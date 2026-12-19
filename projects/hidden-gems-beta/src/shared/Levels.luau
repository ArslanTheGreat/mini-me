--!strict
-- Shared/Levels
-- Player level from lifetime EXP. Pure math, no Roblox globals.
-- Cost from level L to L+1: base + linear*(L-1) + quad*(L-1)^2 (Config.economy.levelCurve).

local Config = require(script.Parent.Config)

local Levels = {}

local function curve()
	local raw = Config.economy and Config.economy.levelCurve
	if type(raw) ~= "table" then
		raw = {}
	end
	local function num(v, fallback)
		if type(v) == "number" and v == v and v ~= math.huge and v ~= -math.huge then
			return v
		end
		return fallback
	end
	return {
		base = math.max(0, num(raw.base, 30)),
		linear = math.max(0, num(raw.linear, 20)),
		quad = math.max(0, num(raw.quad, 5)),
		maxLevel = math.max(1, math.floor(num(raw.maxLevel, 50))),
	}
end

function Levels.costToNext(level: number): number
	local c = curve()
	local l = math.clamp(math.floor(tonumber(level) or 1), 1, c.maxLevel)
	if l >= c.maxLevel then
		return 0
	end
	local x = l - 1
	return math.floor(c.base + c.linear * x + c.quad * x * x)
end

-- Total lifetime EXP needed to be at `level` (level 1 needs 0).
function Levels.expForLevel(level: number): number
	local c = curve()
	local target = math.clamp(math.floor(tonumber(level) or 1), 1, c.maxLevel)
	local total = 0
	for l = 1, target - 1 do
		local x = l - 1
		total += math.floor(c.base + c.linear * x + c.quad * x * x)
	end
	return total
end

-- Returns level, EXP into the current level, EXP needed to finish the current level.
function Levels.fromExp(exp: number): (number, number, number)
	local c = curve()
	local e = math.max(0, math.floor(tonumber(exp) or 0))
	local level = 1
	local spent = 0
	while level < c.maxLevel do
		local x = level - 1
		local need = math.floor(c.base + c.linear * x + c.quad * x * x)
		if e < spent + need then
			return level, e - spent, need
		end
		spent += need
		level += 1
	end
	return c.maxLevel, 0, 0
end

return Levels
