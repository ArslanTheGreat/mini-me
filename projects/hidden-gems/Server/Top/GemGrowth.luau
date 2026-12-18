local Shared = game.ReplicatedStorage.Shared
local Config = require(Shared.Config)
local Roster = require(Shared.Roster)
local C = Config.outfitters
local E = Config.economy
local Growth = {}

local function stepOf(value)
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge or value < 0 then
		return 0
	end
	return math.floor(value)
end

local function copiesOf(p,id)
	if type(p.inventory) ~= "table" then
		return 0
	end
	local value = p.inventory["copy:"..id]
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge or value < 0 then
		return 0
	end
	return math.floor(value)
end

-- A step (a level) is stored on the profile as p.gemkin[id]. It is only ever bought: Growth.upgrade spends
-- the copies and writes the step, and this function only reads that number. Nothing is inferred from the
-- copy count, so the step a player sees is the step the server bought for them.
function Growth.level(p,id)
	if type(p) ~= "table" or type(p.gemkin) ~= "table" then
		return 0
	end
	if type(p.gemkin[id]) == "number" then
		return stepOf(p.gemkin[id])
	end
	return 0
end

function Growth.progress(p,id)
	local level = Growth.level(p,id)
	local steps = if type(C) == "table" and type(C.steps) == "table" then C.steps else {}
	return level, copiesOf(p,id), steps[level+1]
end

-- what the next step costs in copies, or nil at the top step
function Growth.cost(p,id)
	local level = Growth.level(p,id)
	local rawMax = if type(C) == "table" then C.maxLevel else nil
	local maxLevel = if type(rawMax) == "number" and rawMax == rawMax and rawMax == math.floor(rawMax) and rawMax > 0 then rawMax else 5
	if level >= maxLevel then return nil end
	if type(C) ~= "table" or type(C.levelCost) ~= "table" then return nil end
	local rawCost = C.levelCost[level+1]
	if type(rawCost) ~= "number" or rawCost ~= rawCost or rawCost == math.huge or rawCost == -math.huge or rawCost < 0 then
		return nil
	end
	return math.floor(rawCost)
end

-- effect one: her share of the seam rate. 1 at step 0, + C.rateStep per step.
function Growth.share(p,id)
	local rate = if type(E.idleWorkRate) == "number" and E.idleWorkRate == E.idleWorkRate and E.idleWorkRate ~= math.huge and E.idleWorkRate ~= -math.huge then E.idleWorkRate else 0
	local step = if type(C) == "table" and type(C.rateStep) == "number" and C.rateStep == C.rateStep and C.rateStep ~= math.huge and C.rateStep ~= -math.huge then C.rateStep else 0
	return rate * (1 + step*Growth.level(p,id))
end

-- effect two: the wait before a spent idle seam comes back, from the crew's best step.
function Growth.refill(p)
	if type(p) ~= "table" then return math.max(C.refillFloor, 1) end
	local best = 0
	for _,worker in ipairs(if type(p.team) == "table" then p.team else {}) do
		if type(worker) ~= "table" then continue end
		local level = Growth.level(p,worker.id)
		if level > best then best = level end
	end
	return math.max(C.refillFloor, 1 - C.refillStep*best)
end

function Growth.cut(p,node,q)
	if type(p) ~= "table" then return end
	if typeof(node) ~= "Instance" then return end
	if type(q) ~= "number" or q ~= q or q == math.huge or q == -math.huge then return end
	q = math.clamp(math.floor(q), 1, type(Config.gradeNames) == "table" and #Config.gradeNames or 1)
	if type(p.inventory) ~= "table" then p.inventory = {} end
	local chance = 0
	for _,worker in ipairs(if type(p.team) == "table" then p.team else {}) do
		if type(worker) ~= "table" or type(worker.id) ~= "string" then continue end
		local id = worker.id
		local row = Roster.byId[id]
		if row and type(p.cards) == "table" and type(p.cards.met) == "table" and p.cards.met[id] and E.idleGrades[Roster.tierRank[row.rarity]] >= q then
			chance += C.gradeStep*Growth.level(p,id)
		end
	end
	local grade = q
	if q < #Config.gradeNames and math.random() < math.min(chance,C.gradeCap) then grade += 1 end
	local key = "gem:"..node:GetAttribute("Variant")..":"..Config.gradeNames[grade]
	p.inventory[key] = (p.inventory[key] or 0)+1
end

function Growth.bag(p)
	local fragments,gems = {},{}
	local inventory = if type(p.inventory) == "table" then p.inventory else {}
	for key,count in inventory do
		if type(key)~="string" or type(count)~="number" or count<=0 then continue end
		local family = key:match("^fragment:(.+)$")
		if family then fragments[family]=count end
		local variant,grade = key:match("^gem:(.+):([IV]+)$")
		if variant then gems[variant.." · "..grade]=count end
	end
	for _,core in ipairs(if type(p.cores) == "table" then p.cores else {}) do
		if type(core) ~= "table" then continue end
		local rawVariant = core.variant or core.Variant
		local variant = if type(rawVariant) == "string" or type(rawVariant) == "number" then tostring(rawVariant) else "Core"
		local rawGrade = core.gradeName
		local gradeName = if type(rawGrade) == "string" and rawGrade ~= "" then rawGrade elseif type(rawGrade) == "number" then (type(Config.gradeNames) == "table" and Config.gradeNames[rawGrade]) or nil else nil
		if not gradeName and type(core.grade) == "number" and type(Config.gradeNames) == "table" then gradeName = Config.gradeNames[core.grade] end
		local key = variant .. " · " .. (gradeName or "—")
		gems[key]=(gems[key] or 0)+1
	end
	local wallet = if type(p.wallet) == "table" then p.wallet else {}
	return {shards=wallet.shards or 0,fragments=fragments,gems=gems}
end

-- ---------------------------------------------------------------- the screen
-- One row per Gemkin the player holds. Numbers only: the client prints them and never decides one.
function Growth.row(p,id)
	local row = Roster.byId[id]
	if not row then return nil end
	local level = Growth.level(p,id)
	local count = copiesOf(p,id)
	local cost = Growth.cost(p,id)
	local rawMax = if type(C) == "table" then C.maxLevel else nil
	local maxLevel = if type(rawMax) == "number" and rawMax == rawMax and rawMax == math.floor(rawMax) and rawMax > 0 then rawMax else 5
	local rateStep = if type(C) == "table" and type(C.rateStep) == "number" and C.rateStep == C.rateStep and C.rateStep ~= math.huge and C.rateStep ~= -math.huge then C.rateStep else 0
	local refillStep = if type(C) == "table" and type(C.refillStep) == "number" and C.refillStep == C.refillStep and C.refillStep ~= math.huge and C.refillStep ~= -math.huge then C.refillStep else 0
	return {
		id = id,
		name = row.name or row[2] or id,
		family = row.family or row[3] or "",
		copies = count,
		level = level,
		maxLevel = maxLevel,
		cost = cost,
		canUpgrade = cost ~= nil and count >= cost,
		share = rateStep*level,
		shareStep = rateStep,
		refill = refillStep*level,
		refillStep = refillStep,
	}
end

function Growth.owned(p)
	if type(p) ~= "table" then
		return {}
	end
	local seen, ids = {}, {}
	for key in (if type(p.inventory) == "table" then p.inventory else {}) do
		local id = if type(key) == "string" then key:match("^copy:(.+)$") else nil
		if id and not seen[id] and Roster.byId[id] then
			seen[id] = true
			table.insert(ids,id)
		end
	end
	local gemkin = if type(p.gemkin) == "table" then p.gemkin else {}
	for id, level in gemkin do
		local n = if type(level) == "number" or type(level) == "string" then tonumber(level) else nil
		if not seen[id] and n and n == n and n ~= math.huge and n ~= -math.huge and n > 0 and Roster.byId[id] then
			seen[id] = true
			table.insert(ids,id)
		end
	end
	table.sort(ids,function(a,b)
		return tostring(Roster.byId[a].name or a) < tostring(Roster.byId[b].name or b)
	end)
	local out = {}
	for _,id in ipairs(ids) do
		local row = Growth.row(p,id)
		if row then table.insert(out,row) end
	end
	return out
end

function Growth.screen(p)
	local list = Growth.owned(p)
	local held = 0
	for _,row in ipairs(list) do held += 1 end
	return { gemkin = list, held = held }
end

-- The one write the client can ask for: check the copies, spend them, raise the step. Server only.
function Growth.upgrade(p,id)
	if type(p) ~= "table" then return false, "No profile" end
	if type(p.inventory) ~= "table" then p.inventory = {} end
	if type(p.gemkin) ~= "table" then p.gemkin = {} end
	local row = if type(id) == "string" then Roster.byId[id] else nil
	if not row then return false, "No such Gemkin" end
	local name = tostring(row.name or id)
	local level = Growth.level(p,id)
	local rawMax = if type(C) == "table" then C.maxLevel else nil
	local maxLevel = if type(rawMax) == "number" and rawMax == rawMax and rawMax == math.floor(rawMax) and rawMax > 0 then rawMax else 5
	if level >= maxLevel then return false, name.." is at the top step" end
	local rawCost = if type(C) == "table" and type(C.levelCost) == "table" then C.levelCost[level+1] else nil
	local cost = if type(rawCost) == "number" and rawCost == rawCost and rawCost ~= math.huge and rawCost ~= -math.huge and rawCost >= 0 then math.floor(rawCost) else nil
	if not cost then return false, name.." cannot be upgraded" end
	local count = copiesOf(p,id)
	if count < cost then
		return false, string.format("%d more copies for %s", cost-count, name)
	end
	p.inventory["copy:"..id] = count-cost
	p.gemkin[id] = level+1
	return true, string.format("%s is now step %d of %d, %d copies spent", name, level+1, maxLevel, cost)
end

return Growth
