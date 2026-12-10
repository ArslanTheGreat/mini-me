--!strict
-- Deterministic ambient wildlife roster for the Verdant Wilds and the Cinder frontier.
-- Pure Luau: the server only builds the primitive models and asks this module where each
-- creature is, so the orbiting paths can be tested without a Roblox viewport.

export type Kind = "walker" | "swimmer" | "flyer"

-- How a creature carries itself. The server reads this through `behaviour_of`, which has
-- a fallback, so a species without the field still moves exactly as it did before.
export type Behaviour = "hopper" | "grazer" | "glider"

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
	-- Optional so a roster entry written before this field keeps its old motion.
	behaviour: Behaviour?,
}

local BEHAVIOURS: { [string]: boolean } = {
	hopper = true,
	grazer = true,
	glider = true,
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
		behaviour = "hopper",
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
		behaviour = "grazer",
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
		behaviour = "glider",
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
		behaviour = "glider",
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
		behaviour = "glider",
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
		behaviour = "hopper",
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
		if species.behaviour ~= nil and not BEHAVIOURS[species.behaviour] then
			table.insert(problems, species.id .. " has an unknown behaviour " .. tostring(species.behaviour))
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

-- The read used by the server and the scan billboard. An unknown or missing field falls
-- back to a motion family, so an older roster entry never loses its creature.
function Wildlife.behaviour_of(species: Species): string
	local declared = species.behaviour
	if declared ~= nil and BEHAVIOURS[declared] then
		return declared
	end
	if species.kind == "flyer" then
		return "glider"
	elseif species.kind == "swimmer" then
		return "glider"
	end
	return "grazer"
end

function Wildlife.behaviours(): { string }
	local names: { string } = {}
	for name in BEHAVIOURS do
		table.insert(names, name)
	end
	table.sort(names)
	return names
end

-- How close a player can come before a creature reacts. Small creatures startle sooner;
-- the value is bounded so a scan prompt and a startle never fight over the same studs.
function Wildlife.startle_radius(species: Species): number
	local base = if species.kind == "flyer" then 16 elseif species.kind == "swimmer" then 11 else 14
	return math.clamp(base + species.size * 1.5, 10, 26)
end

-- A 0..1 multiplier on how fast the creature travels. Grazers stand and crop in long
-- pauses, hoppers take short breaks, gliders almost never stop. The window is
-- deterministic from `time`, index and the species phase, so a replay is identical.
function Wildlife.pause_factor(species: Species, index: number, time: number): number
	local behaviour = Wildlife.behaviour_of(species)
	local cycle = if behaviour == "grazer" then 5.4 elseif behaviour == "hopper" then 3.2 else 2.6
	local duty = if behaviour == "grazer" then 0.46 elseif behaviour == "hopper" then 0.26 else 0.16
	local idle = cycle * duty
	local shifted = (time + species.phase + index * 1.37) % cycle
	if shifted >= idle then
		return 1
	end
	-- Ease in and out of the pause: full speed at both edges, still in the middle.
	local u = shifted / idle
	return math.clamp(1 - math.sin(u * math.pi), 0, 1)
end

-- Ground clearance of the idle bob, in studs. Hoppers bounce, grazers sway, gliders drift.
-- Never negative and never taller than the creature, so a rig cannot leave its body behind.
function Wildlife.hop(species: Species, index: number, time: number): number
	local behaviour = Wildlife.behaviour_of(species)
	local amplitude = if behaviour == "hopper"
		then species.size * 0.55
		elseif behaviour == "grazer" then species.size * 0.06
		else species.size * 0.12
	local rate = if behaviour == "hopper" then 4.2 elseif behaviour == "grazer" then 1.6 else 1.9
	local wave = 0.5 - 0.5 * math.cos(time * rate + species.phase + index * 0.61)
	return math.clamp(amplitude * wave, 0, species.size * 0.75)
end

-- Bank into the turn, in degrees. Positive banks one way, negative the other; the value
-- is bounded so a fast orbit never rolls the model onto its side.
function Wildlife.lean(species: Species, index: number, time: number): number
	local amplitude = if species.kind == "flyer" then 14 elseif species.kind == "swimmer" then 9 else 5
	local rate = species.speed / math.max(1, species.radius)
	return math.clamp(math.sin((time + index * 0.7) * rate) * amplitude, -14, 14)
end

-- The startled jump that follows a player walking too close. `elapsed` is seconds since
-- the reaction; it returns to 0 within 1.1 s so the creature settles instead of hanging.
function Wildlife.startle_hop(species: Species, elapsed: number): number
	if elapsed < 0 or elapsed > 1.1 then
		return 0
	end
	local u = elapsed / 1.1
	return math.clamp(species.size * 0.8 * math.sin(u * math.pi) * (1 - u), 0, species.size * 0.8)
end

-- The scurry away from a threat, as an offset on X/Z in studs. `awayX` and `awayZ` are a
-- unit direction (or anything close to it); a zero vector becomes no offset. It decays to
-- zero by 0.9 s and never moves further than 2.2 creature lengths.
function Wildlife.scurry(species: Species, elapsed: number, awayX: number, awayZ: number): Point
	local length = math.sqrt(awayX * awayX + awayZ * awayZ)
	if elapsed < 0 or elapsed > 0.9 or length < 0.001 then
		return { x = 0, y = 0, z = 0 }
	end
	local u = elapsed / 0.9
	local reach = species.size * 2.2 * (1 - u) * (1 - u)
	return {
		x = (awayX / length) * reach,
		y = 0,
		z = (awayZ / length) * reach,
	}
end

-- A stable pitch offset in 0.9..1.1, so two hoppers never sound like one duplicated
-- clip and the same creature always sounds like itself.
function Wildlife.pitch_drift(species: Species, index: number): number
	local seed = math.floor(index) * 7
	for position = 1, #species.id do
		seed += string.byte(species.id, position) * position
	end
	return 0.9 + (math.abs(seed) % 21) / 100
end

-- The one line the near-player billboard shows. Short enough to read while moving.
function Wildlife.scan_label(species: Species): string
	return string.upper(species.name) .. "  ·  " .. string.upper(Wildlife.behaviour_of(species))
end

return Wildlife
