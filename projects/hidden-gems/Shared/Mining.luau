-- ReplicatedStorage/Shared/Mining  [ModuleScript]  enabled=True
--!strict
-- Deterministic mining math. Pure Luau: no Roblox globals, so it can be tested alone.
-- Hit-based, as the vision says. A node breaks after N swings by one player.

local Config = require(script.Parent.Config)

local Mining = {}

local function pick(weights: { number }, roll: number): number
	assert(roll >= 0 and roll < 1, 'roll must be in [0, 1)')
	local total = 0
	-- Pass 51 round 08: malformed weight entries must not error the weighted pick.
	for _, w in ipairs(weights) do
		if type(w) == "number" and w == w and math.abs(w) ~= math.huge then
			total += w
		end
	end
	local threshold = roll * total
	local running = 0
	for index, w in ipairs(weights) do
		if type(w) == "number" and w == w and math.abs(w) ~= math.huge then
			running += w
			if threshold < running then return index end
		end
	end
	return #weights
end

-- Pass 24 round 17: a non-finite or out-of-range roll must fall back to 0 instead of failing the pick assert.
local function safeRoll(roll: number): number
	-- Pass 30 round 06: a non-number, non-string roll must not be passed to tonumber.
	if type(roll) ~= "number" and type(roll) ~= "string" then
		roll = 0
	end
	local r = tonumber(roll)
	if not r or r ~= r or math.abs(r) == math.huge or r < 0 or r >= 1 then
		return 0
	end
	return r
end

function Mining.rollTier(roll: number): number
	-- Pass 48 round 03: a non-table or empty tierWeights must not error the weighted pick.
	if type(Config.tierWeights) ~= "table" or #Config.tierWeights < 1 then
		return 1
	end
	return pick(Config.tierWeights, safeRoll(roll))
end

function Mining.rollGrade(roll: number): number
	-- Pass 48 round 04: a non-table or empty gradeWeights must not error the weighted pick.
	if type(Config.gradeWeights) ~= "table" or #Config.gradeWeights < 1 then
		return 1
	end
	return pick(Config.gradeWeights, safeRoll(roll))
end

-- PASS 301: WHAT A CORE PAYS IN FRAGMENTS, BY GRADE. Grade I pays 1 and grade II pays 2; a grade never pays
-- less than the grade below it, so III, IV and V hold at 2 until the board sets them. One row per grade name.
Mining.FRAGMENTS = { I = 1, II = 2, III = 2, IV = 2, V = 2 }

function Mining.fragments(gradeName: string): number
	-- Pass 27 round 1: a non-string grade name must not index FRAGMENTS with a NaN or table key.
	if type(gradeName) ~= "string" then
		return 1
	end
	return Mining.FRAGMENTS[gradeName] or 1
end

function Mining.gradeName(grade: number): string
	local names = Config.gradeNames
	-- Pass 48 round 05: a non-table or empty gradeNames list must not be measured or indexed.
	if type(names) ~= "table" or #names < 1 then
		return "I"
	end
	-- Pass 30 round 09: a non-number, non-string grade must not be passed to tonumber.
	if type(grade) ~= "number" and type(grade) ~= "string" then
		grade = 1
	end
	-- Pass 24 round 14: a non-number, NaN or infinite grade must not index nil or error math.floor.
	local n = tonumber(grade)
	if not n or n ~= n or math.abs(n) == math.huge then
		n = 1
	end
	-- Pass 51 round 10: a non-string grade row must not be returned as a grade name.
	local index = math.clamp(math.floor(n), 1, #names)
	if type(names[index]) ~= "string" then
		names[index] = "I"
	end
	return names[math.clamp(math.floor(n), 1, #names)]
end

function Mining.coreRoll(roll: number): boolean
	-- Pass 30 round 07: a non-number, non-string roll must not be passed to tonumber.
	if type(roll) ~= "number" and type(roll) ~= "string" then
		roll = 0
	end
	-- Pass 24 round 16: a non-finite or out-of-range roll is not a core drop.
	local r = tonumber(roll)
	if not r or r ~= r or math.abs(r) == math.huge or r < 0 or r >= 1 then
		return false
	end
	-- Pass 48 round 06: a non-number, NaN, infinite or out-of-range coreChance must not reach the compare.
	if type(Config.coreChance) ~= "number" or Config.coreChance ~= Config.coreChance or math.abs(Config.coreChance) == math.huge or Config.coreChance < 0 or Config.coreChance > 1 then
		return false
	end
	return r < Config.coreChance
end

function Mining.oddsOneIn(tier: number): number
	-- Pass 30 round 08: a non-number, non-string tier must not be passed to tonumber.
	if type(tier) ~= "number" and type(tier) ~= "string" then
		tier = 1
	end
	local n = tonumber(tier)
	-- Pass 24 round 15: a non-number, NaN or infinite tier must read as tier 1.
	if not n or n ~= n or math.abs(n) == math.huge then
		n = 1
	end
	-- Pass 48 round 07: a non-table or empty tierWeights list must not error the odds sum.
	if type(Config.tierWeights) ~= "table" or #Config.tierWeights < 1 then
		return math.huge
	end
	local total = 0
	-- Pass 51 round 09: malformed weight entries must not error the odds sum or compare.
	for _, w in ipairs(Config.tierWeights) do
		if type(w) == "number" and w == w and math.abs(w) ~= math.huge then
			total += w
		end
	end
	local w = Config.tierWeights[math.clamp(math.floor(n), 1, #Config.tierWeights)]
	if type(w) ~= "number" or w ~= w or math.abs(w) == math.huge then
		return math.huge
	end
	if w <= 0 then return math.huge end
	return total / w
end

function Mining.nodeKind(kind: string)
	-- Pass 28 round 2: a non-string kind must not index Config.nodes with a NaN or table key.
	if type(kind) ~= "string" then
		assert(false, 'unknown node kind ' .. tostring(kind))
	end
	-- Pass 48 round 08: a non-table Config.nodes must not be indexed by the kind.
	if type(Config.nodes) ~= "table" then
		assert(false, 'unknown node kind ' .. tostring(kind))
	end
	local def = Config.nodes[kind]
	-- Pass 51 round 11: a non-table Config.nodes row must not be returned as a node def.
	if type(def) ~= "table" then
		assert(false, 'unknown node kind ' .. tostring(kind))
	end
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
