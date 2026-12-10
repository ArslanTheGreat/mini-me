--!strict
-- Deterministic mining math shared by the server and the headless tests.
-- Pure Luau: no Roblox globals and no `script` reference, so `tests/` can require it
-- outside Studio with the standalone `luau` binary.
--
-- The roster is a World Atlas: each launch territory has its own four living gems, one
-- per rarity. Rarity still decides the drop weight and the power multiplier; the
-- territory decides who lives there, the colour and the payout. `Mining.gem(rarity)`
-- stays the quarry roster so older call sites and saves keep their meaning.

local Mining = {}

export type Rarity = "Common" | "Rare" | "Epic" | "Legendary"

export type Gem = {
	id: string,
	name: string,
	rarity: Rarity,
	-- Which territory this gem belongs to.
	territory: string,
	-- Portrait silhouette family; the client owns the drawing.
	style: string,
	value: number,
	power: number,
	color: { number },
	blurb: string,
}

local RARITIES: { Rarity } = { "Common", "Rare", "Epic", "Legendary" }
local DEFAULT_TERRITORY = "quarry"

local WEIGHTS: { [Rarity]: number } = {
	Common = 60,
	Rare = 27,
	Epic = 10,
	Legendary = 3,
}

-- The Cinder Descent is a high-rarity expedition: the same four Meridian gems appear,
-- but the deeper shell rolls a materially better table. These are still deterministic
-- weights, so a deep vein can be reproduced in a test instead of relying on luck.
local DEEP_WEIGHTS: { [string]: { [Rarity]: number } } = {
	ember = { Common = 34, Rare = 40, Epic = 21, Legendary = 5 },
	grotto = { Common = 16, Rare = 34, Epic = 35, Legendary = 15 },
	core = { Common = 0, Rare = 18, Epic = 50, Legendary = 32 },
	-- The volcano band sits one step above the abyss core: no commons at all, and a bigger
	-- share of Legendary than any other table.
	volcano = { Common = 0, Rare = 10, Epic = 48, Legendary = 42 },
}

-- The volcano draws its gems from the meridian roster, so the collection stays twelve gems
-- and an existing save gains no new ids. Only the ore material and the weight band differ.
local ROSTER_ALIAS: { [string]: string } = {
	volcano = "meridian",
}

-- The roster is original: living gems, one per rarity per territory. Portraits, lore and
-- models are not in this slice.
local ROSTERS: { [string]: { [Rarity]: Gem } } = {
	quarry = {
		Common = {
			id = "mica",
			name = "Mica",
			rarity = "Common",
			territory = "quarry",
			style = "mica",
			value = 5,
			power = 1.25,
			color = { 122, 220, 190 },
			blurb = "A steady shard who never misses a seam.",
		},
		Rare = {
			id = "sable",
			name = "Sable",
			rarity = "Rare",
			territory = "quarry",
			style = "sable",
			value = 20,
			power = 1.6,
			color = { 170, 128, 255 },
			blurb = "Reads the dark rock like a map.",
		},
		Epic = {
			id = "cinder",
			name = "Cinder",
			rarity = "Epic",
			territory = "quarry",
			style = "cinder",
			value = 80,
			power = 2.1,
			color = { 255, 138, 92 },
			blurb = "Her pick runs hot enough to split a vein.",
		},
		Legendary = {
			id = "halcyon",
			name = "Halcyon",
			rarity = "Legendary",
			territory = "quarry",
			style = "halcyon",
			value = 300,
			power = 3.0,
			color = { 255, 214, 110 },
			blurb = "A calm, golden light that the deep rock follows.",
		},
	},
	hollow = {
		Common = {
			id = "lumen",
			name = "Lumen",
			rarity = "Common",
			territory = "hollow",
			style = "lantern",
			value = 9,
			power = 1.25,
			color = { 150, 236, 214 },
			blurb = "Keeps a calcite lamp burning where the sun never reaches.",
		},
		Rare = {
			id = "vesper",
			name = "Vesper",
			rarity = "Rare",
			territory = "hollow",
			style = "veil",
			value = 34,
			power = 1.6,
			color = { 166, 132, 255 },
			blurb = "Her veil catches fluorite colour in the dark.",
		},
		Epic = {
			id = "amara",
			name = "Amara",
			rarity = "Epic",
			territory = "hollow",
			style = "bloom",
			value = 130,
			power = 2.1,
			color = { 210, 128, 255 },
			blurb = "Grows amethyst blooms along the quiet seams.",
		},
		Legendary = {
			id = "selene",
			name = "Selene",
			rarity = "Legendary",
			territory = "hollow",
			style = "wreath",
			value = 480,
			power = 3.0,
			color = { 226, 235, 245 },
			blurb = "A silver wreath in a still pool, with the whole cavern reflected.",
		},
	},
	meridian = {
		Common = {
			id = "petra",
			name = "Petra",
			rarity = "Common",
			territory = "meridian",
			style = "helm",
			value = 16,
			power = 1.25,
			color = { 198, 92, 104 },
			blurb = "Reads garnet seams in the fallen masonry.",
		},
		Rare = {
			id = "juno",
			name = "Juno",
			rarity = "Rare",
			territory = "meridian",
			style = "topknot",
			value = 60,
			power = 1.6,
			color = { 96, 220, 170 },
			blurb = "Carries a jade chisel older than the ruined gate.",
		},
		Epic = {
			id = "auric",
			name = "Auric",
			rarity = "Epic",
			territory = "meridian",
			style = "sun",
			value = 230,
			power = 2.1,
			color = { 255, 205, 96 },
			blurb = "Turns the shaft's old gold into a working light.",
		},
		Legendary = {
			id = "aster",
			name = "Aster",
			rarity = "Legendary",
			territory = "meridian",
			style = "prism",
			value = 820,
			power = 3.0,
			color = { 186, 206, 255 },
			blurb = "The sealed door answers when her relic prism is near.",
		},
	},
}

local TERRITORY_ORDER = { "quarry", "hollow", "meridian" }

local function roster(territory: string?): { [Rarity]: Gem }
	local key = territory or DEFAULT_TERRITORY
	key = ROSTER_ALIAS[key] or key
	local found = ROSTERS[key]
	assert(found, "unknown territory " .. tostring(territory))
	return found
end

function Mining.rarities(): { Rarity }
	return RARITIES
end

function Mining.total_weight(): number
	local total = 0
	for _, rarity in RARITIES do
		total += WEIGHTS[rarity]
	end
	return total
end

-- `roll` is in [0, 1): a higher roll reaches rarer results.
function Mining.roll_rarity(roll: number): Rarity
	assert(roll >= 0 and roll < 1, "roll must be in [0, 1)")
	local threshold = roll * Mining.total_weight()
	local cumulative = 0
	for _, rarity in RARITIES do
		cumulative += WEIGHTS[rarity]
		if threshold < cumulative then
			return rarity
		end
	end
	return RARITIES[#RARITIES]
end

-- Deep shells use a tier-specific table; an unknown tier falls back to the surface
-- table so old saves and unmapped veins keep their established behaviour.
function Mining.roll_deep_rarity(roll: number, tier: string?): Rarity
	assert(roll >= 0 and roll < 1, "roll must be in [0, 1)")
	local weights = if tier then DEEP_WEIGHTS[tier] else nil
	if not weights then
		return Mining.roll_rarity(roll)
	end
	local total = 0
	for _, rarity in RARITIES do
		total += weights[rarity]
	end
	local threshold = roll * total
	local cumulative = 0
	for _, rarity in RARITIES do
		cumulative += weights[rarity]
		if threshold < cumulative then
			return rarity
		end
	end
	return RARITIES[#RARITIES]
end

function Mining.gem(rarity: Rarity, territory: string?): Gem
	return roster(territory)[rarity]
end

-- Read-only copy of one weight table. The showcase needs the real odds for its
-- one-in-X readout; keeping the table private stops a client from changing a roll.
function Mining.weights(tier: string?): { [Rarity]: number }
	local source = if tier and DEEP_WEIGHTS[tier] then DEEP_WEIGHTS[tier] else WEIGHTS
	local copy: { [Rarity]: number } = {}
	for _, rarity in RARITIES do
		copy[rarity] = source[rarity]
	end
	return copy
end

-- Luck can promote one vein roll to the next tier, never past Legendary. The caller
-- decides the probability; this pure helper only owns the ladder.
function Mining.next_rarity(rarity: Rarity): Rarity?
	for index, candidate in RARITIES do
		if candidate == rarity then
			return RARITIES[index + 1]
		end
	end
	return nil
end

-- The four gems of one territory, in rarity order. The HUD shows exactly these four.
function Mining.gems(territory: string?): { Gem }
	local gems = roster(territory)
	local list: { Gem } = {}
	for _, rarity in RARITIES do
		table.insert(list, gems[rarity])
	end
	return list
end

function Mining.territories(): { string }
	return TERRITORY_ORDER
end

function Mining.by_id(id: string): Gem?
	for _, territory in TERRITORY_ORDER do
		for _, rarity in RARITIES do
			local gem = ROSTERS[territory][rarity]
			if gem.id == id then
				return gem
			end
		end
	end
	return nil
end

-- Which territory a discovered id belongs to; used by the save cleaner and the HUD.
function Mining.territory_of(id: string): string?
	local gem = Mining.by_id(id)
	return if gem then gem.territory else nil
end

function Mining.collection_size(): number
	return #TERRITORY_ORDER * #RARITIES
end

-- Mining power grows with level and an optional gem multiplier.
function Mining.mining_power(base: number, level: number, multiplier: number?): number
	assert(base >= 0, "base must be non-negative")
	assert(level >= 1, "level must be at least 1")
	return base * level * (multiplier or 1)
end

-- The pickaxe ladder: 40, 160, 360, ... gems. Every level raises power by the
-- same amount, so a discovery stays worth chasing.
function Mining.pickaxe_cost(level: number): number
	assert(level >= 1, "level must be at least 1")
	return 40 * level * level
end

-- One mined hit's worth of gem value, scaled by the player's power.
function Mining.reward(gem: Gem, power: number): number
	assert(power > 0, "power must be positive")
	return math.max(1, math.floor(gem.value * power + 0.5))
end

-- The whole vein pays once, on the break, for every swing it took to crack it.
-- Paying per hit made the final shatter feel like a formality; paying on break makes
-- the last hit the moment the gem actually appears.
function Mining.vein_reward(gem: Gem, power: number, hits: number): number
	assert(power > 0, "power must be positive")
	assert(hits >= 1, "a vein needs at least one hit")
	return Mining.reward(gem, power) * math.floor(hits)
end

-- Rhythm is the mining loop's second skill: a player who keeps a steady swing going
-- builds resonance, while waiting between hits lets it fall back to one. Pure numbers so
-- the server can own the reward and the client only celebrates the attribute.
Mining.chainWindow = 1.6

function Mining.chain_step(previous: number, secondsSinceLastHit: number): number
	local prior = math.max(0, math.floor(previous))
	if prior < 1 or secondsSinceLastHit < 0 or secondsSinceLastHit > Mining.chainWindow then
		return 1
	end
	return math.min(prior + 1, 9)
end

-- A small, bounded bonus: a full chain is 12%, never a second economy. It rewards the
-- act of swinging rather than sitting on a vein at zero risk.
function Mining.chain_bonus(chain: number): number
	local steady = math.clamp(math.floor(chain), 1, 9)
	return 1 + (steady - 1) * 0.015
end

export type SwingPose = {
	pitch: number,
	yaw: number,
	roll: number,
	lift: number,
}

-- A short, readable three-phase swing: anticipation, strike, recovery. Phase 0 and 1
-- are the resting pose, so the client can snap back to the equipped grip without a
-- visible jump. Variants 2 and 3 mirror the horizontal cut for a left/right combo.
function Mining.swing_pose(phase: number, variant: number): SwingPose
	local t = math.max(0, math.min(1, phase))
	local v = math.floor(variant)
	assert(v >= 1 and v <= 3, "swing variant must be 1..3")
	local raise = if t <= 0.32 then math.sin(math.pi * t / 0.32) else 0
	local strike = if t >= 0.22 then math.sin(math.pi * (t - 0.22) / 0.78) else 0
	local side = if v == 2 then -1 elseif v == 3 then 1 else 0
	return {
		pitch = math.rad(25) * raise - math.rad(85) * strike,
		yaw = math.rad(14) * side * strike,
		roll = math.rad(28) * side * strike,
		lift = 0.14 * strike,
	}
end

-- Higher rarity is not always higher power, so compare the actual field.
function Mining.stronger(candidate: Gem, current: Gem?): boolean
	if current == nil then
		return true
	end
	return candidate.power > current.power
end

return Mining
