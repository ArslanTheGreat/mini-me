-- Save profile. The server owns it; the client only reads attributes.
-- Studio may block DataStore, so every call is guarded and falls back to memory.
--
-- Pass 129: a write that fails is kept and retried in the background, and it is never thrown away.
-- The profile carries a saved revision, and a write refuses to replace a profile with a revision the
-- session has not seen, so an older session can never write over a newer one.
-- The module also publishes ReplicatedStorage.BetaClient, the folder the clients wait for.

local Config = require(game:GetService('ReplicatedStorage').Shared.Config)
local DataStoreService = game:GetService('DataStoreService')
local ReplicatedStorage = game:GetService('ReplicatedStorage')
local HttpService = game:GetService('HttpService')

local Save = {}

-- One profile per connection. The saved revision protects a newer session from stale writes.
local sessions = setmetatable({}, { __mode = "k" })
local closing = false
local studioTest = game:GetService("RunService"):IsStudio() and game.ServerStorage:GetAttribute("HG_IsolatedReview") == true
local store
if not studioTest then
	local ok, result = pcall(function() return DataStoreService:GetDataStore(Config.save.storeName) end)
	if ok then store = result end
end
local Logic = require(game.ReplicatedStorage.Shared.WalletLogic)
local Levels = require(game.ReplicatedStorage.Shared.Levels)

-- writes the store refused, keyed by user id: { key, expected, snapshot, attempts }
local pending = {}
-- Pass 53: the client-ready handshake is logged once per player, never on every remote spam.
local readySeen = setmetatable({}, { __mode = "k" })

-- ---------------------------------------------------------------- the client link
-- ReplicatedStorage.BetaClient is the folder a client waits for. This module creates it on boot, before
-- any player joins, and keeps its SaveState current: ready, retry, conflict, test or unavailable.
local function publish(state: string)
	local folder = ReplicatedStorage:FindFirstChild("BetaClient")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "BetaClient"
		local version = Instance.new("StringValue")
		version.Name = "Version"
		version.Value = "129"
		version.Parent = folder
		local mode = Instance.new("StringValue")
		mode.Name = "SaveMode"
		mode.Value = if store then "datastore" else (studioTest and "test" or "unavailable")
		mode.Parent = folder
		folder.Parent = ReplicatedStorage
		print(string.format("[Save] ReplicatedStorage.BetaClient published, mode %s", mode.Value))
	end
	local stateValue = folder:FindFirstChild("SaveState")
	if not stateValue then
		stateValue = Instance.new("StringValue")
		stateValue.Name = "SaveState"
		stateValue.Parent = folder
	end
	if stateValue.Value ~= state then
		stateValue.Value = state
		print(string.format("[Save] save state now %s", state))
	end
	-- the handshake: a client says it found the folder, and the server logs it, so a slow boot is visible
	local report = folder:FindFirstChild("ClientReady")
	if not report then
		report = Instance.new("RemoteEvent")
		report.Name = "ClientReady"
		report.Parent = folder
		report.OnServerEvent:Connect(function(player)
			if typeof(player) ~= "Instance" or not player:IsA("Player") then
				return
			end
			if readySeen[player] then
				return
			end
			readySeen[player] = true
			print(string.format("[Save] client link ready for %s (version %s, save %s)", player.Name,
				tostring(folder:FindFirstChild("Version") and folder.Version.Value or "?"), state))
		end)
	end
end

-- the test store needs copy(), so it is created after the helpers below. publish() runs first.
publish("starting")

local function blank()
	return {
		cores = {},
		wallet = { shards = 0, exp = 0, lumen = 0 },
		exp = 0,
		shards = 0,
		gems = {},
		pick = 1,
		tutorialDone = false,
		firstRunDone = false,
		inventory = {},
		equipped = {},
	}
end

local function copy(t)
	if type(t) ~= "table" then return t end
	local result = {}
	for k, v in pairs(t) do result[k] = copy(v) end
	return result
end

local function hydrate(data)
	local p = blank()
	if data == nil then return p end
	assert(type(data) == "table", "Bad profile")
	-- Preserve extension fields, including cards, party and future guide data.
	for key, value in pairs(data) do p[key] = value end
	for _,key in {"inventory","equipped","cores","gems","cards","well","wallet"} do
		assert(data[key] == nil or type(data[key]) == "table", "Bad "..key)
	end
	if data.wallet == nil then p.wallet.shards = data.shards or data.dust or 0 end
	-- 2026-12-19: migrate an old Glimmer balance into EXP once. Never error on junk.
	if type(p.wallet) == "table" and p.wallet.exp == nil then
		local old = p.wallet.glimmer
		if type(old) == "number" and old == old and old ~= math.huge and old ~= -math.huge and old > 0 then
			p.wallet.exp = math.floor(old)
		end
	end
	if type(p.glimmer) == "number" and p.glimmer == p.glimmer and p.glimmer ~= math.huge and p.glimmer ~= -math.huge and p.glimmer > 0 then
		p.wallet.exp = math.max(tonumber(p.wallet.exp) or 0, math.floor(p.glimmer))
	end
	p.wallet = Logic.normalise(p.wallet)
	p.exp = math.max(tonumber(p.exp) or 0, p.wallet.exp or 0)
	p.shards, p.dust = p.wallet.shards, p.wallet.shards
	local keys, list = {}, {}
	for key, value in pairs(p.cores) do
		assert(tonumber(key) and type(value) == "table", "Invalid core record")
		table.insert(keys, key)
	end
	table.sort(keys, function(a,b) return tonumber(a) < tonumber(b) end)
	for _, key in ipairs(keys) do table.insert(list, p.cores[key]) end
	p.cores = list
	return p
end

-- Pass 3 round 9: a loaded profile publishes every counter the wallet HUD and the bag read at spawn,
-- so the first frame of a session shows the saved wallet, core count and pick tier instead of zero.
local function pushProfile(player: Player, p: any)
	p.wallet = p.wallet or { shards = 0, exp = 0, lumen = 0 }
	p.shards = p.wallet.shards or 0
	p.dust = p.wallet.shards or 0
	p.exp = math.max(tonumber(p.exp) or 0, tonumber(p.wallet.exp) or 0)
	local level, into, need = Levels.fromExp(p.exp)
	p.pick = p.pick or 1
	player:SetAttribute("BETA_Cores", #p.cores)
	player:SetAttribute("BETA_Shards", p.wallet.shards or 0)
	player:SetAttribute("W_Shards", p.wallet.shards or 0)
	player:SetAttribute("W_EXP", p.wallet.exp or 0)
	player:SetAttribute("W_Level", level)
	player:SetAttribute("W_ExpNow", into)
	player:SetAttribute("W_ExpNeed", need)
	player:SetAttribute("W_Lumen", p.wallet.lumen or 0)
	player:SetAttribute("BETA_Pick", p.pick)
end

function Save.load(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return blank()
	end
	local s = sessions[player]
	if s then
		while s.loading do task.wait() end
		return s.profile
	end
	if closing or player.Parent == nil then return blank() end
	s = { loading = true, profile = blank(), writable = false, key = Config.save.keyPrefix .. player.UserId }
	sessions[player] = s
	local ok, value = pcall(function()
		if not store then return nil end
		local options = Instance.new("DataStoreGetOptions")
		options.UseCache = false
		local data = store:GetAsync(s.key, options)
		return hydrate(data)
	end)
	if ok and value then
		s.profile, s.writable = value, true
		s.expected = value.saveRevision
	elseif not ok and game:GetService("RunService"):IsStudio() and string.find(string.lower(tostring(value)), "studio access to api", 1, true) then
		-- API access is off. Keep Play usable without enabling data store access.
		s.preview = true
		warn("[Save] Studio preview only. Progress is temporary.")
	elseif not ok then
		warn("[Save] Load failed, writes blocked for this session", value)
	end
	s.loading = false
	local state = s.writable and "ready" or ((studioTest or s.preview) and "test" or "unavailable")
	player:SetAttribute("HG_SaveState", state)
	publish(state)
	pushProfile(player, s.profile)
	return s.profile
end

Save.profile = Save.load

function Save.isTest(player)
	local s = sessions[player]
	return studioTest or (s ~= nil and s.preview == true)
end

-- One line that says what is in the profile, so every save can be read in the output.
function Save.summary(player)
	local p = sessions[player] and sessions[player].profile
	if not p then
		return "no profile"
	end
	local parts = {
		"cores=" .. tostring(#p.cores),
		"shards=" .. tostring((p.wallet and p.wallet.shards) or p.shards),
		"exp=" .. tostring((p.wallet and p.wallet.exp) or 0),
		"lumen=" .. tostring((p.wallet and p.wallet.lumen) or 0),
		"pick=" .. tostring(p.pick),
	}
	if p.owned then
		local count = 0
		for _ in pairs(p.owned) do
			count += 1
		end
		table.insert(parts, "girls=" .. tostring(count))
	end
	return table.concat(parts, " ")
end

-- One write attempt, with the revision guard. Returns ok and a short reason.
local function attempt(s, player): (boolean, string)
	local conflict = false
	local ok, result = pcall(function()
		local snapshot = copy(s.profile)
		snapshot.saveRevision = HttpService:GenerateGUID(false)
		return store:UpdateAsync(s.key, function(previous, info)
			if (previous ~= nil and type(previous) ~= "table") or ((previous and previous.saveRevision) ~= s.expected) then
				conflict = true
				return nil
			end
			return snapshot, { player.UserId }, info and info:GetMetadata() or {}
		end)
	end)
	if conflict then return false, "newer profile" end
	if not ok then return false, tostring(result) end
	if result == nil then return false, "no result" end
	s.expected = result.saveRevision
	s.profile.saveRevision = s.expected
	return true, "ok"
end

-- Keep a refused write. The retry worker below owns it until the store takes it.
local function remember(s)
	pending[s.key] = {
		key = s.key,
		expected = s.expected,
		snapshot = copy(s.profile),
		attempts = 0,
	}
end

-- Retry one kept snapshot with the revision guard. Returns ok and a short reason.
local function retryPending(key, entry): (boolean, string)
	local conflict = false
	local snapshot = copy(entry.snapshot)
	snapshot.saveRevision = HttpService:GenerateGUID(false)
	local ok, result = pcall(function()
		return store:UpdateAsync(key, function(previous, info)
			if (previous ~= nil and type(previous) ~= "table") or ((previous and previous.saveRevision) ~= entry.expected) then
				conflict = true
				return nil
			end
			return snapshot, (entry.userId and { entry.userId } or nil), info and info:GetMetadata() or {}
		end)
	end)
	if conflict then return false, "newer profile" end
	if not ok then return false, tostring(result) end
	if result == nil then return false, "no result" end
	-- Pass 19 round 20: a retried write publishes a new revision, so keep the live session and any
	-- newer pending snapshot in step, and only clear the retry badge when nothing else is pending.
	local revision = result.saveRevision
	local pendingNow = pending[key]
	if revision ~= nil then
		if pendingNow and pendingNow ~= entry then
			pendingNow.expected = revision
		end
		local retryStillPending = pendingNow ~= nil and pendingNow ~= entry
		for player, session in pairs(sessions) do
			if session.key == key then
				session.expected = revision
				if session.profile then
					session.profile.saveRevision = revision
				end
				if not retryStillPending then
					if player and player.SetAttribute then
						player:SetAttribute("HG_SaveState", "ready")
					end
					if session.player then
						session.player:SetAttribute("HG_SaveState", "ready")
					end
				end
			end
		end
	end
	return true, "ok"
end

-- Serialize writers. Snapshot after acquiring the slot so later calls include all prior changes.
function Save.save(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false
	end
	local s = sessions[player]
	if not s or not s.writable or s.loading then return false end
	while s.writing do task.wait() end
	if not s.writable or sessions[player] ~= s then return false end
	s.writing = true
	local ok, why = attempt(s, player)
	s.writing = false
	if ok then
		pending[s.key] = nil
		player:SetAttribute("HG_SaveState", "ready")
		publish("ready")
		print(string.format("[Save] wrote profile for %s %s", player.Name, Save.summary(player)))
		return true
	end
	if why == "newer profile" then
		s.writable = false
		player:SetAttribute("HG_SaveState", "conflict")
		publish("conflict")
		warn(string.format("[Save] %s stays unwritten: the store holds a newer profile", player.Name))
		return false
	end
	remember(s)
	player:SetAttribute("HG_SaveState", "retry")
	publish("retry")
	warn(string.format("[Save] write refused for %s (%s), kept for retry", player.Name, why))
	return false
end

-- The retry worker. A refused write is never dropped: it is tried again every 5 s until the store takes
-- it, or until the store says a newer profile is there, which is the one case where writing would lose data.
task.spawn(function()
	while true do
		task.wait(5)
		if store and next(pending) ~= nil then
			for key, entry in pairs(pending) do
				if store then
					local ok, why = retryPending(key, entry)
					if ok then
						if pending[key] == entry then
							pending[key] = nil
							publish("ready")
							print(string.format("[Save] retry wrote %s after %d attempt(s)", key, entry.attempts + 1))
						end
					elseif why == "newer profile" then
						if pending[key] == entry then
							pending[key] = nil
							publish("conflict")
							warn(string.format("[Save] dropped a retry for %s: the store holds a newer profile", key))
						end
					else
						entry.attempts += 1
						if entry.attempts % 6 == 1 then
							warn(string.format("[Save] retry %d for %s failed: %s", entry.attempts, key, tostring(why)))
						end
					end
				end
			end
		end
	end
end)

function Save.leave(player)
	local s = sessions[player]
	if not s or s.closing then return end
	s.closing = true
	if not s.loading and s.writable then
		if not Save.save(player) and s.writable then Save.save(player) end
	end
	sessions[player] = nil
end

function Save.flush()
	closing = true
	for player in pairs(table.clone(sessions)) do task.spawn(Save.leave, player) end
	while next(sessions) do task.wait() end
	-- last chance for anything the store refused earlier
	for key in pairs(pending) do
		print(string.format("[Save] server closing with a write still pending: %s", key))
	end
end

function Save.push(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	pushProfile(player, Save.profile(player))
end

function Save.toast(player, text)
	if typeof(player) ~= "Instance" or not player:IsA("Player") or type(text) ~= "string" then
		return
	end
	player:SetAttribute('BETA_Toast', text)
	player:SetAttribute('BETA_ToastAt', os.clock())
end

local Players = game:GetService("Players")
Players.PlayerRemoving:Connect(function(player)
	Save.leave(player)
end)
return Save
