--!nonstrict
-- ServerScriptService/BetaServer/Guidance
-- The guidance and quest layer. One tracked quest at a time, the opening chain, the
-- exact spot each step wants, the four quest givers and three timed field objectives.
-- The server owns every count. The client only draws what this module publishes on the player.
-- Nothing here gates the mine, the seams, the Deep Well or the girls.

local Players = game:GetService("Players")

local Guidance = {}

local DUST_ATTR = "DW_Shards"
local PULL_ATTR = "DW_Pulls"

-- The opening chain, in this order, and no way to skip one.
local STEPS = {
	{
		key = "first_seam",
		title = "BREAK THE GLOWING ROCK",
		line = "Mine the glowing rock three times.",
		goal = 1,
		reward = 250,
		exp = 20,
		beam = "",
		where = "THE GLOWING ROCK",
		spot = "starter",
	},
	{
		key = "take_core",
		title = "TAKE THE CORE",
		line = "Tap Take core on the floating core.",
		goal = 1,
		reward = 0,
		rewardText = "+1 core",
		beam = "",
		where = "THE CORE",
		spot = "core",
	},
	{
		key = "cut_core",
		title = "CUT THE CORE",
		line = "Hold Cut core at the town bench.",
		goal = 1,
		reward = 0,
		rewardText = "+12 Shards",
		beam = "",
		where = "THE CUTTING BENCH",
		spot = "bench",
	},
	{
		key = "buy_pick",
		title = "BUY THE STONE PICKAXE",
		line = "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 EXP.",
		goal = 1,
		reward = 80,
		exp = 10,
		beam = "",
		where = "THE SHOP",
		spot = "shop",
	},
	{
		key = "five_seams",
		title = "BREAK FIVE ORE SEAMS",
		line = "Break five ore seams on the map with it.",
		goal = 5,
		reward = 60,
		exp = 15,
		beam = "",
		where = "THE NEAREST ORE",
		spot = "seam",
	},
	{
		key = "first_girl",
		title = "VISIT THE DEEP WELL",
		line = "Press Summon at the Deep Well in town.",
		goal = 1,
		reward = 100,
		exp = 20,
		beam = "well",
		where = "THE DEEP WELL",
		spot = "well",
	},
}

-- Field work, open after the chain. Each task resets on its own timer and never punishes a miss.
local DAILY = {
	{ key = "seams", title = "BREAK 20 SEAMS", goal = 20, reward = 80, exp = 15, period = 15 * 60 },
	{ key = "beasts", title = "DEFEAT 3 CREATURES", goal = 3, reward = 70, exp = 15, period = 20 * 60 },
	{ key = "sweep", title = "FELL A WHOLE ORE NODE", goal = 1, reward = 140, exp = 25, period = 30 * 60 },
}

-- Pass 48: every guidance step points at one named townsperson. The card hint uses the live
-- person's name and spot, so it never keeps a wrong name after a rename and never points at a
-- moved or missing person. The talk itself never gates the step; finishing it clears the hint.
local NPC_HINTS = {
	first_seam = { id = "smith", model = "Person_smith", name = "Bram", where = "THE FORGE" },
	take_core = { id = "well_keeper", model = "Person_well_keeper", name = "Sedge", where = "THE PLAZA WELL" },
	cut_core = { id = "shopkeeper", model = "Person_shopkeeper", name = "Marlow", where = "THE SHOP" },
	buy_pick = { id = "shopkeeper", model = "Person_shopkeeper", name = "Marlow", where = "THE SHOP" },
	five_seams = { id = "smith", model = "Person_smith", name = "Bram", where = "THE FORGE" },
	first_girl = { id = "well_keeper", model = "Person_well_keeper", name = "Sedge", where = "THE PLAZA WELL" },
}

local NPC_NAMES = {
	shopkeeper = "Marlow",
	queue_one = "Ida",
	queue_two = "Nell",
	well_keeper = "Sedge",
	smith = "Bram",
	walker_one = "Toby",
	walker_two = "Rowe",
	sweeper = "Pip",
	sitter = "Ottilie",
}

local SPAWN = Vector3.new(4000, 0, 812)
local WELL_SPOT = Vector3.new(4240, 6, 800)
local CORE_SPOT = Vector3.new(4006, 2.5, 813.2)
local BENCH_SPOT = Vector3.new(4148, 5.4, 764)

local state = {}   -- player -> one record of counts and step
local loaded = {} -- player -> true once the save profile has answered
local acceptNudge = {} -- player -> step key already nudged as active
local RETRY_SECONDS = 1.5
local retryAt = {} -- player -> os.clock() time of the next late-profile retry
local publishPlayer: any = nil -- forward pointer so a late profile refreshes the drawn hint
local advancePlayer: any = nil -- Pass 51: forward pointer so a late profile finishes a ready saved step
local setPromptsNow: any = nil -- Pass 51: forward pointer so a late profile refreshes the giver prompt
local prompts = {} -- every quest giver's prompt
local wired = {} -- prompts wired once
local builtGivers = false

local function now()
	return os.time()
end

local function wordsLeft(seconds: number): string
	local s = 0
	if type(seconds) == "number" and seconds == seconds and math.abs(seconds) ~= math.huge then
		s = math.max(0, math.floor(seconds))
	end
	if s < 60 then
		return "resets in under a minute"
	end
	local m = math.floor(s / 60)
	if m < 60 then
		return string.format("resets in %d min", m)
	end
	local h = math.floor(m / 60)
	local rest = m % 60
	if rest == 0 then
		return string.format("resets in %d h", h)
	end
	return string.format("resets in %d h %d min", h, rest)
end

local function deepWell()
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("DeepWell"))
	end)
	return if ok then mod else nil
end

local function saveModule(): any
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("Save", 5))
	end)
	if ok then
		return mod
	end
	return nil
end

local function profileOf(player: Player): (any, any)
	local Save = saveModule()
	if not Save then
		return nil, nil
	end
	local ok, profile = pcall(function()
		return Save.profile(player)
	end)
	if ok and type(profile) == "table" then
		return profile, Save
	end
	return nil, nil
end

local function blankState(player: Player): any
	local startDust = player:GetAttribute(DUST_ATTR)
	if type(startDust) ~= "number" or startDust ~= startDust or math.abs(startDust) == math.huge then
		startDust = 0
	end
	if startDust < 0 then
		startDust = 0
	end
	local s = {
		step = 1,
		accepted = true, -- the first step is always waiting for a brand new player
		awarded = {},
		breaks = 0,
		stepBreaks = 0,
		taken = 0,
		cut = 0,
		bought = false,
		dark = 0,
		earned = 0,
		pulls = 0,
		kills = 0,
		lastDust = startDust,
		daily = {},
		sweepTier = "",
		npcDoneKey = "",
		talked = {},
	}
	for index, task in ipairs(DAILY) do
		s.daily[index] = { win = math.floor(now() / task.period), have = 0, paid = false }
	end
	return s
end

local function stepIndex(key: string): number
	for index, step in ipairs(STEPS) do
		if step.key == key then
			return index
		end
	end
	return #STEPS + 1
end

-- Pass 3 round 8: the opening chain lives in the profile, so a player who has played before comes back
-- to the step they left, not to the starter rock. Only plain data is written, so the save round trip is safe.
local function snapshot(s): any
	local awarded = {}
	for index, done in pairs(s.awarded) do
		-- Pass 13 round 9: keep only a whole step index 1..#STEPS in the saved awarded table.
		local i = tonumber(index)
		if done and type(i) == "number" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS then
			awarded[i] = true
		end
	end
	local awardPartial = {}
	if type(s.awardPartial) == "table" then
		for index, part in pairs(s.awardPartial) do
			-- Pass 13 round 18: keep only a whole awardPartial key 1..#STEPS + 1.
			local key = tonumber(index)
			if type(key) == "number" and key == key and math.abs(key) ~= math.huge and key == math.floor(key) and key >= 1 and key <= #STEPS + 1 then
				if type(part) == "table" and (part.dust == true or (part.exp == true or part.glimmer == true)) then
					awardPartial[key] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }
				end
			end
		end
	end
	local daily = {}
	-- Pass 15 round 10: a non-table daily list is treated as empty.
	local dailyList = if type(s.daily) == "table" then s.daily else {}
	for index, slot in ipairs(dailyList) do
		-- Pass 14 round 20: a corrupt non-table daily slot is saved as a fresh blank slot.
		if type(slot) == "table" then
			daily[index] = { win = slot.win, have = slot.have, paid = slot.paid }
		else
			daily[index] = { win = 0, have = 0, paid = false }
		end
	end
	local talked = {}
	if type(s.talked) == "table" then
		for key, done in pairs(s.talked) do
			if done == true and type(key) == "string" and stepIndex(key) <= #STEPS then
				talked[key] = true
			end
		end
	end
	return {
		version = 1,
		step = s.step,
		accepted = s.accepted,
		awarded = awarded,
		breaks = s.breaks,
		stepBreaks = s.stepBreaks,
		taken = s.taken,
		cut = s.cut,
		bought = s.bought,
		dark = s.dark,
		earned = s.earned,
		pulls = s.pulls,
		kills = s.kills,
		lastDust = s.lastDust,
		daily = daily,
		sweepTier = s.sweepTier,
		awardPartial = awardPartial,
		npcDoneKey = if type(s.npcDoneKey) == "string" then s.npcDoneKey else "",
		talked = talked,
	}
end

local function finiteNumber(value, fallback)
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge then
		return fallback
	end
	return n
end

local function restore(player: Player, saved: any): any
	local s = blankState(player)
	if type(saved) ~= "table" then
		return s
	end
	s.step = math.clamp(math.floor(finiteNumber(saved.step, 1)), 1, #STEPS + 1)
	s.accepted = saved.accepted == true
	if type(saved.awardPartial) == "table" then
		s.awardPartial = {}
		for index, part in pairs(saved.awardPartial) do
			local i = tonumber(index)
			if type(i) == "number" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS + 1 and type(part) == "table" and (part.dust == true or (part.exp == true or part.glimmer == true)) then
				s.awardPartial[i] = { dust = part.dust == true, exp = (part.exp == true or part.glimmer == true) }
			end
		end
	end
	if type(saved.awarded) == "table" then
		for index, done in pairs(saved.awarded) do
			local i = tonumber(index)
			-- Pass 13 round 10: only a finite whole step index counts as awarded.
			if done and type(i) == "number" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS then
				s.awarded[i] = true
			end
		end
	end
	s.breaks = math.max(0, math.floor(finiteNumber(saved.breaks, 0)))
	s.stepBreaks = math.max(0, math.floor(finiteNumber(saved.stepBreaks, 0)))
	s.taken = math.max(0, math.floor(finiteNumber(saved.taken, 0)))
	s.cut = math.max(0, math.floor(finiteNumber(saved.cut, 0)))
	s.bought = saved.bought == true
	s.dark = math.max(0, math.floor(finiteNumber(saved.dark, 0)))
	s.earned = math.max(0, math.floor(finiteNumber(saved.earned, 0)))
	s.pulls = math.max(0, math.floor(finiteNumber(saved.pulls, 0)))
	s.kills = math.max(0, math.floor(finiteNumber(saved.kills, 0)))
	-- Pass 14 round 15: a negative saved lastDust is clamped to 0.
	s.lastDust = math.max(0, finiteNumber(saved.lastDust, s.lastDust))
	if type(saved.daily) == "table" then
		for index in ipairs(DAILY) do
			local slot = saved.daily[index]
			if type(slot) == "table" then
				s.daily[index].win = finiteNumber(slot.win, s.daily[index].win)
				s.daily[index].have = math.max(0, math.floor(finiteNumber(slot.have, 0)))
				s.daily[index].paid = slot.paid == true
			end
		end
	end
	if type(saved.sweepTier) == "string" then
		s.sweepTier = saved.sweepTier
	end
	if type(saved.npcDoneKey) == "string" then
		s.npcDoneKey = saved.npcDoneKey
	end
	if type(saved.talked) == "table" then
		for key, done in pairs(saved.talked) do
			if done == true and type(key) == "string" and stepIndex(key) <= #STEPS then
				s.talked[key] = true
			end
		end
	end
	return s
end

-- Old saves made before profile.guide existed still say what the player did. Use only real ownership
-- evidence, so a brand new profile starts at the first step while a returning one skips what it finished.
local function legacyKind(profile: any): string?
	if profile.tutorialDone == true or profile.firstRunDone == true then
		return "done"
	end
	if (tonumber(profile.pick) or 1) > 1 then
		return "pick"
	end
	-- Pass 3 round 13: a core in the bag is proof the player already took a core, so an old save
	-- resumes at CUT THE CORE instead of sending them back to TAKE THE CORE.
	if type(profile.cores) == "table" and #profile.cores > 0 then
		return "took"
	end
	-- Pass 5 round 17: a save round trip can turn core keys into strings, where #cores is 0.
	if type(profile.cores) == "table" then
		for _ in pairs(profile.cores) do
			return "took"
		end
	end
	local wallet = type(profile.wallet) == "table" and profile.wallet or {}
	for _, kind in ipairs({ "shards", "exp", "lumen" }) do
		if (tonumber(wallet[kind]) or 0) > 0 then
			return "played"
		end
	end
	local cards = type(profile.cards) == "table" and profile.cards or nil
	if cards and type(cards.met) == "table" then
		for id, met in pairs(cards.met) do
			if met == true and id ~= "mica" then
				return "played"
			end
		end
	end
	return nil
end

local function migrate(s, kind: string)
	if kind == "done" then
		s.step = #STEPS + 1
		s.accepted = true
		for index = 1, #STEPS do
			s.awarded[index] = true
		end
	elseif kind == "pick" then
		local pick = stepIndex("five_seams")
		s.step = pick
		s.accepted = false
		for index = 1, pick - 1 do
			s.awarded[index] = true
		end
	elseif kind == "took" then
		local cut = stepIndex("cut_core")
		s.step = cut
		s.accepted = false
		for index = 1, cut - 1 do
			s.awarded[index] = true
		end
	else
		local take = stepIndex("take_core")
		s.step = take
		s.accepted = false
		for index = 1, take - 1 do
			s.awarded[index] = true
		end
	end
end

local function stash(player: Player, s, saveNow: boolean)
	local profile, Save = profileOf(player)
	if not profile then
		return
	end
	profile.guide = snapshot(s)
	if saveNow and Save and type(Save.save) == "function" then
		pcall(function()
			Save.save(player)
		end)
	end
end

local function hasSavedGuide(profile: any): boolean
	-- Pass 50: a NaN or infinite saved step is not a real saved guide.
	return type(profile) == "table" and type(profile.guide) == "table" and type(profile.guide.step) == "number" and profile.guide.step == profile.guide.step and math.abs(profile.guide.step) ~= math.huge
end

local function hasProgress(s): boolean
	if type(s) ~= "table" then
		return false
	end
	return (tonumber(s.breaks) or 0) > 0 or (tonumber(s.taken) or 0) > 0 or (tonumber(s.cut) or 0) > 0
		or s.bought == true or (tonumber(s.dark) or 0) > 0 or (tonumber(s.pulls) or 0) > 0
end

-- Pass 55 target 4: a first-time hint talk is real progress and must survive a late profile or rejoin.
local function hasTalkMemory(s): boolean
	if type(s) ~= "table" then
		return false
	end
	if type(s.npcDoneKey) == "string" and s.npcDoneKey ~= "" then
		return true
	end
	if type(s.talked) == "table" then
		for key, done in pairs(s.talked) do
			if done == true and type(key) == "string" and stepIndex(key) <= #STEPS then
				return true
			end
		end
	end
	return false
end

local function record(player: Player)
	local s = state[player]
	if s then
		if loaded[player] then
			return s
		end
		local nowClock = os.clock()
		local nextTry = retryAt[player]
		if type(nextTry) == "number" and nowClock < nextTry then
			return s
		end
		-- Pass 49: Save may answer after PlayerAdded. Retry instead of keeping a blank step 1 cache.
		local pending = s
		local profile, Save = profileOf(player)
		if not profile then
			-- Pass 50: back off so a missing profile cannot block every tick.
			retryAt[player] = nowClock + RETRY_SECONDS
			return s
		end
		if hasSavedGuide(profile) then
			s = restore(player, profile.guide)
			-- Pass 55 target 4: keep first-time hint memory earned while the profile was loading.
			if type(pending.talked) == "table" then
				if type(s.talked) ~= "table" then
					s.talked = {}
				end
				for key, done in pairs(pending.talked) do
					if done == true and type(key) == "string" and stepIndex(key) <= #STEPS then
						s.talked[key] = true
					end
				end
			end
			if type(pending.npcDoneKey) == "string" and pending.npcDoneKey ~= "" then
				if (type(s.npcDoneKey) ~= "string" or s.npcDoneKey == "") and stepIndex(pending.npcDoneKey) == s.step then
					s.npcDoneKey = pending.npcDoneKey
				end
			end
		else
			local kind = legacyKind(profile)
			if kind then
				-- Pass 50: a fresh profile that answers mid-step keeps the step progress already earned.
				local migrated = blankState(player)
				migrate(migrated, kind)
				profile.guide = snapshot(migrated)
				s = migrated
			end
		end
		state[player] = s
		loaded[player] = true
		retryAt[player] = nil
		-- Pass 50: refresh the hint the old blank cache already drew.
		if publishPlayer then
			pcall(publishPlayer, player)
		end
		if type(profile) == "table" and (hasProgress(s) or hasTalkMemory(s)) then
			profile.guide = snapshot(s)
			-- Pass 55 target 4: save first-time hint memory now so a quick rejoin cannot replay it.
			if Save and type(Save.save) == "function" then
				pcall(function()
					Save.save(player)
				end)
			end
		end
		pcall(function()
			if setPromptsNow then
				setPromptsNow()
			end
		end)
		pcall(function()
			if advancePlayer then
				advancePlayer(player)
			end
		end)
		return s
	end
	local profile, _ = profileOf(player)
	if hasSavedGuide(profile) then
		s = restore(player, profile.guide)
		loaded[player] = true
		retryAt[player] = nil
	else
		s = blankState(player)
		if profile then
			local kind = legacyKind(profile)
			if kind then
				migrate(s, kind)
				profile.guide = snapshot(s)
			end
			loaded[player] = true
			retryAt[player] = nil
		else
			loaded[player] = false
		end
	end
	state[player] = s
	return s
end

-- ---------------------------------------------------------------- targets
local function trimText(value: any): string
	local ok, one = pcall(function()
		local text = string.gsub(tostring(value or ""), "%s+", " ")
		text = string.gsub(text, "^%s+", "")
		text = string.gsub(text, "%s+$", "")
		return text
	end)
	if not ok or type(one) ~= "string" then
		return ""
	end
	return one
end

local function normalizeNpcId(who: any): string
	if type(who) == "string" then
		local ok, one = pcall(function()
			local text = string.lower(trimText(who))
			text = string.gsub(text, "^person_", "")
			text = string.gsub(text, "^girl_", "")
			return text
		end)
		return if ok and type(one) == "string" then one else ""
	end
	if typeof(who) ~= "Instance" then
		return ""
	end
	local okAttr, attrId = pcall(function()
		return who:GetAttribute("PersonId")
	end)
	local id = if okAttr and type(attrId) == "string" and trimText(attrId) ~= "" then string.lower(trimText(attrId)) else ""
	if id ~= "" then
		return id
	end
	local okName, rawName = pcall(function()
		return who.Name
	end)
	if not okName or type(rawName) ~= "string" then
		return ""
	end
	local okOne, one = pcall(function()
		local text = string.lower(trimText(rawName))
		text = string.gsub(text, "^person_", "")
		text = string.gsub(text, "^girl_", "")
		return text
	end)
	return if okOne and type(one) == "string" then one else ""
end

local function npcNameFor(model: Instance, spec: any): string
	local okAttr, attrName = pcall(function()
		return model:GetAttribute("PersonName")
	end)
	if okAttr and type(attrName) == "string" and trimText(attrName) ~= "" then
		return trimText(attrName)
	end
	local id = normalizeNpcId(model)
	local known = if id ~= "" then NPC_NAMES[id] else nil
	if type(known) == "string" and known ~= "" then
		return known
	end
	if spec and type(spec.name) == "string" and trimText(spec.name) ~= "" then
		return trimText(spec.name)
	end
	return ""
end

local function npcDirFor(player: Player, target: Vector3): string
	local ch = player.Character
	local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)
	if not (root and root:IsA("BasePart")) then
		return "NEARBY"
	end
	local from = root.Position
	if not from then
		return "NEARBY"
	end
	local dx, dz = target.X - from.X, target.Z - from.Z
	local flat = math.sqrt(dx * dx + dz * dz)
	if flat < 0.5 then
		return "HERE"
	end
	local okFacing, lookX, lookZ, rightX, rightZ = pcall(function()
		local cf = root.CFrame
		local look, right = cf.LookVector, cf.RightVector
		return look.X, look.Z, right.X, right.Z
	end)
	if not okFacing or type(lookX) ~= "number" or type(lookZ) ~= "number" or type(rightX) ~= "number" or type(rightZ) ~= "number" then
		return "NEARBY"
	end
	local ahead = dx * lookX + dz * lookZ
	local side = dx * rightX + dz * rightZ
	if math.abs(ahead) >= math.abs(side) then
		return if ahead >= 0 then "AHEAD" else "BEHIND"
	end
	return if side >= 0 then "RIGHT" else "LEFT"
end

local function npcInfoFor(player: Player, spec: any)
	if type(spec) ~= "table" or type(spec.model) ~= "string" then
		return nil
	end
	local folk = workspace:FindFirstChild("TownFolk")
	local model = folk and folk:FindFirstChild(spec.model)
	if not model then
		return nil
	end
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel then
		return nil
	end
	local root = model:FindFirstChild("HumanoidRootPart") or model:FindFirstChild("Head") or model.PrimaryPart
	if not (root and root:IsA("BasePart")) then
		local okPivot, pivot = pcall(function()
			return model:GetPivot().Position
		end)
		if not okPivot or not pivot then
			return nil
		end
		root = nil
		local target = pivot
		local okFinite = type(target.X) == "number" and type(target.Y) == "number" and type(target.Z) == "number"
		if not okFinite then
			return nil
		end
		return { id = normalizeNpcId(model), name = npcNameFor(model, spec), target = target, dir = npcDirFor(player, target) }
	end
	local pos = root.Position
	if not pos or type(pos.X) ~= "number" or type(pos.Y) ~= "number" or type(pos.Z) ~= "number" then
		return nil
	end
	return { id = normalizeNpcId(model), name = npcNameFor(model, spec), target = pos, dir = npcDirFor(player, pos) }
end

local function npcHintFor(spec: any, info: any): string
	if not info or type(info.name) ~= "string" or info.name == "" then
		return ""
	end
	local where = if spec and type(spec.where) == "string" and spec.where ~= "" then spec.where else "TOWN"
	return "Talk to " .. info.name .. " at " .. where .. "."
end

local function npcMatches(who: any, spec: any): boolean
	if type(spec) ~= "table" then
		return false
	end
	local id = normalizeNpcId(who)
	if id == "" then
		return false
	end
	if id == spec.id then
		return true
	end
	return type(spec.model) == "string" and id == string.lower(spec.model)
end

local function seamSpot(player: Player): Vector3
	local ch = player.Character
	local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)
	if not (root and root:IsA("BasePart")) then root = nil end
	local from = SPAWN
	if root and root:IsA("BasePart") then
		local pos = root.Position
		if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			from = pos
		end
	end
	local best, bestDist = nil, math.huge
	local function consider(m)
		if typeof(m) ~= "Instance" or not m:IsA("Model") or m:GetAttribute("Spent") or m:GetAttribute("Pocket") then
			return
		end
		if m.Name == "StarterRock" then
			return
		end
		if m:GetAttribute("OreType") == nil and m:GetAttribute("Cavern") ~= true and type(m:GetAttribute("Grade")) ~= "string" then
			return
		end
		local okPivot, pos = pcall(function()
			return m:GetPivot().Position
		end)
		if okPivot and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			local d = (pos - from).Magnitude
			if d < bestDist then
				best, bestDist = pos, d
			end
		end
	end
	local nodes = workspace:FindFirstChild("BETA_Nodes")
	if nodes then
		for _, m in ipairs(nodes:GetChildren()) do consider(m) end
	end
	local ores = workspace:FindFirstChild("HG_Ores")
	if ores then
		for _, m in ipairs(ores:GetChildren()) do consider(m) end
	end
	return best or SPAWN + Vector3.new(0, 0, 4)
end

local function finite(value): boolean
	return type(value) == "number" and value == value and math.abs(value) ~= math.huge
end

local function starterSpot(): Vector3
	local nodes = workspace:FindFirstChild("BETA_Nodes")
	local rock = nodes and nodes:FindFirstChild("StarterRock")
	-- Pass 17 round 14: guard the rock IsA checks inside pcall.
	local okRockModel, isModel = pcall(function()
		return rock:IsA("Model")
	end)
	local okRockPart, isPart = pcall(function()
		return rock:IsA("BasePart")
	end)
	if rock and okRockModel and isModel then
		local ok, pos = pcall(function()
			return rock:GetPivot().Position
		end)
		if ok and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			return pos
		end
	elseif rock and okRockPart and isPart then
		local pos = rock.Position
		if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			return pos
		end
	end
	return Vector3.new(4006, 2, 812)
end

local function coreSpot(): Vector3
	local holder = workspace:FindFirstChild("WellmouthWayfinding") or workspace:FindFirstChild("VillageCavern")
	local core = holder and holder:FindFirstChild("GemCore")
	if not core then
		core = workspace:FindFirstChild("GemCore")
	end
	-- Pass 18 round 13: guard the core IsA check inside pcall.
	local okCore, isCore = pcall(function()
		return core:IsA("BasePart")
	end)
	if core and okCore and isCore then
		local pos = core.Position
		if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			return pos
		end
	end
	return CORE_SPOT
end

local function benchSpot(): Vector3
	local house = workspace:FindFirstChild("HG_CuttingHouse")
	local bench = house and house:FindFirstChild("Cutting bench")
	if bench and bench:IsA("BasePart") then
		local pos = bench.Position
		if pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then
			return pos
		end
	end
	return BENCH_SPOT
end

local function spotFor(player: Player, step): Vector3
	if step.spot == "starter" then
		return starterSpot()
	elseif step.spot == "core" then
		return coreSpot()
	elseif step.spot == "bench" then
		return benchSpot()
	elseif step.spot == "well" then
		return WELL_SPOT
	end
	return seamSpot(player)
end

-- ---------------------------------------------------------------- what the panel says
local function haveOf(s, step): number
	if step.key == "take_core" then
		return math.min(s.taken, step.goal)
	elseif step.key == "cut_core" then
		return math.min(s.cut, step.goal)
	elseif step.key == "first_seam" then
		return math.min(s.breaks, step.goal)
	elseif step.key == "five_seams" then
		return math.min(s.stepBreaks or 0, step.goal)
	elseif step.key == "buy_pick" then
		return math.min(if s.bought then 1 else 0, step.goal)
	elseif step.key == "first_girl" then
		return math.min(s.pulls, 1)
	end
	return 0
end

local function setIf(player: Player, name: string, value: any)
	if player:GetAttribute(name) ~= value then
		player:SetAttribute(name, value)
	end
end

local function publishDaily(player: Player)
	local s = record(player)
	local t = now()
	local reset = false
	-- Pass 16 round 14: guard a non-table daily list and non-table slot.
	if type(s.daily) ~= "table" then
		s.daily = {}
	end
	for index, task in ipairs(DAILY) do
		local slot = s.daily[index]
		if type(slot) ~= "table" then
			slot = { win = 0, have = 0, paid = false }
			s.daily[index] = slot
		end
		local win = math.floor(t / task.period)
		if slot.win ~= win then
			slot.win = win
			slot.have = 0
			slot.paid = false
			reset = true
		end
		local left = task.period - (t % task.period)
		setIf(player, "Q_D" .. index .. "_Text", task.title)
		setIf(player, "Q_D" .. index .. "_Prog", math.min(slot.have, task.goal) .. "/" .. task.goal)
		setIf(player, "Q_D" .. index .. "_Time", wordsLeft(left))
	end
	-- Pass 4 round 12: a new daily window is a real state change, so save it once.
	if reset then
		stash(player, s, true)
	end
end

-- Pass 57 target 3: two Guidance hints can want the same moment. Show the first now and queue
-- the second to show next after a clear gap, so hints never overlap and none is dropped.
local HINT_GAP_SECONDS = 3
local hintQueues: any = {}
local hintBusy: any = {}
local hintToken: any = {}

local function flushHint(player: Player)
	local queue = hintQueues[player]
	if type(queue) ~= "table" or #queue == 0 then
		hintBusy[player] = nil
		return
	end
	local text = table.remove(queue, 1)
	if #queue == 0 then
		hintQueues[player] = nil
	end
	hintBusy[player] = true
	local token = (hintToken[player] or 0) + 1
	hintToken[player] = token
	setIf(player, "Q_NpcHint", text)
	if not task or type(task.delay) ~= "function" then
		hintBusy[player] = nil
		return
	end
	task.delay(HINT_GAP_SECONDS, function()
		if hintToken[player] ~= token then
			return
		end
		if typeof(player) ~= "Instance" or not player.Parent then
			hintQueues[player] = nil
			hintBusy[player] = nil
			return
		end
		hintBusy[player] = nil
		flushHint(player)
	end)
end

local function queueHint(player: Player, text: string)
	if type(text) ~= "string" or text == "" then
		return
	end
	if hintBusy[player] and player:GetAttribute("Q_NpcHint") == text then
		return
	end
	local queue = hintQueues[player]
	if type(queue) == "table" then
		-- Pass 70: never queue the same hint twice in a row.
		for _, queued in ipairs(queue) do
			if queued == text then
				return
			end
		end
	end
	if type(queue) ~= "table" then
		queue = {}
		hintQueues[player] = queue
	end
	if not hintBusy[player] and #queue == 0 and player:GetAttribute("Q_NpcHint") == text then
		return
	end
	if hintBusy[player] then
		-- Pass 58 target 1: a third hint arriving inside the gap queues behind the rest, never drops.
		table.insert(queue, text)
		return
	end
	table.insert(queue, text)
	if not hintBusy[player] then
		flushHint(player)
	end
end

local function dropHintQueue(player: Player)
	hintQueues[player] = nil
	hintBusy[player] = nil
	hintToken[player] = (hintToken[player] or 0) + 1
end

-- Pass 58 target 1: a clear during the 3 second gap cancels the rest, including a pending task.
local function clearHint(player: Player)
	setIf(player, "Q_NpcHint", "")
	dropHintQueue(player)
end

-- Pass 59 target 3: a zone change keeps a valid queued hint in place and cancels clean when the
-- new zone makes those town hints wrong.
local HINT_ZONE_ATTRIBUTES = { "HG_CaveArea", "HG_Zone" }
local function hintZoneAllowed(player: Player): boolean
	local ok, allowed = pcall(function()
		if typeof(player) ~= "Instance" then
			return false
		end
		local area = player:GetAttribute("HG_CaveArea")
		if type(area) == "string" and area ~= "" then
			return false
		end
		local zone = player:GetAttribute("HG_Zone")
		if type(zone) == "string" and zone == "cavern" then
			return false
		end
		return true
	end)
	return ok and allowed == true
end
local function onHintZoneChanged(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	if not hintZoneAllowed(player) then
		clearHint(player)
	end
end
local function watchHintZone(player: Player)
	for _, attribute in ipairs(HINT_ZONE_ATTRIBUTES) do
		pcall(function()
			player:GetAttributeChangedSignal(attribute):Connect(function()
				onHintZoneChanged(player)
			end)
		end)
	end
end

local function publish(player: Player)
	local s = record(player)
	local step = STEPS[s.step]
	local chainDone = s.step > #STEPS
	setIf(player, "Q_Step", s.step)
	setIf(player, "Q_Daily", chainDone)
	if step then
		setIf(player, "Q_Title", step.title)
		setIf(player, "Q_Line", step.line)
		setIf(player, "Q_Prog", haveOf(s, step) .. " of " .. step.goal)
		setIf(player, "Q_Reward", step.rewardText or (if (step.exp or 0) > 0 then string.format("+%d Shards +%d EXP", step.reward or 0, step.exp) else ("+" .. (step.reward or 0) .. " Shards")))
		setIf(player, "Q_Accepted", s.accepted)
		setIf(player, "Q_Where", step.where)
		setIf(player, "Q_Beam", if s.accepted then step.beam else "")
		if step.spot == "shop" then
			setIf(player, "Q_Target", nil)
		else
			setIf(player, "Q_Target", spotFor(player, step))
		end
		setIf(player, "Q_State", if s.accepted then "step" else "offer")
		local npcSpec = NPC_HINTS[step.key]
		local npcInfo = npcInfoFor(player, npcSpec)
		local heard = s.accepted and type(s.talked) == "table" and s.talked[step.key] == true
					local npcDone = (type(s.npcDoneKey) == "string" and s.npcDoneKey == step.key) or heard
			if npcSpec and npcInfo and not npcDone then
				setIf(player, "Q_NpcId", npcSpec.id)
				setIf(player, "Q_NpcName", npcInfo.name)
				setIf(player, "Q_NpcWhere", npcSpec.where)
				setIf(player, "Q_NpcTarget", npcInfo.target)
				setIf(player, "Q_NpcDir", npcInfo.dir)
				queueHint(player, npcHintFor(npcSpec, npcInfo))
				setIf(player, "Q_NpcActive", true)
				setIf(player, "Q_NpcDone", false)
			else
				setIf(player, "Q_NpcId", "")
				setIf(player, "Q_NpcName", "")
				setIf(player, "Q_NpcWhere", "")
				setIf(player, "Q_NpcTarget", nil)
				setIf(player, "Q_NpcDir", "")
				setIf(player, "Q_NpcHint", "")
				clearHint(player)
				setIf(player, "Q_NpcActive", false)
				setIf(player, "Q_NpcDone", npcDone and npcSpec ~= nil and npcInfo ~= nil)
			end

	else
		setIf(player, "Q_Title", "FIELD WORK IS OPEN")
		setIf(player, "Q_Line", "Three tasks, each with its own timer.")
		setIf(player, "Q_Prog", #STEPS .. " of " .. #STEPS)
		setIf(player, "Q_Reward", "chain done")
		setIf(player, "Q_Accepted", true)
		setIf(player, "Q_Where", "")
		setIf(player, "Q_Beam", "")
		setIf(player, "Q_Target", WELL_SPOT)
		setIf(player, "Q_State", "done")
		setIf(player, "Q_NpcId", "")
		setIf(player, "Q_NpcName", "")
		setIf(player, "Q_NpcWhere", "")
		setIf(player, "Q_NpcTarget", nil)
		setIf(player, "Q_NpcDir", "")
		setIf(player, "Q_NpcHint", "")
		clearHint(player)
		setIf(player, "Q_NpcActive", false)
		setIf(player, "Q_NpcDone", false)
	end
	publishDaily(player)
end

publishPlayer = publish

local function canAccept(player: Player): boolean
	local s = state[player]
	if not s then
		return false
	end
	local step = STEPS[s.step]
	if step == nil then
		return false
	end
	if not s.accepted then
		return true
	end
	-- The starter step is active from the first spawn, not offered, so its quest givers stay open until the first rock is paid.
	return step.key == "first_seam" and not (s.awarded[1] == true)
end

local function setPrompts()
	local open = false
	local offered = false
	for _, player in ipairs(Players:GetPlayers()) do
		if canAccept(player) then
			open = true
			local s = state[player]
			local step = s and STEPS[s.step]
			if not (s and s.accepted and step and step.key == "first_seam") then
				offered = true
			end
		end
	end
	local action = if open and not offered then "Quest active" else "Accept quest"
	for index = #prompts, 1, -1 do
		local prompt = prompts[index]
		if not prompt.Parent then
			-- Pass 52 round 22: drop the dead prompt from the wired table too.
			wired[prompt] = nil
			table.remove(prompts, index)
		else
			prompt.Enabled = open
			prompt.ActionText = action
		end
	end
end

setPromptsNow = setPrompts

local function reportLine(player: Player): string
	local s = record(player)
	local step = STEPS[s.step]
	local head
	if step then
		head = string.format("step %d/%d %s %d of %d %s", s.step, #STEPS, step.key, haveOf(s, step), step.goal,
			if s.accepted then "accepted" else "offered")
	else
		head = "chain finished " .. #STEPS .. "/" .. #STEPS
	end
	local bits = {}
	for index, task in ipairs(DAILY) do
		local slot = s.daily[index]
		local left = task.period - (now() % task.period)
		table.insert(bits, string.format("%s %d/%d %s%s", task.key, math.min(slot.have, task.goal), task.goal,
			wordsLeft(left), if slot.paid then " paid" else ""))
	end
	return string.format("[Guide] %s | %s | counts breaks=%d Shards=%d pulls=%d kills=%d", player.Name, head,
		s.breaks, s.earned, s.pulls, s.kills)
		.. " | " .. table.concat(bits, " | ")
end

-- ---------------------------------------------------------------- advancing
local function award(player: Player, s, index: number): boolean
	local step = STEPS[index]
	if s.awarded[index] then
		return true
	end
	-- Pass 6 round 14: pay the rewards before marking the step awarded. A refused reward leaves the
	-- step unpaid and advance stops so the next event retries it; paid parts are remembered so a
	-- retry after a half-paid step never pays the same part twice.
	local partial = type(s.awardPartial) == "table" and type(s.awardPartial[index]) == "table" and s.awardPartial[index] or {}
	local allPaid = true
	local well = deepWell()
	if (step.reward or 0) > 0 and not partial.dust then
		if not well then
			-- Pass 7 round 6: no DeepWell means the Shards reward is still owed, so the step stays unpaid.
			allPaid = false
			print(string.format("[Guide] %s step %d %s has no DeepWell for its Shards reward, will retry", player.Name, index, step.key))
		else
			local beforeDust = tonumber(player:GetAttribute(DUST_ATTR)) or s.lastDust or 0
			-- Pass 13 round 13: a non-finite beforeDust cannot measure a real reward increase.
			if not finiteNumber(beforeDust, nil) then
				beforeDust = finiteNumber(s.lastDust, 0)
			end
			local ok, total = pcall(function()
				return well.addDust(player, step.reward)
			end)
			if ok and type(total) == "number" and total > beforeDust then
				partial.dust = true
				s.lastDust = player:GetAttribute(DUST_ATTR) or total
				print(string.format("[Guide] %s step %d %s paid %d Shards, Shards now %d", player.Name, index, step.key, step.reward, total))
			else
				allPaid = false
				print(string.format("[Guide] %s step %d %s Shards reward failed, will retry", player.Name, index, step.key))
			end
		end
	end
	if step.exp then
		if not partial.exp then
			local ok, Wallet = pcall(function()
				return require(script.Parent:WaitForChild("Wallet"))
			end)
			if ok and Wallet then
				local wok, result = pcall(function()
					return Wallet.add(player, "exp", step.exp, "guide step " .. tostring(index))
				end)
				if wok and result ~= false and result ~= nil then
					partial.exp = true
				else
					allPaid = false
					print(string.format("[Guide] %s step %d %s EXP reward failed, will retry", player.Name, index, step.key))
				end
			else
				-- A missing or unloadable Wallet leaves the EXP reward owed.
				allPaid = false
				print(string.format("[Guide] %s step %d %s has no Wallet for its EXP reward, will retry", player.Name, index, step.key))
			end
		end
	end
	if not allPaid then
		if next(partial) then
			if type(s.awardPartial) ~= "table" then
				s.awardPartial = {}
			end
			s.awardPartial[index] = partial
			stash(player, s, true)
		end
		return false
	end
	if type(s.awardPartial) == "table" then
		s.awardPartial[index] = nil
		if next(s.awardPartial) == nil then
			s.awardPartial = nil
		end
	end
	s.awarded[index] = true
	return true
end

local function advance(player: Player)
	local s = record(player)
	local moved = false
	while true do
		local step = STEPS[s.step]
		if not step then
			break
		end
		if haveOf(s, step) < step.goal then
			break
		end
		if not s.accepted then
			break
		end
		if not award(player, s, s.step) then
			print("[Guide] " .. player.Name .. " reward pending for step " .. tostring(s.step) .. " " .. step.key .. ", advance paused")
			break
		end
		print("[Guide] " .. player.Name .. " finished step " .. s.step .. " " .. step.key .. " | " .. reportLine(player))
		s.step += 1
		moved = true
		if s.step <= #STEPS and STEPS[s.step].key == "five_seams" then
			s.stepBreaks = 0
		end
		if s.step > #STEPS then
			print("[Guide] " .. player.Name .. " finished the opening chain | " .. reportLine(player))
			break
		end
		s.accepted = false
	end
	if moved then
		-- Pass 48: a new step starts with a fresh NPC hint, never the previous step's done flag.
		s.npcDoneKey = ""
		stash(player, s, true)
	end
	setPrompts()
	publish(player)
end

advancePlayer = advance

-- Pass 48: called by NpcTalk when a talk finishes, even while the guidance card is hidden.
-- The server clears the hint for the current step only when the named NPC matches, and
-- publishes straight away so a talk that ends mid-step never leaves a stale hint behind.
function Guidance.talkDone(player: Player, who: any): boolean
	-- Pass 52 round 23: ignore a talk without a real player before touching state.
	if typeof(player) ~= "Instance" then
		return false
	end
	local s = record(player)
	local step = STEPS[s.step]
	if not step then
		return false
	end
	-- Pass 51: remember the talk for every step that names this NPC, even a later step.
	local remembered = false
	if type(s.talked) ~= "table" then
		s.talked = {}
	end
	for key, hint in pairs(NPC_HINTS) do
		if npcMatches(who, hint) and s.talked[key] ~= true then
			s.talked[key] = true
			remembered = true
		end
	end
	if remembered then
		stash(player, s, true)
	end
	local spec = NPC_HINTS[step.key]
	if not spec or not npcMatches(who, spec) then
		return false
	end
	-- Pass 49: an offered step still needs its hint after the talk; accepting is a separate press.
	if not s.accepted then
		return false
	end
	if s.npcDoneKey == step.key then
		return false
	end
	s.npcDoneKey = step.key
	stash(player, s, true)
	publish(player)
	return true
end

function Guidance.accept(player: Player)
	-- Pass 52 round 24: ignore a quest accept prompt without a real player.
	if typeof(player) ~= "Instance" then
		return false
	end
	local s = record(player)
	local step = STEPS[s.step]
	if not step then
		return false
	end
	if s.accepted then
		if step.key == "first_seam" and not (s.awarded[1] == true) then
			-- Pass 70: the already-active refusal shows once per step, not on every press.
			if acceptNudge[player] ~= step.key then
				acceptNudge[player] = step.key
				player:SetAttribute("BETA_Toast", "Quest already active: " .. tostring(step.title))
				player:SetAttribute("BETA_ToastAt", os.clock())
			end
		end
		return false
	end
	s.accepted = true
	acceptNudge[player] = nil
	stash(player, s, true)
	setPrompts()
	player:SetAttribute("BETA_Toast", "Quest accepted: " .. step.title)
	player:SetAttribute("BETA_ToastAt", os.clock())
	print(string.format("[Guide] %s accepted step %d %s", player.Name, s.step, step.key))
	publish(player)
	advance(player)
	return true
end

-- ---------------------------------------------------------------- the events the counts follow
function Guidance.seamBroke(player: Player, tier: string)
	local s = record(player)
	s.breaks += 1
	local index, task = 1, DAILY[1]
	-- Pass 16 round 15: guard a non-table daily list and non-table slot.
	if type(s.daily) ~= "table" then
		s.daily = {}
	end
	local slot = s.daily[index]
	if type(slot) ~= "table" then
		slot = { win = math.floor(now() / task.period), have = 0, paid = false }
		s.daily[index] = slot
	end
	local win = math.floor(now() / task.period)
	local changed = false
	if slot.win ~= win then
		slot.win = win
		slot.have = 0
		slot.paid = false
		changed = true
	end
	if s.step > #STEPS then
		slot.have += 1
		changed = true
	end
	local step = STEPS[s.step]
	if step and step.key == "five_seams" then
		s.stepBreaks = (s.stepBreaks or 0) + 1
		changed = true
	end
	if tier == "node" then
		local task3 = DAILY[3]
		local slot3 = s.daily[3]
		if type(slot3) ~= "table" then
			slot3 = { win = math.floor(now() / task3.period), have = 0, paid = false }
			s.daily[3] = slot3
		end
		local win3 = math.floor(now() / task3.period)
		if slot3.win ~= win3 then
			slot3.win = win3
			slot3.have = 0
			slot3.paid = false
			changed = true
		end
		if s.step > #STEPS and slot3.have < 1 then
			slot3.have = 1
			changed = true
		end
	end
	if changed then
		stash(player, s, true)
	end
	advance(player)
end

function Guidance.coreTaken(player: Player)
	local s = record(player)
	s.taken += 1
	stash(player, s, true)
	local step = STEPS[s.step]
	if not step or step.key ~= "take_core" then
		return false
	end
	s.accepted = true
	print(string.format("[Guide] %s took a core, %d of %d", player.Name, math.min(s.taken, step.goal), step.goal))
	advance(player)
	return true
end

function Guidance.coreCut(player: Player)
	local s = record(player)
	s.cut += 1
	stash(player, s, true)
	local step = STEPS[s.step]
	if not step or step.key ~= "cut_core" then
		return false
	end
	s.accepted = true
	print(string.format("[Guide] %s cut a core, %d of %d", player.Name, math.min(s.cut, step.goal), step.goal))
	advance(player)
	return true
end

function Guidance.creatureDown(player: Player)
	local s = record(player)
	s.kills += 1
	-- Pass 17 round 15: guard a non-table daily list and slot like publishDaily.
	if type(s.daily) ~= "table" then
		s.daily = {}
	end
	local task = DAILY[2]
	local slot = s.daily[2]
	if type(slot) ~= "table" then
		slot = { win = math.floor(now() / task.period), have = 0, paid = false }
		s.daily[2] = slot
	end
	local win = math.floor(now() / task.period)
	local changed = false
	if slot.win ~= win then
		slot.win = win
		slot.have = 0
		slot.paid = false
		changed = true
	end
	if s.step > #STEPS then
		slot.have += 1
		changed = true
	end
	if changed then
		stash(player, s, true)
	end
	publish(player)
end

local function sweepCheck(player: Player)
	local s = record(player)
	if s.step <= #STEPS then
		return
	end
	local total, spent = {}, {}
	local seen = {}
	local function note(m)
		-- Pass 13 round 12: refuse a non-Instance seam entry before calling IsA.
		if typeof(m) ~= "Instance" then
			return
		end
		if seen[m] or not m:IsA("Model") then
			return
		end
		if m:GetAttribute("Pocket") then
			return
		end
		local tier = m:GetAttribute("SeamTier")
		if type(tier) == "string" then
			seen[m] = true
			total[tier] = (total[tier] or 0) + 1
			if m:GetAttribute("Spent") then
				spent[tier] = (spent[tier] or 0) + 1
			end
		end
	end
	local gotAll = false
	local okSeams, SeamList = pcall(function()
		return require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))
	end)
	if okSeams and SeamList and type(SeamList.all) == "function" then
		local okAll, entries = pcall(SeamList.all)
		if okAll and type(entries) == "table" then
			gotAll = true
			for _, entry in ipairs(entries) do
				-- Pass 14 round 16: only a table seam entry can carry a model field.
				local item = entry
				if type(entry) == "table" then
					item = entry.model or entry
				end
				note(item)
			end
		end
	end
	if not gotAll then
		local nodes = workspace:FindFirstChild("BETA_Nodes")
		if not nodes then
			return
		end
		for _, m in ipairs(nodes:GetChildren()) do
			-- Pass 15 round 19: guard fallback node IsA inside pcall.
			local okM, isModel = pcall(function()
				return m:IsA("Model")
			end)
			if okM and isModel and m:GetAttribute("Cavern") then
				note(m)
			end
		end
	end
	for tier, count in pairs(total) do
		if count >= 3 and (spent[tier] or 0) >= count then
			-- Pass 17 round 16: guard a non-table daily list and slot.
			if type(s.daily) ~= "table" then
				s.daily = {}
			end
			local slot = s.daily[3]
			local task = DAILY[3]
			if type(slot) ~= "table" then
				slot = { win = math.floor(now() / task.period), have = 0, paid = false }
				s.daily[3] = slot
			end
			local win = math.floor(now() / task.period)
			local changed = false
			if slot.win ~= win then
				slot.win = win
				slot.have = 0
				slot.paid = false
				changed = true
			end
			if slot.have < 1 then
				slot.have = 1
				s.sweepTier = tier
				changed = true
				print(string.format("[Guide] %s cleared every seam in %s (%d seams)", player.Name, tier, count))
			end
			if changed then
				stash(player, s, true)
			end
			return
		end
	end
end

local function payDaily(player: Player)
	local s = record(player)
	local paid = false
	local well = deepWell()
	if not well then
		-- no well means no payout yet; leave completed slots unpaid so the next tick pays once.
		return
	end
	for index, task in ipairs(DAILY) do
		local slot = s.daily[index]
		if not slot.paid and slot.have >= task.goal then
			local beforeDust = tonumber(player:GetAttribute(DUST_ATTR)) or s.lastDust or 0
			-- Pass 13 round 14: a non-finite beforeDust cannot measure a real reward increase.
			if not finiteNumber(beforeDust, nil) then
				beforeDust = finiteNumber(s.lastDust, 0)
			end
			local ok, total = pcall(function()
				return well.addDust(player, task.reward)
			end)
			if ok and type(total) == "number" and total > beforeDust then
				slot.paid = true
				paid = true
				s.lastDust = player:GetAttribute(DUST_ATTR) or total
				if (task.exp or 0) > 0 then
					pcall(function()
						local Wallet = require(script.Parent:WaitForChild("Wallet"))
						Wallet.add(player, "exp", task.exp, "field work " .. tostring(task.key))
					end)
				end
				print(string.format("[Guide] %s finished field work %s, paid %d Shards + %d EXP, Shards now %d", player.Name, task.key, task.reward, task.exp or 0, total))
			else
				print(string.format("[Guide] %s field work %s reward failed, will retry", player.Name, task.key))
			end
		end
	end
	if paid then
		stash(player, s, true)
	end
end

-- ---------------------------------------------------------------- quest givers
local function attach(inst: Instance?, label: string)
	-- Pass 12 round 14: reject a non-Instance target before reading children.
	if not inst or typeof(inst) ~= "Instance" then
		return nil
	end
	local prompt = nil
	local children = {}
	for _, child in ipairs(inst:GetChildren()) do
		table.insert(children, child)
	end
	for _, child in ipairs(children) do
		if child.Name == "QuestPrompt" then
			-- Pass 17 round 17: guard the child IsA check inside pcall.
			local okChild, isChild = pcall(function()
				return child:IsA("ProximityPrompt")
			end)
			if okChild and isChild and prompt == nil then
				prompt = child
			else
				child:Destroy()
			end
		end
	end
	if prompt then
		prompt.ActionText = "Accept quest"
		prompt.ObjectText = label
		prompt.HoldDuration = 0
		prompt.RequiresLineOfSight = false
		prompt.MaxActivationDistance = 9
		pcall(function() prompt.Priority = 10 end)
		pcall(function() prompt.Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton end)
		prompt.KeyboardKeyCode = Enum.KeyCode.G
		prompt.Enabled = false
		if not wired[prompt] then
			wired[prompt] = true
			prompt.Triggered:Connect(function(player)
				Guidance.accept(player)
			end)
		end
		if table.find(prompts, prompt) == nil then
			table.insert(prompts, prompt)
		end
		return prompt
	end
	prompt = Instance.new("ProximityPrompt")
	prompt.Name = "QuestPrompt"
	prompt.ActionText = "Accept quest"
	prompt.ObjectText = label
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 9
	-- Pass 19 round 18: outrank NpcTalk's default-priority Talk prompt so E opens Accept quest first.
	pcall(function() prompt.Priority = 10 end)
	-- Fault 5 (Studio Play): the shopkeeper quest prompt hid the talk prompt. OnePerButton shows
	-- both prompts for different keys (G for the quest, E for talk).
	pcall(function() prompt.Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton end)
	prompt.RequiresLineOfSight = false
	prompt.KeyboardKeyCode = Enum.KeyCode.G
	prompt.Enabled = false
	prompt.Parent = inst
	wired[prompt] = true
	prompt.Triggered:Connect(function(player)
		Guidance.accept(player)
	end)
	if table.find(prompts, prompt) == nil then
		table.insert(prompts, prompt)
	end
	return prompt
end

local function bodyOf(model: Instance?): Instance?
	-- Pass 12 round 15: reject a non-Instance model before IsA.
	if not model or typeof(model) ~= "Instance" then
		return nil
	end
	if model:IsA("BasePart") then
		return model
	end
	local root = model:FindFirstChild("HumanoidRootPart")
	if root and root:IsA("BasePart") then
		return root
	end
	local head = model:FindFirstChild("Head")
	if head and head:IsA("BasePart") then
		return head
	end
	return nil
end

local function boardPad(board: Instance?, post: Instance?): Instance?
	if not (board and board:IsA("BasePart")) then
		return nil
	end
	-- Pass 12 round 17: validate board and post positions before placing the tap pad.
	local bpos = board.Position
	if not bpos or type(bpos.X) ~= "number" or type(bpos.Y) ~= "number" or type(bpos.Z) ~= "number"
		or bpos.X ~= bpos.X or bpos.Y ~= bpos.Y or bpos.Z ~= bpos.Z
		or math.abs(bpos.X) == math.huge or math.abs(bpos.Y) == math.huge or math.abs(bpos.Z) == math.huge then
		return nil
	end
	local y = 3.0
	if post and post:IsA("BasePart") then
		local ppos = post.Position
		local psize = post.Size
		local postY = ppos and ppos.Y
		local sizeY = psize and psize.Y
		if type(postY) == "number" and postY == postY and math.abs(postY) ~= math.huge
			and type(sizeY) == "number" and sizeY == sizeY and math.abs(sizeY) ~= math.huge then
			y = postY - sizeY / 2 + 0.6
		end
	end
	local old = workspace:FindFirstChild("QuestBoardTap")
	if old then
		old:Destroy()
	end
	-- Pass 13 round 19: reject a pad Z that overflows to infinity.
	local padZ = bpos.Z + 4.4
	if type(padZ) ~= "number" or padZ ~= padZ or math.abs(padZ) == math.huge then
		return nil
	end
	local pad = Instance.new("Part")
	pad.Name = "QuestBoardTap"
	pad.Size = Vector3.new(7, 1.2, 3)
	pad.Anchored = true
	pad.CanCollide = false
	pad.CanQuery = true
	pad.CanTouch = false
	pad.Color = Color3.fromRGB(228, 178, 106)
	pad.Material = Enum.Material.WoodPlanks
	pad.Position = Vector3.new(bpos.X, y, padZ)
	pad.Parent = workspace
	return pad
end

local function buildGivers()
	if builtGivers then
		return
	end
	local holder = workspace:FindFirstChild("WellmouthWayfinding") or workspace:FindFirstChild("VillageCavern")
	local way = holder
	if holder and holder.Name == "VillageCavern" then
		way = holder:FindFirstChild("Wayfinding")
	end
	local board = way and way:FindFirstChild("Quest marker")
	local post = way and way:FindFirstChild("Quest post")
	local folk = workspace:FindFirstChild("TownFolk")
	local marlow = folk and folk:FindFirstChild("Person_shopkeeper")
	local sedge = folk and folk:FindFirstChild("Person_well_keeper")
	local bram = folk and folk:FindFirstChild("Person_smith")
	local boardReady = board ~= nil and board:IsA("BasePart")
	local allHere = boardReady and marlow ~= nil and sedge ~= nil and bram ~= nil
	local boardHost = bodyOf(board) or bodyOf(post) or boardPad(board, post)
	local count = 0
	for _, spec in ipairs({
		{ boardHost, "Quest board" },
		{ bodyOf(marlow), "Villager" },
		{ bodyOf(sedge), "Villager" },
		{ bodyOf(bram), "Villager" },
	}) do
		if attach(spec[1], spec[2]) then
			count += 1
		end
	end
	builtGivers = allHere and count > 0
	print(string.format("[Guide] %d quest givers ready", count))
end

-- ---------------------------------------------------------------- the loop
local function tick()
	for _, player in ipairs(Players:GetPlayers()) do
		local s = record(player)
		local dust = player:GetAttribute(DUST_ATTR)
		if type(dust) == "number" and dust == dust and dust ~= math.huge and dust ~= -math.huge then
			if dust > s.lastDust then
				s.earned += dust - s.lastDust
			end
			s.lastDust = dust
		end
		local pulls = player:GetAttribute(PULL_ATTR)
		if type(pulls) == "number" and pulls == pulls and pulls ~= math.huge and pulls ~= -math.huge then
			if pulls >= 0 then
				pulls = math.floor(pulls)
				s.pulls = pulls
			end
		end
					local pick = player:GetAttribute("BETA_Pick")
			if type(pick) == "number" and pick >= 2 then
				-- Pass 20 round 15: an infinite pick count must not complete the buy step.
				if pick == pick and pick ~= math.huge and pick ~= -math.huge then
					s.bought = true
					-- Pass 3 round 10: buying the pickaxe in SHOP completes the step even when the offer was
					-- still open, so the player does not have to walk back to a giver and accept a done step.
					local boughtStep = STEPS[s.step]
					if boughtStep and boughtStep.key == "buy_pick" and not s.accepted then
						s.accepted = true
						stash(player, s, true)
					end
				end
			end
		local ch = player.Character
		-- Pass 14 round 17: only an Instance character can be searched for the root.
		if ch ~= nil and typeof(ch) ~= "Instance" then
			ch = nil
		end
		local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)
		local rootY = nil
		if root and root:IsA("BasePart") then
			local pos = root.Position
			if pos and type(pos.Y) == "number" and pos.Y == pos.Y and math.abs(pos.Y) ~= math.huge then
				rootY = pos.Y
			end
		end
		sweepCheck(player)
		advance(player)
		payDaily(player)
		publish(player)
	end
end

function Guidance.report(player: Player?): string
	if player then
		return reportLine(player)
	end
	local bits = {}
	for _, p in ipairs(Players:GetPlayers()) do
		table.insert(bits, reportLine(p))
	end
	return table.concat(bits, "\n")
end

local started = false

function Guidance.start()
	if started then
		return
	end
	started = true
	Players.PlayerAdded:Connect(function(player)
		-- Pass 52 round 21: a bad join callback cannot throw red into the server Output.
		pcall(function()
			record(player)
			publish(player)
			watchHintZone(player)
			setPrompts()
		end)
	end)
	Players.PlayerRemoving:Connect(function(player)
		-- Pass 52 round 21: a leaving player always clears its tables even when prompts fail.
		pcall(function()
			state[player] = nil
			loaded[player] = nil
			retryAt[player] = nil
			acceptNudge[player] = nil
		end)
		pcall(setPrompts)
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		record(player)
		publish(player)
		watchHintZone(player)
	end
	task.spawn(function()
		for _ = 1, 40 do
			buildGivers()
			if builtGivers then
				break
			end
			task.wait(0.5)
		end
		setPrompts()
	end)
	task.spawn(function()
		while true do
			task.wait(0.5)
			pcall(tick)
		end
	end)
	print("[Guide] guidance started, " .. #STEPS .. " chain steps, " .. #DAILY .. " field tasks")
end

return Guidance
