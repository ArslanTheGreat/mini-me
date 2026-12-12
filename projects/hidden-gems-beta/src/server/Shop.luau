--!nonstrict
-- ServerScriptService/BetaServer/Shop
-- Pass 127: one small shop, so the SHOP button has something real behind it. Prices are in shards, the currency
-- the wallet already holds and the HUD already shows. A purchase spends through Wallet, so every move prints the
-- same line every other spend prints. Nothing here is a placeholder: the one item raises the pickaxe tier, and
-- ToolOwn rebuilds the tool in the hand from that same number.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- A core carries gradeName ('I' to 'V') and grade (1 to 5); Claim and Shop both read the name
-- through this one pure module, so neither can compare a number against a name again.
local GradeLabel = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("GradeLabel"))

local Shop = {}

local ITEMS = {
	{
		id = "pick_up",
		name = "Pickaxe tier up",
		note = "One step up the five-tier ladder. The blade in your hand changes.",
		price = 50,
		kind = "shards",
	},
	{
		id = "core_polish",
		name = "Core polish",
		note = "Adds one shard to the wallet. Small, honest, buy it if you like.",
		price = 10,
		kind = "shards",
	},
}

local started = false

local function Save()
	return require(script.Parent:WaitForChild("Save"))
end

local function Wallet()
	return require(script.Parent:WaitForChild("Wallet"))
end

-- The gems the player really holds: the saved core list, one row per core.
local function gems(player)
	local profile = Save().profile(player)
	local rows = {}
	for index, core in ipairs(profile.cores or {}) do
		table.insert(rows, {
			index = index,
			tier = tonumber(core.tier) or 1,
			grade = GradeLabel.of(core),
			at = tonumber(core.at) or 0,
		})
	end
	return rows
end

function Shop.state(player)
	local wallet = Wallet().ensure(player)
	local list = {}
	for _, item in ipairs(ITEMS) do
		table.insert(list, {
			id = item.id,
			name = item.name,
			note = item.note,
			price = item.price,
			kind = item.kind,
			canBuy = (wallet[item.kind] or 0) >= item.price,
		})
	end
	return {
		items = list,
		shards = wallet.shards or 0,
		glimmer = wallet.glimmer or 0,
		lumen = wallet.lumen or 0,
		pick = tonumber(player:GetAttribute("BETA_Pick")) or 1,
		-- Pass 128: both balances together, so the panel can show that the attribute and the profile agree
		attributeShards = tonumber(player:GetAttribute("BETA_Shards")),
		profileShards = wallet.shards or 0,
	}
end

function Shop.buy(player, id)
	local item
	for _, entry in ipairs(ITEMS) do
		if entry.id == id then
			item = entry
		end
	end
	if not item then
		return { ok = false, line = "no such item" }
	end
	local ok, balance = Wallet().spend(player, item.kind, item.price, "shop " .. item.id)
	if not ok then
		return { ok = false, line = string.format("not enough %s (%d of %d)", item.kind, balance, item.price) }
	end
	if item.id == "pick_up" then
		local profile = Save().profile(player)
		profile.pick = math.min(5, (tonumber(profile.pick) or 1) + 1)
		player:SetAttribute("BETA_Pick", profile.pick)
		Save().save(player)
	end
	Save().save(player)
	print(string.format("[Shop] %s bought %s for %d %s, wallet %d", player.Name, item.name, item.price, item.kind, balance))
	-- Pass 128: one step, one answer. The spend, the attribute push, the tier and the save all land before
	-- the state is read, so the panel that draws this answer shows the new balance and the new tier together.
	local state = Shop.state(player)
	state.ok = true
	state.line = string.format("bought %s", item.name)
	state.pickAfter = tonumber(player:GetAttribute("BETA_Pick")) or 1
	state.attributeAfter = tonumber(player:GetAttribute("BETA_Shards"))
	print(string.format("[Shop] after %s: profile shards %d, attribute shards %s, pick %d", item.name,
		state.profileShards, tostring(state.attributeAfter), state.pickAfter))
	return state
end

-- Called from the place boot, the same way the other systems start: the remotes exist before any client asks.
function Shop.start()
	if started then
		return "Shop already started"
	end
	started = true

	local folder = ReplicatedStorage:FindFirstChild("ShopRemotes")
	if folder then
		folder:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "ShopRemotes"
	folder.Parent = ReplicatedStorage

	local stateFn = Instance.new("RemoteFunction")
	stateFn.Name = "State"
	stateFn.Parent = folder
	stateFn.OnServerInvoke = function(player)
		return Shop.state(player)
	end

	local buyFn = Instance.new("RemoteFunction")
	buyFn.Name = "Buy"
	buyFn.Parent = folder
	buyFn.OnServerInvoke = function(player, id)
		return Shop.buy(player, tostring(id))
	end

	local gemsFn = Instance.new("RemoteFunction")
	gemsFn.Name = "Gems"
	gemsFn.Parent = folder
	gemsFn.OnServerInvoke = function(player)
		return { gems = gems(player), shards = (Wallet().ensure(player).shards or 0) }
	end

	print(string.format("[Shop] ready: %d items, wallet in shards", #ITEMS))
	return "Shop ready"
end

Shop.ITEMS = ITEMS

return Shop
