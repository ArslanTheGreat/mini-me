--!strict
-- Pure presentation tuning for the visual showcase. No Roblox globals, no `script`
-- reference: the headless specs pin every palette, and the client modules only read it.
--
-- Two owners keep their existing authority:
--   * DayNight, DepthAtmosphere and AbyssAtmosphere still own fog, ambient and the sun.
--   * This module owns the extra grade (colour correction, bloom), the zone accents,
--     the reveal tier ladder and the camera feel numbers. It never writes a reward.

export type RGB = { number }

export type Style = {
	tint: RGB,
	saturation: number,
	contrast: number,
	brightness: number,
	bloomIntensity: number,
	bloomSize: number,
	bloomThreshold: number,
	accent: RGB,
	particle: string,
	particleRate: number,
	particleSpeed: number,
	glow: number,
}

export type Tier = {
	id: string,
	label: string,
	color: RGB,
	sequence: boolean,
	shake: number,
	callouts: { string },
}

local ZONES: { [string]: Style } = {
	neutral = {
		tint = { 255, 248, 238 },
		saturation = 0.12,
		contrast = 0.08,
		brightness = 0,
		bloomIntensity = 0.35,
		bloomSize = 24,
		bloomThreshold = 0.95,
		accent = { 140, 220, 235 },
		particle = "mote",
		particleRate = 8,
		particleSpeed = 1.2,
		glow = 0.35,
	},
	-- Verdant Reach: warm camp light over a green canyon, mint edge glow.
	quarry = {
		tint = { 255, 246, 226 },
		saturation = 0.3,
		contrast = 0.2,
		brightness = 0.015,
		bloomIntensity = 0.55,
		bloomSize = 30,
		bloomThreshold = 0.9,
		accent = { 122, 220, 190 },
		particle = "mote",
		particleRate = 12,
		particleSpeed = 1.4,
		glow = 0.4,
	},
	-- Hollow Lanterns: violet cave water with a cool, deep tint.
	hollow = {
		tint = { 206, 222, 255 },
		saturation = 0.3,
		contrast = 0.2,
		brightness = 0,
		bloomIntensity = 0.55,
		bloomSize = 30,
		bloomThreshold = 0.9,
		accent = { 158, 132, 255 },
		particle = "mote",
		particleRate = 20,
		particleSpeed = 1.1,
		glow = 0.55,
	},
	-- Lost Meridian: gold ruin light on old stone.
	meridian = {
		tint = { 255, 236, 206 },
		saturation = 0.26,
		contrast = 0.18,
		brightness = 0.005,
		bloomIntensity = 0.5,
		bloomSize = 28,
		bloomThreshold = 0.92,
		accent = { 238, 196, 112 },
		particle = "mote",
		particleRate = 14,
		particleSpeed = 1.3,
		glow = 0.5,
	},
	-- Cinder Descent: hot rim light and rising embers.
	cinder = {
		tint = { 255, 214, 196 },
		saturation = 0.4,
		contrast = 0.26,
		brightness = 0.005,
		bloomIntensity = 0.6,
		bloomSize = 34,
		bloomThreshold = 0.85,
		accent = { 255, 120, 72 },
		particle = "ember",
		particleRate = 26,
		particleSpeed = 3,
		glow = 0.6,
	},
	reef = {
		tint = { 204, 246, 255 },
		saturation = 0.32,
		contrast = 0.18,
		brightness = 0.01,
		bloomIntensity = 0.55,
		bloomSize = 28,
		bloomThreshold = 0.9,
		accent = { 86, 240, 255 },
		particle = "bubble",
		particleRate = 16,
		particleSpeed = 1.6,
		glow = 0.5,
	},
	kelp = {
		tint = { 196, 255, 220 },
		saturation = 0.3,
		contrast = 0.2,
		brightness = 0,
		bloomIntensity = 0.5,
		bloomSize = 26,
		bloomThreshold = 0.92,
		accent = { 86, 230, 170 },
		particle = "bubble",
		particleRate = 14,
		particleSpeed = 1.5,
		glow = 0.45,
	},
	twilight = {
		tint = { 196, 208, 255 },
		saturation = 0.26,
		contrast = 0.22,
		brightness = -0.005,
		bloomIntensity = 0.48,
		bloomSize = 26,
		bloomThreshold = 0.9,
		accent = { 130, 160, 255 },
		particle = "bubble",
		particleRate = 12,
		particleSpeed = 1.4,
		glow = 0.4,
	},
	ruins = {
		tint = { 210, 236, 232 },
		saturation = 0.2,
		contrast = 0.22,
		brightness = -0.005,
		bloomIntensity = 0.42,
		bloomSize = 24,
		bloomThreshold = 0.92,
		accent = { 120, 220, 200 },
		particle = "bubble",
		particleRate = 10,
		particleSpeed = 1.2,
		glow = 0.35,
	},
	trench = {
		tint = { 190, 210, 255 },
		saturation = 0.18,
		contrast = 0.24,
		brightness = -0.01,
		bloomIntensity = 0.4,
		bloomSize = 22,
		bloomThreshold = 0.94,
		accent = { 110, 190, 255 },
		particle = "bubble",
		particleRate = 8,
		particleSpeed = 1,
		glow = 0.3,
	},
	vent = {
		tint = { 255, 214, 204 },
		saturation = 0.34,
		contrast = 0.24,
		brightness = 0,
		bloomIntensity = 0.55,
		bloomSize = 30,
		bloomThreshold = 0.88,
		accent = { 255, 140, 96 },
		particle = "ember",
		particleRate = 22,
		particleSpeed = 2.4,
		glow = 0.55,
	},
}

local TIERS: { Tier } = {
	{
		id = "common",
		label = "FOUND",
		color = { 120, 210, 230 },
		sequence = false,
		shake = 0.05,
		callouts = { "VEIN OPEN" },
	},
	{
		id = "rare",
		label = "LUCKY",
		color = { 70, 232, 255 },
		sequence = false,
		shake = 0.09,
		callouts = { "LUCK RISING", "LUCKY" },
	},
	{
		id = "epic",
		label = "INSANE",
		color = { 255, 92, 214 },
		sequence = true,
		shake = 0.14,
		callouts = { "SIGNAL", "LUCK RISING", "INSANE" },
	},
	{
		id = "legendary",
		label = "GODLY",
		color = { 255, 206, 84 },
		sequence = true,
		shake = 0.2,
		callouts = { "SIGNAL", "GODLY LUCK", "GODLY" },
	},
	{
		id = "transcendent",
		label = "MIRACLE",
		color = { 160, 255, 232 },
		sequence = true,
		shake = 0.26,
		callouts = { "MIRACLE SIGNAL", "BEYOND LUCK", "MIRACLE" },
	},
}

local RARITY_RANK: { [string]: number } = {
	Common = 1,
	Rare = 2,
	Epic = 3,
	Legendary = 4,
	Transcendent = 5,
}

local TERRITORY_ZONE: { [string]: string } = {
	quarry = "quarry",
	hollow = "hollow",
	meridian = "meridian",
}

-- Deep veins roll a different weight table. The index is the existing DepthTier value.
local DEEP_TIER_NAME: { [number]: string } = {
	[1] = "ember",
	[2] = "grotto",
	[3] = "core",
}

local Showcase = {}

function Showcase.zone_ids(): { string }
	local ids: { string } = {}
	for id in ZONES do
		table.insert(ids, id)
	end
	table.sort(ids)
	return ids
end

function Showcase.zone(id: string?): Style
	if id and ZONES[id] then
		return ZONES[id]
	end
	return ZONES.neutral
end

-- A player is in the Cinder when the zone says so, underwater when Submerged is true,
-- and otherwise in the territory. One helper so every client module agrees.
function Showcase.zone_for(territory: string?, zone: string?, abyss: string?, submerged: boolean): string
	if zone == "cinder" then
		return "cinder"
	end
	if submerged then
		if abyss and ZONES[abyss] then
			return abyss
		end
		return "reef"
	end
	if territory and TERRITORY_ZONE[territory] then
		return TERRITORY_ZONE[territory]
	end
	return "neutral"
end

function Showcase.deep_tier(index: number?): string?
	if not index then
		return nil
	end
	return DEEP_TIER_NAME[math.floor(index)]
end

function Showcase.tiers(): { Tier }
	return TIERS
end

function Showcase.tier_for_rarity(rarity: string?): Tier
	local rank = if rarity then RARITY_RANK[rarity] else nil
	local index = math.clamp(rank or 1, 1, #TIERS)
	return TIERS[index]
end

function Showcase.rarity_rank(rarity: string?): number
	if not rarity then
		return 0
	end
	return RARITY_RANK[rarity] or 0
end


-- Wheel-of-fortune style bucket for the compact HUD chip. LuckBonus is a plain
-- multiplier, so the thresholds are presentation only and never feed a roll.
function Showcase.luck_tier(luck: number): Tier
	local value = math.max(1, luck)
	if value >= 1.9 then
		return Showcase.tier_for_rarity("Transcendent")
	elseif value >= 1.6 then
		return Showcase.tier_for_rarity("Legendary")
	elseif value >= 1.35 then
		return Showcase.tier_for_rarity("Epic")
	elseif value >= 1.15 then
		return Showcase.tier_for_rarity("Rare")
	end
	return Showcase.tier_for_rarity("Common")
end

-- The server does not scale the weights. Luck promotes one vein roll one step up with
-- chance clamp((luck - 1) * 1.5, 0, 0.5) (Boot.award_deposit), never past Legendary.
-- This is the real promotion chance, mirrored here so the readout cannot lie.
function Showcase.promotion(luck: number): number
	local safeLuck = if luck == luck and luck > 0 then luck else 1
	return math.clamp((safeLuck - 1) * 1.5, 0, 0.5)
end

local RARITY_ORDER: { string } = { "Common", "Rare", "Epic", "Legendary" }

-- Real chance of ending on `rarity` after one promotion step, from the table Mining.weights
-- returns. A promoted roll still ends on the gem the server pays, so the readout includes it.
function Showcase.one_in(rarity: string, weights: { [string]: number }, luck: number): number
	local total = 0
	for _, value in weights do
		total += value
	end
	if total <= 0 then
		return 0
	end
	local weight = weights[rarity]
	if not weight then
		return 0
	end
	local chance = weight / total
	local promotion = Showcase.promotion(luck)
	for index, name in RARITY_ORDER do
		if name == rarity and index > 1 then
			chance += (weights[RARITY_ORDER[index - 1]] or 0) / total * promotion
			break
		end
	end
	return math.max(1, 1 / math.clamp(chance, 0.0001, 1))
end

-- The celebration level for one find. A full-screen beat needs one-in-eight or rarer;
-- a good but common find gets the short badge; everything else keeps the HUD streak.
function Showcase.reveal_stage(rarity: string?, _odds: number): string
	-- Owner decision, pass 3: any find at or above the rare band plays the full five-rung
	-- beat, so a real mined vein celebrates on screen and not only an injected event. The
	-- short banner stays for anything below the band. The beat still prints the real one-in-X
	-- odds for the roll that happened; nothing here changes the weights or the odds.
	if Showcase.rarity_rank(rarity) >= 3 then
		return "full"
	end
	return "none"
end

function Showcase.group_int(value: number): string
	local rounded = math.max(0, math.floor(value + 0.5))
	local text = tostring(rounded)
	local out = ""
	local count = 0
	for index = #text, 1, -1 do
		out = string.sub(text, index, index) .. out
		count += 1
		if count % 3 == 0 and index > 1 then
			out = " " .. out
		end
	end
	return out
end

function Showcase.format_odds(value: number): string
	if value <= 0 then
		return "?"
	end
	if value < 10 then
		return string.format("1 IN %.1f", value)
	end
	return "1 IN " .. Showcase.group_int(value)
end

function Showcase.climb(t: number): number
	local clamped = math.clamp(t, 0, 1)
	return 1 - (1 - clamped) ^ 3
end

local function lerp(a: number, b: number, t: number): number
	return a + (b - a) * t
end

function Showcase.blend(from: Style, to: Style, t: number): Style
	local alpha = math.clamp(t, 0, 1)
	local function mix(a: RGB, b: RGB): RGB
		return {
			lerp(a[1], b[1], alpha),
			lerp(a[2], b[2], alpha),
			lerp(a[3], b[3], alpha),
		}
	end
	return {
		tint = mix(from.tint, to.tint),
		saturation = lerp(from.saturation, to.saturation, alpha),
		contrast = lerp(from.contrast, to.contrast, alpha),
		brightness = lerp(from.brightness, to.brightness, alpha),
		bloomIntensity = lerp(from.bloomIntensity, to.bloomIntensity, alpha),
		bloomSize = lerp(from.bloomSize, to.bloomSize, alpha),
		bloomThreshold = lerp(from.bloomThreshold, to.bloomThreshold, alpha),
		accent = mix(from.accent, to.accent),
		-- A particle family cannot be mixed, so the new zone takes it at once.
		particle = to.particle,
		particleRate = lerp(from.particleRate, to.particleRate, alpha),
		particleSpeed = lerp(from.particleSpeed, to.particleSpeed, alpha),
		glow = lerp(from.glow, to.glow, alpha),
	}
end

-- Speed widens the lens for a launch or a fast run and settles back when the player
-- stops. Bounded on both ends so a physics glitch cannot change the lens forever.
function Showcase.fov_for_speed(speed: number, base: number): number
	local safeBase = math.clamp(base, 40, 100)
	local fast = math.max(0, speed - 8)
	return math.clamp(safeBase + fast * 0.22, safeBase, safeBase + 14)
end

function Showcase.shake_offset(elapsed: number, duration: number, amplitude: number, frequency: number): { x: number, y: number, z: number }
	local span = math.max(0.01, duration)
	local falloff = math.clamp(1 - elapsed / span, 0, 1)
	local phase = math.max(0, elapsed) * math.max(1, frequency)
	local amp = math.max(0, amplitude) * falloff
	return {
		x = math.sin(phase * 1.7) * amp,
		y = math.cos(phase * 2.1) * amp * 0.7,
		z = math.sin(phase * 2.9) * amp * 0.35,
	}
end

function Showcase.validate(): { string }
	local problems: { string } = {}
	local function check_color(name: string, color: RGB)
		if #color ~= 3 then
			table.insert(problems, name .. " needs three channels")
			return
		end
		for _, value in color do
			if value ~= value or value < 0 or value > 255 then
				table.insert(problems, name .. " has a channel outside 0-255")
			end
		end
	end
	for id, zone in ZONES do
		check_color(id .. ".tint", zone.tint)
		check_color(id .. ".accent", zone.accent)
		if zone.saturation < 0 or zone.saturation > 1 then
			table.insert(problems, id .. " saturation is outside 0-1")
		end
		if zone.contrast < 0 or zone.contrast > 0.6 then
			table.insert(problems, id .. " contrast is outside 0-0.6")
		end
		if zone.bloomIntensity < 0 or zone.bloomIntensity > 1.5 then
			table.insert(problems, id .. " bloom is outside 0-1.5")
		end
		if zone.particleRate < 0 or zone.particleRate > 60 then
			table.insert(problems, id .. " particle rate is outside 0-60")
		end
	end
	local lastRank = 0
	for _, tier in TIERS do
		check_color(tier.id .. ".color", tier.color)
		local rank = RARITY_RANK[tier.id == "common" and "Common" or tier.id == "rare" and "Rare" or tier.id == "epic" and "Epic" or tier.id == "legendary" and "Legendary" or "Transcendent"]
		if rank <= lastRank then
			table.insert(problems, tier.id .. " breaks the rarity order")
		end
		lastRank = rank
		if tier.sequence and #tier.callouts < 2 then
			table.insert(problems, tier.id .. " needs at least two callouts")
		end
	end
	return problems
end

return Showcase
