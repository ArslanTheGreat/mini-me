--!strict
-- Headless spec for Crown Isle. Run from the project root:
--   ../../.tools/luau tests/CrownPlan.spec.luau
-- It proves the terraces step down, the bridge meets both rims, every seam sits on a
-- walkable terrace, and the descent mouth is on the crater floor.

local Plan = require("../src/shared/CrownPlan")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local center = Plan.center()
local mouth = Plan.mouth()
local terraces = Plan.terraces()
local bridge = Plan.bridge()

check("four terraces", #terraces == 4, tostring(#terraces))
check("the crown is wide", Plan.radius() >= 300, tostring(Plan.radius()))
check("the crater has a floor", Plan.crater_floor() < terraces[#terraces].top)
check("the mouth is the crater centre", mouth.x == center.x and mouth.z == center.z)
check("the mouth is on the crater floor", mouth.y == Plan.crater_floor(), tostring(mouth.y))

local ordered = true
local rings = true
for index, terrace in terraces do
	if terrace.inner >= terrace.outer then
		rings = false
	end
	if index > 1 and terrace.top >= terraces[index - 1].top then
		ordered = false
	end
end
check("terraces step down toward the crater", ordered)
check("every terrace has a ring", rings)
check("the outer terrace is the bridge height", terraces[1].top == bridge.top)

check("the bridge starts on Skyreach", math.abs(bridge.startX - (-430)) < 1, tostring(bridge.startX))
check("the bridge ends on the crown rim", math.abs(bridge.endX - (center.x + Plan.radius())) < 1, tostring(bridge.endX))
check("the bridge is wide enough", bridge.width >= 16)

local onTerrace = true
local clearOfMouth = true
for _, spot in Plan.veins() do
	local at = Plan.vein_position(spot)
	local found = false
	for _, terrace in terraces do
		if spot.radius >= terrace.inner and spot.radius <= terrace.outer and math.abs(spot.top - terrace.top) < 0.01 then
			found = true
		end
	end
	if not found then
		onTerrace = false
	end
	local dx = at.x - center.x
	local dz = at.z - center.z
	if math.sqrt(dx * dx + dz * dz) <= Plan.crater_radius() then
		clearOfMouth = false
	end
end
check("eight seams are placed", #Plan.veins() == 8, tostring(#Plan.veins()))
check("every seam is on a terrace", onTerrace)
check("no seam is in the crater", clearOfMouth)

local problems = Plan.validate()
check("the crown plan validates", #problems == 0, table.concat(problems, "; "))

local arrival = Plan.arrival()
check("arrival waits on the Skyreach side", math.abs(arrival.x - (-415)) < 1 and arrival.y >= bridge.top)
check("the island gate is at the rim", math.abs(Plan.gate().x - (center.x + Plan.radius() + 12)) < 20)
check("the quarry portal is on the ground", Plan.quarry_portal().y == 0)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("CrownPlan: %d check(s) failed", failures))
end
