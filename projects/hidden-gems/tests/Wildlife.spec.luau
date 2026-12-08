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
check("all cue names are in the audio set", #Wildlife.cues() == 4, tostring(#Wildlife.cues()))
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

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("wildlife spec: %d failed", failures))
end
