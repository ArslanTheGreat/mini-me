--!strict
-- v55 mythical creatures. Three rare silhouettes move through the world on deterministic
-- paths. The server builds the bodies; this module owns where they are, so a sighting can
-- be reproduced in a headless test instead of depending on a viewport or a random seed.

export type Vec = {
	x: number,
	y: number,
	z: number,
}

export type Kind = "stag" | "serpent" | "skywhale"

export type Mythical = {
	id: string,
	name: string,
	biome: string,
	kind: Kind,
	center: Vec,
	radius: number,
	speed: number,
	phase: number,
	size: number,
	color: { number },
	accent: { number },
	sightRadius: number,
	discoveryId: string,
}

local MYTHICALS: { Mythical } = {
	{
		id = "aurora",
		name = "Aurora, the Frost Stag",
		biome = "Frost Ridge",
		kind = "stag",
		center = { x = -132, y = 0.45, z = 330 },
		radius = 30,
		speed = 3.4,
		phase = 0.4,
		size = 3.2,
		color = { 88, 164, 224 },
		accent = { 174, 244, 255 },
		sightRadius = 44,
		discoveryId = "myth_aurora",
	},
	{
		id = "tidecrown",
		name = "The Tidecrown",
		biome = "Glasswater Deeps",
		kind = "serpent",
		center = { x = 345, y = -16, z = 610 },
		radius = 34,
		speed = 4.6,
		phase = 2.2,
		size = 3.6,
		color = { 38, 138, 174 },
		accent = { 116, 255, 238 },
		sightRadius = 44,
		discoveryId = "myth_tidecrown",
	},
	{
		id = "aetherwing",
		name = "The Aetherwing",
		biome = "Skyreach",
		kind = "skywhale",
		center = { x = 0, y = 101, z = 620 },
		radius = 62,
		speed = 7.2,
		phase = 1.1,
		size = 5.4,
		color = { 224, 186, 118 },
		accent = { 255, 244, 198 },
		sightRadius = 58,
		discoveryId = "myth_aetherwing",
	},
}

local BY_ID: { [string]: Mythical } = {}
for _, mythical in MYTHICALS do
	BY_ID[mythical.id] = mythical
end

local Mythicals = {}

function Mythicals.list(): { Mythical }
	return MYTHICALS
end

function Mythicals.by_id(id: string): Mythical?
	return BY_ID[id]
end

function Mythicals.require(id: string): Mythical
	return assert(BY_ID[id], string.format("unknown mythical %q", id))
end

local function finite(value: number): boolean
	return value == value and value ~= math.huge and value ~= -math.huge
end

-- The single source of motion. Stags walk the ridge, the serpent undulates below the
-- reef surface, and the skywhale banks high above the islands.
function Mythicals.orbit(mythical: Mythical, time: number): Vec
	local angle = mythical.phase + time * mythical.speed / mythical.radius
	local bob = 0
	if mythical.kind == "stag" then
		bob = math.abs(math.sin(time * 2.4 + mythical.phase)) * 0.24
	elseif mythical.kind == "serpent" then
		bob = math.sin(time * 1.35 + mythical.phase) * 1.8
	else
		bob = math.sin(time * 0.9 + mythical.phase) * 2.4
	end
	return {
		x = mythical.center.x + math.cos(angle) * mythical.radius,
		y = mythical.center.y + bob,
		z = mythical.center.z + math.sin(angle) * mythical.radius,
	}
end

-- A second sample gives the server a tangent without repeating the orbit maths. Keeping
-- it here makes the client and server agree on which way the creature faces.
function Mythicals.heading(mythical: Mythical, time: number): Vec
	local now = Mythicals.orbit(mythical, time)
	local later = Mythicals.orbit(mythical, time + 0.08)
	return { x = later.x - now.x, y = later.y - now.y, z = later.z - now.z }
end

function Mythicals.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, mythical in MYTHICALS do
		if seen[mythical.id] then
			table.insert(problems, "duplicate mythical id " .. mythical.id)
		end
		seen[mythical.id] = true
		if mythical.id == "" or mythical.name == "" or mythical.biome == "" then
			table.insert(problems, "a mythical has an empty identity field")
		end
		if mythical.kind ~= "stag" and mythical.kind ~= "serpent" and mythical.kind ~= "skywhale" then
			table.insert(problems, mythical.id .. " has an unknown kind")
		end
		if not finite(mythical.radius) or mythical.radius < 10 then
			table.insert(problems, mythical.id .. " needs a radius of at least ten studs")
		end
		if not finite(mythical.speed) or mythical.speed <= 0 then
			table.insert(problems, mythical.id .. " needs a positive speed")
		end
		if not finite(mythical.phase) then
			table.insert(problems, mythical.id .. " needs a finite phase")
		end
		if not finite(mythical.sightRadius) or mythical.sightRadius < 20 then
			table.insert(problems, mythical.id .. " needs a sight radius of at least twenty studs")
		end
		if not finite(mythical.center.x) or not finite(mythical.center.y) or not finite(mythical.center.z) then
			table.insert(problems, mythical.id .. " needs a finite centre")
		end
		for _, colour in { mythical.color, mythical.accent } do
			if #colour ~= 3 then
				table.insert(problems, mythical.id .. " needs two RGB triples")
			else
				for _, channel in colour do
					if not finite(channel) or channel < 0 or channel > 255 then
						table.insert(problems, mythical.id .. " has a colour channel outside 0-255")
					end
				end
			end
		end
		if mythical.discoveryId == "" then
			table.insert(problems, mythical.id .. " needs a field-guide discovery")
		end
	end
	return problems
end

return Mythicals
