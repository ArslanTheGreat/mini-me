--!strict
-- Pure Endless Descent layout: the deep mine shaft under Crown Isle's crater.
--
-- The mouth is the round cloud platform at the centre of the floating crown. Eight
-- floors are authored here; `floor_for_index` keeps producing a valid deeper floor for
-- any index, so the server can cut more floors without a data change. The headless spec
-- proves the floors stay ordered, keep their vein spots inside the walkable ring, and
-- get richer with depth.

export type Vec = { x: number, y: number, z: number }

export type Floor = {
	index: number,
	name: string,
	subtitle: string,
	y: number,
	depth: number,
	radius: number,
	tier: string,
	accent: { number },
	veinSpots: { Vec },
	landing: Vec,
}

local CrownPlan = require("./CrownPlan")
-- One source for the crater centre and floor. The mouth is not a quarry prop any more:
-- the island builder and the descent builder now point at the same CrownPlan values.
local MOUTH: Vec = CrownPlan.mouth()
local MOUTH_RADIUS = 8.5
local HOLE_RADIUS = 5.5
local FIRST_Y = -150
local SPACING = 118
local AUTHORED = 8
-- A landing sits on the 45 degree spoke, away from the six-vein ring and the drop tube.
local LANDING_ANGLE = math.rad(45)

type Band = {
	maxDepth: number,
	tier: string,
	accent: { number },
}

-- Shallow floors use the Ember table, the middle floors the Grotto table and the deep
-- floors the Core table, so the same mining authority scales the drop with the depth.
local BANDS: { Band } = {
	{ maxDepth = 420, tier = "ember", accent = { 120, 226, 208 } },
	{ maxDepth = 820, tier = "grotto", accent = { 168, 140, 255 } },
	{ maxDepth = 1400, tier = "core", accent = { 255, 150, 92 } },
}

local NAMES: { { name: string, subtitle: string } } = {
	{ name = "The First Cut", subtitle = "Timber shorings and the last daylight" },
	{ name = "Lantern Hollow", subtitle = "Rope bridges over a black drop" },
	{ name = "Glassroot Gallery", subtitle = "Glowing roots in the rock" },
	{ name = "The Cinder Stair", subtitle = "Warm stone and old fire" },
	{ name = "Amethyst Vault", subtitle = "A seam the size of a house" },
	{ name = "The Long Dark", subtitle = "No rails, no sky" },
	{ name = "Sunken Choir", subtitle = "Water sings inside the walls" },
	{ name = "The Deep Market", subtitle = "The last floor the miners finished" },
}

local FLOOR_TOP = 0.7
local SEALED_DEPTH = 24

local DescentPlan = {}

local function band_for_depth(depth: number): Band
	for _, band in BANDS do
		if depth < band.maxDepth then
			return band
		end
	end
	return BANDS[#BANDS]
end

function DescentPlan.mouth(): Vec
	return { x = MOUTH.x, y = MOUTH.y, z = MOUTH.z }
end

function DescentPlan.mouth_radius(): number
	return MOUTH_RADIUS
end

function DescentPlan.hole_radius(): number
	return HOLE_RADIUS
end

function DescentPlan.first_y(): number
	return FIRST_Y
end

function DescentPlan.spacing(): number
	return SPACING
end

function DescentPlan.authored(): number
	return AUTHORED
end

-- Radii taper with depth, but never below 18 studs: a floor always has room for the
-- landing, four lanterns and the three-seam ring.
function DescentPlan.radius(index: number): number
	return math.max(18, 30 - (index - 1) * 1.4)
end

function DescentPlan.depth_for_index(index: number): number
	return FIRST_Y - (index - 1) * SPACING
end

function DescentPlan.floor_for_index(index: number): Floor
	local safe = math.max(1, math.floor(index))
	local name: string
	local subtitle: string
	if safe <= #NAMES then
		name = NAMES[safe].name
		subtitle = NAMES[safe].subtitle
	else
		local band = band_for_depth(SPACING * (safe - 1))
		name = string.format("Deepworks %d", safe)
		subtitle = string.format("Uncut %s stone. The shaft keeps going.", band.tier)
	end
	local depth = DescentPlan.depth_for_index(safe)
	local radius = DescentPlan.radius(safe)
	local accent = band_for_depth(-depth).accent
	-- The landing sits at 45 degrees. Seam angles start at least 120 degrees from it, then
	-- rotate by a small per-floor jitter, so a seam and its host rocks can never spawn on
	-- the landing or the lift pads (the closest seam stays about 36 studs away).
	local jitter = math.rad((safe * 17) % 40)
	local spots: { Vec } = {}
	for step = 0, 2 do
		local angle = LANDING_ANGLE + math.rad(120 + step * 60) + jitter
		local reach = radius * 0.64
		table.insert(spots, {
			x = MOUTH.x + math.sin(angle) * reach,
			y = depth,
			z = MOUTH.z + math.cos(angle) * reach,
		})
	end
	return {
		index = safe,
		name = name,
		subtitle = subtitle,
		y = depth,
		depth = -depth,
		radius = radius,
		tier = band_for_depth(-depth).tier,
		accent = accent,
		veinSpots = spots,
		landing = {
			x = MOUTH.x + math.sin(LANDING_ANGLE) * radius * 0.62,
			y = depth,
			z = MOUTH.z + math.cos(LANDING_ANGLE) * radius * 0.62,
		},
	}
end

function DescentPlan.floors(): { Floor }
	local list: { Floor } = {}
	for index = 1, AUTHORED do
		table.insert(list, DescentPlan.floor_for_index(index))
	end
	return list
end

-- The shaft tube must end flush with the next floor's top, never above it: a tube that
-- stops above the floor is a rock collar around the hole and blocks the way down.
function DescentPlan.tube_bottom(index: number): number
	if index < AUTHORED then
		return DescentPlan.depth_for_index(index + 1) + FLOOR_TOP
	end
	return DescentPlan.depth_for_index(index) - SEALED_DEPTH
end

function DescentPlan.floor_top(index: number): number
	return DescentPlan.depth_for_index(index) + FLOOR_TOP
end

function DescentPlan.tier_for_y(y: number): string
	return band_for_depth(-y).tier
end

-- The floor a player is standing on, from their height. Above the first floor returns nil.
function DescentPlan.floor_for_y(y: number): number?
	if y > FIRST_Y + SPACING * 0.5 then
		return nil
	end
	local index = math.floor((FIRST_Y - y) / SPACING) + 1
	return math.max(1, index)
end

return DescentPlan
