--!strict
-- Headless spec for the Skyreach island/bridge/tree plan.

local SkyLayout = require("../src/shared/SkyLayout")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local function overlap(a: SkyLayout.Rect, b: SkyLayout.Rect): (number, number)
	local x = math.min(a.x + a.w / 2, b.x + b.w / 2) - math.max(a.x - a.w / 2, b.x - b.w / 2)
	local z = math.min(a.z + a.d / 2, b.z + b.d / 2) - math.max(a.z - a.d / 2, b.z - b.d / 2)
	return x, z
end

local function contains(rect: SkyLayout.Rect, x: number, z: number): boolean
	return x >= rect.x - rect.w / 2
		and x <= rect.x + rect.w / 2
		and z >= rect.z - rect.d / 2
		and z <= rect.z + rect.d / 2
end

local dock = SkyLayout.dock()
local islands = SkyLayout.islands()
local bridges = SkyLayout.bridges()
local trees = SkyLayout.trees()
local outposts = SkyLayout.outposts()

check("three sky islands", #islands == 3, tostring(#islands))
check("two sky bridges", #bridges == 2, tostring(#bridges))
check("three sky pines", #trees == 3, tostring(#trees))
check("one high-island outpost", #outposts == 1, tostring(#outposts))
check("two sky seams", #SkyLayout.veins() == 2, tostring(#SkyLayout.veins()))
check("sky plan validates", #SkyLayout.validate() == 0, table.concat(SkyLayout.validate(), "; "))
check("manta clears the high island", SkyLayout.mantaCruiseY() - 1.1 > 87.2, tostring(SkyLayout.mantaCruiseY()))
check("manta clears every sky pine", SkyLayout.mantaCruiseY() - 1.1 > 101.2, tostring(SkyLayout.mantaCruiseY()))
for _, vein in SkyLayout.veins() do
	local surface = false
	for _, island in islands do
		if math.abs(vein.top - island.top) < 0.01 then
			surface = true
		end
	end
	check(vein.id .. " sits on an island surface", surface)
end

for _, bridge in bridges do
	local dockX, dockZ = overlap(bridge, dock)
	check(bridge.id .. " reaches the dock", dockX >= 0 and dockZ >= 0)
	check(bridge.id .. " has >=3 studs of dock overlap", dockX >= 3 and dockZ >= 3, string.format("%.1f x %.1f", dockX, dockZ))
	local linked = false
	local bestX, bestZ = 0, 0
	for _, island in islands do
		local islandX, islandZ = overlap(bridge, island)
		if islandX >= 3 and islandZ >= 3 then
			linked = true
			bestX, bestZ = islandX, islandZ
		end
	end
	check(bridge.id .. " reaches an island", linked)
	check(bridge.id .. " has >=3 studs of island overlap", bestX >= 3 and bestZ >= 3, string.format("%.1f x %.1f", bestX, bestZ))
end

local high = SkyLayout.island("SkyIslandHigh")
for _, outpost in outposts do
	check(outpost.id .. " is on the high island", high ~= nil and contains(high, outpost.x, outpost.z))
	check(outpost.id .. " surface matches the high island", high ~= nil and math.abs(outpost.top - high.top) < 0.01)
	for _, tree in trees do
		local dx, dz = tree.x - outpost.x, tree.z - outpost.z
		local radius = tree.size / 2 + math.max(outpost.w, outpost.d) / 2
		check(outpost.id .. " stays clear of " .. tree.id, dx * dx + dz * dz >= radius * radius)
	end
end

for _, island in islands do
	if island.airOnly then
		check(island.id .. " is the air-only destination", island.id == "SkyIslandHigh")
	else
		local linked = false
		for _, bridge in bridges do
			local linkX, linkZ = overlap(bridge, island)
			if linkX >= 3 and linkZ >= 3 then
				linked = true
			end
		end
		check(island.id .. " has a bridge", linked)
	end
end

for _, tree in trees do
	local island = SkyLayout.island(tree.island)
	check(tree.id .. " names an island", island ~= nil)
	if island then
		check(tree.id .. " is rooted on " .. island.id, contains(island, tree.x, tree.z))
		check(tree.id .. " sits on the surface", math.abs(island.top - tree.top) < 0.001)
	end
end

check("unknown island is nil", SkyLayout.island("not-an-island") == nil)

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("sky layout spec: %d failed", failures))
end
