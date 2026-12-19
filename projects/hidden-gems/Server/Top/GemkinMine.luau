--!nonstrict
-- ServerScriptService/GemkinMine
-- PASS 183: the Gemkin mines. This is the one place her four stats become a result.
--   Power -> what one swing is worth;   Speed -> how short her swing cycle is
--   Luck             -> the relative bonus on the rare rolls of that ore (a Gemkin copy, a seam core)
--   Endurance        -> how long she holds full speed on one ore before her speed fades
--   her two abilities -> one runner, one table lookup a girl, built from Roster at load
-- The server calls every function here. Nothing here reads the client.

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared.Config)
local Roster = require(Shared.Roster)
local Growth = require(script.Parent.GemGrowth)

-- 2026-12-19 live compat: Codex's v892 Roster moved mining stats into Shared.GemkinMining.
local gemkinMiningModule = Shared:FindFirstChild("GemkinMining")
local okGemkinMining, GemkinMining = pcall(require, gemkinMiningModule)
if not okGemkinMining then
	GemkinMining = nil
end

local function miningOf(id, row)
	local mining = row and row.mining
	if mining then return mining end
	return GemkinMining and GemkinMining[id]
end

-- PASS 186: a stale compiled Config must not break this module, so every read of the block has a default.
local G = Config.Gemkin or {}
local E = Config.economy or {}
local C = Config.outfitters

local GemkinMine = {}

-- A step is bought with copies (Config.outfitters.levelCost, unchanged: 1, 2, 3, 4 for steps one to four).
-- The step opens one of Config.Gemkin.statMultiplier's levels: step 0 is level 1, step 4 is level 100.
local anchors = {}
for level, mult in pairs(G.statMultiplier or { [1] = 1 }) do
	table.insert(anchors, { level = level, mult = mult })
end
table.sort(anchors, function(a, b)
	return a.level < b.level
end)
if #anchors == 0 then
	anchors = { { level = 1, mult = 1 } }
end

function GemkinMine.levelMultiplier(level)
	if type(level) ~= "number" or level ~= level or level == math.huge or level == -math.huge then
		return anchors[1].mult
	end
	if level <= anchors[1].level then
		return anchors[1].mult
	end
	for i = 2, #anchors do
		local hi = anchors[i]
		if level <= hi.level then
			local lo = anchors[i - 1]
			local span = hi.level - lo.level
			local t = if span > 0 then (level - lo.level) / span else 0
			return lo.mult + (hi.mult - lo.mult) * t
		end
	end
	return anchors[#anchors].mult
end

-- the step she has bought, and the Gemkin level 1..100 that step opens
function GemkinMine.levelOf(p, id)
	local step = Growth.level(p, id)
	local minLevel = if type(G.minLevel) == "number" and G.minLevel == G.minLevel then G.minLevel else 1
	if minLevel == math.huge or minLevel == -math.huge then minLevel = 1 end
	local maxLevel = if type(G.maxLevel) == "number" and G.maxLevel == G.maxLevel then G.maxLevel else 100
	if maxLevel == math.huge or maxLevel == -math.huge then maxLevel = 100 end
	local rawTop = if type(C) == "table" then C.maxLevel else nil
	local top = math.max(1, if type(rawTop) == "number" and rawTop == rawTop then rawTop else 1)
	if top == math.huge or top == -math.huge then top = 1 end
	local level = minLevel + (maxLevel - minLevel) * (math.clamp(step, 0, top) / top)
	return level, step
end
-- her real stats: the roster numbers times her level multiplier
function GemkinMine.stats(p, id)
	if type(Roster) ~= "table" or type(Roster.byId) ~= "table" or type(id) ~= "string" then
		return nil
	end
	local row = Roster.byId[id]
	local mining = miningOf(id, row)
	if not mining then
		return nil
	end
	local level, step = GemkinMine.levelOf(p, id)
	local mult = GemkinMine.levelMultiplier(level)
	-- Pass 17 walk-around: BETA's Roster keeps Power/Speed/Luck/Endurance flat on the mining row, the
	-- map's Roster nests them under `stats`. Read both shapes so an ore node swing never errors in BETA.
	local s = mining.stats or mining
	local function stat(name)
		local value = s[name]
		if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
			return 0
		end
		return value
	end
	return {
		id = id,
		name = row.name,
		tier = mining.tier,
		rarity = mining.rarity,
		level = level,
		step = step,
		mult = mult,
		Power = stat("Power") * mult,
		Speed = stat("Speed") * mult,
		Luck = stat("Luck") * mult,
		Endurance = stat("Endurance") * mult,
	}
end

-- The girl in the bag: the lead of the party the cards screen keeps. Never a client value.
function GemkinMine.activeId(p)
	local cards = p and type(p) == "table" and p.cards
	local party = type(cards) == "table" and cards.party
	local id = type(party) == "table" and party[1]
	if type(id) == "string" and Roster.byId[id] and (type(cards.met) ~= "table" or cards.met[id]) then
		return id
	end
	return (G.guidebook and G.guidebook.starterId) or "mica"
end

-- ---------------------------------------------------------------- the ability runner
-- Every girl's two abilities are read once, by name, into one table. No per-girl script code: a swing asks
-- this table for her two rows and nothing else.
--   channel: what the ability multiplies. progress the swing, luck the rare rolls, endurance the fade.
--   condition: what a conditional ability waits for. deep the deep caverns, first the first seam of the
--              ore, cracked a face that already shows a crack.
local ENDURANCE_WORDS = { "full efficiency" }
local LUCK_WORDS = { "rare find", "clean cut", "intact", "yield", "chip", "find", "survey", "mapping",
	"haul", "capacity", "conversion" }

local function channelOf(effect)
	local text = string.lower(if type(effect) == "string" then effect else "")
	for _, word in ipairs(ENDURANCE_WORDS) do
		if string.find(text, word, 1, true) then
			return "endurance"
		end
	end
	for _, word in ipairs(LUCK_WORDS) do
		if string.find(text, word, 1, true) then
			return "luck"
		end
	end
	return "progress"
end

local function conditionOf(effect)
	local text = string.lower(if type(effect) == "string" then effect else "")
	if string.find(text, "dark", 1, true) or string.find(text, "unlit", 1, true)
		or string.find(text, "night", 1, true) or string.find(text, "dusk", 1, true)
		or string.find(text, "shade", 1, true) then
		return "deep"
	end
	if string.find(text, "first", 1, true) or string.find(text, "fresh", 1, true)
		or string.find(text, "new ", 1, true) then
		return "first"
	end
	return "cracked"
end

local plan = (Roster.ABILITY_PLAN or {})
GemkinMine.abilities = {}

for _, girl in ipairs(Roster.all) do
	local mining = miningOf(girl.id, girl)
	if mining and type(mining.abilities) == "table" then
		local list = {}
		for _, a in ipairs(mining.abilities) do
			table.insert(list, {
				name = a.name,
				kind = a.type,
				quality = a.quality,
				percent = a.bonusPercent,
				channel = (plan[a.name] and plan[a.name].channel) or channelOf(a.effect),
				condition = (plan[a.name] and plan[a.name].condition) or conditionOf(a.effect),
			})
		end
		GemkinMine.abilities[girl.id] = list
	end
end
local function met(condition, ctx)
	if condition == "deep" then
		return (ctx.floor or 0) >= 2
	end
	if condition == "first" then
		return ctx.first == true
	end
	return ctx.cracked == true
end

-- her two abilities for one swing, as fractions to add to the three channels
function GemkinMine.bonus(id, ctx)
	local out = { progress = 0, luck = 0, endurance = 0, fired = {} }
	local list = GemkinMine.abilities[id]
	if not list or type(ctx) ~= "table" then
		return out
	end
	local qualityMax = if type(G.qualityMax) == "number" and G.qualityMax == G.qualityMax and G.qualityMax > 0 and G.qualityMax ~= math.huge then G.qualityMax else 20
	local percentDivisor = if type(G.percentDivisor) == "number" and G.percentDivisor == G.percentDivisor and G.percentDivisor > 0 and G.percentDivisor ~= math.huge then G.percentDivisor else 100
	for _, a in ipairs(list) do
		local fires = false
		local q = if type(a.quality) == "number" and a.quality == a.quality and a.quality ~= math.huge and a.quality ~= -math.huge then a.quality else 0
		if a.kind == "passive" then
			-- always on, and never rolled: a passive is the floor of her talent
			fires = true
		elseif ctx.quiet then
			fires = false
		elseif a.kind == "triggered" then
			-- the listed event: the swing beat. The mine already lands a power blow every third hit.
			fires = type(ctx.swing) == "number" and ctx.swing == ctx.swing and (ctx.swing % 3 == 0) and math.random() <= q / qualityMax
		else
			-- conditional: only when its condition is true, then the quality roll out of 20
			fires = met(a.condition, ctx) and math.random() <= q / qualityMax
		end
		if fires then
			local percent = if type(a.percent) == "number" and a.percent == a.percent and a.percent ~= math.huge and a.percent ~= -math.huge then a.percent else 0
			out[a.channel] += percent / percentDivisor
			table.insert(out.fired, a.name)
		end
	end
	return out
end

-- ---------------------------------------------------------------- one swing
-- The work one ore has taken from this player, in seconds. Endurance reads it; a respawn clears it.
local workedByOre = setmetatable({}, { __mode = "k" })

-- PASS 184: one swing's damage on a seam. Her progress figure is scaled so the grade's pool is the work the
-- old swing count did: Mica at 1.0008 lands on 40 a swing for a grade I floor 0 seam (120 / 3 swings).
function GemkinMine.damage(swing, seamHealth, grade)
	local units = (E.qualityHits and E.qualityHits[grade]) or 3
	if type(swing) ~= "table" or type(seamHealth) ~= "number" or seamHealth ~= seamHealth or seamHealth == math.huge or seamHealth == -math.huge or seamHealth <= 0 or units <= 0 then
		return 0
	end
	local progress = swing.progress
	if type(progress) ~= "number" or progress ~= progress or progress == math.huge or progress == -math.huge then
		return 0
	end
	return progress * (seamHealth / units)
end

-- PASS 185: the time one swing of hers takes, the review's cycle: cycleSeconds / (1 + speedWeight * Speed / K).
-- Speed shortens the cycle, so a fast girl swings more often instead of hitting harder. Mica's is 0.40 s.
function GemkinMine.swingCycle(p, id)
	id = id or GemkinMine.activeId(p)
	local row = Roster.byId[id]
	local mining = miningOf(id, row)
	if not mining then
		return Config.hitInterval
	end
	-- PASS 186: the cycle reads her base Speed, not the level-boosted one. The level multiplier is counted once,
	-- in Power, so a level 100 Mica cuts 2.50x and not 3.66x.
	local refs = G.tierReference or {}
	local rawRef = refs[mining.tier] or refs[1] or 20
	local ref = if type(rawRef) == "number" and rawRef == rawRef and rawRef ~= math.huge and rawRef ~= -math.huge and rawRef > 0 then rawRef else 20
	local statsRow = mining.stats or mining
	local rawSpeed = statsRow.Speed
	local speed = if type(rawSpeed) == "number" and rawSpeed == rawSpeed and rawSpeed ~= math.huge and rawSpeed ~= -math.huge then rawSpeed else 0
	local cycle = (G.cycleSeconds or 0.58) / (1 + (G.speedWeight or 0.5) * speed / ref)
	-- PASS 186: never slower than the fixed 0.40 s beat the game had before, so no girl is worse off: the
	-- cycle is capped at the old beat, never stretched past it.
	return math.min(Config.hitInterval or 0.4, cycle)
end

function GemkinMine.work(player, ore, seconds)
	if ore == nil or player == nil then
		return 0
	end
	local dt = if type(seconds) == "number" and seconds == seconds and seconds ~= math.huge and seconds ~= -math.huge then seconds else 0
	local inner = workedByOre[ore]
	if not inner then
		if dt <= 0 then
			return 0
		end
		inner = {}
		workedByOre[ore] = inner
	end
	local total = (inner[player] or 0) + dt
	inner[player] = total
	return total
end

function GemkinMine.clearWork(ore)
	if ore == nil then
		return
	end
	workedByOre[ore] = nil
end

local function enduranceFactor(s, ref, worked)
	local fullSeconds = if type(G.enduranceFullSeconds) == "number" and G.enduranceFullSeconds == G.enduranceFullSeconds and G.enduranceFullSeconds ~= math.huge and G.enduranceFullSeconds >= 0 then G.enduranceFullSeconds else 12
	local fadeSeconds = if type(G.enduranceFadeSeconds) == "number" and G.enduranceFadeSeconds == G.enduranceFadeSeconds and G.enduranceFadeSeconds ~= math.huge and G.enduranceFadeSeconds > 0 then G.enduranceFadeSeconds else 10
	local floor = if type(G.enduranceFloor) == "number" and G.enduranceFloor == G.enduranceFloor and G.enduranceFloor ~= math.huge then math.clamp(G.enduranceFloor, 0, 1) else 0.8
	local speed = if type(ref) == "number" and ref == ref and ref ~= math.huge and ref > 0 then ref else 20
	local base = if type(s) == "table" and type(s.Endurance) == "number" and s.Endurance == s.Endurance and s.Endurance ~= math.huge and s.Endurance ~= -math.huge then s.Endurance else 0
	local workedSeconds = if type(worked) == "number" and worked == worked and worked ~= math.huge and worked ~= -math.huge and worked > 0 then worked else 0
	local full = fullSeconds * (1 + base / speed)
	if workedSeconds <= full then
		return 1
	end
	local t = math.clamp((workedSeconds - full) / fadeSeconds, 0, 1)
	return 1 - (1 - floor) * t
end

-- One swing of the pick on one ore. ctx: { floor, grade, swing, cracked, first, worked, quiet }
-- Returns the progress it makes, the relative luck bonus, the endurance factor and the abilities that fired.
function GemkinMine.swing(p, id, ctx)
	local s = GemkinMine.stats(p, id)
	if not s then
		return { progress = 0, luck = 0, endurance = 1, bonus = { progress = 0, luck = 0, endurance = 0, fired = {} } }
	end
	local ctxTable = if type(ctx) == "table" then ctx else {}
	local refs = if type(G.tierReference) == "table" then G.tierReference else {}
	local ref = refs[s.tier] or refs[1] or 20
	local bonus = GemkinMine.bonus(id, ctxTable)
	local base = (G.progressFactor or 0.05887) * s.Power
	local endurance = enduranceFactor(s, ref, ctxTable.worked or 0)
	local progress = base * (1 + bonus.progress) * (1 + bonus.endurance) * endurance
	local luckK = if type(G.luckK) == "table" then G.luckK else {}
	local luckKeeper = luckK[s.tier] or luckK[1] or 20
	local luck = s.Luck / (s.Luck + luckKeeper) + bonus.luck
	return { progress = progress, luck = luck, endurance = endurance, bonus = bonus, stats = s }
end

-- a rare roll bent by her Luck, relative and never added to the roll itself
function GemkinMine.rareChance(base, swing)
	local b = if type(base) == "number" and base == base and base ~= math.huge and base ~= -math.huge then base else 0
	local luck = if type(swing) == "table" and type(swing.luck) == "number" and swing.luck == swing.luck and swing.luck ~= math.huge and swing.luck ~= -math.huge then swing.luck else 0
	return math.clamp(b * (1 + luck), 0, 1)
end

-- ---------------------------------------------------------------- the one number on her card
-- "Cuts a grade III seam in 3.2 s": the swings a seam of the reference grade takes her, times the swing
-- beat. Passives count, because they are always on; a trigger or a condition is a moment, not a rate.
function GemkinMine.cutsText(p, id)
	local hits = if type(E.qualityHits) == "table" and #E.qualityHits > 0 then E.qualityHits else { 3, 6, 8, 12, 16 }
	local rawGrade = if type(G.rateGrade) == "number" and G.rateGrade == G.rateGrade and G.rateGrade ~= math.huge and G.rateGrade ~= -math.huge then G.rateGrade else 3
	local grade = math.clamp(math.floor(rawGrade), 1, #hits)
	local hitsForGrade = hits[grade]
	if type(hitsForGrade) ~= "number" or hitsForGrade ~= hitsForGrade or hitsForGrade <= 0 then
		return nil
	end
	local swing = GemkinMine.swing(p, id, { floor = 0, grade = grade, swing = 1, quiet = true, worked = 0 })
	if type(swing.progress) ~= "number" or swing.progress ~= swing.progress or swing.progress <= 0 then
		return nil
	end
	local swings = math.clamp(math.ceil(hitsForGrade / swing.progress), 1, hitsForGrade)
	local seconds = swings * GemkinMine.swingCycle(p, id)
	local names = if type(Config.gradeNames) == "table" then Config.gradeNames else {}
	return string.format("Cuts a grade %s seam in %.1f s", names[grade] or tostring(grade), seconds)
end

return GemkinMine
