--!strict
-- Headless whole-world asset contract for v59. No Roblox globals.
-- Every named visual asset must carry a complete Hero/Turnaround/Exploded triplet and
-- all seven numerical points. Coverage is pinned to the actual game rosters.

local AssetForge = require("../src/shared/AssetForge")

local failures = 0

local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

local all = AssetForge.all()
local coverage = AssetForge.coverage()

check("catalog has at least 100 named assets", AssetForge.count() >= 100, tostring(AssetForge.count()))
check("validate returns no problems", #AssetForge.validate() == 0, table.concat(AssetForge.validate(), "; "))
check("21 gems", coverage.gems == 21, tostring(coverage.gems))
check("12 cards", coverage.cards == 12, tostring(coverage.cards))
check("12 muses", coverage.muses == 12, tostring(coverage.muses))
check("10 creatures including the Warden", coverage.creatures == 10, tostring(coverage.creatures))
check("14 characters", coverage.characters == 14, tostring(coverage.characters))
check("7 machines", coverage.machines == 7, tostring(coverage.machines))
check("11 tools", coverage.tools == 11, tostring(coverage.tools))
check("21 places", coverage.places == 21, tostring(coverage.places))
check("8 structures", coverage.structures == 8, tostring(coverage.structures))

local ids: { [string]: boolean } = {}
local missing: { string } = {}
for _, entry in all do
	if ids[entry.id] then
		table.insert(missing, "duplicate " .. entry.id)
	end
	ids[entry.id] = true
	for _, field: string in { "hero", "turnaround", "exploded", "overview", "proportions", "palette", "glow", "motion", "conflict", "collision", "lod", "pivot" } do
		local value = (entry :: any)[field]
		if type(value) ~= "string" or string.match(value :: string, "^%s*$") ~= nil then
			table.insert(missing, entry.id .. "." .. field)
		end
	end
end
check("every seven-point field is populated", #missing == 0, table.concat(missing, ", "))

local familyCounts: { [string]: number } = {}
for _, family in AssetForge.families() do
	familyCounts[family] = #AssetForge.by_family(family)
end
check("all ten required families are present", #AssetForge.families() >= 10, tostring(#AssetForge.families()))
check("no family is empty", (#AssetForge.by_family("gem") > 0 and #AssetForge.by_family("creature") > 0 and #AssetForge.by_family("character") > 0 and #AssetForge.by_family("machine") > 0 and #AssetForge.by_family("place") > 0 and #AssetForge.by_family("structure") > 0), tostring(#AssetForge.families()))

local mica = AssetForge.by_id("gem_mica")
check("known gem resolves", mica ~= nil and mica.name == "Mica")
check("hero has authored text and the conflict rule makes it ground truth", mica ~= nil and #mica.hero > 20 and string.find(mica.conflict, "ground truth") ~= nil)
local forge = AssetForge.by_id("structure_volcanicforge")
check("volcanic forge resolves", forge ~= nil and forge.family == "structure")
check("mesh block has positive dimensions", forge ~= nil and forge.mesh.width > 0 and forge.mesh.height > 0 and forge.mesh.depth > 0)
check("unknown id is nil", AssetForge.by_id("not-an-asset") == nil)

print(string.format("%d checks failed across %d assets and %d families", failures, AssetForge.count(), #AssetForge.families()))
if failures > 0 then
	error(string.format("asset forge spec: %d failed", failures))
end
