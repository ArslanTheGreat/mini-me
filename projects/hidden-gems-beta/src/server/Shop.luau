--!nonstrict
-- ServerScriptService/BetaServer/Shop
-- Pass 127: one small shop, so the SHOP button has something real behind it. The live SHOP panel is FieldBag
-- (Gear tab): Shop.state and Shop.buy are one wrapper around Outfitters, which builds the pick_up row from
-- PickaxeLadder (Stone Pickaxe 250 Shards + 20 Glimmer) and spends through Wallet.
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

	local gemkinFn = Instance.new("RemoteFunction")
	gemkinFn.Name = "Gemkin"
	gemkinFn.Parent = folder
	gemkinFn.OnServerInvoke = function(player, id)
		return Shop.gemkin(player, id)
	end

	print(string.format("[Shop] ready: %d items, wallet in shards", #ITEMS))
	return "Shop ready"
end

Shop.ITEMS = ITEMS

-- The live SHOP panel is FieldBag (Gear tab); its state and buy calls come from Outfitters.
-- These are the only Shop.state and Shop.buy definitions; Shop.start calls Shop.buy with all three arguments.
local Outfitters = require(script.Parent.Parent:WaitForChild("Outfitters"))
local WalletMod = require(script.Parent:WaitForChild("Wallet"))
local Growth = require(script.Parent.Parent:WaitForChild("GemGrowth"))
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

-- Round 14: the Gemkin screen asks here. No id reads the list; an id spends copies on one step.
function Shop.gemkin(player, id)
	local profile = Save().profile(player)
	local line = nil
	local ok = nil
	if type(id) == "string" and id ~= "" then
		ok, line = Growth.upgrade(profile, id)
		if ok then
			Save().push(player)
			Save().save(player)
		end
	end
	local screen = Growth.screen(profile)
	screen.ok = ok
	screen.line = line or string.format("%d Gemkin in your bag", screen.held or 0)
	return screen
end

return Shop
