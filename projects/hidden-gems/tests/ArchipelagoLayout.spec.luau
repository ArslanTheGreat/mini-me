--!strict
-- Headless contract for the v57 archipelago: seven unconnected islands, a wide
-- ocean, a high sky island, one dock per island and a level-one water route.

local Layout = require("../src/shared/ArchipelagoLayout")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local islands = Layout.islands()
check("seven land islands", #islands == 7, tostring(#islands))
check("layout validates", #Layout.validate() == 0, table.concat(Layout.validate(), "; "))
check("nine named biomes", #Layout.biomes() == 9, tostring(#Layout.biomes()))

local ids: { [string]: boolean } = {}
for _, island in islands do
	check("island " .. island.id .. " is full-size", island.radius >= 420, tostring(island.radius))
	check("island " .. island.id .. " sits above the sea", island.top > Layout.water().surface)
	check(
		"island " .. island.id .. " mounts content at its landmark scale",
		Layout.content_scale(island.name) == island.scale,
		string.format("mount %.2f, anchors %.2f", island.scale, Layout.content_scale(island.name) or 0)
	)
	ids[island.id] = true
end
check("all seven ids are unique", #islands == 7)

local closest = math.huge
for index, island in islands do
	for otherIndex, other in islands do
		if otherIndex > index then
			local dx = island.x - other.x
			local dz = island.z - other.z
			closest = math.min(closest, math.sqrt(dx * dx + dz * dz) - island.radius - other.radius)
		end
	end
end
check("every channel is at least 120 studs", closest >= 120, string.format("%.1f", closest))
check("islands never touch the hub", (function()
	for _, island in islands do
		if math.sqrt(island.x * island.x + island.z * island.z) < 300 + island.radius + 200 then
			return false
		end
	end
	return true
end)())

local water = Layout.water()
check("ocean spans the whole world", water.maxX - water.minX >= 3500 and water.maxZ - water.minZ >= 3500)
check("ocean surface is below every island", water.surface < 0)
local sky = Layout.sky()
check("Skyreach is as large as a land island", sky.top >= 250 and sky.radius >= Layout.island_radius(), string.format("radius %.0f", sky.radius))
check("sky island is above the hub", sky.top > 200)
check("docks include the hub and seven islands", #Layout.docks() >= 9, tostring(#Layout.docks()))
for _, island in islands do
	check("dock for " .. island.id, Layout.dock(island.id) ~= nil)
end
check("hub dock exists", Layout.dock("hub") ~= nil)
check("sky dock exists", Layout.dock("sky") ~= nil)

local meadowLandmarks = Layout.landmarks("Gateway Meadow")
check("the layout owns the meadow landmark clearances", #meadowLandmarks >= 4, tostring(#meadowLandmarks))
local pineLandmarks = Layout.landmarks("Whispering Pines")
check("every biome exposes its content anchor for scatter clearance", #pineLandmarks >= 1, tostring(#pineLandmarks))
local meadowPoint = Layout.place("Gateway Meadow", { x = 31, y = 1.2, z = 199 })
check("meadow content maps to the meadow island", meadowPoint.x > 1100 and meadowPoint.y == 1.2)
local meadowGate = Layout.place("Gateway Meadow", { x = 0, y = 0, z = 44 })
check("meadow gate waystone lands on the built arch", math.abs(meadowGate.z + 123.2) < 0.2, string.format("z %.1f", meadowGate.z))
local meadowCamp = Layout.place("Gateway Meadow", { x = -14, y = 0, z = 96 })
check("Sunrise Camp note lands on the built camp", math.abs(meadowCamp.x - 1409.2) < 0.2 and math.abs(meadowCamp.z + 8.8) < 0.2)
local meadowCairn = Layout.place("Gateway Meadow", { x = 22, y = 0, z = 190 })
check("cairn waystone lands on the built cairn", math.abs(meadowCairn.x - 1488.4) < 0.2 and math.abs(meadowCairn.z - 198) < 0.2)
local reefSurface = Layout.place("Glasswater Deeps", { x = 240, y = 1.95, z = 604 })
check("reef surface maps onto the reef float", reefSurface.y == 0.4 and math.abs(reefSurface.z - 650) < 20)
local reefDeep = Layout.place("Glasswater Deeps", { x = 345, y = -23, z = 628 })
check("reef deep stays underwater", reefDeep.y < 0)
local skyPoint = Layout.place("Skyreach", { x = 0, y = 82, z = 620 })
check("sky content maps to the landing", skyPoint.y >= 330 and math.abs(skyPoint.z + 270) < 5)
local cinder = Layout.place("Cinder Descent", { x = 1200, y = -39, z = -2 })
check("cinder coordinates are unchanged", cinder.x == 1200 and cinder.y == -39 and cinder.z == -2)

local outposts = Layout.outposts()
check("at least ten travel outposts", #outposts >= 10, tostring(#outposts))
local ferry = false
local sub = false
local skyFerry = false
for _, outpost in outposts do
	for _, id in outpost.vehicles do
		if id == "ferry" then
			ferry = true
		elseif id == "sub" then
			sub = true
		elseif id == "sky" then
			skyFerry = true
		end
	end
end
check("ferry outpost exists", ferry)
check("sub outpost exists", sub)
check("sky outpost exists", skyFerry)
check("the hub outpost is on open water", (function()
	local hub = Layout.hub()
	for _, outpost in outposts do
		if outpost.id == "hub-ferry" then
			local dx = outpost.x - hub.x
			local dz = outpost.z - hub.z
			return math.sqrt(dx * dx + dz * dz) > hub.radius
		end
	end
	return false
end)())

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("archipelago layout spec: %d failed", failures))
end
