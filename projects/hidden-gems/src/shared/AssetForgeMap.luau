--!strict
-- Pure bridge from a runtime identity to one v59 asset sheet. The server decorator and
-- the headless spec use the same map, so a renamed model cannot silently stop being
-- covered by the catalog. This module reads no Roblox globals.

local AssetForge = require("./AssetForge")

type Entry = AssetForge.Entry

local AssetForgeMap = {}

local function normalise(value: string): string
	return (string.lower(value):gsub("[^%w]", ""))
end

local function entry(id: string): Entry?
	return AssetForge.by_id(id)
end

function AssetForgeMap.gem_by_name(name: string): Entry?
	local target = normalise(name)
	if target == "" then
		return nil
	end
	for _, spec in AssetForge.by_family("gem") do
		if normalise(spec.name) == target then
			return spec
		end
	end
	return nil
end

-- Surface veins roll a gem and then paint the cluster, so their runtime identity is the
-- colour rather than a text id. Match the closest authored gem palette deterministically.
function AssetForgeMap.gem_by_colour(red: number, green: number, blue: number): Entry?
	local best: Entry? = nil
	local bestScore = math.huge
	for _, spec in AssetForge.by_family("gem") do
		for _, colour in spec.mesh.colors do
			if #colour >= 3 then
				local dr = red - colour[1]
				local dg = green - colour[2]
				local db = blue - colour[3]
				local score = dr * dr + dg * dg + db * db
				if score < bestScore or (score == bestScore and best ~= nil and spec.id < best.id) then
					best = spec
					bestScore = score
				end
			end
		end
	end
	return best
end

local CREW: { [string]: string } = {
	MicaTheMiner = "character_mica_miner",
	BramTheForeman = "character_bram_foreman",
	NellTheProspector = "character_nell_prospector",
}

function AssetForgeMap.crew_spec(modelName: string): Entry?
	local id = CREW[modelName]
	return if id then entry(id) else nil
end

local STRUCTURES: { [string]: string } = {
	DiveBoard = "structure_diveboard",
	AirDome = "structure_reeddome",
	Research = "structure_research",
	SubDock = "structure_subdock",
	Elevator = "structure_elevator",
	Cathedral = "structure_ventcathedral",
	VentCathedral = "structure_ventcathedral",
	ForgeDock = "structure_forgedock",
	Forge = "structure_volcanicforge",
	VolcanicForge = "structure_volcanicforge",
}

function AssetForgeMap.structure_spec(kind: string): Entry?
	local id = STRUCTURES[kind]
	return if id then entry(id) else nil
end

local ZONE_FOLDERS: { [string]: string } = {
	ReefLandmark = "reef",
	GiantKelp = "kelp",
	SunkenRuins = "ruins",
	TrenchWall = "trench",
	VentCathedral = "vent",
}

local STRUCTURE_PARTS: { [string]: string } = {
	ReefAirDome = "structure_reeddome",
	TidewreckResearch = "structure_research",
	RuinElevator = "structure_elevator",
	VolcanicForge = "structure_volcanicforge",
	AbyssalWarden = "boss_abyssal_warden",
	HarborDiveBoard = "structure_diveboard",
	SubDock = "structure_subdock",
	ForgeDockDeck = "structure_forgedock",
	CathedralGeode = "structure_ventcathedral",
}

function AssetForgeMap.structure_instance_spec(instanceName: string): Entry?
	local id = STRUCTURE_PARTS[instanceName]
	return if id then entry(id) else nil
end

function AssetForgeMap.island_spec(islandId: string): Entry?
	if islandId == "hub" then
		return entry("expedition_quarry")
	elseif islandId == "sky" then
		return entry("place_skyreach")
	end
	return entry("island_" .. islandId)
end

function AssetForgeMap.expedition_spec(id: string): Entry?
	return entry("expedition_" .. id)
end

function AssetForgeMap.zone_spec(id: string): Entry?
	return entry("zone_" .. id)
end

function AssetForgeMap.tier_spec(id: string): Entry?
	return entry("cinder_" .. id)
end

function AssetForgeMap.creature_spec(id: string): Entry?
	local spec = entry("creature_" .. id)
	if spec and spec.family == "creature" then
		return spec
	end
	return nil
end

function AssetForgeMap.mythical_spec(id: string): Entry?
	local spec = entry("mythical_" .. id)
	if spec and spec.family == "creature" then
		return spec
	end
	return nil
end

function AssetForgeMap.wayfarer_spec(id: string): Entry?
	local spec = entry("wayfarer_" .. id)
	if spec and spec.family == "character" then
		return spec
	end
	return nil
end

function AssetForgeMap.abyss_npc_spec(id: string): Entry?
	local spec = entry("abyss_npc_" .. id)
	if spec and spec.family == "character" then
		return spec
	end
	return nil
end

function AssetForgeMap.vehicle_spec(id: string): Entry?
	local spec = entry("vehicle_" .. id)
	if spec and spec.family == "machine" then
		return spec
	end
	return nil
end

function AssetForgeMap.pickaxe_spec(tierId: string): Entry?
	local spec = entry("pickaxe_" .. tierId)
	if spec and spec.family == "tool" then
		return spec
	end
	return nil
end

function AssetForgeMap.tool_spec(id: string): Entry?
	local spec = entry("tool_" .. id)
	if spec and spec.family == "tool" then
		return spec
	end
	return nil
end

function AssetForgeMap.place_folder_spec(folderName: string): Entry?
	if folderName == "GlasswaterHub" then
		return entry("expedition_quarry")
	elseif folderName == "AbyssForge" or folderName == "Ocean" or folderName == "GlasswaterDeeps" then
		return entry("place_glasswater_ocean")
	elseif ZONE_FOLDERS[folderName] then
		return AssetForgeMap.zone_spec(ZONE_FOLDERS[folderName])
	elseif string.sub(folderName, 1, 7) == "Island_" then
		return AssetForgeMap.island_spec(string.sub(folderName, 8))
	elseif string.sub(folderName, 1, 15) == "ExpeditionGate_" then
		return AssetForgeMap.expedition_spec(string.sub(folderName, 16))
	end
	return nil
end

return AssetForgeMap
