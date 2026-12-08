--!strict
-- Headless spec for the Verdant Wilds route plan. No Roblox globals.
-- Run from projects/hidden-gems: ../../.tools/luau tests/WildsLayout.spec.luau

local WildsLayout = require("../src/shared/WildsLayout")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local trails = WildsLayout.trails()
local mesas = WildsLayout.mesas()
local problems = WildsLayout.validate()

check("route plan has a full main trail and branches", #trails >= 30, tostring(#trails))
check("route plan has fourteen solid mesas", #mesas == 14, tostring(#mesas))
check("every branch joins the trail network", #problems == 0, table.concat(problems, "; "))
local frost_end = nil
for _, trail in trails do
	if trail.id == "FrostBranch_03" then
		frost_end = trail
	end
end
check("north branch reaches Frost Ridge", frost_end ~= nil and frost_end.z >= 300)
local frontier_end = nil
for _, trail in trails do
	if trail.id == "FrontierTrail_11" then
		frontier_end = trail
	end
end
check("frontier trail reaches the far north", frontier_end ~= nil and frontier_end.z >= 600)
check("route plan crosses both new regions", #trails >= 50, tostring(#trails))

if failures > 0 then
	error(string.format("%d wilds-layout checks failed", failures))
end
print("ok   all WildsLayout checks passed")
