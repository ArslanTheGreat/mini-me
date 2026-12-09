--!strict
-- Pure data and maths for the v58 Abyssal Forge. No Roblox globals: the server builder,
-- the client HUD and the headless specs all read this same table.
--
-- The old Glasswater ocean was a 16-stud water slab over a flat -20 floor. This module
-- replaces that with one continuous water column and six authored depth bands. The
-- volcano island is an open-ocean landmark; the marine codex is separate from the
-- twelve-card Atlas collection.

export type Vec = { x: number, y: number, z: number }

export type Zone = {
	id: string,
	name: string,
	subtitle: string,
	minY: number,
	maxY: number,
	accent: { number },
	fog: { number },
	gem: string,
	gemColor: { number },
	rarity: string,
	oxygenScale: number,
	landmark: Vec,
	veins: { Vec },
}

export type Gear = {
	level: number,
	name: string,
	oxygen: number,
	rating: number,
	cost: number,
	color: { number },
}

export type Npc = {
	id: string,
	name: string,
	role: string,
	region: string,
	at: Vec,
	wander: number,
	lines: { string },
}

export type Structure = {
	id: string,
	name: string,
	kind: string,
	at: Vec,
	anchor: Vec,
}

local function v(x: number, y: number, z: number): Vec
	return { x = x, y = y, z = z }
end

local ZONES: { Zone } = {
	{
		id = "reef",
		name = "Sunlit Reef",
		subtitle = "Warm limestone, pearl geodes and the first drop-off",
		minY = -60,
		maxY = -2,
		accent = { 116, 238, 218 },
		fog = { 72, 178, 186 },
		gem = "Sunlit Reef Pearl",
		gemColor = { 255, 229, 190 },
		rarity = "Common",
		oxygenScale = 1.0,
		landmark = v(0, -30, 620),
		veins = { v(150, -34, 560), v(-165, -44, 610) },
	},
	{
		id = "kelp",
		name = "Giant Kelp Forest",
		subtitle = "Ribbon forests and dappled god-rays",
		minY = -180,
		maxY = -60,
		accent = { 126, 214, 134 },
		fog = { 26, 92, 82 },
		gem = "Kelp Amber",
		gemColor = { 243, 186, 94 },
		rarity = "Rare",
		oxygenScale = 1.1,
		landmark = v(-760, -110, 0),
		veins = { v(-700, -112, 0), v(720, -112, 40) },
	},
	{
		id = "twilight",
		name = "Twilight Cliff",
		subtitle = "Indigo walls and the cold rim of the trench",
		minY = -380,
		maxY = -180,
		accent = { 122, 138, 255 },
		fog = { 22, 34, 82 },
		gem = "Twilight Aquamarine",
		gemColor = { 108, 207, 255 },
		rarity = "Epic",
		oxygenScale = 1.25,
		landmark = v(0, -280, 0),
		veins = { v(0, -282, 20), v(-420, -318, -300) },
	},
	{
		id = "ruins",
		name = "Sunken Ruins",
		subtitle = "Broken arches, plinths and a drowned archive",
		minY = -620,
		maxY = -380,
		accent = { 214, 154, 112 },
		fog = { 30, 52, 68 },
		gem = "Ruin Garnet",
		gemColor = { 225, 92, 104 },
		rarity = "Epic",
		oxygenScale = 1.4,
		landmark = v(600, -480, 900),
		veins = { v(600, -478, 900), v(-600, -524, 900) },
	},
	{
		id = "trench",
		name = "Trench Wall",
		subtitle = "Black water, narrow shelves and a long way up",
		minY = -920,
		maxY = -620,
		accent = { 92, 128, 255 },
		fog = { 10, 18, 44 },
		gem = "Trench Sapphire",
		gemColor = { 58, 120, 255 },
		rarity = "Legendary",
		oxygenScale = 1.6,
		landmark = v(0, -760, -900),
		veins = { v(0, -762, -900), v(140, -762, -1040) },
	},
	{
		id = "vent",
		name = "Hydrothermal Vent",
		subtitle = "Black smokers, sulphur crust and the abyssal cathedral",
		minY = -1080,
		maxY = -920,
		accent = { 255, 132, 84 },
		fog = { 34, 18, 26 },
		gem = "Abyssal Opal",
		gemColor = { 255, 154, 218 },
		rarity = "Legendary",
		oxygenScale = 1.8,
		landmark = v(0, -980, 0),
		veins = { v(0, -982, 0), v(-140, -982, 120) },
	},
}

local GEAR: { Gear } = {
	{ level = 0, name = "Drift Suit Mk I", oxygen = 75, rating = 120, cost = 0, color = { 140, 224, 230 } },
	{ level = 1, name = "Tidal Rebreather Mk II", oxygen = 130, rating = 300, cost = 450, color = { 92, 204, 255 } },
	{ level = 2, name = "Abyssal Suit Mk III", oxygen = 185, rating = 650, cost = 1800, color = { 122, 150, 255 } },
	{ level = 3, name = "Ventwalker Mk IV", oxygen = 240, rating = 1100, cost = 4500, color = { 255, 170, 100 } },
}

local VOLCANO = {
	x = 1650,
	z = -1500,
	radius = 300,
	summit = 230,
	calderaY = 180,
	shoreY = 0,
}

local STRUCTURES: { Structure } = {
	{ id = "diveboard", name = "Harbor Dive Board", kind = "DiveBoard", at = v(8, 1, 268), anchor = v(8, 0, 268) },
	{ id = "reeddome", name = "Reef Air-Dome", kind = "AirDome", at = v(0, -320, 700), anchor = v(0, -348, 700) },
	{ id = "research", name = "Tidewreck Research Station", kind = "Research", at = v(-360, -520, 920), anchor = v(-360, -545, 920) },
	{ id = "subdock", name = "Glasswing Sub Dock", kind = "SubDock", at = v(-80, -1, 700), anchor = v(-80, -2, 700) },
	{ id = "elevator", name = "Ruin Elevator", kind = "Elevator", at = v(600, -420, 900), anchor = v(600, -445, 900) },
	{ id = "ventcathedral", name = "Vent Cathedral", kind = "Cathedral", at = v(0, -980, 0), anchor = v(0, -1080, 0) },
	{ id = "forgedock", name = "Forge Dock", kind = "ForgeDock", at = v(1650, 2, -1180), anchor = v(1650, 2, -1180) },
	-- The forge sits on a basalt shelf south of the shield, not inside the solid cone.
	-- A causeway links it to the lava-tube shore and the spiral stair starts beside it.
	{ id = "volcanicforge", name = "Volcanic Forge", kind = "Forge", at = v(1650, 5, -1060), anchor = v(1650, 2, -1060) },
}

local NPCS: { Npc } = {
	{
		id = "marlow",
		name = "Marlow the Sounder",
		role = "Dive master",
		region = "harbor",
		at = v(16, 1, 272),
		wander = 8,
		lines = {
			"Down there, sound travels farther than light. Follow the pings home.",
			"Your tank is a promise. Keep one breath for the way back.",
			"The reef is bright. The trench is honest. Both will test you.",
			"I marked the domes. Green light means air. Learn the colour.",
		},
	},
	{
		id = "ione",
		name = "Ione the Kelpwarden",
		role = "Kelp scout",
		region = "kelp",
		at = v(-720, -114, 20),
		wander = 28,
		lines = {
			"The kelp remembers every storm. It will remember you too.",
			"Amber grows where the current slows. Look for the still patches.",
			"Something large passed the forest last night. It did not feed.",
			"Keep your fins quiet. The forest listens with more than ears.",
		},
	},
	{
		id = "tethys",
		name = "Tethys the Domekeeper",
		role = "Dome keeper",
		region = "dome",
		at = v(0, -336, 700),
		wander = 6,
		lines = {
			"The dome is old air, but it is honest air. Breathe.",
			"Pressure is a ladder. Climb only as deep as your suit allows.",
			"Every pearl has a small animal inside its story. Be gentle.",
			"Another diver went below the rating. The sea kept the rest.",
		},
	},
	{
		id = "orra",
		name = "Orra the Archivist",
		role = "Marine archivist",
		region = "research",
		at = v(-340, -539, 900),
		wander = 5,
		lines = {
			"The archive sank with the city. The gems kept the index.",
			"Garnet is the colour of a promise made under pressure.",
			"I have catalogued nine wrecks. The tenth keeps moving.",
			"Give me a shell and I will give you a chapter.",
		},
	},
	{
		id = "vale",
		name = "Vale the Bell Diver",
		role = "Ruin guide",
		region = "ruins",
		at = v(610, -485, 890),
		wander = 10,
		lines = {
			"These arches held a market. Now they hold the tide.",
			"Mind the stonework. It was old before the first pickaxe.",
			"The bell still rings on the current. Only I listen.",
			"Take a shard, leave the arch. The sea is not a quarry.",
		},
	},
	{
		id = "nix",
		name = "Nix the Trench Scout",
		role = "Trench scout",
		region = "trench",
		at = v(20, -765, -880),
		wander = 16,
		lines = {
			"The wall is a long fall with a short lesson.",
			"Keep your light low. Things down here are drawn to bright things.",
			"Twelve hundred metres is a number. Fear is not.",
			"On the far side there is a door with no wall.",
		},
	},
	{
		id = "ignis",
		name = "Ignis the Forgekeeper",
		role = "Forge master",
		region = "forge",
		at = v(1650, 2, -1060),
		wander = 6,
		lines = {
			"The fire does not care how many gems you carry. It cares what you do with them.",
			"Ignis ruby is patient. It waits a century to look this obvious.",
			"Bring me heat, bring me pressure, bring me a seam worth the walk.",
			"The mountain is awake. That is not always a warning.",
		},
	},
	{
		id = "cato",
		name = "Cato the Ash Guide",
		role = "Ash guide",
		region = "volcano",
		at = v(1650, 2, -1120),
		wander = 12,
		lines = {
			"Black sand, black water, bright mountain. Walk with your feet on the basalt.",
			"The forge is south. The fire is north. The smoke is honest in between.",
			"Every lava tube is a road the mountain made for itself.",
			"Come back after the ash falls. The island looks different.",
		},
	},
}

local GEAR_BY_LEVEL: { [number]: Gear } = {}
for _, gear in GEAR do
	GEAR_BY_LEVEL[gear.level] = gear
end

local ZONE_BY_ID: { [string]: Zone } = {}
for _, zone in ZONES do
	ZONE_BY_ID[zone.id] = zone
end

local Abyss = {}

function Abyss.zones(): { Zone }
	return ZONES
end

function Abyss.zone_by_id(id: string): Zone?
	return ZONE_BY_ID[id]
end

function Abyss.gear(): { Gear }
	return GEAR
end

function Abyss.gear_for(level: number): Gear
	return GEAR_BY_LEVEL[math.clamp(math.floor(level), 0, #GEAR - 1)]
end

function Abyss.next_gear(level: number): Gear?
	local current = math.clamp(math.floor(level), 0, #GEAR - 1)
	if current >= #GEAR - 1 then
		return nil
	end
	return GEAR[current + 2]
end

function Abyss.volcano(): any
	return VOLCANO
end

function Abyss.structures(): { Structure }
	return STRUCTURES
end

function Abyss.npcs(): { Npc }
	return NPCS
end

function Abyss.marine_veins(): { Vec }
	local list: { Vec } = {}
	for _, zone in ZONES do
		for _, spot in zone.veins do
			table.insert(list, spot)
		end
	end
	return list
end

function Abyss.ignis_veins(): { Vec }
	return {
		-- Ignis seams sit on each shield terrace instead of floating inside the cone.
		-- Y is just above the matching disc top: 35, 67, 104, 145 and 178.
		v(1650, 37, -1240),
		v(1650, 37, -1760),
		v(1803, 69, -1628),
		v(1518, 106, -1548),
		v(1728, 147, -1455),
		v(1610, 180, -1500),
	}
end

function Abyss.zone_at(y: number): Zone?
	for _, zone in ZONES do
		if y <= zone.maxY and y > zone.minY then
			return zone
		end
	end
	return nil
end

function Abyss.depth_at(y: number): number
	return math.max(0, -y)
end

function Abyss.pressure_at(y: number): number
	-- One stud is one metre for the gauge. Pressure is displayed as depth pressure,
	-- not as a pretend subsea psi; the rating comparison stays in the same unit.
	return Abyss.depth_at(y)
end

function Abyss.oxygen_for(level: number): number
	return Abyss.gear_for(level).oxygen
end

function Abyss.rating_for(level: number): number
	return Abyss.gear_for(level).rating
end

function Abyss.oxygen_drain(level: number, y: number): number
	local zone = Abyss.zone_at(y)
	return if zone then zone.oxygenScale else 1
end

function Abyss.pressure_band(y: number): number
	local depth = Abyss.depth_at(y)
	if depth >= 920 then
		return 6
	elseif depth >= 620 then
		return 5
	elseif depth >= 380 then
		return 4
	elseif depth >= 180 then
		return 3
	elseif depth >= 60 then
		return 2
	elseif depth >= 2 then
		return 1
	end
	return 0
end

function Abyss.can_survive(level: number, y: number): boolean
	return Abyss.pressure_at(y) <= Abyss.rating_for(level)
end

function Abyss.zone_name(y: number): string
	local zone = Abyss.zone_at(y)
	return if zone then zone.name else "Surface"
end

function Abyss.marine_gem_names(): { [string]: boolean }
	local names: { [string]: boolean } = {}
	for _, zone in ZONES do
		names[zone.gem] = true
		names[zone.name .. " Shard"] = true
		names["Abyssal Crown " .. zone.id] = true
	end
	return names
end

function Abyss.is_marine_gem(name: string): boolean
	return Abyss.marine_gem_names()[name] == true
end

function Abyss.is_ignis_gem(name: string): boolean
	return name == "Ignis Ruby" or name == "Magma Heart Diamond" or name == "Obsidian Shard"
end

function Abyss.gem_for(zoneId: string, roll: number): { name: string, color: { number }, rarity: string }
	local zone = assert(ZONE_BY_ID[zoneId], "unknown abyss zone " .. zoneId)
	local value = math.clamp(roll, 0, 0.999)
	local rarity = zone.rarity
	if value < 0.58 then
		return { name = zone.gem, color = zone.gemColor, rarity = "Common" }
	elseif value < 0.86 then
		return { name = zone.name .. " Shard", color = zone.accent, rarity = "Rare" }
	end
	return { name = "Abyssal Crown " .. zone.id, color = zone.accent, rarity = "Legendary" }
end

function Abyss.npc_at(id: string): Npc?
	for _, npc in NPCS do
		if npc.id == id then
			return npc
		end
	end
	return nil
end

function Abyss.validate(): { string }
	local problems: { string } = {}
	if #ZONES ~= 6 then
		table.insert(problems, "the abyss needs six zones")
	end
	local lastMax = 0
	for _, zone in ZONES do
		if zone.maxY >= lastMax then
			table.insert(problems, zone.id .. " is not ordered below the previous zone")
		end
		lastMax = zone.maxY
		if #zone.veins ~= 2 then
			table.insert(problems, zone.id .. " needs two marine seams")
		end
		if zone.minY >= zone.maxY then
			table.insert(problems, zone.id .. " has an inverted depth band")
		end
	end
	if #Abyss.marine_veins() ~= 12 then
		table.insert(problems, "the abyss needs twelve marine seams")
	end
	if #Abyss.ignis_veins() ~= 6 then
		table.insert(problems, "the volcano needs six Ignis seams")
	end
	if #GEAR ~= 4 then
		table.insert(problems, "dive gear needs four tiers")
	end
	for index, gear in GEAR do
		if gear.level ~= index - 1 then
			table.insert(problems, "dive gear levels must be 0..3")
		end
		if index > 1 and gear.cost <= GEAR[index - 1].cost then
			table.insert(problems, "dive gear costs must rise")
		end
	end
	if #NPCS < 8 then
		table.insert(problems, "the abyss needs eight regional NPCs")
	end
	-- The volcano must not overlap an island. The ring layout is not required here;
	-- use the published worst-case island at (1440, 0) and the 430-stud radius.
	local islandGap = math.sqrt((VOLCANO.x - 1440) ^ 2 + (VOLCANO.z - 0) ^ 2)
	if islandGap < 430 + VOLCANO.radius then
		table.insert(problems, "the volcano overlaps the east island")
	end
	if VOLCANO.summit <= VOLCANO.calderaY or VOLCANO.calderaY <= VOLCANO.shoreY then
		table.insert(problems, "volcano heights are not stacked")
	end
	return problems
end

return Abyss
