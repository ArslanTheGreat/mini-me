--!nonstrict
-- ReplicatedStorage/Shared/GemkinGuidebook
-- Pass 182: the page a floor shows in the guidebook. For each floor it holds the ore kinds found there and the
-- girls each kind can give, with the word the player reads. Data only: no screen is built and the Gemkin screen
-- is not touched. It is built from GemkinPools, so the page and the drop roll can never disagree.

local Config = require(script.Parent.Config)
local GemkinPools = require(script.Parent.GemkinPools)

local Guidebook = {}
-- PASS 186: a stale compiled Config must not break the page.
local rules = (Config.Gemkin and Config.Gemkin.guidebook) or { freeFloors = { 0, 1 }, price = { [0] = 0, [1] = 0, [2] = 75 } }
if type(rules) ~= "table" then
	rules = { freeFloors = { 0, 1 }, price = { [0] = 0, [1] = 0, [2] = 75 } }
end
if type(rules.freeFloors) ~= "table" then
	rules.freeFloors = { 0, 1 }
end
if type(rules.price) ~= "table" then
	rules.price = {}
end

local NAMES = {
	[0] = "Town and fields",
	[1] = "Shallow caves",
	[2] = "Deep caverns",
}

local FREE = {}
for _, floor in ipairs(rules.freeFloors) do
	FREE[floor] = true
end

Guidebook.floorOrder = {}
Guidebook.floors = {}

local function pageFor(floor)
	local page = Guidebook.floors[floor]
	if page then
		return page
	end
	page = {
		id = floor,
		name = string.format("Floor %d - %s", floor, NAMES[floor] or "unmapped"),
		free = FREE[floor] == true,
		price = rules.price[floor] or 0,
		kinds = {},
		rows = {},
	}
	Guidebook.floors[floor] = page
	table.insert(Guidebook.floorOrder, floor)
	return page
end

local rows = if type(GemkinPools.rows) == "table" then GemkinPools.rows else {}
for _, row in ipairs(rows) do
	local page = pageFor(row.floor)
	local kind
	for _, entry in ipairs(page.kinds) do
		if entry.kind == row.kind then
			kind = entry
			break
		end
	end
	if not kind then
		kind = { kind = row.kind, tiers = {} }
		table.insert(page.kinds, kind)
	end
	table.insert(kind.tiers, row.tier)

	local girls = {}
	for _, girl in ipairs(row.girls) do
		table.insert(girls, { id = girl.id, name = girl.name, word = girl.word })
	end
	table.insert(page.rows, { kind = row.kind, tier = row.tier, girls = girls })
end

table.sort(Guidebook.floorOrder)
for _, page in Guidebook.floors do
	table.sort(page.kinds, function(a, b)
		return a.kind < b.kind
	end)
	for _, kind in page.kinds do
		table.sort(kind.tiers)
	end
	table.sort(page.rows, function(a, b)
		if a.kind ~= b.kind then
			return a.kind < b.kind
		end
		return a.tier < b.tier
	end)
end

-- what the shop charges for one floor's page: 0 for a page the tutorial already gave
function Guidebook.priceOf(floor)
	if type(floor) ~= "number" or floor ~= floor or floor == math.huge or floor == -math.huge then
		return 0
	end
	local page = Guidebook.floors[floor]
	return if page then page.price else 0
end

function Guidebook.isFree(floor)
	if type(floor) ~= "number" or floor ~= floor or floor == math.huge or floor == -math.huge then
		return false
	end
	local page = Guidebook.floors[floor]
	return page ~= nil and page.free
end

return Guidebook
