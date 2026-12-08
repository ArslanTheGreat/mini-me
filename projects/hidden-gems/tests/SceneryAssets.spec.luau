--!strict
-- Headless spec: `luau tests/SceneryAssets.spec.luau` from the project root.
-- Pins the uploaded KayKit Dungeon Remastered / RPG Tools Bits models.

local SceneryAssets = require("../src/shared/SceneryAssets")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local expectedIds = {
	FloorTile = 100960685828430,
	FloorTileRocks = 132559250537120,
	Wall = 92407425870511,
	WallCorner = 108060715883783,
	WallPillar = 112185708673814,
	WallScaffold = 122313561061064,
	MineDoor = 98156788322345,
	ArchWindow = 133628010236367,
	Column = 78752166617335,
	Torch = 93973336748842,
	Rubble = 101678568955417,
	Crates = 79355233138566,
	Barrel = 123158372489721,
	Lantern = 105039195318348,
	Anvil = 85707058150478,
	Pickaxe = 88024127501542,
	ForestTreeTall = 76057048679379,
	ForestTreeBroad = 79606874805612,
	ForestTreeYoung = 109936420731869,
	ForestRock = 100272863884644,
	ForestBush = 70868930861323,
}

local expectedOrder = {
	"FloorTile",
	"FloorTileRocks",
	"Wall",
	"WallCorner",
	"WallPillar",
	"WallScaffold",
	"MineDoor",
	"ArchWindow",
	"Column",
	"Torch",
	"Rubble",
	"Crates",
	"Barrel",
	"Lantern",
	"Anvil",
	"Pickaxe",
	"ForestTreeTall",
	"ForestTreeBroad",
	"ForestTreeYoung",
	"ForestRock",
	"ForestBush",
}

check("all twenty-one free CC0 scenery/tool/forest models are registered", #SceneryAssets.specs == 21, tostring(#SceneryAssets.specs))

local actualOrder = {}
for _, spec in SceneryAssets.specs do
	table.insert(actualOrder, spec.key)
end
check("the registry is pinned in layout order", table.concat(actualOrder, ",") == table.concat(expectedOrder, ","))

local seenKeys: { [string]: boolean } = {}
local seenIds: { [number]: boolean } = {}
for _, spec in SceneryAssets.specs do
	check(spec.key .. " has a unique key", not seenKeys[spec.key], spec.key)
	seenKeys[spec.key] = true
	check(spec.key .. " has a unique asset id", not seenIds[spec.assetId], tostring(spec.assetId))
	seenIds[spec.assetId] = true
	check(spec.key .. " matches its pinned asset id", expectedIds[spec.key] == spec.assetId, tostring(spec.assetId))
	check(spec.key .. " has a positive integer asset id", spec.assetId > 0 and spec.assetId % 1 == 0, tostring(spec.assetId))
	check(spec.key .. " has a display name", #spec.displayName > 0, spec.displayName)
	check(spec.key .. " has a playable target size", spec.targetSize >= 1 and spec.targetSize <= 22, tostring(spec.targetSize))
	check(spec.key .. " can be looked up by key", SceneryAssets.by_key(spec.key) == spec, spec.key)
end

check("the pickaxe is available as a held tool asset", SceneryAssets.by_key("Pickaxe") ~= nil)
check("unknown scenery keys return nil", SceneryAssets.by_key("Dragon") == nil)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("scenery assets spec: %d failed", failures))
end
