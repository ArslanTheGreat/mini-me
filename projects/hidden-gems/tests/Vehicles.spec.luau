--!strict
-- Headless spec for the seven archipelago vehicles: buggy, ferry, skiff, rig, sub, sky and
-- the deep-shelf bathysphere.

local Vehicles = require("../src/shared/Vehicles")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local list = Vehicles.list()
check("seven vehicles", #list == 7, tostring(#list))
check("blueprints validate", #Vehicles.validate() == 0, table.concat(Vehicles.validate(), "; "))
check("buggy is the first", list[1].id == "buggy" and not list[1].hover)
check("ferry is the level-one crossing", list[5].id == "ferry" and list[5].mode == "water" and list[5].unlockLevel == 1)
check("ferry carries four", list[5].seats == 4)
check("skiff floats", list[2].id == "skiff" and list[2].mode == "water" and not list[2].hover)
check("rig is heavy", list[3].id == "rig" and list[3].maxSpeed < list[1].maxSpeed)
check("sub dives", list[4].id == "sub" and list[4].mode == "sub" and (list[4].depth or 0) < 0)
check("bathysphere dives to the ruins", list[6].id == "bathysphere" and list[6].mode == "sub" and (list[6].depth or 0) <= -420)
check("sky ferry flies", list[7].id == "sky" and list[7].mode == "air" and (list[7].cruiseY or 0) > 200)
local bounds = Vehicles.bounds()
check("ocean bounds contain all islands", bounds.minX < -1700 and bounds.maxX > 1700 and bounds.minZ < -1700 and bounds.maxZ > 1700, tostring(bounds.maxZ))
check("land machines use wheels", list[1].mode == "land" and list[3].mode == "land")
check("rig takes one seat", list[3].seats == 1)
check("buggy, skiff, sub, bathysphere and sky are two-seaters", list[1].seats == 2 and list[2].seats == 2 and list[4].seats == 2 and list[6].seats == 2 and list[7].seats == 2)
check("vehicle names match the authored sheets", list[1].name == "Dune Buggy" and list[2].name == "Harbour Skiff" and list[3].name == "Core Rig" and list[5].name == "Tideferry")
check("all have positive clearance", list[1].clearance > 0 and list[2].clearance > 0 and list[3].clearance > 0 and list[5].clearance > 0)
check("unknown vehicle is rejected", not pcall(function()
	Vehicles.require("not-a-vehicle")
end))
check("buggy unlocks at level one", Vehicles.can_spawn("buggy", 1) == true)
check("ferry unlocks at level one", Vehicles.can_spawn("ferry", 1) == true)
check("skiff requires level four", Vehicles.can_spawn("skiff", 3) == false and Vehicles.can_spawn("skiff", 4) == true)
check("rig requires level seven", Vehicles.can_spawn("rig", 6) == false and Vehicles.can_spawn("rig", 7) == true)
check("sub requires level five", Vehicles.can_spawn("sub", 4) == false and Vehicles.can_spawn("sub", 5) == true)
check("sky ferry requires level six", Vehicles.can_spawn("sky", 5) == false and Vehicles.can_spawn("sky", 6) == true)
check("level four unlocks three machines", #Vehicles.unlocked(4) == 3, tostring(#Vehicles.unlocked(4)))
check("level six unlocks five machines", #Vehicles.unlocked(6) == 5, tostring(#Vehicles.unlocked(6)))
check("level seven unlocks six machines", #Vehicles.unlocked(7) == 6, tostring(#Vehicles.unlocked(7)))
check("level eight unlocks the bathysphere", #Vehicles.unlocked(8) == 7 and Vehicles.can_spawn("bathysphere", 7) == false)

local throttle, steer = Vehicles.drive_command(0.01, 0.01)
check("tiny throttle has a deadzone", throttle == 0 and steer == 0)
local full = Vehicles.drive_command(2, -2)
check("throttle clamps", full == 1)
local reverse, turn = Vehicles.drive_command(-0.5, 0.7)
check("reverse and turn pass through", reverse == -0.5 and turn == 0.7)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("vehicles spec: %d failed", failures))
end
