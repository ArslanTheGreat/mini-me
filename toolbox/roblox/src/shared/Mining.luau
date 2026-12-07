--!strict
-- Deterministic mining math shared by the server and the headless tests.
-- Pure Luau: no Roblox globals and no `script` reference, so `tests/` can require it
-- outside Studio with the standalone `luau` binary.

local Mining = {}

export type Rarity = "Common" | "Rare" | "Epic" | "Legendary"

local RARITIES: { Rarity } = { "Common", "Rare", "Epic", "Legendary" }

local WEIGHTS: { [Rarity]: number } = {
	Common = 60,
	Rare = 27,
	Epic = 10,
	Legendary = 3,
}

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

-- Mining power grows with level and an optional gem multiplier.
function Mining.mining_power(base: number, level: number, multiplier: number?): number
	assert(base >= 0, "base must be non-negative")
	assert(level >= 1, "level must be at least 1")
	return base * level * (multiplier or 1)
end

return Mining
