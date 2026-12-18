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
		line = "Swing the glowing rock three times.",
		goal = 1,
		reward = 250,
		glimmer = 20,
		beam = "",
		where = "THE GLOWING ROCK",
		spot = "starter",
	},
	{
		key = "take_core",
		title = "TAKE THE CORE",
		line = "Tap TAKE on the floating core.",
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
		line = "Hold CUT at the town bench.",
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
		line = "Buy the Stone Pickaxe in SHOP for 250 Shards + 20 Glimmer.",
		goal = 1,
		reward = 25,
		beam = "",
		where = "THE SHOP",
		spot = "shop",
	},
	{
		key = "five_seams",
		title = "BREAK FIVE SEAMS",
		line = "Break five real seams with it.",
		goal = 5,
		reward = 15,
		beam = "mine",
		where = "THE SEAM",
		spot = "seam",
	},
	{
		key = "dark_tier",
		title = "GO DOWN TO DARK BASALT",
		line = "Follow the violet beam to the mine mouth, then the stair.",
		goal = 1,
		reward = 20,
		beam = "mine",
		where = "DARK BASALT",
		spot = "dark",
	},
	{
		key = "first_girl",
		title = "PULL YOUR FIRST GIRL",
		line = "Stand at the Deep Well and pull. She fights beside you.",
		goal = 1,
		reward = 30,
		beam = "well",
		where = "THE DEEP WELL",
		spot = "well",
	},
}

-- Field work, open after the chain. Each task resets on its own timer and never punishes a miss.
local DAILY = {
	{ key = "seams", title = "BREAK 20 SEAMS", goal = 20, reward = 40, period = 15 * 60 },
	{ key = "beasts", title = "DEFEAT 3 CREATURES", goal = 3, reward = 30, period = 20 * 60 },
	{ key = "sweep", title = "CLEAR A WHOLE TIER", goal = 1, reward = 60, period = 30 * 60 },
}

-- Map places carry HG_Beta_PlaceInfo.MapKey; BETA has no MapKey so it keeps its own spots.
local placeInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
local mapKeyValue = placeInfo and placeInfo:FindFirstChild("MapKey")
local MAP_KEY = if mapKeyValue and mapKeyValue:IsA("StringValue") then mapKeyValue.Value else "BETA"
local IS_LM = MAP_KEY == "LostMeridian" or game.PlaceId == 86033568702773
local IS_HL = MAP_KEY == "HollowLanterns" or game.PlaceId == 107283362385679
local SPAWN = if IS_LM then Vector3.new(0, 3, 2) elseif IS_HL then Vector3.new(0, 3, 10) else Vector3.new(4000, 0, 812)
local DARK_SPOT = if IS_LM then Vector3.new(70, -216, -640) elseif IS_HL then Vector3.new(-250, -279, -760) else Vector3.new(4360, -73, 1010)
local WELL_SPOT = if IS_LM then Vector3.new(-22, -29.8, -171) elseif IS_HL then Vector3.new(0, 5, 10) else Vector3.new(4240, 6, 800)
local CORE_SPOT = Vector3.new(4006, 2.5, 813.2)
local BENCH_SPOT = Vector3.new(4148, 5.4, 764)

-- Lost Meridian quest wording from map audit round 2.
if IS_LM then
	for _, step in ipairs(STEPS) do
		if step.key == "dark_tier" then
			step.title = "GO DOWN TO THE SUNKEN SHRINE"
			step.line = "Follow the violet beam through the Tide Vault and down the shaft."
			step.where = "THE SUNKEN SHRINE"
		elseif step.key == "first_girl" then
			step.line = "Stand at the Deep Well in the Tide Vault and pull. She fights beside you."
		end
	end
end

local state = {}   -- player -> one record of counts and step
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
				if type(part) == "table" and (part.dust == true or part.glimmer == true) then
					awardPartial[key] = { dust = part.dust == true, glimmer = part.glimmer == true }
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
			if type(i) == "number" and i == i and math.abs(i) ~= math.huge and i == math.floor(i) and i >= 1 and i <= #STEPS + 1 and type(part) == "table" and (part.dust == true or part.glimmer == true) then
				s.awardPartial[i] = { dust = part.dust == true, glimmer = part.glimmer == true }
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
	for _, kind in ipairs({ "shards", "glimmer", "lumen" }) do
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

local function record(player: Player)
	local s = state[player]
	if s then
		return s
	end
	local profile, _ = profileOf(player)
	if profile and type(profile.guide) == "table" then
		s = restore(player, profile.guide)
	else
		s = blankState(player)
		if profile then
			local kind = legacyKind(profile)
			if kind then
				migrate(s, kind)
				profile.guide = snapshot(s)
			end
		end
	end
	state[player] = s
	return s
end

-- ---------------------------------------------------------------- targets
local function seamSpot(player: Player): Vector3
	local nodes = workspace:FindFirstChild("BETA_Nodes") or workspace:FindFirstChild("HG_Ores")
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
	if nodes then
		for _, m in ipairs(nodes:GetChildren()) do
			-- Pass 16 round 16: guard the node IsA inside pcall.
			local okM, isModel = pcall(function()
				return m:IsA("Model")
			end)
			if okM and isModel and m:GetAttribute("Cavern") and not m:GetAttribute("Spent") and not m:GetAttribute("Pocket") then
				local tier = m:GetAttribute("SeamTier")
				if tier ~= "vault" then
					-- Pass 13 round 11: read the node pivot inside pcall and accept only a finite position.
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
			end
		end
	end
	if IS_LM then
		return best or Vector3.new(40, 4, -15)
	end
	return best or SPAWN + Vector3.new(0, 0, 4)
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
	if IS_LM or IS_HL then
		return SPAWN + Vector3.new(0, 0, 4)
	end
	return Vector3.new(4006, 2, 812)
end

local function coreSpot(): Vector3
	local holder = workspace:FindFirstChild("VillageCavern")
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
	if IS_LM or IS_HL then
		return SPAWN + Vector3.new(0, 0, 4)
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
	if IS_LM or IS_HL then
		return SPAWN + Vector3.new(0, 0, 4)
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
	elseif step.spot == "dark" then
		return DARK_SPOT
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
	elseif step.key == "dark_tier" then
		return math.min(s.dark, 1)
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
		setIf(player, "Q_Reward", step.rewardText or ("+" .. step.reward .. " Shards"))
		setIf(player, "Q_Accepted", s.accepted)
		setIf(player, "Q_Where", step.where)
		setIf(player, "Q_Beam", if s.accepted then step.beam else "")
		if step.spot == "shop" then
			setIf(player, "Q_Target", nil)
		else
			setIf(player, "Q_Target", spotFor(player, step))
		end
		setIf(player, "Q_State", if s.accepted then "step" else "offer")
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
	end
	publishDaily(player)
end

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
			table.remove(prompts, index)
		else
			prompt.Enabled = open
			prompt.ActionText = action
		end
	end
end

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
	if step.glimmer then
		if not partial.glimmer then
			local ok, Wallet = pcall(function()
				return require(script.Parent:WaitForChild("Wallet"))
			end)
			if ok and Wallet then
				local wok, result = pcall(function()
					return Wallet.add(player, "glimmer", step.glimmer, "guide step " .. tostring(index))
				end)
				if wok and result ~= false and result ~= nil then
					partial.glimmer = true
				else
					allPaid = false
					print(string.format("[Guide] %s step %d %s Glimmer reward failed, will retry", player.Name, index, step.key))
				end
			else
				-- Pass 7 round 7: a missing or unloadable Wallet leaves the Glimmer reward owed.
				allPaid = false
				print(string.format("[Guide] %s step %d %s has no Wallet for its Glimmer reward, will retry", player.Name, index, step.key))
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
		stash(player, s, true)
	end
	setPrompts()
	publish(player)
end

function Guidance.accept(player: Player)
	local s = record(player)
	local step = STEPS[s.step]
	if not step then
		return false
	end
	if s.accepted then
		-- Pass 18 round 14: the starter step is active from spawn; pressing a giver says it is already active.
		if step.key == "first_seam" and not (s.awarded[1] == true) then
			player:SetAttribute("BETA_Toast", "Quest already active: " .. tostring(step.title))
			player:SetAttribute("BETA_ToastAt", os.clock())
		end
		return false
	end
	s.accepted = true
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
	if changed then
		stash(player, s, true)
	end
	advance(player)
end

function Guidance.coreTaken(player: Player)
	local s = record(player)
	local step = STEPS[s.step]
	if not step or step.key ~= "take_core" then
		return false
	end
	s.accepted = true
	s.taken += 1
	print(string.format("[Guide] %s took a core, %d of %d", player.Name, math.min(s.taken, step.goal), step.goal))
	advance(player)
	return true
end

function Guidance.coreCut(player: Player)
	local s = record(player)
	local step = STEPS[s.step]
	if not step or step.key ~= "cut_core" then
		return false
	end
	s.accepted = true
	s.cut += 1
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
		-- Pass 6 round 15: no well means no payout yet; leave every completed slot unpaid so the next
		-- tick with a well pays it once.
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
				print(string.format("[Guide] %s finished field work %s, paid %d Shards, Shards now %d", player.Name, task.key, task.reward, total))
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
	prompt.RequiresLineOfSight = false
	prompt.KeyboardKeyCode = Enum.KeyCode.G
	prompt.Enabled = false
	pcall(function() prompt.Priority = 10 end)
	-- Fault 5 (Studio Play): the shopkeeper quest prompt hid the talk prompt. OnePerButton shows
	-- both prompts for different keys (G for the quest, E for talk).
	pcall(function() prompt.Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton end)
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
	local holder = workspace:FindFirstChild("VillageCavern")
	local way = holder and holder:FindFirstChild("Wayfinding")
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
		if rootY and rootY < -55 then
			-- Pass 5 round 18: only count the dark tier while its step is accepted, so a player who
			-- went down early does not finish the step the moment they accept it.
			local step = STEPS[s.step]
			if step and step.key == "dark_tier" and s.accepted and s.dark < 1 then
				s.dark = 1
				print("[Guide] " .. player.Name .. " reached the dark basalt tier")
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
		record(player)
		publish(player)
		setPrompts()
	end)
	Players.PlayerRemoving:Connect(function(player)
		state[player] = nil
		setPrompts()
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		record(player)
		publish(player)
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
