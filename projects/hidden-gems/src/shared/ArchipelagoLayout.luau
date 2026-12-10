--!strict
-- Pure v57 archipelago plan. Seven handcrafted biome islands ring the quarry hub,
-- separated by open water; Skyreach is a large floating island above the hub. The
-- server builder and the headless spec read the same numbers, so a channel cannot
-- silently close and an island cannot drift into another.

export type Island = {
	id: string,
	name: string,
	x: number,
	z: number,
	radius: number,
	top: number,
	scale: number,
	accent: { number },
	content: string,
	keys: { string },
	scatter: number,
}

export type Dock = {
	id: string,
	island: string,
	x: number,
	z: number,
	top: number,
	dirX: number,
	dirZ: number,
	inner: number,
	outer: number,
	outpostX: number,
	outpostZ: number,
	outpostY: number,
}

export type Outpost = {
	id: string,
	name: string,
	x: number,
	y: number,
	z: number,
	vehicles: { string },
}

export type Water = {
	surface: number,
	minX: number,
	maxX: number,
	minZ: number,
	maxZ: number,
}

export type Point = {
	x: number,
	y: number,
	z: number,
}

export type Sky = {
	x: number,
	z: number,
	top: number,
	radius: number,
}

local ISLAND_RADIUS = 430
local RING = 1440
local TOP = 0
local SURFACE = -1.5
local HUB_RADIUS = 300
local SKY_RADIUS = 430
local SKY_TOP = 330
-- One ocean from the hub to the far volcano island: the bounds clear every shore plus the
-- volcano's own 210-stud radius at (1900, -900).
local WATER_BOUNDS = 2500

-- One uniform scale per biome is shared by the mounted v54 scene and the legacy
-- Field Guide/NPC mapper. If these drifted apart, an authored waystone could point
-- metres away from the landmark that owns it.
local SCALES: { [string]: number } = {
	meadow = 2.2,
	pines = 1.9,
	lake = 2.2,
	canyon = 1.9,
	frost = 1.9,
	ashen = 1.8,
	mossback = 1.3,
}

local specs: { { id: string, name: string, angle: number, scale: number, accent: { number }, content: string, keys: { string }, scatter: number } } = {
	{
		id = "meadow",
		name = "Gateway Meadow",
		angle = 0,
		scale = SCALES.meadow,
		accent = { 124, 212, 128 },
		content = "meadow",
		keys = { "ForestTreeBroad", "ForestTreeYoung", "ForestBush" },
		scatter = 52,
	},
	{
		id = "pines",
		name = "Whispering Pines",
		angle = 51.4286,
		scale = SCALES.pines,
		accent = { 92, 214, 164 },
		content = "pines",
		keys = { "ForestTreeTall", "ForestTreeBroad", "ForestTreeYoung" },
		scatter = 60,
	},
	{
		id = "lake",
		name = "Sunken Lake",
		angle = 102.8571,
		scale = SCALES.lake,
		accent = { 108, 224, 244 },
		content = "lake",
		keys = { "ForestTreeYoung", "ForestBush" },
		scatter = 40,
	},
	{
		id = "canyon",
		name = "Redstone Canyon",
		angle = 154.2857,
		scale = SCALES.canyon,
		accent = { 255, 154, 96 },
		content = "canyon",
		keys = { "ForestRock" },
		scatter = 42,
	},
	{
		id = "frost",
		name = "Frost Ridge",
		angle = 205.7143,
		scale = SCALES.frost,
		accent = { 190, 242, 255 },
		content = "frost",
		keys = { "ForestTreeTall", "ForestTreeYoung", "ForestRock" },
		scatter = 38,
	},
	{
		id = "ashen",
		name = "Ashen Reach",
		angle = 257.1429,
		scale = SCALES.ashen,
		accent = { 255, 112, 72 },
		content = "ashen",
		keys = { "ForestRock" },
		scatter = 40,
	},
	{
		id = "mossback",
		name = "Mossback Highlands",
		angle = 308.5714,
		scale = SCALES.mossback,
		accent = { 144, 224, 172 },
		content = "mossback",
		keys = { "ForestTreeBroad", "ForestTreeTall" },
		scatter = 44,
	},
}

local islands: { Island } = {}
for _, spec in specs do
	local radians = math.rad(spec.angle)
	islands[#islands + 1] = {
		id = spec.id,
		name = spec.name,
		x = math.cos(radians) * RING,
		z = math.sin(radians) * RING,
		radius = ISLAND_RADIUS,
		top = TOP,
		scale = spec.scale,
		accent = spec.accent,
		content = spec.content,
		keys = spec.keys,
		scatter = spec.scatter,
	}
end

local HUB = { x = 0, z = 0, radius = HUB_RADIUS, top = TOP }
local SKY: Sky = { x = 0, z = 0, top = SKY_TOP, radius = SKY_RADIUS }

local function unit(x: number, z: number): (number, number)
	local length = math.sqrt(x * x + z * z)
	if length < 0.001 then
		return 0, 1
	end
	return x / length, z / length
end

local function dock_for(island: Island): Dock
	local dirX, dirZ = unit(-island.x, -island.z)
	local inner = island.radius - 15
	local outer = island.radius + 95
	return {
		id = island.id .. "-dock",
		island = island.id,
		x = island.x + dirX * (inner + outer) / 2,
		z = island.z + dirZ * (inner + outer) / 2,
		top = 0.6,
		dirX = dirX,
		dirZ = dirZ,
		inner = inner,
		outer = outer,
		outpostX = island.x + dirX * (outer + 12),
		outpostZ = island.z + dirZ * (outer + 12),
		outpostY = -1.15,
	}
end

local docks: { Dock } = {}
for _, island in islands do
	docks[#docks + 1] = dock_for(island)
end
-- The hub pier runs south from the quarry's open gate. The outpost pad sits beside
-- the end of the pier, not on it, so a spawned ferry has open water.
docks[#docks + 1] = {
	id = "hub-dock",
	island = "hub",
	x = 0,
	z = 250,
	top = 0.6,
	dirX = 0,
	dirZ = 1,
	inner = 180,
	outer = 320,
			outpostX = 22,
		outpostZ = 314,
		outpostY = -0.4,
}
-- The sky dock is a landing platform, not a water pier.
docks[#docks + 1] = {
	id = "sky-dock",
	island = "sky",
	x = 0,
	z = -270,
	top = SKY_TOP + 0.6,
	dirX = 0,
	dirZ = -1,
	inner = SKY_RADIUS - 70,
	outer = SKY_RADIUS - 10,
	outpostX = 0,
	outpostZ = -255,
	outpostY = SKY_TOP + 0.8,
}

local outposts: { Outpost } = {
	{
		id = "hub-ferry",
		name = "Glasswater Ferry",
		x = 22,
		y = -1.15,
		z = 314,
		vehicles = { "ferry", "skiff", "sub" },
	},
	{
		id = "reef-sub",
		name = "Glasswater Reef",
		x = 0,
		y = -1.15,
		z = 650,
		vehicles = { "sub", "bathysphere" },
	},
	{
		id = "sky-manta",
		name = "Skyreach High",
		x = 0,
		y = SKY_TOP + 0.8,
		z = -255,
		vehicles = { "sky" },
	},
}
for _, island in islands do
	local found: Dock? = nil
	for _, candidate in docks do
		if candidate.island == island.id then
			found = candidate
			break
		end
	end
	assert(found, "missing dock for " .. island.id)
	table.insert(outposts, {
		id = island.id .. "-ferry",
		name = island.name .. " Dock",
		x = found.outpostX,
		y = found.outpostY,
		z = found.outpostZ,
		vehicles = { "ferry" },
	})
end

local BIOME_ISLAND: { [string]: string } = {
	["Gateway Meadow"] = "meadow",
	["Whispering Pines"] = "pines",
	["Sunken Lake"] = "lake",
	["Redstone Canyon"] = "canyon",
	["Frost Ridge"] = "frost",
	["Ashen Reach"] = "ashen",
	["Mossback Highlands"] = "mossback",
}

-- The v54 content was authored around these centres. A single uniform scale per
-- biome keeps the old walking distances readable on an 860-stud island without a
-- second hand-authored coordinate table for every field note.
local ANCHORS: { [string]: { x: number, z: number, scale: number } } = {
	["Gateway Meadow"] = { x = 0, z = 100, scale = SCALES.meadow },
	["Whispering Pines"] = { x = -150, z = 160, scale = SCALES.pines },
	["Sunken Lake"] = { x = 144, z = 166, scale = SCALES.lake },
	["Redstone Canyon"] = { x = 0, z = 270, scale = SCALES.canyon },
	["Frost Ridge"] = { x = -135, z = 295, scale = SCALES.frost },
	["Ashen Reach"] = { x = 0, z = 500, scale = SCALES.ashen },
	["Mossback Highlands"] = { x = -330, z = 590, scale = SCALES.mossback },
}

-- Landmark clearances belong to the map plan, not to the server scatter loop. The
-- content centre protects each mounted biome scene; the meadow adds the built gate,
-- camp and cairn so a collidable tree cannot grow through a player-facing prop.
local LANDMARKS: { [string]: { { x: number, z: number } } } = {
	["Gateway Meadow"] = {
		{ x = 0, z = 44 },
		{ x = -14, z = 96 },
		{ x = 22, z = 190 },
	},
}

local BIOMES: { string } = {
	"Gateway Meadow",
	"Whispering Pines",
	"Sunken Lake",
	"Redstone Canyon",
	"Frost Ridge",
	"Ashen Reach",
	"Mossback Highlands",
	"Glasswater Deeps",
	"Skyreach",
}

local ArchipelagoLayout = {}

function ArchipelagoLayout.islands(): { Island }
	return islands
end

function ArchipelagoLayout.content_scale(biome: string): number?
	local anchor = ANCHORS[biome]
	return if anchor then anchor.scale else nil
end

function ArchipelagoLayout.landmarks(biome: string): { Point }
	local points: { Point } = {}
	local anchor = ANCHORS[biome]
	if anchor then
		table.insert(points, ArchipelagoLayout.place(biome, { x = anchor.x, y = 0, z = anchor.z }))
	end
	local extras = LANDMARKS[biome]
	if extras then
		for _, point in extras do
			table.insert(points, ArchipelagoLayout.place(biome, { x = point.x, y = 0, z = point.z }))
		end
	end
	return points
end

function ArchipelagoLayout.island(id: string): Island?
	for _, island in islands do
		if island.id == id then
			return island
		end
	end
	return nil
end

function ArchipelagoLayout.hub(): { x: number, z: number, radius: number, top: number }
	return HUB
end

function ArchipelagoLayout.sky(): Sky
	return SKY
end

function ArchipelagoLayout.docks(): { Dock }
	return docks
end

function ArchipelagoLayout.dock(id: string): Dock?
	for _, dock in docks do
		if dock.id == id or dock.island == id then
			return dock
		end
	end
	return nil
end

function ArchipelagoLayout.outposts(): { Outpost }
	return outposts
end

function ArchipelagoLayout.biomes(): { string }
	return BIOMES
end

function ArchipelagoLayout.water(): Water
	return {
		surface = SURFACE,
		minX = -WATER_BOUNDS,
		maxX = WATER_BOUNDS,
		minZ = -WATER_BOUNDS,
		maxZ = WATER_BOUNDS,
	}
end

function ArchipelagoLayout.island_radius(): number
	return ISLAND_RADIUS
end

-- Map a v54 surface coordinate onto the island that owns its biome. Cinder Descent is
-- already a separate underground map and is returned unchanged. Reef content splits
-- cleanly: surface markers stand on the reef float, deep markers stay underwater.
function ArchipelagoLayout.place(biome: string, point: Point): Point
	if biome == "Cinder Descent" then
		return { x = point.x, y = point.y, z = point.z }
	end
	if biome == "Glasswater Deeps" then
		if point.y >= 0 then
			return { x = (point.x - 245) * 1.5, y = 0.4, z = 650 + (point.z - 604) * 1.5 }
		end
		return {
			x = (point.x - 345) * 0.7,
			y = if point.y < -20 then -14 else point.y,
			z = 650 + (point.z - 610) * 0.7,
		}
	end
	if biome == "Skyreach" then
		return {
			x = SKY.x + point.x * 0.8,
			y = SKY.top + 1 + (point.y - 82),
			z = (SKY.z - 270) + (point.z - 620) * 0.8,
		}
	end
	local id = BIOME_ISLAND[biome]
	local island = if id then ArchipelagoLayout.island(id) else nil
	local anchor = ANCHORS[biome]
	if not island or not anchor then
		return { x = point.x, y = point.y, z = point.z }
	end
	local y = point.y
	-- The old lake fish swam at Y -3 in a carved basin. The v57 lake scene carries its
	-- water as an authored pond above the island shell, so lift that one species band.
	if biome == "Sunken Lake" and y < 0 then
		y += 3.5
	end
	return {
		x = island.x + (point.x - anchor.x) * anchor.scale,
		y = y,
		z = island.z + (point.z - anchor.z) * anchor.scale,
	}
end

-- Human-readable errors. Empty means the seven islands, ocean channels, docks and
-- sky island can be built without touching one another.
function ArchipelagoLayout.validate(): { string }
	local errors: { string } = {}
	local seen: { [string]: boolean } = {}
	if #islands ~= 7 then
		table.insert(errors, string.format("expected 7 islands, got %d", #islands))
	end
	for _, island in islands do
		if seen[island.id] then
			table.insert(errors, "duplicate island id " .. island.id)
		end
		seen[island.id] = true
		if island.radius <= 0 or island.scale <= 0 then
			table.insert(errors, island.id .. " has invalid dimensions")
		end
		local anchor = ANCHORS[island.name]
		if anchor and math.abs(island.scale - anchor.scale) > 0.001 then
			table.insert(errors, island.id .. " mounts its content at a different scale than its landmarks")
		end
		local hubDistance = math.sqrt(island.x * island.x + island.z * island.z)
		if hubDistance < HUB_RADIUS + island.radius + 200 then
			table.insert(errors, island.id .. " is too close to the hub")
		end
		if math.abs(island.x) + island.radius + 120 > WATER_BOUNDS
			or math.abs(island.z) + island.radius + 120 > WATER_BOUNDS
		then
			table.insert(errors, island.id .. " leaves the ocean bounds")
		end
		for _, other in islands do
			if other.id ~= island.id then
				local dx = island.x - other.x
				local dz = island.z - other.z
				local gap = math.sqrt(dx * dx + dz * dz) - island.radius - other.radius
				if gap < 120 then
					table.insert(errors, string.format("%s and %s have only %.1f studs of water", island.id, other.id, gap))
				end
			end
		end
	end
	for _, dock in docks do
		if dock.outer <= dock.inner then
			table.insert(errors, dock.id .. " has an inverted pier")
		end
		if dock.island ~= "hub" and dock.island ~= "sky" then
			local island = ArchipelagoLayout.island(dock.island)
			if island and dock.outer > island.radius + 110 then
				table.insert(errors, dock.id .. " reaches too far from its island")
			end
		end
	end
	if SKY.top < 250 then
		table.insert(errors, "Skyreach is too low to read as a sky island")
	end
	if SKY.radius < ISLAND_RADIUS then
		table.insert(errors, "Skyreach must be as large as a land island")
	end
	if SURFACE >= TOP then
		table.insert(errors, "ocean surface is not below the island tops")
	end
	if #ArchipelagoLayout.outposts() < 10 then
		table.insert(errors, "the dock network is missing outposts")
	end
	return errors
end

return ArchipelagoLayout
