--!strict
-- Headless spec: `luau tests/DescentPlan.spec.luau` from the project root.
-- Proves the endless shaft stays ordered, keeps its seams on the walkable ring, and
-- keeps producing valid floors past the authored eight.

local DescentPlan = require("../src/shared/DescentPlan")
local CrownPlan = require("../src/shared/CrownPlan")

local failures = 0

local function check(name: string, condition: boolean, detail: string?)
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local floors = DescentPlan.floors()
check("eight floors are authored", #floors == DescentPlan.authored(), tostring(#floors))
check("the mouth has a radius", DescentPlan.mouth_radius() > DescentPlan.hole_radius())
check("the first floor sits below the surface", floors[1].y < -100, tostring(floors[1].y))
local crownMouth = CrownPlan.mouth()
local mouth = DescentPlan.mouth()
check(
	"the shaft mouth sits in the Crown crater",
	mouth.x == crownMouth.x and mouth.y == crownMouth.y and mouth.z == crownMouth.z
)
check("the mouth hangs above floor one", mouth.y > floors[1].y + 100, tostring(mouth.y))

local ordered = true
local shrinking = true
for index = 2, #floors do
	if not (floors[index].y < floors[index - 1].y) then
		ordered = false
	end
	if floors[index].radius > floors[index - 1].radius + 0.001 then
		shrinking = false
	end
end
check("floors only go down", ordered)
check("floors taper with depth", shrinking)
check("the last authored floor is deep", floors[#floors].depth > 900, tostring(floors[#floors].depth))

local inside = true
local spaced = true
for _, floor in floors do
	for _, at in floor.veinSpots do
		local dx = at.x - DescentPlan.mouth().x
		local dz = at.z - DescentPlan.mouth().z
		local reach = math.sqrt(dx * dx + dz * dz)
		if reach < DescentPlan.hole_radius() + 2 or reach > floor.radius - 2 then
			inside = false
		end
		if math.abs(at.y - floor.y) > 0.001 then
			spaced = false
		end
	end
	if #floor.veinSpots ~= 3 then
		inside = false
	end
end
check("every seam is on the walkable ring", inside)
check("every seam sits on its floor", spaced)

local names = {}
local unique = true
local landingInside = true
for _, floor in floors do
	if names[floor.name] then
		unique = false
	end
	names[floor.name] = true
	local dx = floor.landing.x - DescentPlan.mouth().x
	local dz = floor.landing.z - DescentPlan.mouth().z
	local reach = math.sqrt(dx * dx + dz * dz)
	if reach > floor.radius - 2 or reach < DescentPlan.hole_radius() + 1 then
		landingInside = false
	end
end
check("the eight floors have unique names", unique)
check("every landing is inside its floor", landingInside)

local clearLanding = true
for _, floor in floors do
	for _, at in floor.veinSpots do
		local dx = at.x - floor.landing.x
		local dz = at.z - floor.landing.z
		if math.sqrt(dx * dx + dz * dz) < 8 then
			clearLanding = false
		end
	end
end
check("no seam blocks a landing or lift pad", clearLanding)

local flush = true
for index = 1, DescentPlan.authored() - 1 do
	local bottom = DescentPlan.tube_bottom(index)
	local nextTop = DescentPlan.floor_top(index + 1)
	if math.abs(bottom - nextTop) > 0.01 then
		flush = false
	end
end
check("the shaft tube meets the next floor's top", flush)
check("the hole is wide enough to fall through", DescentPlan.hole_radius() >= 5)
check("the sealed floor tube stops above the plug", DescentPlan.tube_bottom(DescentPlan.authored()) > DescentPlan.floor_for_index(DescentPlan.authored()).y - 30)

local endless = DescentPlan.floor_for_index(40)
check("floor 40 is generated past the authored set", endless.index == 40 and endless.y < floors[#floors].y)
check("floor 40 still has three seams", #endless.veinSpots == 3)
check("floor 40 has a generated name", string.find(endless.name, "Deepworks") ~= nil, endless.name)
check("depth raises the tier", DescentPlan.tier_for_y(-150) == "ember" and DescentPlan.tier_for_y(-1200) == "core")
check("floor 0 clamps to the first floor", DescentPlan.floor_for_index(0).index == 1)
check("y above the shaft maps to nil", DescentPlan.floor_for_y(10) == nil)
check("y on floor 1 maps to floor 1", DescentPlan.floor_for_y(floors[1].y) == 1, tostring(DescentPlan.floor_for_y(floors[1].y)))
check("y on floor 8 maps to floor 8", DescentPlan.floor_for_y(floors[8].y) == 8, tostring(DescentPlan.floor_for_y(floors[8].y)))

if failures > 0 then
	error(string.format("DescentPlan: %d check(s) failed", failures))
end
print("DescentPlan: all checks passed")
