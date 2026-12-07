--!strict
-- Deterministic mining math shared by the server and the headless tests.
-- Pure Luau: no Roblox globals and no `script` reference, so `tests/` can require it
-- outside Studio with the standalone `luau` binary.

local Mining = {}

export type Rarity = "Common" | "Rare" | "Epic" | "Legendary"

export type Gem = {
	id: string,
	name: string,
	rarity: Rarity,
	value: number,
	power: number,
	color: { number },
	blurb: string,
}

local RARITIES: { Rarity } = { "Common", "Rare", "Epic", "Legendary" }

local WEIGHTS: { [Rarity]: number } = {
	Common = 60,
	Rare = 27,
	Epic = 10,
	Legendary = 3,
}

-- The roster is original: four living gems, one per rarity, each a miner with a
-- distinct colour and power. Portraits, lore and models are not in this slice.
local GEMS: { [Rarity]: Gem } = {
	Common = {
		id = "mica",
		name = "Mica",
		rarity = "Common",
		value = 5,
		power = 1.25,
		color = { 122, 220, 190 },
		blurb = "A steady shard who never misses a seam.",
	},
	Rare = {
		id = "sable",
		name = "Sable",
		rarity = "Rare",
		value = 20,
		power = 1.6,
		color = { 170, 128, 255 },
		blurb = "Reads the dark rock like a map.",
	},
	Epic = {
		id = "cinder",
		name = "Cinder",
		rarity = "Epic",
		value = 80,
		power = 2.1,
		color = { 255, 138, 92 },
		blurb = "Her pick runs hot enough to split a vein.",
	},
	Legendary = {
		id = "halcyon",
		name = "Halcyon",
		rarity = "Legendary",
		value = 300,
		power = 3.0,
		color = { 255, 214, 110 },
		blurb = "A calm, golden light that the deep rock follows.",
	},
}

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

function Mining.gem(rarity: Rarity): Gem
	return GEMS[rarity]
end

function Mining.by_id(id: string): Gem?
	for _, rarity in RARITIES do
		local gem = GEMS[rarity]
		if gem.id == id then
			return gem
		end
	end
	return nil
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

-- One mined hit pays the gem's value scaled by the player's power.
function Mining.reward(gem: Gem, power: number): number
	assert(power > 0, "power must be positive")
	return math.max(1, math.floor(gem.value * power + 0.5))
end

-- Higher rarity is not always higher power, so compare the actual field.
function Mining.stronger(candidate: Gem, current: Gem?): boolean
	if current == nil then
		return true
	end
	return candidate.power > current.power
end

return Mining
