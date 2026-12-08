--!strict
-- Deterministic ambient wildlife roster for the Verdant Wilds and the Cinder frontier.
-- Pure Luau: the server only builds the primitive models and asks this module where each
-- creature is, so the orbiting paths can be tested without a Roblox viewport.

export type Kind = "walker" | "swimmer" | "flyer"

export type Point = {
	x: number,
	y: number,
	z: number,
}

export type Species = {
	id: string,
	name: string,
	biome: string,
	kind: Kind,
	center: Point,
	radius: number,
	count: number,
	speed: number,
	phase: number,
	cue: string,
	cueInterval: number,
	color: { number },
	accent: { number },
	size: number,
}

local CUES: { [string]: boolean } = {
	CreatureChirp = true,
	CreatureLow = true,
	Wingbeat = true,
	WaterLap = true,
	ReefPulse = true,
}

local SPECIES: { Species } = {
	{
		id = "meadow_hopper",
		name = "Meadow Hopper",
		biome = "Gateway Meadow",
		kind = "walker",
		center = { x = 0, y = 0, z = 100 },
		radius = 28,
		count = 4,
		speed = 6.0,
		phase = 0.0,
		cue = "CreatureChirp",
		cueInterval = 7.5,
		color = { 224, 205, 166 },
		accent = { 255, 244, 214 },
		size = 1.7,
	},
	{
		id = "pine_stag",
		name = "Pine Stag",
		biome = "Whispering Pines",
		kind = "walker",
		center = { x = -150, y = 0, z = 170 },
		radius = 35,
		count = 2,
		speed = 4.5,
		phase = 1.7,
		cue = "CreatureLow",
		cueInterval = 11.0,
		color = { 113, 79, 57 },
		accent = { 198, 158, 106 },
		size = 3.1,
	},
	{
		id = "lake_glimmer",
		name = "Lake Glimmerfish",
		biome = "Sunken Lake",
		kind = "swimmer",
		center = { x = 145, y = -3, z = 166 },
		radius = 12,
		count = 5,
		speed = 3.2,
		phase = 0.4,
		cue = "WaterLap",
		cueInterval = 6.0,
		color = { 110, 232, 224 },
		accent = { 210, 255, 244 },
		size = 1.0,
	},
	{
		id = "reef_ray",
		name = "Reef Ray",
		biome = "Glasswater Deeps",
		kind = "swimmer",
		center = { x = 345, y = -14, z = 610 },
		radius = 35,
		count = 3,
		speed = 5.5,
		phase = 2.1,
		cue = "ReefPulse",
		cueInterval = 9.0,
		color = { 164, 126, 244 },
		accent = { 244, 214, 255 },
		size = 2.4,
	},
	{
		id = "sky_ray",
		name = "Sky Ray",
		biome = "Skyreach",
		kind = "flyer",
		center = { x = 0, y = 82, z = 620 },
		radius = 55,
		count = 3,
		speed = 9.0,
		phase = 0.9,
		cue = "Wingbeat",
		cueInterval = 5.5,
		color = { 246, 205, 108 },
		accent = { 255, 242, 188 },
		size = 3.8,
	},
	{
		id = "emberling",
		name = "Emberling",
		biome = "Ashen Reach",
		kind = "walker",
		center = { x = 0, y = 0, z = 470 },
		radius = 25,
		count = 2,
		speed = 3.8,
		phase = 1.2,
		cue = "CreatureLow",
		cueInterval = 8.5,
		color = { 236, 110, 65 },
		accent = { 255, 210, 122 },
		size = 1.5,
	},
}

local BY_ID: { [string]: Species } = {}
for _, species in SPECIES do
	BY_ID[species.id] = species
end

local Wildlife = {}

function Wildlife.list(): { Species }
	return SPECIES
end

function Wildlife.by_id(id: string): Species?
	return BY_ID[id]
end

function Wildlife.require(id: string): Species
	return assert(BY_ID[id], string.format("unknown wildlife species %q", id))
end

function Wildlife.cues(): { string }
	local names: { string } = {}
	for name in CUES do
		table.insert(names, name)
	end
	table.sort(names)
	return names
end

local function finite(value: number): boolean
	return value == value and value ~= math.huge and value ~= -math.huge
end

local function colour_ok(colour: { number }): boolean
	if #colour ~= 3 then
		return false
	end
	for _, channel in colour do
		if not finite(channel) or channel < 0 or channel > 255 then
			return false
		end
	end
	return true
end

-- Human-readable problems. An empty list means the roster is safe to build.
function Wildlife.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, species in SPECIES do
		if seen[species.id] then
			table.insert(problems, "duplicate species id " .. species.id)
		end
		seen[species.id] = true
		if species.id == "" or species.name == "" or species.biome == "" then
			table.insert(problems, "species has an empty identity field")
		end
		if species.kind ~= "walker" and species.kind ~= "swimmer" and species.kind ~= "flyer" then
			table.insert(problems, species.id .. " has an unknown kind")
		end
		if species.count < 1 or species.count ~= math.floor(species.count) then
			table.insert(problems, species.id .. " needs a positive whole count")
		end
		if not finite(species.radius) or species.radius <= 0 then
			table.insert(problems, species.id .. " needs a positive radius")
		end
		if not finite(species.speed) or species.speed <= 0 then
			table.insert(problems, species.id .. " needs a positive speed")
		end
		if not finite(species.phase) then
			table.insert(problems, species.id .. " needs a finite phase")
		end
		if not finite(species.cueInterval) or species.cueInterval <= 0 then
			table.insert(problems, species.id .. " needs a positive cue interval")
		end
		if not CUES[species.cue] then
			table.insert(problems, species.id .. " uses an unknown cue " .. species.cue)
		end
		if not finite(species.size) or species.size <= 0 then
			table.insert(problems, species.id .. " needs a positive size")
		end
		if not colour_ok(species.color) or not colour_ok(species.accent) then
			table.insert(problems, species.id .. " needs two RGB triples")
		end
		if not finite(species.center.x) or not finite(species.center.y) or not finite(species.center.z) then
			table.insert(problems, species.id .. " needs a finite centre")
		end
	end
	return problems
end

local function index_phase(species: Species, index: number): number
	return species.phase + (index - 1) * (math.pi * 2 / species.count)
end

-- The single source of motion. `time` is seconds, index is 1-based. Walkers bob on the
-- ground, swimmers undulate below the waterline and flyers rise and bank around a ring.
function Wildlife.orbit(species: Species, index: number, time: number): Point
	assert(index >= 1 and index <= species.count, "wildlife index out of range")
	local angle = index_phase(species, index) + time * species.speed / species.radius
	local bob = 0
	if species.kind == "walker" then
		bob = math.abs(math.sin(time * 3 + species.phase)) * 0.22
	elseif species.kind == "swimmer" then
		bob = math.sin(time * 1.8 + species.phase) * 0.4
	else
		bob = math.sin(time * 1.4 + species.phase) * 3
	end
	return {
		x = species.center.x + math.cos(angle) * species.radius,
		y = species.center.y + bob,
		z = species.center.z + math.sin(angle) * species.radius,
	}
end

return Wildlife
