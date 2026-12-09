--!strict
-- Headless coverage spec for the v59 runtime-to-catalog bridge. It proves every built
-- family has a stable runtime id and every mining/marine/Ignis gem name resolves.

local ReplicatedStorage = nil
local AssetForge = require("../src/shared/AssetForge")
local Map = require("../src/shared/AssetForgeMap")
local Mining = require("../src/shared/Mining")
local Abyss = require("../src/shared/Abyss")

local failures = 0
local function check(name: string, condition: boolean, detail: string?): ()
	if condition then
		print("ok   " .. name)
	else
		failures += 1
		print("FAIL " .. name .. (if detail then " — " .. detail else ""))
	end
end

check("catalog has 116 entries", AssetForge.count() == 116, tostring(AssetForge.count()))
check("catalog validates", #AssetForge.validate() == 0, table.concat(AssetForge.validate(), "; "))

local gemCount = 0
local creatureCount = 0
local characterCount = 0
local machineCount = 0
local toolCount = 0
local placeCount = 0
local structureCount = 0

for _, spec in AssetForge.all() do
	if spec.family == "gem" then
		gemCount += 1
		local resolved = Map.gem_by_name(spec.name)
		check("gem name maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "creature" then
		creatureCount += 1
		local prefix = string.sub(spec.id, 1, 9)
		local id = string.sub(spec.id, if prefix == "mythical_" then 10 else 10)
		local resolved = if prefix == "mythical_" then Map.mythical_spec(id) else Map.creature_spec(id)
		check("creature id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "boss" then
		creatureCount += 1
		local resolved = Map.structure_instance_spec("AbyssalWarden")
		check("boss id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "character" then
		characterCount += 1
		local resolved: AssetForge.Entry? = nil
		if string.sub(spec.id, 1, 10) == "character_" then
			resolved = Map.crew_spec(
				if spec.id == "character_mica_miner" then "MicaTheMiner"
				elseif spec.id == "character_bram_foreman" then "BramTheForeman"
				else "NellTheProspector"
			)
		elseif string.sub(spec.id, 1, 9) == "wayfarer_" then
			resolved = Map.wayfarer_spec(string.sub(spec.id, 10))
		else
			resolved = Map.abyss_npc_spec(string.sub(spec.id, 11))
		end
		check("character id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "machine" then
		machineCount += 1
		local resolved = Map.vehicle_spec(string.sub(spec.id, 9))
		check("vehicle id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "tool" then
		toolCount += 1
		local prefix = string.sub(spec.id, 1, 8)
		local resolved = if prefix == "pickaxe_" then Map.pickaxe_spec(string.sub(spec.id, 9)) else Map.tool_spec(string.sub(spec.id, 6))
		check("tool id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "place" then
		placeCount += 1
		local resolved: AssetForge.Entry? = nil
		if string.sub(spec.id, 1, 7) == "island_" then
			resolved = Map.island_spec(string.sub(spec.id, 8))
		elseif string.sub(spec.id, 1, 5) == "zone_" then
			resolved = Map.zone_spec(string.sub(spec.id, 6))
		elseif string.sub(spec.id, 1, 7) == "cinder_" then
			resolved = Map.tier_spec(string.sub(spec.id, 8))
		elseif string.sub(spec.id, 1, 10) == "expedition" then
			resolved = Map.expedition_spec(string.sub(spec.id, 12))
		elseif spec.id == "place_skyreach" then
			resolved = Map.island_spec("sky")
		elseif spec.id == "place_glasswater_ocean" then
			resolved = Map.place_folder_spec("AbyssForge")
		end
		check("place id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	elseif spec.family == "structure" then
		structureCount += 1
		local suffix = string.sub(spec.id, 11)
		local kind = if suffix == "reeddome" then "AirDome"
			elseif suffix == "ventcathedral" then "Cathedral"
			elseif suffix == "volcanicforge" then "Forge"
			elseif suffix == "research" then "Research"
			elseif suffix == "subdock" then "SubDock"
			elseif suffix == "elevator" then "Elevator"
			elseif suffix == "forgedock" then "ForgeDock"
			else "DiveBoard"
		local resolved = Map.structure_spec(kind)
		check("structure id maps: " .. spec.id, resolved ~= nil and resolved.id == spec.id)
	end
end

check("21 gems mapped", gemCount == 21, tostring(gemCount))
check("10 creatures mapped", creatureCount == 10, tostring(creatureCount))
check("14 characters mapped", characterCount == 14, tostring(characterCount))
check("7 machines mapped", machineCount == 7, tostring(machineCount))
check("11 tools mapped", toolCount == 11, tostring(toolCount))
check("21 places mapped", placeCount == 21, tostring(placeCount))
check("8 structures mapped", structureCount == 8, tostring(structureCount))

for _, territory in Mining.territories() do
	for _, gem in Mining.gems(territory) do
		local resolved = Map.gem_by_name(gem.name)
		check("mining gem maps: " .. gem.name, resolved ~= nil and resolved.id == "gem_" .. gem.id)
	end
end
for _, zone in Abyss.zones() do
	local resolved = Map.gem_by_name(zone.gem)
	check("marine gem maps: " .. zone.gem, resolved ~= nil and resolved.family == "gem")
end
local ignisCount = 0
for _, spec in AssetForge.all() do
	if spec.runtime == "AbyssWorld.build_seam" and string.sub(spec.id, 1, 4) == "gem_" then
		local resolved = Map.gem_by_name(spec.name)
		check("seam gem maps: " .. spec.name, resolved ~= nil and resolved.id == spec.id)
		ignisCount += 1
	end
end
check("all 9 seam gems mapped", ignisCount == 9, tostring(ignisCount))

local closest = Map.gem_by_colour(122, 220, 190)
check("surface colour resolves to Mica", closest ~= nil and closest.id == "gem_mica", if closest then closest.id else "nil")
check("unknown name is not invented", Map.gem_by_name("Definitely Not A Gem") == nil)
local reefFolder = Map.place_folder_spec("ReefLandmark")
check("reef landmark maps to its zone", reefFolder ~= nil and reefFolder.id == "zone_reef")
local meadowFolder = Map.place_folder_spec("Island_meadow")
check("island folder maps to its sheet", meadowFolder ~= nil and meadowFolder.id == "island_meadow")
local oceanFolder = Map.place_folder_spec("AbyssForge")
check("abyss folder maps to the ocean", oceanFolder ~= nil and oceanFolder.id == "place_glasswater_ocean")

print(string.format("%d checks failed", failures))
if failures > 0 then
	error(string.format("asset forge map spec: %d failed", failures))
end
