--!strict
-- Headless spec: `luau tests/PropAssets.spec.luau` from the project root.
-- Pins the uploaded KayKit model registry without needing Roblox globals.

local PropAssets = require("../src/shared/PropAssets")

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
	StoneLarge = 130077066219520,
	StoneSmall = 106698638396835,
	IronNugget = 82518313847407,
	CopperNugget = 109201891677684,
	GoldNugget = 107221981826740,
}

check("five free-tier props are registered", #PropAssets.specs == 5, tostring(#PropAssets.specs))
check("the registry is pinned in layout order", table.concat((function()
	local keys = {}
	for _, spec in PropAssets.specs do
		table.insert(keys, spec.key)
	end
	return keys
end)(), ",") == "StoneLarge,StoneSmall,IronNugget,CopperNugget,GoldNugget")

local seenKeys: { [string]: boolean } = {}
local seenIds: { [number]: boolean } = {}
for _, spec in PropAssets.specs do
	check(spec.key .. " has a unique key", not seenKeys[spec.key], spec.key)
	seenKeys[spec.key] = true
	check(spec.key .. " has a unique asset id", not seenIds[spec.assetId], tostring(spec.assetId))
	seenIds[spec.assetId] = true
	check(spec.key .. " matches its pinned asset id", expectedIds[spec.key] == spec.assetId, tostring(spec.assetId))
	check(spec.key .. " has a positive integer asset id", spec.assetId > 0 and spec.assetId % 1 == 0, tostring(spec.assetId))
	check(spec.key .. " has a display name", #spec.displayName > 0, spec.displayName)
	check(spec.key .. " has a playable target size", spec.targetSize >= 1 and spec.targetSize <= 6, tostring(spec.targetSize))
	check(spec.key .. " can be looked up by id", PropAssets.by_id(spec.key) == spec, spec.key)
end

check("unknown prop keys return nil", PropAssets.by_id("Gem") == nil)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("prop assets spec: %d failed", failures))
end
