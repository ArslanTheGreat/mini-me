--!strict
-- Pure Cinder Descent layout. The server turns these numbers into parts; the headless
-- specs prove the three tiers stay ordered, have room for their veins, and expose the
-- depth bands the client uses for atmosphere and sound.
--
-- Tier 1 is the surface-adjacent Ember Shelf, tier 2 is the bioluminescent Glasswater
-- Grotto, and tier 3 is the Molten Abyssal Core. The descent is a separate landmark
-- expedition: it does not add a thirteenth Atlas territory or disturb the twelve-gem
-- collection.

export type Vec = { x: number, y: number, z: number }

export type Tier = {
	id: string,
	name: string,
	subtitle: string,
	y: number,
	radius: number,
	accent: { number },
	veinSpots: { Vec },
	anchors: { Vec },
	landmark: Vec,
}

local BASE = { x = 1200, y = 0, z = 0 }

local function v(x: number, y: number, z: number): Vec
	return { x = BASE.x + x, y = y, z = BASE.z + z }
end

local TIERS: { Tier } = {
	{
		id = "ember",
		name = "Ember Shelf",
		subtitle = "Surface quarry / crystal bluffs",
		y = -40,
		radius = 72,
		accent = { 255, 174, 92 },
		veinSpots = {
			v(-44, -40, 18),
			v(38, -40, -30),
			v(12, -40, 48),
			v(-28, -40, -48),
			v(54, -40, 34),
			v(-62, -40, 42),
		},
		anchors = {
			v(-66, -30, -22),
			v(66, -30, 22),
		},
		landmark = v(0, -40, -2),
	},
	{
		id = "grotto",
		name = "Glasswater Grotto",
		subtitle = "Bioluminescent cavern / squeeze corridors",
		y = -300,
		radius = 64,
		accent = { 100, 238, 218 },
		veinSpots = {
			v(-40, -300, 12),
			v(38, -300, 16),
			v(20, -300, -42),
			v(-34, -300, -36),
			v(52, -300, -10),
			v(-58, -300, 48),
		},
		anchors = {
			v(0, -288, -54),
			v(-52, -286, 0),
		},
		landmark = v(0, -300, 0),
	},
	{
		id = "core",
		name = "Molten Abyssal Core",
		subtitle = "Magma crust / high-rarity geode",
		y = -800,
		radius = 72,
		accent = { 255, 102, 72 },
		veinSpots = {
			v(-46, -800, 24),
			v(42, -800, 30),
			v(56, -800, -22),
			v(-38, -800, -42),
			v(8, -800, 58),
			v(-58, -800, -8),
		},
		anchors = {
			v(-64, -782, 14),
			v(64, -782, -12),
		},
		landmark = v(0, -800, -4),
	},
}

local BY_ID: { [string]: Tier } = {}
for _, tier in TIERS do
	BY_ID[tier.id] = tier
end

local Deepworks = {}

function Deepworks.base(): Vec
	return BASE
end

function Deepworks.tiers(): { Tier }
	return TIERS
end

function Deepworks.by_id(id: string): Tier?
	return BY_ID[id]
end

function Deepworks.require(id: string): Tier
	return assert(BY_ID[id], string.format("unknown deep tier %q", id))
end

-- Depth bands are deliberately absolute: the client can key lighting and sound from
-- the character's Y without trusting a dark-zone state field.
function Deepworks.depth_level(y: number): number
	if y <= -750 then
		return 3
	elseif y <= -250 then
		return 2
	elseif y <= -20 then
		return 1
	end
	return 0
end

function Deepworks.tier_for_depth(y: number): Tier?
	local level = Deepworks.depth_level(y)
	if level == 0 then
		return nil
	end
	return TIERS[level]
end

export type Atmosphere = {
	ambient: { number },
	outdoorAmbient: { number },
	fogColor: { number },
	fogEnd: number,
	density: number,
	brightness: number,
}

-- The client applies this locally, so players in different tiers do not fight over a
-- shared Lighting property. Tier 0 is intentionally the quarry daylight baseline.
function Deepworks.atmosphere(depthLevel: number): Atmosphere
	if depthLevel >= 3 then
		return {
			ambient = { 82, 24, 18 },
			outdoorAmbient = { 122, 38, 24 },
			fogColor = { 48, 10, 8 },
			fogEnd = 190,
			density = 0.62,
			brightness = 0.7,
		}
	elseif depthLevel == 2 then
		return {
			ambient = { 18, 64, 68 },
			outdoorAmbient = { 30, 92, 98 },
			fogColor = { 10, 44, 52 },
			fogEnd = 250,
			density = 0.5,
			brightness = 0.82,
		}
	elseif depthLevel == 1 then
		return {
			ambient = { 74, 48, 36 },
			outdoorAmbient = { 128, 78, 54 },
			fogColor = { 92, 58, 42 },
			fogEnd = 320,
			density = 0.4,
			brightness = 1.05,
		}
	end
	return {
		ambient = { 100, 112, 130 },
		outdoorAmbient = { 138, 152, 170 },
		fogColor = { 158, 186, 212 },
		fogEnd = 680,
		density = 0.16,
		brightness = 2.6,
	}
end

-- Zone-specific soundscape levels. The client layers three client-shipped cues at
-- these volumes; keeping the mix here means the audio check is pure and the same
-- numbers are used by the client and its contract test.
export type Soundscape = {
	wind: number,
	drip: number,
	rumble: number,
}

function Deepworks.soundscape(depthLevel: number): Soundscape
	local level = math.clamp(math.floor(depthLevel), 0, 3)
	return {
		wind = math.max(0.02, 0.14 - level * 0.03),
		drip = 0.02 + level * 0.035,
		rumble = 0.02 + level * 0.04,
	}
end

function Deepworks.next_tier(id: string): Tier?
	local tier = BY_ID[id]
	if not tier then
		return nil
	end
	local index = tier.id == "ember" and 2 or (tier.id == "grotto" and 3 or nil)
	return if index then TIERS[index] else nil
end

function Deepworks.previous_tier(id: string): Tier?
	if id == "grotto" then
		return TIERS[1]
	elseif id == "core" then
		return TIERS[2]
	end
	return nil
end

function Deepworks.return_to_surface(): Vec
	return v(0, 0, 20)
end

function Deepworks.validate(): { string }
	local problems: { string } = {}
	if #TIERS ~= 3 then
		table.insert(problems, "the descent must have exactly three tiers")
	end
	local lastY = math.huge
	for _, tier in TIERS do
		if tier.y >= lastY then
			table.insert(problems, tier.id .. " is not below the previous tier")
		end
		lastY = tier.y
		if tier.radius < 30 then
			table.insert(problems, tier.id .. " is too small to traverse")
		end
		if #tier.veinSpots ~= 6 then
			table.insert(problems, tier.id .. " must expose six mining spots")
		end
		if #tier.anchors < 2 then
			table.insert(problems, tier.id .. " needs at least two grapple anchors")
		end
	end
	for index, tier in TIERS do
		if Deepworks.depth_level(tier.y) ~= index then
			table.insert(problems, tier.id .. " depth band does not match its order")
		end
	end
	return problems
end

return Deepworks
