-- Save profile. The server owns it; the client only reads attributes.
-- Studio may block DataStore, so every call is guarded and falls back to memory.

local Config = require(game:GetService('ReplicatedStorage').Shared.Config)
local DataStoreService = game:GetService('DataStoreService')

local Save = {}

-- Pass 84: one owner. A module replaced during a live session becomes a second instance with its own
-- cache, so the miner and the bench saw two core lists. The table now lives in a registry instance in
-- ServerStorage, and every instance of this module borrows the same one.
local ServerStorage = game:GetService("ServerStorage")

-- Pass 86: no instance keeps its own table. Every call asks the registry for the one table of profiles,
-- so a module replaced during a live session cannot split the miner from the bench.
local function registry()
	local reg = ServerStorage:FindFirstChild("HG_SaveRegistry")
	if not reg or not reg:IsA("BindableFunction") then
		if reg then
			reg:Destroy()
		end
		reg = Instance.new("BindableFunction")
		reg.Name = "HG_SaveRegistry"
		local fresh = {}
		reg.OnInvoke = function()
			return { profiles = fresh }
		end
		reg.Parent = ServerStorage
	end
	local ok, shared = pcall(function()
		return reg:Invoke()
	end)
	if ok and type(shared) == "table" and type(shared.profiles) == "table" then
		return shared.profiles
	end
	-- the registry's owner is gone: adopt it with a table of our own so the world keeps one list
	local fresh = {}
	reg.OnInvoke = function()
		return { profiles = fresh }
	end
	return fresh
end

local store = nil
do
	local ok, res = pcall(function() return DataStoreService:GetDataStore(Config.save.storeName) end)
	store = if ok then res else nil
	if not store then warn('[BETA] no DataStore; profiles live in memory only') end
end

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

function Save.profile(player)
	local profiles = registry()
	local p = profiles[player.UserId]
	if not p then
		p = blank()
		profiles[player.UserId] = p
	end
	p.cores = p.cores or {}
	return p
end

function Save.load(player)
	local p = Save.profile(player)
	if not store then return p end
	local ok, data = pcall(function()
		return store:GetAsync(Config.save.keyPrefix .. player.UserId)
	end)
	if ok and type(data) == 'table' then
		for key, value in pairs(blank()) do
			if data[key] ~= nil then p[key] = data[key] end
		end
	end
	-- old saves: a shard count becomes the wallet, and the wallet always has three counters
	p.wallet = p.wallet or { shards = 0, glimmer = 0, lumen = 0 }
	for _, kind in ipairs({ 'shards', 'glimmer', 'lumen' }) do
		local n = p.wallet[kind]
		p.wallet[kind] = if type(n) == 'number' and n > 0 then math.floor(n) else 0
	end
	if p.wallet.shards == 0 then
		local legacy = if type(data) == 'table' then (data.wallet and 0 or data.shards) else 0
		if type(legacy) == 'number' and legacy > 0 then
			p.wallet.shards = math.floor(legacy)
		end
	end
	return p
end

-- One line that says what is in the profile, so every save can be read in the output.
function Save.summary(player)
	local p = registry()[player.UserId]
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

-- Writes the profile now. No interval, no queue: the caller decides when a moment matters
-- (a core cut, a core banked, a purchase, leaving), and this writes it.
function Save.save(player)
	local p = registry()[player.UserId]
	if not p then
		return false
	end
	local ok = false
	if store then
		ok = pcall(function()
			store:SetAsync(Config.save.keyPrefix .. player.UserId, p)
		end)
	end
	print(string.format("[Save] wrote profile for %s (store=%s) %s", player.Name, tostring(ok), Save.summary(player)))
	return ok
end

function Save.push(player)
	local p = Save.profile(player)
	p.wallet = p.wallet or { shards = 0, glimmer = 0, lumen = 0 }
	p.shards = p.wallet.shards
	player:SetAttribute('BETA_Cores', #p.cores)
	player:SetAttribute('BETA_Shards', p.wallet.shards)
	player:SetAttribute('W_Shards', p.wallet.shards)
	player:SetAttribute('W_Glimmer', p.wallet.glimmer)
	player:SetAttribute('W_Lumen', p.wallet.lumen)
	player:SetAttribute('BETA_Pick', p.pick)
end

function Save.toast(player, text)
	player:SetAttribute('BETA_Toast', text)
	player:SetAttribute('BETA_ToastAt', os.clock())
end

return Save