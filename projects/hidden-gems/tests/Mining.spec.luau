--!strict
-- Headless spec: `luau tests/Mining.spec.luau` from the project root.
-- No Roblox globals, so it runs in CI and on a build server without Studio.

local Mining = require("../src/shared/Mining")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("weights sum to 100", Mining.total_weight() == 100, tostring(Mining.total_weight()))
check("roll 0.00 is Common", Mining.roll_rarity(0.0) == "Common", Mining.roll_rarity(0.0))
check("roll 0.59 is Common", Mining.roll_rarity(0.59) == "Common", Mining.roll_rarity(0.59))
check("roll 0.60 is Rare", Mining.roll_rarity(0.60) == "Rare", Mining.roll_rarity(0.60))
check("roll 0.87 is Epic", Mining.roll_rarity(0.87) == "Epic", Mining.roll_rarity(0.87))
check("roll 0.97 is Legendary", Mining.roll_rarity(0.97) == "Legendary", Mining.roll_rarity(0.97))
check("roll 0.999 is Legendary", Mining.roll_rarity(0.999) == "Legendary", Mining.roll_rarity(0.999))
check("power scales with level", Mining.mining_power(2, 3) == 6, tostring(Mining.mining_power(2, 3)))
check("power scales with multiplier", Mining.mining_power(2, 3, 1.5) == 9, tostring(Mining.mining_power(2, 3, 1.5)))

local rejected = false
local ok, err = pcall(function()
	Mining.roll_rarity(1.0)
end)
if not ok and err ~= nil then
	rejected = true
end
check("roll 1.0 is rejected", rejected)

-- Roster: one original gem per rarity, all four ids distinct.
local ids: { [string]: boolean } = {}
for _, rarity in Mining.rarities() do
	local gem = Mining.gem(rarity)
	check("gem rarity matches " .. rarity, gem.rarity == rarity, gem.rarity)
	check("gem id is unique for " .. rarity, not ids[gem.id], gem.id)
	ids[gem.id] = true
	check("gem value is positive for " .. rarity, gem.value > 0, tostring(gem.value))
	check("gem power is at least 1 for " .. rarity, gem.power >= 1, tostring(gem.power))
	check("gem colour is an RGB triple for " .. rarity, #gem.color == 3, tostring(#gem.color))
end

check("roster has four gems", #Mining.rarities() == 4, tostring(#Mining.rarities()))
check("starter gem is Mica", Mining.gem("Common").name == "Mica", Mining.gem("Common").name)
check("lookup by id finds Halcyon", Mining.by_id("halcyon") ~= nil)
check("lookup by unknown id returns nil", Mining.by_id("not-a-gem") == nil)

check("power at level 1 is 1.25x", Mining.mining_power(1, 1, Mining.gem("Common").power) == 1.25)
check("first pickaxe costs 40", Mining.pickaxe_cost(1) == 40, tostring(Mining.pickaxe_cost(1)))
check("second pickaxe costs 160", Mining.pickaxe_cost(2) == 160, tostring(Mining.pickaxe_cost(2)))
check("cost rises with level", Mining.pickaxe_cost(3) > Mining.pickaxe_cost(2))
check("common reward scales", Mining.reward(Mining.gem("Common"), 1.25) == 6, tostring(Mining.reward(Mining.gem("Common"), 1.25)))
check("legendary reward scales", Mining.reward(Mining.gem("Legendary"), 1.25) == 375, tostring(Mining.reward(Mining.gem("Legendary"), 1.25)))
check("reward is never below one", Mining.reward(Mining.gem("Common"), 0.01) == 1)
check("any gem beats no gem", Mining.stronger(Mining.gem("Common"), nil))
check("legendary beats epic", Mining.stronger(Mining.gem("Legendary"), Mining.gem("Epic")))
check("epic does not beat legendary", not Mining.stronger(Mining.gem("Epic"), Mining.gem("Legendary")))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("mining spec: %d failed", failures))
end
