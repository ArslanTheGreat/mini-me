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

local function touches(a: SkyLayout.Rect, b: SkyLayout.Rect): boolean
	local x, z = overlap(a, b)
	return x >= -0.01 and z >= -0.01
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

check("three sky islands", #islands == 3, tostring(#islands))
check("two sky bridges", #bridges == 2, tostring(#bridges))
check("three sky pines", #trees == 3, tostring(#trees))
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
	check(bridge.id .. " reaches the dock", touches(bridge, dock))
	local linked = false
	for _, island in islands do
		if touches(bridge, island) then
			linked = true
		end
	end
	check(bridge.id .. " reaches an island", linked)
end

for _, island in islands do
	if island.airOnly then
		check(island.id .. " is the air-only destination", island.id == "SkyIslandHigh")
	else
		local linked = false
		for _, bridge in bridges do
			if touches(bridge, island) then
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
