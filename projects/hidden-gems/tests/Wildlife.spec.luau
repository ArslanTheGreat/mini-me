--!strict
-- Headless spec for the ambient wildlife roster.

local Wildlife = require("../src/shared/Wildlife")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local species = Wildlife.list()
check("six species", #species == 6, tostring(#species))
check("roster validates", #Wildlife.validate() == 0, table.concat(Wildlife.validate(), "; "))
check("three walkers", #Wildlife.list() == 6 and Wildlife.require("meadow_hopper").kind == "walker" and Wildlife.require("pine_stag").kind == "walker" and Wildlife.require("emberling").kind == "walker")
check("two swimmers", Wildlife.require("lake_glimmer").kind == "swimmer" and Wildlife.require("reef_ray").kind == "swimmer")
check("one flyer", Wildlife.require("sky_ray").kind == "flyer")
check("meadow has four hoppers", Wildlife.require("meadow_hopper").count == 4)
check("reef has three rays", Wildlife.require("reef_ray").count == 3)
check("all cue names are in the audio set", #Wildlife.cues() == 5, tostring(#Wildlife.cues()))
for _, item in species do
	check("unique id " .. item.id, Wildlife.by_id(item.id) == item)
	check("positive count " .. item.id, item.count > 0 and item.count == math.floor(item.count))
	check("positive radius " .. item.id, item.radius > 0)
	check("positive size " .. item.id, item.size > 0)
	check("cue is known " .. item.id, table.find(Wildlife.cues(), item.cue) ~= nil, item.cue)
end
check("unknown species is rejected", not pcall(function()
	Wildlife.require("not-a-creature")
end))

local hopper = Wildlife.require("meadow_hopper")
local first = Wildlife.orbit(hopper, 1, 0)
local again = Wildlife.orbit(hopper, 1, 0)
local later = Wildlife.orbit(hopper, 1, 3)
check("orbit is deterministic", first.x == again.x and first.y == again.y and first.z == again.z)
check("orbit moves with time", first.x ~= later.x or first.z ~= later.z)
local radius = math.sqrt((first.x - hopper.center.x) ^ 2 + (first.z - hopper.center.z) ^ 2)
check("orbit stays on its ring", math.abs(radius - hopper.radius) < 0.001, tostring(radius))
check("walker bob is non-negative", first.y >= hopper.center.y)
check("fourth hopper has its own phase", Wildlife.orbit(hopper, 4, 0).x ~= first.x)
check("orbit rejects an out-of-range index", not pcall(function()
	Wildlife.orbit(hopper, 5, 0)
end))
local fish = Wildlife.require("lake_glimmer")
local fishPoint = Wildlife.orbit(fish, 1, 2)
check("swimmer stays below its surface centre", fishPoint.y <= fish.center.y + 0.41, tostring(fishPoint.y))
local ray = Wildlife.require("sky_ray")
check("flyer stays above its centre", Wildlife.orbit(ray, 1, 0).y >= ray.center.y - 3.01)

-- Behaviour, startle and the ambient motion that keeps the world alive.
local behaviours = Wildlife.behaviours()
check("three behaviours", #behaviours == 3, tostring(#behaviours))
for _, item in species do
	local declared = item.behaviour
	check("behaviour is declared " .. item.id, declared ~= nil and table.find(behaviours, declared) ~= nil, tostring(declared))
	check("behaviour_of agrees " .. item.id, Wildlife.behaviour_of(item) == declared)
	local radiusOfStartle = Wildlife.startle_radius(item)
	check("startle radius is bounded " .. item.id, radiusOfStartle >= 10 and radiusOfStartle <= 26, tostring(radiusOfStartle))
	check("scan label names the creature " .. item.id, string.find(Wildlife.scan_label(item), string.upper(item.name)) == 1)
end
check("grazer startles later than a glider its own size", Wildlife.startle_radius(Wildlife.require("pine_stag")) > Wildlife.startle_radius(Wildlife.require("lake_glimmer")))

local grazer = Wildlife.require("pine_stag")
local glider = Wildlife.require("lake_glimmer")
local function factor_range(item: Wildlife.Species): (number, number)
	local low, high = 2, -1
	for step = 0, 400 do
		local value = Wildlife.pause_factor(item, 1, step * 0.02)
		low = math.min(low, value)
		high = math.max(high, value)
	end
	return low, high
end
local grazerLow, grazerHigh = factor_range(grazer)
local gliderLow, gliderHigh = factor_range(glider)
check("pause factor stays in 0..1", grazerLow >= 0 and grazerHigh <= 1 and gliderLow >= 0 and gliderHigh <= 1)
check("a grazer fully stops", grazerLow < 0.05, tostring(grazerLow))
check("a grazer also walks", grazerHigh > 0.99, tostring(grazerHigh))
check("pause is deterministic", Wildlife.pause_factor(hopper, 1, 2.5) == Wildlife.pause_factor(hopper, 1, 2.5))

local hopperHop = 0
for step = 0, 200 do
	hopperHop = math.max(hopperHop, Wildlife.hop(hopper, 1, step * 0.02))
end
local grazerHop = 0
for step = 0, 200 do
	grazerHop = math.max(grazerHop, Wildlife.hop(grazer, 1, step * 0.02))
end
check("hop never goes below the body", Wildlife.hop(hopper, 1, 0.3) >= 0)
check("hop stays under the creature", hopperHop > 0 and hopperHop <= hopper.size * 0.75, tostring(hopperHop))
check("a hopper bounces more than a grazer", hopperHop > grazerHop, string.format("%.2f vs %.2f", hopperHop, grazerHop))

local lean = Wildlife.lean(Wildlife.require("sky_ray"), 1, 4.2)
check("lean is bounded", math.abs(lean) <= 14, tostring(lean))
check("a still creature leans nowhere", math.abs(Wildlife.lean(Wildlife.require("sky_ray"), 1, 0)) <= 14)

check("startle hop starts at zero", Wildlife.startle_hop(hopper, 0) == 0)
check("startle hop ends at zero", Wildlife.startle_hop(hopper, 1.2) == 0)
check("startle hop peaks mid-reaction", Wildlife.startle_hop(hopper, 0.45) > 0.1, tostring(Wildlife.startle_hop(hopper, 0.45)))
check("startle hop stays under the creature", Wildlife.startle_hop(hopper, 0.45) <= hopper.size * 0.8)

local scurry = Wildlife.scurry(hopper, 0.1, 0, 2)
check("scurry follows the away direction", scurry.z > 0 and math.abs(scurry.x) < 0.001, string.format("%.2f %.2f", scurry.x, scurry.z))
check("scurry is capped", scurry.z <= hopper.size * 2.2 + 0.001, tostring(scurry.z))
check("scurry decays", Wildlife.scurry(hopper, 0.5, 0, 2).z < scurry.z)
check("scurry ends", Wildlife.scurry(hopper, 0.95, 0, 2).z == 0)
check("scurry needs a direction", Wildlife.scurry(hopper, 0.1, 0, 0).z == 0)

local drift = Wildlife.pitch_drift(hopper, 1)
check("pitch drift is in 0.9..1.1", drift >= 0.9 and drift <= 1.1, tostring(drift))
check("pitch drift is stable", drift == Wildlife.pitch_drift(hopper, 1))
check("two creatures drift apart", Wildlife.pitch_drift(hopper, 1) ~= Wildlife.pitch_drift(hopper, 2))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("wildlife spec: %d failed", failures))
end
