--!strict
-- Headless whole-world coherence spec. It requires only the pure plan, so it can run
-- with `.tools/luau projects/hidden-gems/tests/WorldPlan.spec.luau` from the project root.

local Plan = require("../src/shared/WorldPlan")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local layers = Plan.layers()
check("four layers", #layers == 4, tostring(#layers))
local expectedLayers = { surface = -2, sky = 300, ocean = -1080, cinder = -880 }
for _, layer in layers do
	check("layer " .. layer.id .. " starts at its authored floor", layer.minY == expectedLayers[layer.id], tostring(layer.minY))
end

local places = Plan.places()
check("49 owned places", #places == 49 and Plan.count() == 49, tostring(Plan.count()))
local problems = Plan.validate()
check("plan validates", #problems == 0, table.concat(problems, "; "))

local coverage = Plan.coverage()
check("no unmapped content", #coverage.unmapped == 0, table.concat(coverage.unmapped, ","))
check("every island is counted", coverage.counts.islands == 7, tostring(coverage.counts.islands))
check("every marine zone is counted", coverage.counts.zones == 6, tostring(coverage.counts.zones))
check("every Cinder tier is counted", coverage.counts.tiers == 3, tostring(coverage.counts.tiers))
check("every structure is counted", coverage.counts.structures == 8, tostring(coverage.counts.structures))
check("every outpost is counted", coverage.counts.outposts == 10, tostring(coverage.counts.outposts))
check("every dock is counted", coverage.counts.docks == 9, tostring(coverage.counts.docks))

local quarry = Plan.by_id("quarry")
local volcano = Plan.by_id("volcano")
local skyreach = Plan.by_id("skyreach")
local crown = Plan.by_id("crown-isle")
local vent = Plan.by_id("zone-vent")
local core = Plan.by_id("cinder-core")
local dome = Plan.by_id("structure-reeddome")
local skyDock = Plan.by_id("dock-sky-dock")
local skyOutpost = Plan.by_id("outpost-sky-manta")
check("quarry owns the Atlas quarry", quarry ~= nil and quarry.owner == "territory:quarry")
check("volcano is one surface place", volcano ~= nil and volcano.layer == "surface")
check("Skyreach is the sky layer", skyreach ~= nil and skyreach.layer == "sky")
check("Crown Isle is a second sky place", crown ~= nil and crown.layer == "sky" and crown.owner == "sky-crown")
check("Crown Isle keeps its authored radius", crown ~= nil and crown.radius == 340, if crown then tostring(crown.radius) else "nil")
check("vent is the deepest ocean zone", vent ~= nil and vent.minY == -1080)
check("core is the deepest Cinder tier", core ~= nil and core.y == -800)
check("air dome belongs to the ocean", dome ~= nil and dome.layer == "ocean")
check("sky dock belongs to the sky", skyDock ~= nil and skyDock.layer == "sky")
check("sky outpost belongs to the sky", skyOutpost ~= nil and skyOutpost.layer == "sky")

check("buggy stays on the surface", coverage.vehicles.buggy == "surface")
check("ferry uses the ocean", coverage.vehicles.ferry == "ocean")
check("sub uses the ocean", coverage.vehicles.sub == "ocean")
check("sky uses the sky", coverage.vehicles.sky == "sky")
check("reef dome landmark is in the ocean", coverage.landmarks.reef_dome == "ocean")
check("sky dock landmark is in the sky", coverage.landmarks.sky_dock == "sky")
check("abyssal geode landmark is in Cinder", coverage.landmarks.abyssal_geode == "cinder")

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("world plan spec: %d failed", failures))
end
