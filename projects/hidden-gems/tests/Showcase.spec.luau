--!strict
-- Headless spec for the presentation tuning: zone palettes, rarity ladder, the one-in-X
-- readout built from the real Mining weights, and the camera feel numbers.

local Showcase = require("../src/shared/Showcase")
local Mining = require("../src/shared/Mining")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("showcase validates", #Showcase.validate() == 0, table.concat(Showcase.validate(), "; "))
check("every palette has a colour", #Showcase.zone_ids() >= 10)
check("unknown zone falls back", Showcase.zone("nope").particleRate > 0)

check("quarry keeps its mint accent", Showcase.zone_for("quarry", nil, nil, false) == "quarry")
check("hollow is its own zone", Showcase.zone_for("hollow", nil, nil, false) == "hollow")
check("cinder wins over territory", Showcase.zone_for("quarry", "cinder", nil, false) == "cinder")
check("underwater uses the abyss band", Showcase.zone_for("quarry", nil, "kelp", true) == "kelp")
check("underwater falls back to reef", Showcase.zone_for("quarry", nil, nil, true) == "reef")
check("deep tier maps from the HUD index", Showcase.deep_tier(1) == "ember" and Showcase.deep_tier(3) == "core")
check("surface tier zero uses surface weights", Showcase.deep_tier(0) == nil)

local raw = Mining.weights(nil)
local surface: { [string]: number } = {}
for key, value in raw do
	surface[key] = value
end
local common = Showcase.one_in("Common", surface, 1)
local legendary = Showcase.one_in("Legendary", surface, 1)
check("common odds follow the real weights", math.abs(common - 100 / 60) < 0.001, tostring(common))
check("legendary odds follow the real weights", math.abs(legendary - 100 / 3) < 0.001, tostring(legendary))
check("rarer gems show a larger number", legendary > common)
check("luck improves the readout", Showcase.one_in("Legendary", surface, 2) < legendary)
check("luck cannot pass one in one", Showcase.one_in("Common", surface, 12) >= 1)
check("promotion starts at zero", Showcase.promotion(1) == 0)
check("promotion is capped", Showcase.promotion(9) == 0.5)
local promoted = Showcase.one_in("Legendary", surface, 1.5)
check("promotion lifts the real odds", math.abs(promoted - 12.5) < 0.001, tostring(promoted))
check("stage full for a chase find", Showcase.reveal_stage("Legendary", 12.5) == "full")
-- Owner decision, pass 3: the beat fires on the band, not on the odds, so a real mined rare
-- celebrates. The banner still carries anything below the band.
check("stage full for an epic at any odds", Showcase.reveal_stage("Epic", 4) == "full")
check("stage none for the band below", Showcase.reveal_stage("Rare", 99) == "none")
check("stage full for a frequent legendary", Showcase.reveal_stage("Legendary", 2) == "full")
check("stage full for transcendent", Showcase.reveal_stage("Transcendent", 1) == "full")
check("stage none for common", Showcase.reveal_stage("Common", 40) == "none")
check("stage none for a missing rarity", Showcase.reveal_stage(nil, 40) == "none")
check("unknown rarity is a question mark", Showcase.format_odds(0) == "?")
check("small odds keep one decimal", Showcase.format_odds(3.75) == "1 IN 3.8")
check("large odds stay whole", Showcase.format_odds(33.4) == "1 IN 33")
check("big odds are grouped", Showcase.format_odds(12345) == "1 IN 12 345")
check("grouping is stable", Showcase.group_int(1234567) == "1 234 567")

check("climb starts at zero", Showcase.climb(0) == 0)
check("climb ends at one", Showcase.climb(1) == 1)
check("climb is front-loaded", Showcase.climb(0.5) > 0.5)

check("common does not run a sequence", Showcase.tier_for_rarity("Common").sequence == false)
check("epic runs a sequence", Showcase.tier_for_rarity("Epic").sequence == true)
check("legendary outshines epic", Showcase.tier_for_rarity("Legendary").shake > Showcase.tier_for_rarity("Epic").shake)
check("transcendent is the top tier", Showcase.tier_for_rarity("Transcendent").label == "MIRACLE")
check("unknown rarity reads common", Showcase.tier_for_rarity("???") == Showcase.tier_for_rarity("Common"))
check("luck chip escalates", Showcase.luck_tier(2).label == "MIRACLE" and Showcase.luck_tier(1).label == "FOUND")

check("base lens holds at rest", Showcase.fov_for_speed(0, 70) == 70)
check("speed widens the lens", Showcase.fov_for_speed(40, 70) > 70)
check("the lens is capped", Showcase.fov_for_speed(999, 70) <= 84)
check("the lens is monotonic", Showcase.fov_for_speed(60, 70) >= Showcase.fov_for_speed(30, 70))

local startShake = Showcase.shake_offset(0, 0.3, 0.2, 30)
local lateShake = Showcase.shake_offset(0.25, 0.3, 0.2, 30)
check("shake starts inside its amplitude", math.abs(startShake.y) <= 0.2)
check("shake decays", math.abs(lateShake.x) + math.abs(lateShake.y) < math.abs(startShake.x) + math.abs(startShake.y))
check("shake ends at zero", Showcase.shake_offset(1, 0.3, 0.2, 30).x == 0)

local from = Showcase.zone("quarry")
local to = Showcase.zone("cinder")
local mid = Showcase.blend(from, to, 0.5)
check("blend sits between the zones", mid.saturation > from.saturation and mid.saturation < to.saturation)
check("blend keeps the target particle", mid.particle == to.particle)
check("blend at one is the target", math.abs(Showcase.blend(from, to, 1).bloomIntensity - to.bloomIntensity) < 0.0001)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("showcase spec: %d failed", failures))
end
