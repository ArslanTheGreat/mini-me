--!nonstrict
-- ServerScriptService/BetaServer/Shop
-- Pass 127: one small shop, so the SHOP button has something real behind it. Prices are in shards, the currency
-- the wallet already holds and the HUD already shows. A purchase spends through Wallet, so every move prints the
-- same line every other spend prints. Nothing here is a placeholder: the one item raises the pickaxe tier, and
-- ToolOwn rebuilds the tool in the hand from that same number.
-- FIRST-REWARD: the pickaxe price and glimmer cost come from PickaxeLadder for the player's next tier, and the
-- pickaxe cap is the ladder's length; both wallets are charged, and a short wallet is named in the refusal.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- A core carries gradeName ('I' to 'V') and grade (1 to 5); Claim and Shop both read the name
-- through this one pure module, so neither can compare a number against a name again.
local GradeLabel = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("GradeLabel"))
local PickaxeLadder = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeLadder"))

local Shop = {}

local MAX_PICK = math.min(PickaxeLadder.MAX_TIER, #PickaxeLadder.rows)
Shop.MAX_TIER = MAX_PICK

local ITEMS = {
	{
		id = "pick_up",
		name = "Pickaxe tier up",
		note = "One step up the five-tier ladder. The blade in your hand changes.",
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

-- The next pickaxe rung for one tier, read straight from the ladder: name, shards, glimmer, and whether
-- there is a rung left to buy.
function Shop.pickOffer(pick: number)
	local level = math.clamp(math.floor(tonumber(pick) or 1), 1, MAX_PICK)
	local row = PickaxeLadder.row(math.min(level + 1, MAX_PICK))
	return {
		key = row.key,
		name = row.name,
		price = tonumber(row.price) or 0,
		glimmer = tonumber(row.glimmer) or 0,
		canUpgrade = level < MAX_PICK,
	}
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

local function refuse(player, itemName: string, line: string)
	print(string.format("[Shop] %s refused %s: %s", player.Name, itemName, line))
	return { ok = false, line = line }
end

function Shop.state(player)
	local wallet = Wallet().ensure(player)
	local pick = tonumber(player:GetAttribute("BETA_Pick")) or 1
	local list = {}
	for _, item in ipairs(ITEMS) do
		local price = item.price or 0
		local glimmer = 0
		local canBuy = false
		if item.id == "pick_up" then
			local offer = Shop.pickOffer(pick)
			price = offer.price
			glimmer = offer.glimmer
			canBuy = offer.canUpgrade and (wallet.shards or 0) >= price and (wallet.glimmer or 0) >= glimmer
		else
			canBuy = (wallet[item.kind] or 0) >= price
		end
		table.insert(list, {
			id = item.id,
			name = item.name,
			note = item.note,
			price = price,
			glimmer = glimmer,
			kind = item.kind,
			canBuy = canBuy,
		})
	end
	return {
		items = list,
		shards = wallet.shards or 0,
		glimmer = wallet.glimmer or 0,
		lumen = wallet.lumen or 0,
		pick = pick,
		maxTier = MAX_PICK,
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
	local profile = Save().profile(player)
	if item.id == "pick_up" then
		local pick = math.clamp(math.floor(tonumber(profile.pick) or 1), 1, MAX_PICK)
		if pick >= MAX_PICK then
			return refuse(player, item.name, string.format("pickaxe is already at max tier (%d of %d)", pick, MAX_PICK))
		end
		local offer = Shop.pickOffer(pick)
		local price = offer.price
		local glimmerCost = offer.glimmer
		local wallet = Wallet().ensure(player)
		local shards = tonumber(wallet.shards) or 0
		local glimmer = tonumber(wallet.glimmer) or 0
		if shards < price then
			return refuse(player, item.name, string.format("not enough shards (%d of %d)", shards, price))
		end
		if glimmer < glimmerCost then
			return refuse(player, item.name, string.format("not enough glimmer (%d of %d)", glimmer, glimmerCost))
		end
		local okShards, shardsAfter = Wallet().spend(player, "shards", price, "shop pick_up")
		if not okShards then
			return refuse(player, item.name, string.format("not enough shards (%d of %d)", shardsAfter, price))
		end
		local okGlimmer, glimmerAfter = Wallet().spend(player, "glimmer", glimmerCost, "shop pick_up glimmer")
		if not okGlimmer then
			Wallet().add(player, "shards", price, "shop pick_up refund")
			return refuse(player, item.name, string.format("not enough glimmer (%d of %d)", glimmerAfter, glimmerCost))
		end
		profile.pick = math.min(MAX_PICK, pick + 1)
		player:SetAttribute("BETA_Pick", profile.pick)
		Save().save(player)
		print(string.format("[Shop] %s bought %s for %d shards + %d glimmer, shards %d glimmer %d",
			player.Name, item.name, price, glimmerCost, shardsAfter, glimmerAfter))
	else
		local ok, balance = Wallet().spend(player, item.kind, item.price, "shop " .. item.id)
		if not ok then
			return refuse(player, item.name, string.format("not enough %s (%d of %d)", item.kind, balance, item.price))
		end
		Save().save(player)
		print(string.format("[Shop] %s bought %s for %d %s, wallet %d", player.Name, item.name, item.price, item.kind, balance))
	end
	Save().save(player)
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
	buyFn.OnServerInvoke = function(player, id, action)
		return Shop.buy(player, tostring(id), action)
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

-- The live SHOP panel is FieldBag (Gear tab); its state and buy calls come from Outfitters.
local Outfitters = require(script.Parent.Parent:WaitForChild("Outfitters"))
local WalletMod = require(script.Parent:WaitForChild("Wallet"))
function Shop.state(player)
	local data = Outfitters.state(player)
	if type(data) == "table" then
		local shards = WalletMod.balance(player, "shards")
		local glimmer = WalletMod.balance(player, "glimmer")
		local pick = tonumber(data.pick) or 1
		for _, item in ipairs(data.items or {}) do
			local owned = data.owned and data.owned[item.id] == true
			if item.id == "pick_up" then
				item.canBuy = pick < MAX_PICK and (item.price or 0) <= shards and (item.glimmer or 0) <= glimmer
			else
				item.canBuy = (not owned) and (item.price or 0) <= shards and (item.glimmer or 0) <= glimmer
			end
		end
	end
	return data
end
function Shop.buy(player, id, action)
	local result = Outfitters.request(player, tostring(id), action or "buy")
	if type(result) ~= "table" then
		return {ok=false, line="Try again in a moment"}
	end
	if result.ok == nil then
		result.ok = result.items ~= nil and result.owned ~= nil
	end
	return result
end

return Shop
