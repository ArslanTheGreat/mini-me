--!strict
-- Headless spec for the tactile hit-feel math and the IK helper bounds.

local Juice = require("../src/shared/Juice")
local IKMath = require("../src/shared/IKMath")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("hitstop is at least 18ms", Juice.hitstop(1) >= 0.018)
check("hitstop is capped", Juice.hitstop(999) <= 0.034)
check("stronger hits shake more", Juice.shake(4, "Common").amplitude > Juice.shake(1, "Common").amplitude)
check("legendary hits shake most", Juice.shake(2, "Legendary").amplitude > Juice.shake(2, "Common").amplitude)
check("shake duration is bounded", Juice.shake(2, "Rare").duration <= 0.3)
check("pitch stays in range", Juice.pitch(1) >= 0.9 and Juice.pitch(999) <= 1.1)
check("pitch is deterministic", Juice.pitch(7) == Juice.pitch(7))
check("gem material reads glass", Juice.material_cue("Amethyst Crystal") == "Glass")
check("volcanic material reads volcanic glass", Juice.material_cue("Magma Crust") == "VolcanicGlass")
check("metal material reads metal", Juice.material_cue("Iron Vein") == "Metal")
check("stone material falls back", Juice.material_cue("Slate") == "Stone")
check("legendary light lasts longer", Juice.light_lifetime("Legendary") > Juice.light_lifetime("Common"))
check("debris is bounded", Juice.debris_count(99) <= 20 and Juice.debris_count(1) >= 5)

check("IK helper validates", IKMath.validate())
check("foot target is clamped to the leg's reach", IKMath.clamp_foot(10, 4, 1, 3) == 7)
check("foot target cannot drop too far", IKMath.clamp_foot(10, -100, 1, 3) == 7)
check("foot target cannot rise too far", IKMath.clamp_foot(10, 100, 1, 3) == 13)
check("look weight is strong at centre", IKMath.look_weight(1, 75) > 0.99)
check("look weight is zero behind", IKMath.look_weight(-1, 75) == 0)
check("look cone accepts near target", IKMath.within_cone(10, 25, 0.99, 75))
check("look cone rejects far target", not IKMath.within_cone(40, 25, 0.99, 75))
check("smooth weight approaches target", IKMath.smooth_weight(0, 1, 0.2) > 0.9)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("juice spec: %d failed", failures))
end
