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
local GemkinMining = require(Shared.GemkinMining)
local Growth = require(script.Parent.GemGrowth)

-- 2026-12-19 live compat: Codex's v892 Roster moved mining stats into Shared.GemkinMining.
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
	local top = math.max(1, C.maxLevel)
	local level = G.minLevel + (G.maxLevel - G.minLevel) * (math.clamp(step, 0, top) / top)
	return level, step
end
-- her real stats: the roster numbers times her level multiplier
function GemkinMine.stats(p, id)
	local row = Roster.byId[id]
	local mining = miningOf(id, row)
	if not mining then
		return nil
	end
	local level, step = GemkinMine.levelOf(p, id)
	local mult = GemkinMine.levelMultiplier(level)
	local s = mining.stats
	return {
		id = id,
		name = row.name,
		tier = mining.tier,
		rarity = mining.rarity,
		level = level,
		step = step,
		mult = mult,
		Power = s.Power * mult,
		Speed = s.Speed * mult,
		Luck = s.Luck * mult,
		Endurance = s.Endurance * mult,
	}
end

-- The girl in the bag: the lead of the party the cards screen keeps. Never a client value.
function GemkinMine.activeId(p)
	local cards = p and p.cards
	local party = cards and cards.party
	local id = party and party[1]
	if type(id) == "string" and Roster.byId[id] and (not cards.met or cards.met[id]) then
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
	local text = string.lower(effect or "")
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
	local text = string.lower(effect or "")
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
	if not list then
		return out
	end
	for _, a in ipairs(list) do
		local fires = false
		if a.kind == "passive" then
			-- always on, and never rolled: a passive is the floor of her talent
			fires = true
		elseif ctx.quiet then
			fires = false
		elseif a.kind == "triggered" then
			-- the listed event: the swing beat. The mine already lands a power blow every third hit.
			fires = (ctx.swing % 3 == 0) and math.random() <= a.quality / G.qualityMax
		else
			-- conditional: only when its condition is true, then the quality roll out of 20
			fires = met(a.condition, ctx) and math.random() <= a.quality / G.qualityMax
		end
		if fires then
			out[a.channel] += a.percent / G.percentDivisor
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
	if not seamHealth or seamHealth <= 0 or units <= 0 then
		return 0
	end
	return (swing and swing.progress or 0) * (seamHealth / units)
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
	local ref = refs[mining.tier] or refs[1] or 20
	local cycle = (G.cycleSeconds or 0.58) / (1 + (G.speedWeight or 0.5) * mining.stats.Speed / ref)
	-- PASS 186: never slower than the fixed 0.40 s beat the game had before, so no girl is worse off: the
	-- cycle is capped at the old beat, never stretched past it.
	return math.min(Config.hitInterval or 0.4, cycle)
end

-- PASS 196: IDLE WORK PAYS. This counted her seconds on an ore and paid nothing, so a team that worked a
-- node for minutes moved no Shards. The pay follows the ore team's own rule: each met girl of the party
-- works at her own share (Growth.share), the crew is capped at Config.economy.idleCap, the rate per second
-- is that quality's active rate, and one ore pays at most its idleCapacity in a run.
local paidSeconds = setmetatable({}, { __mode = "k" })
local idleFraction = setmetatable({}, { __mode = "k" })

local function profileOf(player)
	local ok, Save = pcall(function()
		return require(script.Parent.BetaServer:WaitForChild("Save"))
	end)
	if not ok or not Save then
		return nil
	end
	local ok2, profile = pcall(Save.profile, player)
	if ok2 then
		return profile
	end
	return nil
end

function GemkinMine.work(player, ore, seconds)
	local inner = workedByOre[ore]
	if not inner then
		if not seconds or seconds <= 0 then
			return 0
		end
		inner = {}
		workedByOre[ore] = inner
	end
	local total = (inner[player] or 0) + (seconds or 0)
	inner[player] = total
	local rateTable = E.quality or { 1 }
	local quality = math.clamp(tonumber(ore and ore:GetAttribute("Quality")) or 1, 1, #rateTable)
	local profile = profileOf(player)
	local workers = 0
	if profile then
		local cards = profile.cards or {}
		for _, id in ipairs(cards.party or {}) do
			local row = Roster.byId[id]
			if row and cards.met and cards.met[id] then
				workers += Growth.share(profile, id)
			end
		end
	end
	if workers > 0 and seconds and seconds > 0 then
		-- PASS 197: the rate is a share of what a player earns by hand on that grade, not a rate of its own.
		-- A player earns one node's pay at a time: qualityShardRate / qualityRespawn for that grade. Idle earns
		-- Config.economy.idleActiveShare of it with a full crew, and less with a smaller crew, so idle can never
		-- beat playing, on any grade and with any five girls.
		local active = ((E.qualityShardRate and E.qualityShardRate[quality]) or 0) / math.max(1, (E.qualityRespawn and E.qualityRespawn[quality]) or 1)
		local crew = math.min(E.idleCap or 0.10, workers) / math.max(0.0001, E.idleCap or 0.10)
		local rate = (E.idleActiveShare or 0.40) * active * crew
		local cap = (E.idleCapacity and E.idleCapacity[quality]) or 0
		paidSeconds[player] = paidSeconds[player] or {}
		local done = paidSeconds[player][ore] or 0
		local earned = math.min(rate * seconds, math.max(0, cap - done))
		paidSeconds[player][ore] = done + earned
		local pool = (idleFraction[player] or 0) + earned
		local amount = math.floor(pool)
		idleFraction[player] = pool - amount
		if amount > 0 then
			local ok, Wallet = pcall(function()
				return require(script.Parent.BetaServer:WaitForChild("Wallet"))
			end)
			if ok and Wallet then
				Wallet.add(player, "shards", amount, "idle work")
			end
		end
	end
	return total
end

function GemkinMine.clearWork(ore)
	workedByOre[ore] = nil
end

local function enduranceFactor(s, ref, worked)
	local full = G.enduranceFullSeconds * (1 + s.Endurance / ref)
	if worked <= full then
		return 1
	end
	local t = math.clamp((worked - full) / G.enduranceFadeSeconds, 0, 1)
	return 1 - (1 - G.enduranceFloor) * t
end

-- One swing of the pick on one ore. ctx: { floor, grade, swing, cracked, first, worked, quiet }
-- Returns the progress it makes, the relative luck bonus, the endurance factor and the abilities that fired.
function GemkinMine.swing(p, id, ctx)
	local s = GemkinMine.stats(p, id)
	if not s then
		return { progress = 0, luck = 0, endurance = 1, bonus = { progress = 0, luck = 0, endurance = 0, fired = {} } }
	end
	local ref = G.tierReference[s.tier] or G.tierReference[1]
	local bonus = GemkinMine.bonus(id, ctx)
	local base = (G.progressFactor or 0.05887) * s.Power
	local endurance = enduranceFactor(s, ref, ctx.worked or 0)
	local progress = base * (1 + bonus.progress) * (1 + bonus.endurance) * endurance
	local luck = s.Luck / (s.Luck + (G.luckK[s.tier] or G.luckK[1])) + bonus.luck
	return { progress = progress, luck = luck, endurance = endurance, bonus = bonus, stats = s }
end

-- a rare roll bent by her Luck, relative and never added to the roll itself
function GemkinMine.rareChance(base, swing)
	return math.clamp((base or 0) * (1 + (swing.luck or 0)), 0, 1)
end

-- ---------------------------------------------------------------- the one number on her card
-- "Cuts a grade III seam in 3.2 s": the swings a seam of the reference grade takes her, times the swing
-- beat. Passives count, because they are always on; a trigger or a condition is a moment, not a rate.
function GemkinMine.cutsText(p, id)
	local grade = math.clamp(G.rateGrade or 3, 1, #E.qualityHits)
	local swing = GemkinMine.swing(p, id, { floor = 0, grade = grade, swing = 1, quiet = true, worked = 0 })
	if swing.progress <= 0 then
		return nil
	end
	local swings = math.clamp(math.ceil(E.qualityHits[grade] / swing.progress), 1, E.qualityHits[grade])
	local seconds = swings * GemkinMine.swingCycle(p, id)
	return string.format("Cuts a grade %s seam in %.1f s", Config.gradeNames[grade], seconds)
end

return GemkinMine
