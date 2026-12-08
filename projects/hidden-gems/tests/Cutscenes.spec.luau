--!strict
-- Headless spec for the shot-by-shot cutscene data.

local Cutscenes = require("../src/shared/Cutscenes")
local Deepworks = require("../src/shared/Deepworks")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local list = Cutscenes.list()
check("three scenes", #list == 3, tostring(#list))
check("all scenes validate", #Cutscenes.validate() == 0, table.concat(Cutscenes.validate(), "; "))
check("descent exists", Cutscenes.by_id("CinderDescent") ~= nil)
check("golem exists", Cutscenes.by_id("LavaGolem") ~= nil)
check("legendary exists", Cutscenes.by_id("LegendaryFind") ~= nil)
local golem = Cutscenes.require("LavaGolem")
check("golem has three shots", #golem.shots == 3, tostring(#golem.shots))
check("golem is skippable", golem.skippable)
check("golem duration is over five seconds", Cutscenes.duration(golem) > 5)
check("golem has a zoom punch", golem.shots[2].endFov < golem.shots[2].startFov)
check("golem has shake", golem.shots[2].shake > golem.shots[1].shake)
check("all shots have positive durations", golem.shots[1].duration > 0 and golem.shots[2].duration > 0 and golem.shots[3].duration > 0)
check("all shots have a look target", golem.shots[1].lookStart.x ~= 0 or golem.shots[1].lookStart.y ~= 0)

-- The first-descent and Warden cameras must stay inside their own closed shells. This
-- catches the old CinderDescent shots that finished below Ember Shelf's sealed floor.
local function inside_tier(sceneId: string, tierId: string): (boolean, string)
	local scene = Cutscenes.require(sceneId)
	local tier = Deepworks.require(tierId)
	local half = tier.radius + 8
	local floorTop = tier.y
	local ceilingBottom = tier.landmark.y + 32
	for shotIndex, shot in scene.shots do
		for _, point in { shot.start, shot.lookStart, shot.finish, shot.lookEnd } do
			if point.y < floorTop + 1 or point.y > ceilingBottom - 1 then
				return false, string.format("%s shot %d has y %.1f outside %.1f..%.1f", sceneId, shotIndex, point.y, floorTop + 1, ceilingBottom - 1)
			end
			if math.abs(point.x - tier.landmark.x) > half or math.abs(point.z - tier.landmark.z) > half then
				return false, string.format("%s shot %d leaves the shell at (%.1f, %.1f)", sceneId, shotIndex, point.x, point.z)
			end
		end
	end
	return true, ""
end
local descentInside, descentWhy = inside_tier("CinderDescent", "ember")
check("descent camera stays inside Ember Shelf", descentInside, descentWhy)
local wardenInside, wardenWhy = inside_tier("LavaGolem", "core")
check("Warden camera stays inside the Abyssal Core", wardenInside, wardenWhy)
check("unknown scene is rejected", not pcall(function()
	Cutscenes.require("not-a-scene")
end))

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("cutscenes spec: %d failed", failures))
end
