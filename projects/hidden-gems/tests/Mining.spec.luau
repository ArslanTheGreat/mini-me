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
-- Deep tables: Ember is merely richer than the surface, the Core has no Commons at all.
check("unknown tier falls back to surface", Mining.roll_deep_rarity(0.5, "unknown") == Mining.roll_rarity(0.5))
check("ember 0.0 is still Common", Mining.roll_deep_rarity(0.0, "ember") == "Common", Mining.roll_deep_rarity(0.0, "ember"))
check("ember 0.34 is Rare", Mining.roll_deep_rarity(0.34, "ember") == "Rare", Mining.roll_deep_rarity(0.34, "ember"))
check("grotto 0.0 is Common", Mining.roll_deep_rarity(0.0, "grotto") == "Common", Mining.roll_deep_rarity(0.0, "grotto"))
check("core 0.0 is already Rare", Mining.roll_deep_rarity(0.0, "core") == "Rare", Mining.roll_deep_rarity(0.0, "core"))
check("core 0.5 is Epic", Mining.roll_deep_rarity(0.5, "core") == "Epic", Mining.roll_deep_rarity(0.5, "core"))
check("core 0.68 is Legendary", Mining.roll_deep_rarity(0.68, "core") == "Legendary", Mining.roll_deep_rarity(0.68, "core"))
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

-- A vein pays once on the break, not once per hit.
check("vein reward pays all four hits", Mining.vein_reward(Mining.gem("Common"), 1.25, 4) == 24, tostring(Mining.vein_reward(Mining.gem("Common"), 1.25, 4)))
check("vein reward follows the player's actual swings", Mining.vein_reward(Mining.gem("Common"), 1.25, 2) == 12, tostring(Mining.vein_reward(Mining.gem("Common"), 1.25, 2)))
check("vein reward rejects zero hits", not pcall(function()
	Mining.vein_reward(Mining.gem("Common"), 1, 0)
end))

local rest = Mining.swing_pose(0, 1)
local peak = Mining.swing_pose(0.62, 1)
local finish = Mining.swing_pose(1, 1)
check("swing starts at rest", math.abs(rest.pitch) < 0.0001 and math.abs(rest.lift) < 0.0001)
check("swing has a real strike", peak.pitch < -1.0 and peak.lift > 0.1, tostring(peak.pitch))
check("swing recovers to rest", math.abs(finish.pitch) < 0.0001 and math.abs(finish.lift) < 0.0001)
local left = Mining.swing_pose(0.62, 2)
local right = Mining.swing_pose(0.62, 3)
check("swing variants mirror", left.roll < 0 and right.roll > 0, tostring(left.roll) .. "/" .. tostring(right.roll))
check("rarity promotes one step", Mining.next_rarity("Common") == "Rare" and Mining.next_rarity("Epic") == "Legendary")
check("legendary has no next rarity", Mining.next_rarity("Legendary") == nil)

check("swing variants stay readable", math.abs(left.yaw) > 0.01 and math.abs(right.yaw) > 0.01)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("mining spec: %d failed", failures))
end
