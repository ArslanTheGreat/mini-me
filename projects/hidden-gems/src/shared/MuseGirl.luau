--!strict
-- Pure part plan for the Gem Muse summon.
--
-- This module owns the girl's geometry: no Roblox globals, no Instance.new, so the
-- headless spec can pin every part, offset, colour and rank accent. MuseSummon turns
-- the plan into anchored parts on the server. Z is negative toward the face, matching
-- Roblox's LookVector, so the model faces the player when it is aimed at them.

local Mining = require("./Mining")

local MuseGirl = {}

export type Part = {
	name: string,
	shape: string, -- Block | Ball | Cylinder
	size: { number },
	offset: { number },
	rot: { number },
	color: { number },
	material: string,
	transparency: number,
	orbit: boolean,
}

export type Plan = {
	id: string,
	name: string,
	height: number,
	parts: { Part },
}

local SKIN = { 232, 196, 168 }
local FACE = { 246, 220, 196 }
local EYES = { 16, 22, 36 }
local TRIM = { 255, 240, 200 }
local BOOTS = { 27, 34, 48 }
local DARK = { 20, 26, 40 }
local GOLD = { 255, 214, 132 }

local STYLE_NAME: { [string]: string } = {
	mica = "headlamp",
	sable = "hood",
	cinder = "ember_spikes",
	halcyon = "sun_halo",
	lumen = "circlet",
	vesper = "veil",
	amara = "amethyst_blooms",
	selene = "silver_wreath",
	petra = "ruin_helm",
	juno = "jade_topknot",
	auric = "sun_disc",
	aster = "relic_prism",
}

local function mix(a: { number }, b: { number }, t: number): { number }
	return {
		math.floor(a[1] + (b[1] - a[1]) * t + 0.5),
		math.floor(a[2] + (b[2] - a[2]) * t + 0.5),
		math.floor(a[3] + (b[3] - a[3]) * t + 0.5),
	}
end

local function add(
	parts: { Part },
	name: string,
	shape: string,
	size: { number },
	offset: { number },
	color: { number },
	material: string,
	rot: { number }?,
	transparency: number?,
	orbit: boolean?
): ()
	table.insert(parts, {
		name = name,
		shape = shape,
		size = size,
		offset = offset,
		rot = rot or { 0, 0, 0 },
		color = color,
		material = material,
		transparency = transparency or 0,
		orbit = orbit or false,
	})
end

-- The body is 4.53 studs from boot sole to hair top. The sole sits 0.35 above the
-- model origin, so the follow pivot only adds the bob.
local function base(parts: { Part }, gem: { number }): ()
	local dress = mix(gem, DARK, 0.22)
	local skirt = mix(gem, DARK, 0.38)
	local hair = mix(gem, { 255, 255, 255 }, 0.26)
	local hair_deep = mix(gem, DARK, 0.10)

	add(parts, "Root", "Block", { 0.2, 0.2, 0.2 }, { 0, 0.1, 0 }, DARK, "SmoothPlastic", nil, 1)
	add(parts, "Torso", "Block", { 1.25, 1.45, 0.62 }, { 0, 2.73, 0 }, dress, "Fabric")
	add(parts, "Waist", "Block", { 1.05, 0.28, 0.55 }, { 0, 1.97, 0 }, TRIM, "SmoothPlastic")
	add(parts, "SkirtFront", "Block", { 0.95, 1.25, 0.18 }, { 0, 1.50, -0.38 }, skirt, "Fabric", { -8, 0, 0 })
	add(parts, "SkirtBack", "Block", { 0.95, 1.25, 0.18 }, { 0, 1.50, 0.38 }, skirt, "Fabric", { 8, 0, 0 })
	add(parts, "SkirtL", "Block", { 0.18, 1.25, 0.80 }, { -0.50, 1.50, 0 }, skirt, "Fabric", { 0, 0, -8 })
	add(parts, "SkirtR", "Block", { 0.18, 1.25, 0.80 }, { 0.50, 1.50, 0 }, skirt, "Fabric", { 0, 0, 8 })
	add(parts, "Neck", "Cylinder", { 0.32, 0.36, 0.32 }, { 0, 3.50, 0 }, SKIN, "SmoothPlastic")
	add(parts, "Head", "Ball", { 1.05, 1.05, 1.05 }, { 0, 4.10, 0 }, SKIN, "SmoothPlastic")
	add(parts, "Face", "Block", { 0.58, 0.40, 0.12 }, { 0, 4.08, -0.60 }, FACE, "SmoothPlastic")
	add(parts, "EyeL", "Block", { 0.09, 0.12, 0.04 }, { -0.16, 4.13, -0.67 }, EYES, "Glass")
	add(parts, "EyeR", "Block", { 0.09, 0.12, 0.04 }, { 0.16, 4.13, -0.67 }, EYES, "Glass")
	add(parts, "Mouth", "Block", { 0.16, 0.04, 0.03 }, { 0, 3.98, -0.66 }, EYES, "SmoothPlastic")
	add(parts, "HairCap", "Ball", { 1.25, 0.75, 1.05 }, { 0, 4.50, 0.15 }, hair, "SmoothPlastic")
	add(parts, "HairBack", "Block", { 1.00, 1.55, 0.40 }, { 0, 3.95, 0.55 }, hair_deep, "SmoothPlastic")
	add(parts, "HairL", "Block", { 0.28, 1.10, 0.30 }, { -0.62, 3.83, -0.22 }, hair, "SmoothPlastic", { 0, 0, -4 })
	add(parts, "HairR", "Block", { 0.28, 1.10, 0.30 }, { 0.62, 3.83, -0.22 }, hair, "SmoothPlastic", { 0, 0, 4 })
	add(parts, "ArmL", "Cylinder", { 0.26, 1.20, 0.26 }, { -0.82, 2.70, 0 }, dress, "Fabric", { 0, 0, -10 })
	add(parts, "ArmR", "Cylinder", { 0.26, 1.20, 0.26 }, { 0.82, 2.70, 0 }, dress, "Fabric", { 0, 0, 10 })
	add(parts, "HandL", "Ball", { 0.26, 0.26, 0.26 }, { -0.92, 2.07, -0.05 }, SKIN, "SmoothPlastic")
	add(parts, "HandR", "Ball", { 0.26, 0.26, 0.26 }, { 0.92, 2.07, -0.05 }, SKIN, "SmoothPlastic")
	add(parts, "LegL", "Cylinder", { 0.28, 1.25, 0.28 }, { -0.28, 1.20, 0 }, BOOTS, "Fabric")
	add(parts, "LegR", "Cylinder", { 0.28, 1.25, 0.28 }, { 0.28, 1.20, 0 }, BOOTS, "Fabric")
	add(parts, "BootL", "Block", { 0.40, 0.30, 0.58 }, { -0.28, 0.50, -0.08 }, BOOTS, "Metal")
	add(parts, "BootR", "Block", { 0.40, 0.30, 0.58 }, { 0.28, 0.50, -0.08 }, BOOTS, "Metal")
	add(parts, "ChestGem", "Ball", { 0.36, 0.36, 0.36 }, { 0, 2.87, -0.34 }, gem, "Neon", nil, 0.05)
	add(parts, "ShoulderGemL", "Ball", { 0.24, 0.24, 0.24 }, { -0.70, 2.82, 0 }, gem, "Neon", nil, 0.1)
	add(parts, "ShoulderGemR", "Ball", { 0.24, 0.24, 0.24 }, { 0.70, 2.82, 0 }, gem, "Neon", nil, 0.1)
	-- Orbit shards are posed by a child orbit model; they never change the body pivot.
	add(parts, "Shard1", "Block", { 0.16, 0.55, 0.16 }, { -0.75, 2.10, -0.40 }, gem, "Neon", { 0, 0, 18 }, 0.05, true)
	add(parts, "Shard2", "Block", { 0.16, 0.55, 0.16 }, { 0.75, 2.65, -0.35 }, gem, "Neon", { 0, 0, -18 }, 0.05, true)
	add(parts, "Shard3", "Block", { 0.16, 0.55, 0.16 }, { -0.80, 3.20, 0.20 }, hair, "Neon", { -14, 0, 12 }, 0.05, true)
	add(parts, "Shard4", "Block", { 0.16, 0.55, 0.16 }, { 0.80, 3.65, 0.15 }, hair, "Neon", { 14, 0, -12 }, 0.05, true)
	add(parts, "Shard5", "Block", { 0.16, 0.55, 0.16 }, { 0.10, 1.70, 0.70 }, gem, "Neon", { -18, 0, 0 }, 0.05, true)
end

local function style(parts: { Part }, id: string, gem: { number }, pale: { number }): ()
	if id == "mica" then
		add(parts, "HeadlampBand", "Block", { 1.30, 0.16, 1.30 }, { 0, 4.53, -0.05 }, pale, "Neon", nil, 0.1)
		add(parts, "LampCore", "Ball", { 0.22, 0.22, 0.22 }, { 0, 4.53, -0.66 }, { 255, 246, 200 }, "Neon", nil, 0)
	elseif id == "sable" then
		add(parts, "Hood", "Block", { 1.42, 1.30, 1.50 }, { 0, 4.48, 0.12 }, mix(gem, DARK, 0.55), "Fabric", nil, 0.15)
		add(parts, "HoodRim", "Block", { 1.20, 0.16, 1.28 }, { 0, 4.98, -0.02 }, pale, "Neon", nil, 0.2)
	elseif id == "cinder" then
		for index = 1, 3 do
			add(parts, "Ember" .. index, "Block", { 0.18, 0.62, 0.18 }, { -0.42 + (index - 1) * 0.42, 5.10, 0.05 }, gem, "Neon", { 0, 0, (index - 2) * 14 }, 0.05)
		end
	elseif id == "halcyon" then
		add(parts, "SunHalo", "Block", { 1.60, 0.14, 1.60 }, { 0, 5.10, 0.10 }, GOLD, "Neon", nil, 0.15)
	elseif id == "lumen" then
		add(parts, "Circlet", "Block", { 1.05, 0.14, 1.05 }, { 0, 4.98, -0.02 }, pale, "Neon", nil, 0.1)
		add(parts, "CircletCore", "Ball", { 0.20, 0.20, 0.20 }, { 0, 4.98, -0.62 }, pale, "Neon", nil, 0)
	elseif id == "vesper" then
		add(parts, "Veil", "Block", { 1.10, 2.20, 0.18 }, { 0, 3.95, 0.42 }, mix(gem, DARK, 0.45), "Fabric", nil, 0.25)
	elseif id == "amara" then
		for index = 1, 3 do
			add(parts, "Bloom" .. index, "Ball", { 0.30, 0.30, 0.30 }, { -0.42 + (index - 1) * 0.42, 5.05, 0.05 }, gem, "Neon", nil, 0.05)
		end
	elseif id == "selene" then
		add(parts, "Wreath", "Block", { 1.30, 0.12, 1.30 }, { 0, 4.98, 0.02 }, { 226, 236, 240 }, "Metal", nil, 0.1)
		add(parts, "WreathGem", "Ball", { 0.18, 0.18, 0.18 }, { 0, 4.98, -0.60 }, gem, "Neon", nil, 0)
	elseif id == "petra" then
		add(parts, "Helm", "Block", { 1.30, 0.55, 1.24 }, { 0, 4.90, 0.05 }, gem, "Metal", nil, 0.05)
		add(parts, "HelmGem", "Ball", { 0.18, 0.18, 0.18 }, { 0, 4.90, -0.62 }, pale, "Neon", nil, 0)
	elseif id == "juno" then
		add(parts, "Topknot", "Ball", { 0.55, 0.55, 0.55 }, { 0, 5.15, 0.20 }, gem, "SmoothPlastic")
	elseif id == "auric" then
		add(parts, "SunDisc", "Block", { 1.10, 0.12, 1.10 }, { 0, 5.10, 0.20 }, GOLD, "Neon", nil, 0.15)
		add(parts, "SunRayL", "Block", { 0.12, 0.60, 0.12 }, { -0.58, 5.10, 0.20 }, GOLD, "Neon", { 0, 0, -30 }, 0.1)
		add(parts, "SunRayR", "Block", { 0.12, 0.60, 0.12 }, { 0.58, 5.10, 0.20 }, GOLD, "Neon", { 0, 0, 30 }, 0.1)
	elseif id == "aster" then
		add(parts, "Prism", "Block", { 0.42, 0.60, 0.42 }, { 0, 5.15, -0.05 }, pale, "Neon", { 0, 45, 0 }, 0.05)
	end
end

local function rank_parts(parts: { Part }, rank: number, gem: { number }, pale: { number }): ()
	if rank < 3 then
		return
	end
	for index = 1, 6 do
		local angle = (index - 1) * math.pi / 3
		add(
			parts,
			"Halo" .. index,
			"Ball",
			{ 0.16, 0.16, 0.16 },
			{ math.cos(angle) * 0.80, 5.35, math.sin(angle) * 0.80 },
			if index % 2 == 0 then pale else gem,
			"Neon",
			nil,
			0.05,
			true
		)
	end
	if rank < 5 then
		return
	end
	for index = 1, 4 do
		add(
			parts,
			"Crown" .. index,
			"Ball",
			{ 0.14, 0.14, 0.14 },
			{ -0.36 + (index - 1) * 0.24, 5.55, -0.30 },
			GOLD,
			"Neon",
			nil,
			0.02,
			true
		)
	end
end

function MuseGirl.style(id: string): string
	return STYLE_NAME[id] or "none"
end

function MuseGirl.height(): number
	return 4.53
end

function MuseGirl.plan(id: string, rank: number): Plan?
	local muse = Mining.by_id(id)
	if not muse then
		return nil
	end
	local gem = muse.color
	local pale = mix(gem, { 255, 255, 255 }, 0.65)
	local parts: { Part } = {}
	base(parts, gem)
	style(parts, id, gem, pale)
	rank_parts(parts, math.max(1, math.floor(rank)), gem, pale)
	return { id = id, name = muse.name, height = 4.53, parts = parts }
end

return MuseGirl
