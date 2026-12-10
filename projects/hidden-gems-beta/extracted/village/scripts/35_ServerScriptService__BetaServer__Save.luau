-- ServerScriptService/BetaServer/Save  [ModuleScript]  enabled=True
-- Save profile. The server owns it; the client only reads attributes.
-- Studio may block DataStore, so every call is guarded and falls back to memory.

local Config = require(game:GetService('ReplicatedStorage').Shared.Config)
local DataStoreService = game:GetService('DataStoreService')

local Save = {}
local cache = {}
local store = nil
do
	local ok, res = pcall(function() return DataStoreService:GetDataStore(Config.save.storeName) end)
	store = if ok then res else nil
	if not store then warn('[BETA] no DataStore; profiles live in memory only') end
end

local function blank()
	return {
		cores = {},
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
	local p = cache[player.UserId]
	if not p then
		p = blank()
		cache[player.UserId] = p
	end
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
	return p
end

function Save.save(player)
	local p = cache[player.UserId]
	if not p or not store then return end
	pcall(function()
		store:SetAsync(Config.save.keyPrefix .. player.UserId, p)
	end)
end

function Save.push(player)
	local p = Save.profile(player)
	player:SetAttribute('BETA_Cores', #p.cores)
	player:SetAttribute('BETA_Shards', p.shards)
	player:SetAttribute('BETA_Pick', p.pick)
end

function Save.toast(player, text)
	player:SetAttribute('BETA_Toast', text)
	player:SetAttribute('BETA_ToastAt', os.clock())
end

return Save
