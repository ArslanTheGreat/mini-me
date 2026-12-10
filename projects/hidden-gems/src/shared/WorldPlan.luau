--!strict
-- Hidden Gems whole-world coherence plan. Every authored place is owned by one of four
-- layers, every layer has one vertical volume, and the plan checks the joins between
-- them: surface -> ocean -> vent, surface -> sky, and surface -> Cinder.
--
-- This is a pure data module. It does not build a part, award a gem or read a player.
-- The server builders and the headless spec can all ask the same plan where a place is
-- allowed to be, which is how a map change is caught before it becomes a floating prop.

local Layout = require("./ArchipelagoLayout")
local CrownPlan = require("./CrownPlan")
local Abyss = require("./Abyss")
local Deepworks = require("./Deepworks")
local Atlas = require("./Atlas")
local Vehicles = require("./Vehicles")
local WildlifeData = require("./Wildlife")
local Mythicals = require("./Mythicals")
local Wayfarers = require("./Wayfarers")
local Discoveries = require("./Discoveries")

export type LayerId = "surface" | "sky" | "ocean" | "cinder"
export type PlaceKind = "hub" | "island" | "volcano" | "annex" | "zone" | "tier" | "structure" | "outpost" | "dock"

export type Layer = {
	id: LayerId,
	name: string,
	minY: number,
	maxY: number,
	role: string,
}

export type Place = {
	id: string,
	name: string,
	kind: PlaceKind,
	layer: LayerId,
	x: number,
	y: number,
	z: number,
	radius: number,
	top: number?,
	minY: number?,
	maxY: number?,
	-- Stable source key, for example "island:meadow" or "zone:vent". A key may be
	-- owned by exactly one place; this is the map's no-double-build contract.
	owner: string,
	vehicles: { string }?,
}

export type Coverage = {
	counts: { [string]: number },
	unmapped: { string },
	vehicles: { [string]: LayerId },
	landmarks: { [string]: LayerId },
}

local LAYERS: { Layer } = {
	{
		id = "surface",
		name = "Surface Archipelago",
		minY = -2,
		maxY = 260,
		role = "Seven land islands, the quarry hub, the volcano and the underground Atlas annexes.",
	},
	{
		id = "sky",
		name = "Skyreach",
		minY = 300,
		maxY = 650,
		role = "Skyreach and Crown Isle, the sky dock, Sky Manta lane and the high-air creatures.",
	},
	{
		id = "ocean",
		name = "Glasswater Deep",
		minY = -1080,
		maxY = -2,
		role = "Six ordered marine bands, the air-dome, research station, elevator and vent field.",
	},
	{
		id = "cinder",
		name = "Cinder Descent",
		minY = -880,
		maxY = -20,
		role = "Three enclosed underground tiers and the Warden arena. It is a map, not open water.",
	},
}

local LAYER_BY_ID: { [string]: Layer } = {}
for _, layer in LAYERS do
	LAYER_BY_ID[layer.id] = layer
end

local places: { Place } = {}
local byId: { [string]: Place } = {}
local owners: { [string]: string } = {}
local duplicateOwners: { string } = {}

local function add(place: Place): ()
	places[#places + 1] = place
	byId[place.id] = place
	if owners[place.owner] then
		table.insert(duplicateOwners, place.owner)
	else
		owners[place.owner] = place.id
	end
end

-- Surface: the quarry hub owns the quarry Atlas territory. The hub radius is the
-- authored 300-stud safe shell, not a guessed visual boundary.
local hub = Layout.hub()
add({
	id = "quarry",
	name = "Verdant Reach Quarry",
	kind = "hub",
	layer = "surface",
	x = hub.x,
	y = hub.top,
	z = hub.z,
	radius = hub.radius,
	top = hub.top,
	owner = "territory:quarry",
})

for _, island in Layout.islands() do
	add({
		id = "island-" .. island.id,
		name = island.name,
		kind = "island",
		layer = "surface",
		x = island.x,
		y = island.top,
		z = island.z,
		radius = island.radius,
		top = island.top,
		owner = "island:" .. island.id,
	})
end

local volcano = Abyss.volcano() :: {
	x: number,
	z: number,
	radius: number,
	summit: number,
	calderaY: number,
	shoreY: number,
}
add({
	id = "volcano",
	name = "Volcanic Forge Island",
	kind = "volcano",
	layer = "surface",
	x = volcano.x,
	y = volcano.shoreY,
	z = volcano.z,
	radius = volcano.radius,
	top = volcano.summit,
	owner = "volcano",
})

-- Atlas annexes use their authored server bases. Hollow Lanterns is a cavern at
-- (0, -160, 420); Lost Meridian is at (-420, 40, 0). They are surface-layer
-- destinations but sit outside the surface walking volume, so the validator exempts
-- their vertical containment and horizontal island clearance.
add({
	id = "annex-hollow",
	name = "Hollow Lanterns",
	kind = "annex",
	layer = "surface",
	x = 0,
	y = -160,
	z = 420,
	radius = 45,
	top = -134,
	owner = "territory:hollow",
})
add({
	id = "annex-meridian",
	name = "Lost Meridian",
	kind = "annex",
	layer = "surface",
	x = -420,
	y = 40,
	z = 0,
	radius = 45,
	top = 40,
	owner = "territory:meridian",
})
-- Ember Isle: the volcanic island across the ocean, reachable by boat or swim rather
-- than a gate, so it is planned as its own landmass with the volcano ore family.
add({
	id = "ember-isle",
	name = "Ember Isle",
	kind = "island",
	layer = "surface",
	x = 1900,
	y = 0,
	z = -900,
	radius = 210,
	top = 0,
	owner = "territory:volcano",
})

-- Sky: two floating islands. Their radii match the authored radii of land islands;
-- the layer is separate, so their XZ footprints may sit above the hub. The second is
-- the terraced crater that holds the Endless Descent mouth.
local sky = Layout.sky()
add({
	id = "skyreach",
	name = "Skyreach",
	kind = "island",
	layer = "sky",
	x = sky.x,
	y = sky.top,
	z = sky.z,
	radius = sky.radius,
	top = sky.top,
	owner = "sky",
})
local crown = CrownPlan.center()
add({
	id = "crown-isle",
	name = "Crown Isle",
	kind = "island",
	layer = "sky",
	x = crown.x,
	y = crown.y,
	z = crown.z,
	radius = CrownPlan.radius(),
	top = crown.y,
	owner = "sky-crown",
})

-- Deep ocean: six bands share one water column. Their XZ positions are landmarks, not
-- sealed circles; the vertical band is the authored ownership contract. Each zone has
-- the same 230-stud half-width as the server's zone shelf.
for _, zone in Abyss.zones() do
	add({
		id = "zone-" .. zone.id,
		name = zone.name,
		kind = "zone",
		layer = "ocean",
		x = zone.landmark.x,
		y = zone.landmark.y,
		z = zone.landmark.z,
		radius = 230,
		top = zone.maxY,
		minY = zone.minY,
		maxY = zone.maxY,
		owner = "zone:" .. zone.id,
	})
end

-- Cinder: the three vertical chambers are ordered far apart. A +/-20-stud vertical
-- envelope is deliberately stricter than the visual shell so a tier cannot drift into
-- its neighbour without the plan failing.
for _, tier in Deepworks.tiers() do
	add({
		id = "cinder-" .. tier.id,
		name = tier.name,
		kind = "tier",
		layer = "cinder",
		x = tier.landmark.x,
		y = tier.landmark.y,
		z = tier.landmark.z,
		radius = tier.radius,
		top = tier.y + 20,
		minY = tier.y - 20,
		maxY = tier.y + 20,
		owner = "tier:" .. tier.id,
	})
end

local STRUCTURE_RADIUS: { [string]: number } = {
	DiveBoard = 10,
	AirDome = 34,
	Research = 28,
	SubDock = 18,
	Elevator = 18,
	Cathedral = 34,
	ForgeDock = 12,
	Forge = 35,
}
local SURFACE_STRUCTURES: { [string]: boolean } = {
	diveboard = true,
	subdock = true,
	forgedock = true,
	volcanicforge = true,
}
for _, structure in Abyss.structures() do
	local layer: LayerId = if SURFACE_STRUCTURES[structure.id] then "surface" else "ocean"
	add({
		id = "structure-" .. structure.id,
		name = structure.name,
		kind = "structure",
		layer = layer,
		x = structure.at.x,
		y = structure.at.y,
		z = structure.at.z,
		radius = STRUCTURE_RADIUS[structure.kind] or 16,
		top = structure.at.y,
		owner = "structure:" .. structure.id,
	})
end

-- Outposts and docks are surface water destinations except the one sky landing. The
-- vehicles list is copied from the layout, so coverage can prove every bay resolves.
for _, outpost in Layout.outposts() do
	local layer: LayerId = if outpost.y >= sky.top then "sky" else "surface"
	add({
		id = "outpost-" .. outpost.id,
		name = outpost.name,
		kind = "outpost",
		layer = layer,
		x = outpost.x,
		y = outpost.y,
		z = outpost.z,
		radius = 14,
		top = outpost.y + 2,
		owner = "outpost:" .. outpost.id,
		vehicles = outpost.vehicles,
	})
end

for _, dock in Layout.docks() do
	local layer: LayerId = if dock.top >= sky.top then "sky" else "surface"
	add({
		id = "dock-" .. dock.id,
		name = dock.id,
		kind = "dock",
		layer = layer,
		x = dock.x,
		y = dock.top,
		z = dock.z,
		radius = 20,
		top = dock.top,
		owner = "dock:" .. dock.id,
	})
end

local BIOME_LAYER: { [string]: LayerId } = {
	["Gateway Meadow"] = "surface",
	["Whispering Pines"] = "surface",
	["Sunken Lake"] = "surface",
	["Redstone Canyon"] = "surface",
	["Frost Ridge"] = "surface",
	["Ashen Reach"] = "surface",
	["Mossback Highlands"] = "surface",
	["Glasswater Deeps"] = "ocean",
	["Skyreach"] = "sky",
	["Cinder Descent"] = "cinder",
}

local function layer_for_biome(biome: string): LayerId?
	return BIOME_LAYER[biome]
end

local function layer_for_vehicle(mode: string): LayerId
	if mode == "air" then
		return "sky"
	elseif mode == "water" or mode == "sub" then
		return "ocean"
	end
	return "surface"
end

local function layer_for_npc_region(region: string): LayerId?
	if region == "harbor" or region == "forge" or region == "volcano" then
		return "surface"
	elseif region == "kelp" or region == "dome" or region == "research"
		or region == "ruins" or region == "trench" then
		return "ocean"
	end
	return nil
end

local function coverage(): Coverage
	local unmapped: { string } = {}
	local vehicleLayers: { [string]: LayerId } = {}
	local landmarkLayers: { [string]: LayerId } = {}
	local counts: { [string]: number } = {
		places = #places,
		layers = #LAYERS,
		islands = #Layout.islands(),
		zones = #Abyss.zones(),
		tiers = #Deepworks.tiers(),
		structures = #Abyss.structures(),
		outposts = #Layout.outposts(),
		docks = #Layout.docks(),
		territories = Atlas.count(),
		vehicles = #Vehicles.list(),
		discoveries = Discoveries.count(),
		echoSites = #Discoveries.echo_sites(),
		wildlife = #WildlifeData.list(),
		mythicals = #Mythicals.list(),
		wayfarers = #Wayfarers.list(),
		abyssNpcs = #Abyss.npcs(),
	}

	for _, vehicle in Vehicles.list() do
		local layer = layer_for_vehicle(vehicle.mode)
		vehicleLayers[vehicle.id] = layer
		if not LAYER_BY_ID[layer] then
			table.insert(unmapped, "vehicle:" .. vehicle.id)
		end
	end

	for _, entry in Discoveries.markers() do
		local layer = layer_for_biome(entry.biome)
		if layer then
			landmarkLayers[entry.id] = layer
		else
			table.insert(unmapped, "landmark:" .. entry.id)
		end
	end
	for _, entry in Discoveries.list() do
		if not layer_for_biome(entry.biome) then
			table.insert(unmapped, "discovery:" .. entry.id)
		end
	end
	for _, site in Discoveries.echo_sites() do
		if not layer_for_biome(site.biome) then
			table.insert(unmapped, "echo:" .. site.id)
		end
	end
	for _, species in WildlifeData.list() do
		if not layer_for_biome(species.biome) then
			table.insert(unmapped, "wildlife:" .. species.id)
		end
	end
	for _, mythical in Mythicals.list() do
		if not layer_for_biome(mythical.biome) then
			table.insert(unmapped, "mythical:" .. mythical.id)
		end
	end
	for _, npc in Wayfarers.list() do
		if not layer_for_biome(npc.biome) then
			table.insert(unmapped, "wayfarer:" .. npc.id)
		end
	end
	for _, npc in Abyss.npcs() do
		if not layer_for_npc_region(npc.region) then
			table.insert(unmapped, "npc:" .. npc.id)
		end
	end

	return {
		counts = counts,
		unmapped = unmapped,
		vehicles = vehicleLayers,
		landmarks = landmarkLayers,
	}
end

local function finite(value: number): boolean
	return value == value and value ~= math.huge and value ~= -math.huge
end

local function validate(): { string }
	local problems: { string } = {}
	if #LAYERS ~= 4 then
		table.insert(problems, "the world must have exactly four layers")
	end
	local layerSeen: { [string]: boolean } = {}
	for _, layer in LAYERS do
		if layerSeen[layer.id] then
			table.insert(problems, "duplicate layer " .. layer.id)
		end
		layerSeen[layer.id] = true
		if layer.minY >= layer.maxY then
			table.insert(problems, layer.id .. " has an inverted vertical volume")
		end
		if layer.name == "" or layer.role == "" then
			table.insert(problems, layer.id .. " has an empty identity")
		end
	end
	if #places ~= 50 then
		table.insert(problems, string.format("expected 50 owned places, got %d", #places))
	end
	for _, problem in CrownPlan.validate() do
		table.insert(problems, "crown: " .. problem)
	end
	for _, biome in Layout.biomes() do
		if not BIOME_LAYER[biome] then
			table.insert(problems, "biome has no layer: " .. biome)
		end
	end
	for _, owner in duplicateOwners do
		table.insert(problems, "owner is claimed by more than one place: " .. owner)
	end

	local placeSeen: { [string]: boolean } = {}
	for _, place in places do
		if placeSeen[place.id] then
			table.insert(problems, "duplicate place id " .. place.id)
		end
		placeSeen[place.id] = true
		if place.name == "" or place.owner == "" then
			table.insert(problems, place.id .. " has an empty identity")
		end
		local layer = LAYER_BY_ID[place.layer]
		if not layer then
			table.insert(problems, place.id .. " uses unknown layer " .. place.layer)
		elseif not finite(place.x) or not finite(place.y) or not finite(place.z) or not finite(place.radius) then
			table.insert(problems, place.id .. " has a non-finite coordinate")
		else
			if place.radius <= 0 then
				table.insert(problems, place.id .. " has no footprint")
			end
			-- Annexes are separate underground maps owned by the surface layer. Their
			-- vertical shell is outside the walking volume by design; do not fake them
			-- into the surface Y band.
			if place.kind ~= "annex"
				and (place.y < layer.minY - 0.001 or place.y > layer.maxY + 0.001) then
				table.insert(problems, string.format("%s sits at Y %.1f outside its %s layer", place.id, place.y, place.layer))
			end
		end
		if place.minY and place.maxY then
			if place.minY >= place.maxY then
				table.insert(problems, place.id .. " has an inverted footprint band")
			end
			if layer and (place.minY < layer.minY - 0.001 or place.maxY > layer.maxY + 0.001) then
				table.insert(problems, place.id .. " leaves its layer's vertical volume")
			end
		end
		if place.vehicles then
			for _, vehicleId in place.vehicles do
				if not Vehicles.by_id(vehicleId) then
					table.insert(problems, place.id .. " offers unknown vehicle " .. vehicleId)
				end
			end
		end
	end

	-- Surface islands and the hub must keep the published 120-stud water channel. The
	-- volcano is an island too; no island, hub or volcano may overlap another.
	local surfaceLand: { Place } = {}
	for _, place in places do
		if place.layer == "surface" and (place.kind == "hub" or place.kind == "island" or place.kind == "volcano") then
			table.insert(surfaceLand, place)
		end
	end
	for index, first in surfaceLand do
		for other = index + 1, #surfaceLand do
			local second = surfaceLand[other]
			local dx = first.x - second.x
			local dz = first.z - second.z
			local distance = math.sqrt(dx * dx + dz * dz)
			local gap = distance - first.radius - second.radius
			local minimum = if first.kind == "island" and second.kind == "island" then 120 else 0
			if gap < minimum then
				table.insert(problems, string.format("%s and %s overlap or lose their clearance (%.1f)", first.id, second.id, gap))
			end
		end
	end

	-- Surface and sky must not share a vertical volume. The surface ceiling is 260
	-- (volcano summit 230 plus 30 studs of mast/heat clearance); sky starts at 300.
	local surface = LAYER_BY_ID.surface :: Layer
	local skyLayer = LAYER_BY_ID.sky :: Layer
	local ocean = LAYER_BY_ID.ocean :: Layer
	local cinder = LAYER_BY_ID.cinder :: Layer
	if skyLayer.minY <= surface.maxY then
		table.insert(problems, "Skyreach shares vertical volume with the surface")
	end
	if surface.minY < ocean.maxY then
		table.insert(problems, "surface floor is below the ocean top")
	end
	local water = Layout.water()
	if water.surface <= ocean.maxY or water.surface > surface.maxY then
		table.insert(problems, "the waterline is not ordered between surface and ocean")
	end
	if cinder.maxY >= surface.minY then
		table.insert(problems, "Cinder is not sealed below the surface")
	end

	local zones = Abyss.zones()
	local lastMax = 0
	for _, zone in zones do
		if zone.maxY >= lastMax then
			table.insert(problems, "marine zone " .. zone.id .. " is not ordered below the previous zone")
		end
		lastMax = zone.maxY
	end
	if #zones > 0 and zones[#zones].minY < ocean.minY then
		table.insert(problems, "the vent zone is deeper than the ocean floor")
	end
	local tiers = Deepworks.tiers()
	local lastTierY = math.huge
	for _, tier in tiers do
		if tier.y >= lastTierY then
			table.insert(problems, "Cinder tier " .. tier.id .. " is not below the previous tier")
		end
		lastTierY = tier.y
	end

	-- Ownership counts are exact. A duplicated owner is already reported above, so a
	-- count alone would miss a missing place; compare every expected source id.
	local expected: { [string]: number } = {
		island = #Layout.islands(),
		zone = #Abyss.zones(),
		tier = #Deepworks.tiers(),
		structure = #Abyss.structures(),
		outpost = #Layout.outposts(),
		dock = #Layout.docks(),
		territory = Atlas.count(),
	}
	local ownerCounts: { [string]: number } = {}
	for _, place in places do
		local prefix = string.match(place.owner, "^([^:]+):") or place.owner
		ownerCounts[prefix] = (ownerCounts[prefix] or 0) + 1
	end
	for key, count in expected do
		if (ownerCounts[key] or 0) ~= count then
			table.insert(problems, string.format("expected %d %s owners, got %d", count, key, ownerCounts[key] or 0))
		end
	end
	if ownerCounts.volcano ~= 1 then
		table.insert(problems, "the volcano must be owned once")
	end
	if ownerCounts.sky ~= 1 then
		table.insert(problems, "Skyreach must be owned once")
	end
	if ownerCounts["sky-crown"] ~= 1 then
		table.insert(problems, "Crown Isle must be owned once")
	end

	-- Every place must have a source key and every source family must have a place.
	local sourceKeys: { [string]: boolean } = {}
	for _, place in places do
		sourceKeys[place.owner] = true
	end
	for _, island in Layout.islands() do
		if not sourceKeys["island:" .. island.id] then
			table.insert(problems, "island is missing from the plan: " .. island.id)
		end
	end
	for _, zone in Abyss.zones() do
		if not sourceKeys["zone:" .. zone.id] then
			table.insert(problems, "zone is missing from the plan: " .. zone.id)
		end
	end
	for _, tier in Deepworks.tiers() do
		if not sourceKeys["tier:" .. tier.id] then
			table.insert(problems, "tier is missing from the plan: " .. tier.id)
		end
	end
	for _, structure in Abyss.structures() do
		if not sourceKeys["structure:" .. structure.id] then
			table.insert(problems, "structure is missing from the plan: " .. structure.id)
		end
	end
	for _, outpost in Layout.outposts() do
		if not sourceKeys["outpost:" .. outpost.id] then
			table.insert(problems, "outpost is missing from the plan: " .. outpost.id)
		end
	end
	for _, dock in Layout.docks() do
		if not sourceKeys["dock:" .. dock.id] then
			table.insert(problems, "dock is missing from the plan: " .. dock.id)
		end
	end
	for _, territory in Atlas.list() do
		if not sourceKeys["territory:" .. territory.id] then
			table.insert(problems, "Atlas territory is missing from the plan: " .. territory.id)
		end
	end

	local cov = coverage()
	if #cov.unmapped > 0 then
		table.insert(problems, "unmapped content: " .. table.concat(cov.unmapped, ", "))
	end
	if cov.counts.places ~= #places then
		table.insert(problems, "coverage place count disagrees with the plan")
	end
	return problems
end

local WorldPlan = {}

function WorldPlan.layers(): { Layer }
	return LAYERS
end

function WorldPlan.places(): { Place }
	return places
end

function WorldPlan.by_id(id: string): Place?
	return byId[id]
end

function WorldPlan.count(): number
	return #places
end

function WorldPlan.coverage(): Coverage
	return coverage()
end

function WorldPlan.validate(): { string }
	return validate()
end

return WorldPlan
