-- ReplicatedStorage/Shared/Mining  [ModuleScript]  enabled=True
--!strict
-- Deterministic mining math. Pure Luau: no Roblox globals, so it can be tested alone.
-- Hit-based, as the vision says. A node breaks after N swings by one player.

local Config = require(script.Parent.Config)

local Mining = {}

local function pick(weights: { number }, roll: number): number
	assert(roll >= 0 and roll < 1, 'roll must be in [0, 1)')
	local total = 0
	for _, w in ipairs(weights) do total += w end
	local threshold = roll * total
	local running = 0
	for index, w in ipairs(weights) do
		running += w
		if threshold < running then return index end
	end
	return #weights
end

function Mining.rollTier(roll: number): number
	return pick(Config.tierWeights, roll)
end

function Mining.rollGrade(roll: number): number
	return pick(Config.gradeWeights, roll)
end

-- PASS 301: WHAT A CORE PAYS IN FRAGMENTS, BY GRADE. Grade I pays 1 and grade II pays 2; a grade never pays
-- less than the grade below it, so III, IV and V hold at 2 until the board sets them. One row per grade name.
Mining.FRAGMENTS = { I = 1, II = 2, III = 2, IV = 2, V = 2 }

function Mining.fragments(gradeName: string): number
	return Mining.FRAGMENTS[gradeName] or 1
end

function Mining.gradeName(grade: number): string
	return Config.gradeNames[math.clamp(math.floor(grade), 1, #Config.gradeNames)]
end

function Mining.coreRoll(roll: number): boolean
	return roll < Config.coreChance
end

function Mining.oddsOneIn(tier: number): number
	local total = 0
	for _, w in ipairs(Config.tierWeights) do total += w end
	local w = Config.tierWeights[math.clamp(tier, 1, #Config.tierWeights)]
	if w <= 0 then return math.huge end
	return total / w
end

function Mining.nodeKind(kind: string)
	local def = Config.nodes[kind]
	assert(def, 'unknown node kind ' .. tostring(kind))
	return def
end

function Mining.makeCore(kind: string, rTier: number, rGrade: number)
	local tier = Mining.rollTier(rTier)
	local grade = Mining.rollGrade(rGrade)
	return {
		tier = tier,
		grade = grade,
		gradeName = Mining.gradeName(grade),
		label = 'Tier ' .. tier .. ' core (' .. Mining.gradeName(grade) .. ')',
		fromKind = kind,
	}
end

return Mining
