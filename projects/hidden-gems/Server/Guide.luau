--!nonstrict
-- ServerScriptService/BetaServer/Guide
-- Pass 184: the server side of the guidebook and the free first girl.
-- The pages are Shared/GemkinGuidebook, built from GemkinPools: this file holds no girl, ore kind or weight of its
-- own. What it holds is the player's part - the pages she has bought, her Shards and the girls she carries - and
-- the two writes a client may ask for. Every check and every spend happens here.
--
-- The unlock is saved on the profile as p.guide = { ["2"] = true }, and the free first girl as p.freeGirl = "mica".
-- Save writes the whole profile to the player's key, so both survive a rejoin.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared:WaitForChild("Config"))
local Guidebook = require(Shared:WaitForChild("GemkinGuidebook"))
local Roster = require(Shared:WaitForChild("Roster"))

local Guide = {}
local started = false

local function Save()
	return require(script.Parent:WaitForChild("Save"))
end
local function Wallet()
	return require(script.Parent:WaitForChild("Wallet"))
end

-- the floor pages this player owns: a free page, or one she bought once
local function unlocked(p, floor)
	if Guidebook.isFree(floor) then
		return true
	end
	if type(p) ~= "table" then
		return false
	end
	local book = p.guide
	if type(book) ~= "table" then
		return false
	end
	return book[tostring(floor)] == true or book[floor] == true
end

-- the girls she holds: the list the Gemkin screen draws, from GemGrowth and the copies in her bag
local function ownedOf(p)
	local seen = {}
	if type(p) ~= "table" then
		return seen
	end
	local ok, Growth = pcall(function()
		return require(script.Parent.Parent:WaitForChild("GemGrowth"))
	end)
	if ok and Growth then
		for _, row in ipairs(Growth.owned(p)) do
			seen[row.id] = true
		end
	end
	local inventory = if type(p.inventory) == "table" then p.inventory else {}
	for key in inventory do
		local id = if type(key) == "string" then string.match(key, "^copy:(.+)$") else nil
		if id and Roster.byId[id] then
			seen[id] = true
		end
	end
	return seen
end
-- one small colour a girl for the chip beside her name, taken from her own colours
local function chips()
	local out = {}
	local roster = if type(Roster.all) == "table" then Roster.all else {}
	for _, row in ipairs(roster) do
		local colour = if type(row) == "table" then (row.familyColour or row.clothColour or row.skinColour) else nil
		if typeof(colour) == "Color3" then
			out[row.id] = { math.floor(colour.R * 255 + 0.5), math.floor(colour.G * 255 + 0.5), math.floor(colour.B * 255 + 0.5) }
		end
	end
	return out
end

-- what the screen needs: which pages are open, her Shards, the girls she holds and their chips
function Guide.state(player)
	if typeof(player) ~= "Instance" then
		return { pages = {}, shards = 0, owned = {}, chips = {} }
	end
	local p = Save().profile(player)
	local pages = {}
	local order = if type(Guidebook.floorOrder) == "table" then Guidebook.floorOrder else {}
	for _, floor in ipairs(order) do
		table.insert(pages, {
			id = floor,
			price = Guidebook.priceOf(floor),
			free = Guidebook.isFree(floor),
			unlocked = unlocked(p, floor),
		})
	end
	return {
		pages = pages,
		shards = Wallet().balance(player, "shards") or 0,
		owned = ownedOf(p),
		chips = chips(),
	}
end

local function pageFloor(value)
	local n = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) then
		return nil
	end
	return n
end

-- one buy. The price comes from GemkinGuidebook on this side, never from the client.
function Guide.buy(player, floor)
	if typeof(player) ~= "Instance" then
		return { pages = {}, shards = 0, owned = {}, chips = {} }, "Player missing"
	end
	floor = pageFloor(floor)
	local page = floor and Guidebook.floors[floor]
	if not page then
		return Guide.state(player), "There is no such page"
	end
	if Guidebook.isFree(floor) then
		return Guide.state(player), "That page is free already"
	end
	local p = Save().profile(player)
	if unlocked(p, floor) then
		return Guide.state(player), "That page is already yours"
	end
	local rawPrice = Guidebook.priceOf(floor)
	local price = if type(rawPrice) == "number" and rawPrice == rawPrice and rawPrice ~= math.huge and rawPrice ~= -math.huge and rawPrice >= 0 then math.floor(rawPrice) else 0
	local wallet = Wallet()
	local rawHave = wallet.balance(player, "shards")
	local have = if type(rawHave) == "number" and rawHave == rawHave and rawHave ~= math.huge and rawHave ~= -math.huge and rawHave >= 0 then math.floor(rawHave) else 0
	if have < price then
		return Guide.state(player), string.format("You need %d more Shards", price - have)
	end
	-- a page with no price needs no spend; a paid page is spent here, on the server
	if price > 0 then
		local ok = wallet.spend(player, "shards", price, "guidebook floor " .. tostring(floor))
		if not ok then
			return Guide.state(player), "Not enough Shards"
		end
	end
	p.guide = if type(p.guide) == "table" then p.guide else {}
	p.guide[tostring(floor)] = true
	Save().push(player)
	Save().save(player)
	Save().toast(player, string.format("Floor %d unlocked", floor))
	print(string.format("[Guide] %s bought floor %d for %d Shards, %d left, written to the profile",
		player.Name, floor, price, wallet.balance(player, "shards")))
	return Guide.state(player), string.format("Floor %d unlocked for %d Shards", floor, price)
end
-- The free first girl. Once a profile only: p.freeGirl holds her id after the first grant, so a second join finds
-- it set and gives nothing. Server side, and written with the player.
function Guide.giveStarter(player)
	if typeof(player) ~= "Instance" then
		return false
	end
	local gemkinConfig = if type(Config.Gemkin) == "table" then Config.Gemkin else {}
	local guidebookConfig = if type(gemkinConfig.guidebook) == "table" then gemkinConfig.guidebook else {}
	local id = guidebookConfig.starterId or "mica"
	if not Roster.byId[id] then
		return false
	end
	-- A join can arrive while the profile's own load is still settling, and a write made then can land on a
	-- table the load then puts aside. So the grant is written, read back from the live profile, and tried again
	-- until it is really there. A profile that already holds her stops at once, so she is given one time only.
	for _ = 1, 20 do
		if player.Parent ~= Players then
			return false
		end
		local p = Save().profile(player)
		if type(p) ~= "table" then
			task.wait(0.5)
			continue
		end
		if p.freeGirl ~= nil then
			return false
		end
		if type(p.inventory) ~= "table" then p.inventory = {} end
		p.inventory["copy:" .. id] = (p.inventory["copy:" .. id] or 0) + 1
		if type(p.gemkin) ~= "table" then p.gemkin = {} end
		p.gemkin[id] = p.gemkin[id] or 0
		if type(p.cards) ~= "table" then p.cards = {} end
		if type(p.cards.met) ~= "table" then p.cards.met = {} end
		p.cards.met[id] = p.cards.met[id] or 1
		if type(p.cards.party) ~= "table" then p.cards.party = {} end
		if #p.cards.party == 0 then
			p.cards.party = { id }
		end
		p.freeGirl = id
		if Save().profile(player).freeGirl == id then
			Save().push(player)
			Save().save(player)
			Save().toast(player, "Mica joined you - the guidebook is in the HUD")
			print(string.format("[Guide] %s got her first Gemkin %s free, once", player.Name, id))
			return true
		end
		task.wait(0.5)
	end
	warn(string.format("[Guide] %s has no first Gemkin: the profile never settled", player.Name))
	return false
end

function Guide.start()
	if started then
		return "Guide already started"
	end
	started = true
	local folder = ReplicatedStorage:FindFirstChild("ShopRemotes")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "ShopRemotes"
		folder.Parent = ReplicatedStorage
	end
	local existing = folder:FindFirstChild("Guide")
	if existing then
		existing:Destroy()
	end
	local remote = Instance.new("RemoteFunction")
	remote.Name = "Guide"
	remote.Parent = folder
	remote.OnServerInvoke = function(player, action, floor)
		if action == "buy" then
			local state, line = Guide.buy(player, floor)
			return { state = state, line = line }
		end
		return { state = Guide.state(player), line = nil }
	end
	Players.PlayerAdded:Connect(function(player)
		task.spawn(Guide.giveStarter, player)
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		task.spawn(Guide.giveStarter, player)
	end
	print("[Guide] ready: guidebook remote and the free first girl")
	return "Guide ready"
end

return Guide
