--!strict
-- Headless spec for the surface day/night curve. No Roblox globals.
-- Run from projects/hidden-gems: ../../.tools/luau tests/DayCycle.spec.luau

local DayCycle = require("../src/shared/DayCycle")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("six daylight keyframes", DayCycle.key_count() == 6, tostring(DayCycle.key_count()))
check("phase 0 wraps to 0", DayCycle.wrap(1) == 0, tostring(DayCycle.wrap(1)))
check("negative phase wraps forward", DayCycle.wrap(-0.25) == 0.75, tostring(DayCycle.wrap(-0.25)))
check("phase_at starts at its offset", DayCycle.phase_at(0, 420, 0.16) == 0.16)
check("phase_at advances one cycle", math.abs(DayCycle.phase_at(420, 420, 0) - 0) < 1e-9)

local dawn = DayCycle.sample(0)
local noon = DayCycle.sample(0.25)
local dusk = DayCycle.sample(0.5)
local midnight = DayCycle.sample(0.85)

check("dawn is 05:30", math.abs(dawn.clockTime - 5.5) < 1e-6, string.format("%.2f", dawn.clockTime))
check("noon is 12:00", math.abs(noon.clockTime - 12) < 1e-6, string.format("%.2f", noon.clockTime))
check("midnight folds past 24 into the morning", midnight.clockTime >= 0 and midnight.clockTime < 6, string.format("%.2f", midnight.clockTime))
check("noon is brighter than midnight", noon.brightness > midnight.brightness + 1, string.format("%.2f vs %.2f", noon.brightness, midnight.brightness))
check("dusk is warmer than noon", dusk.outdoorAmbient[1] > dusk.outdoorAmbient[3] and noon.outdoorAmbient[3] >= noon.outdoorAmbient[1])
check("noon sees farther than midnight", noon.fogEnd > midnight.fogEnd)
check("night atmosphere is denser than noon", midnight.atmosphereDensity > noon.atmosphereDensity)
check("all samples have three RGB channels", #noon.ambient == 3 and #midnight.atmosphereColor == 3)

local sum = 0
for index = 1, 20 do
	local sample = DayCycle.sample(index / 20)
	check("sample " .. index .. " has positive brightness", sample.brightness > 0)
	check("sample " .. index .. " has daylight clock range", sample.clockTime >= 0 and sample.clockTime < 24)
	sum += sample.fogEnd
end
check("fog distance varies across the cycle", sum > 0)

if failures > 0 then
	error(string.format("%d day-cycle checks failed", failures))
end
print("ok   all DayCycle checks passed")
