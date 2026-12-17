-- Save profile. The server owns it; the client only reads attributes.
-- Studio may block DataStore, so every call is guarded and falls back to memory.
--
-- Pass 129: a write that fails is kept and retried in the background, and it is never thrown away.
-- The profile carries a saved revision, and a write refuses to replace a profile with a revision the
-- session has not seen, so an older session can never write over a newer one.
-- The module also publishes ReplicatedStorage.BetaClient, the folder the clients wait for.

local Config = require((game:GetService('ReplicatedStorage') :: any).Shared.Config)
local DataStoreService = game:GetService('DataStoreService')
local ReplicatedStorage = game:GetService('ReplicatedStorage')
local HttpService = game:GetService('HttpService')

local Save: any = {}

-- One profile per connection. The saved revision protects a newer session from stale writes.
local sessions = setmetatable({}, { __mode = "k" })
local closing = false
local studioTest = game:GetService("RunService"):IsStudio() and game:GetService("ServerStorage"):GetAttribute("HG_IsolatedReview") == true
local store
if not studioTest then
	local ok, result = pcall(function() return DataStoreService:GetDataStore(Config.save.storeName) end)
	if ok then store = result end
end
local Logic = require((game :: any).ReplicatedStorage.Shared.WalletLogic)

-- writes the store refused, keyed by user id: { key, expected, snapshot, attempts }
local pending = {}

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
		wallet = { shards = 0, glimmer = 0, lumen = 0 },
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
	p.wallet = Logic.normalise(p.wallet)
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
	p.wallet = p.wallet or { shards = 0, glimmer = 0, lumen = 0 }
	p.shards = p.wallet.shards or 0
	p.dust = p.wallet.shards or 0
	p.pick = p.pick or 1
	player:SetAttribute("BETA_Cores", #p.cores)
	player:SetAttribute("BETA_Shards", p.wallet.shards or 0)
	player:SetAttribute("W_Shards", p.wallet.shards or 0)
	player:SetAttribute("W_Glimmer", p.wallet.glimmer or 0)
	player:SetAttribute("W_Lumen", p.wallet.lumen or 0)
	player:SetAttribute("BETA_Pick", p.pick)
end

function Save.load(player)
	local s = sessions[player]
	if s then
		while s.loading do task.wait() end
		return s.profile
	end
	if closing or player.Parent == nil then return blank() end
	s = { loading = true, profile = blank(), writable = false, key = Config.save.keyPrefix .. player.UserId, player = player }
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
	else
		-- Pass 6 round 6: a failed or missing store must not publish a blank zeroed profile to the
		-- player. Keep the session unwritable, mark the failure and show the unavailable message.
		s.loadFailed = true
		if ok then
			warn("[Save] Load failed, no store, writes blocked for this session")
		else
			warn("[Save] Load failed, writes blocked for this session", value)
		end
	end
	s.loading = false
	local state = s.writable and "ready" or ((studioTest or s.preview) and "test" or "unavailable")
	player:SetAttribute("HG_SaveState", state)
	publish(state)
	if s.loadFailed then
		Save.toast(player, "Save unavailable: progress will not be saved this session")
	else
		pushProfile(player, s.profile)
	end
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
		"glimmer=" .. tostring((p.wallet and p.wallet.glimmer) or 0),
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
local function remember(s, player)
	pending[s.key] = {
		key = s.key,
		player = player,
		userId = player and player.UserId or nil,
		expected = s.expected,
		snapshot = copy(s.profile),
		attempts = 0,
	}
end

-- Retry one kept snapshot with the revision guard. Returns ok and a short reason.
local function retryPending(key, entry): (boolean, string)
	if not store then return false, "no store" end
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
	-- Pass 7 round 15: a retried write publishes a new revision, so keep the live session's expected
	-- revision in step and its next Save.save is not refused as a false conflict.
	local revision = result.saveRevision
	if revision ~= nil then
		for player, session in pairs(sessions) do
			if session.key == key then
				session.expected = revision
				if session.profile then
					session.profile.saveRevision = revision
				end
				-- Pass 8 round 1: a successful background retry clears the player's retry badge too,
				-- instead of leaving HG_SaveState at retry until the next Save.save or publish.
				if player and player.SetAttribute then
					player:SetAttribute("HG_SaveState", "ready")
				end
				if session.player then
					session.player:SetAttribute("HG_SaveState", "ready")
				end
			end
		end
	end
	return true, "ok"
end

-- Serialize writers. Snapshot after acquiring the slot so later calls include all prior changes.
function Save.save(player)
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
	remember(s, player)
	player:SetAttribute("HG_SaveState", "retry")
	publish("retry")
	warn(string.format("[Save] write refused for %s (%s), kept for retry", player.Name, why))
	return false
end

-- Pass 9 round 1: a conflict stops the matching session from writing and tells the player, even
-- when the conflict is found by the retry worker or the shutdown flush.
local function markConflict(key, who)
	for player, session in pairs(sessions) do
		if session.key == key then
			session.writable = false
			player:SetAttribute("HG_SaveState", "conflict")
		end
	end
	-- Pass 11 round 2: after Save.leave removed the session, the pending snapshot still carries
	-- its player, so the conflict state reaches the client instead of being lost.
	if who then
		who:SetAttribute("HG_SaveState", "conflict")
	end
end

-- The retry worker. A refused write is never dropped: it is tried again every 5 s until the store takes
-- it, or until the store says a newer profile is there, which is the one case where writing would lose data.
task.spawn(function()
	while true do
		task.wait(5)
		if store and next(pending) ~= nil then
			for key, entry in pairs(pending) do
				local ok, why = retryPending(key, entry)
				if ok then
					pending[key] = nil
					publish("ready")
					print(string.format("[Save] retry wrote %s after %d attempt(s)", key, entry.attempts + 1))
				elseif why == "newer profile" then
					pending[key] = nil
					markConflict(key, entry.player)
					publish("conflict")
					warn(string.format("[Save] dropped a retry for %s: the store holds a newer profile", key))
				else
					entry.attempts += 1
					if entry.attempts % 6 == 1 then
						warn(string.format("[Save] retry %d for %s failed: %s", entry.attempts, key, tostring(why)))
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
	-- Last chance: retry and await every refused snapshot before the server closes. A successful retry
	-- clears pending; a store that still refuses keeps the snapshot in pending for the next flush.
	for key, entry in pairs(table.clone(pending)) do
		if store then
			local ok, why = retryPending(key, entry)
			if ok then
				pending[key] = nil
				publish("ready")
				print(string.format("[Save] shutdown retry wrote %s after %d attempt(s)", key, entry.attempts + 1))
			elseif why == "newer profile" then
				pending[key] = nil
				markConflict(key, entry.player)
				publish("conflict")
				warn(string.format("[Save] dropped a shutdown retry for %s: the store holds a newer profile", key))
			else
				entry.attempts += 1
				warn(string.format("[Save] server closing with a write still pending: %s (kept: %s)", key, tostring(why)))
			end
		else
			warn(string.format("[Save] server closing with a write still pending: %s (kept: no store)", key))
		end
	end
end

function Save.push(player)
	local s = sessions[player]
	if s and s.loadFailed then
		return
	end
	pushProfile(player, Save.profile(player))
end

function Save.toast(player, text)
	player:SetAttribute('BETA_Toast', text)
	player:SetAttribute('BETA_ToastAt', os.clock())
end

-- Pass 4 loose end: the server boot path binds shutdown once, so Save.flush runs on a real close.
-- Pass 5 round 4: the same boot path binds PlayerRemoving once, so a normal leave runs Save.leave
-- and starts its immediate save instead of waiting for the 60 s loop or server close.
local shutdownBound = false
local leaveBound = false

function Save.bindLeave()
	if leaveBound then
		return false
	end
	local ok, Players = pcall(function()
		return game:GetService("Players")
	end)
	if not ok or not Players or not Players.PlayerRemoving then
		return false
	end
	local connected = pcall(function()
		Players.PlayerRemoving:Connect(function(player)
			Save.leave(player)
		end)
	end)
	if not connected then
		return false
	end
	leaveBound = true
	return true
end

function Save.bindShutdown()
	Save.bindLeave()
	if shutdownBound then
		return false
	end
	if type(game.BindToClose) ~= "function" then
		return false
	end
	shutdownBound = true
	game:BindToClose(function()
		Save.flush()
	end)
	return true
end

-- Bind PlayerRemoving and shutdown on module load so a restore keeps the round 11 leave fix.
Save.bindShutdown()

return Save
