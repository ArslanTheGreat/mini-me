--!nonstrict
-- ServerScriptService/BetaServer/GirlCards
-- Pass 61: forty three girls from one table. This module owns who is met, how far her bond has run,
-- which three ride in the party, and that she shows as a card. Bond rises from a cut and
-- from a fight. At full bond she reveals her card once. Every girl is met in the world at her find
-- spot. Nothing here sells a card and nothing here adds a currency.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))

local Cards = {}

local BOND_MAX = 100
local PARTY_MAX = 3
local STARTER = "mica"
local MEET_RADIUS = 14
-- Pass 55: the find plinth, ground slab, crest and glow all read these from the real floor base.
local FIND_PLINTH_SIZE = 2.6
local FIND_PLINTH_LIFT = 0.2
local FIND_PLINTH_HEIGHT = 0.4
local FIND_GROUND_SIZE = 2.8
local FIND_GROUND_LIFT = 0.7
local FIND_GROUND_HEIGHT = 1.4
local FIND_CREST_LIFT = 2.4
local FIND_LABEL_LIFT = 3.4
local FIND_LIGHT_RANGE = math.sqrt(MEET_RADIUS * MEET_RADIUS + FIND_CREST_LIFT * FIND_CREST_LIFT)
-- Pass 59: a first find pays Shards and EXP once; a repeat find pays nothing.
local FIRST_FIND_SHARDS = Roster.firstFindAward.shards
local FIRST_FIND_EXP = Roster.firstFindAward.exp
-- Pass 59: old saves used the first three ids before the 43 girl table landed.
local LEGACY_IDS = { miner = "mica", fighter = "pippa" }

local state = {} -- player -> { met, bond, party, mode, revealed }
local findPrompts = {} -- player -> single nearest un-met find id shown in the prompt
local findSpots = {}
local PROMPT_SWITCH_MARGIN = 1.5 -- Pass 66: keep the current prompt unless the other girl is clearly closer

local function setFindPrompt(player, spot)
	local id = spot and spot.girl and spot.girl.id or nil
	if findPrompts[player] == id then
		return
	end
	findPrompts[player] = id
	player:SetAttribute("HG_FindPrompt", id)
end

local function finiteNumber(value, fallback)
	local n = tonumber(value)
	if not n or n ~= n or n == math.huge or n == -math.huge then
		return fallback
	end
	return n
end

local function knownCardId(id)
	if type(id) ~= "string" then
		return nil
	end
	local mapped = LEGACY_IDS[id] or id
	if Roster.byId[mapped] then
		return mapped
	end
	return nil
end

local function normalizeSavedFlagList(raw)
	local out = {}
	if type(raw) ~= "table" then
		return out
	end
	for _, g in ipairs(Roster.all) do
		if raw[g.id] == true then
			out[g.id] = true
		end
	end
	for legacy, target in pairs(LEGACY_IDS) do
		if raw[legacy] == true then
			out[target] = true
		end
	end
	-- an older save stored the list as an array of ids, not a keyed map
	for _, value in ipairs(raw) do
		local id = knownCardId(value)
		if id then
			out[id] = true
		end
	end
	return out
end

local function orderedListIds(list)
	local keys = {}
	if type(list) ~= "table" then
		return keys
	end
	for k in pairs(list) do
		if type(k) == "number" and k == k and k ~= math.huge and k ~= -math.huge and k == math.floor(k) then
			table.insert(keys, k)
		end
	end
	table.sort(keys)
	return keys
end

local function parseSavedParty(raw)
	if type(raw) == "string" then
		local list = {}
		for piece in string.gmatch(raw, "[^,]+") do
			local id = string.match(piece, "^%s*(.-)%s*$")
			if id and id ~= "" then
				table.insert(list, id)
			end
		end
		return list
	end
	if type(raw) ~= "table" then
		return {}
	end
	for _, k in ipairs(orderedListIds(raw)) do
		local mapped = knownCardId(raw[k])
		if mapped then
			raw[k] = mapped
		end
	end
	return raw
end

local function cleanPartyList(list, met, fallback)
	local party, seen = {}, {}
	if type(list) == "table" then
		for _, k in ipairs(orderedListIds(list)) do
			local id = list[k]
			if type(id) == "string" and id ~= "" and Roster.byId[id] and not seen[id] and (met == nil or met[id] == true) and #party < PARTY_MAX then
				seen[id] = true
				table.insert(party, id)
			end
		end
	end
	if #party == 0 and fallback ~= false then
		party = { STARTER }
	end
	return party
end

local function blank()
	local met, bond, mode, revealed = { [STARTER] = true }, {}, {}, {}
	for _, g in ipairs(Roster.all) do
		bond[g.id] = 0
		mode[g.id] = "card"
		revealed[g.id] = false
	end
	return { met = met, bond = bond, party = { STARTER }, mode = mode, revealed = revealed }
end

local function saved(player)
	local ok, Save = pcall(function()
		return require(script.Parent:WaitForChild("Save"))
	end)
	if not ok then
		return nil, nil
	end
	local profile = Save.profile(player)
	if type(profile) ~= "table" then
		return nil, Save
	end
	if type(profile.cards) ~= "table" then
		profile.cards = blank()
	end
	local c = profile.cards
	local rawMet = type(c.met) == "table" and c.met or {}
	local rawBond = type(c.bond) == "table" and c.bond or {}
	local rawMode = type(c.mode) == "table" and c.mode or {}
	local rawRevealed = type(c.revealed) == "table" and c.revealed or {}
	local rawParty = (type(c.party) == "table" or type(c.party) == "string") and c.party or {}
	-- Pass 59: migrate old id keys, array-shaped lists, a flat bond number and a comma party string.
	rawMet = normalizeSavedFlagList(rawMet)
	rawRevealed = normalizeSavedFlagList(rawRevealed)
	if type(c.bond) == "number" then
		rawBond = { [STARTER] = finiteNumber(c.bond, 0) }
	end
	rawParty = parseSavedParty(rawParty)
	local met, bond, mode, revealed = {}, {}, {}, {}
	-- a new row in the table must not break an old save
	for _, g in ipairs(Roster.all) do
		met[g.id] = rawMet[g.id] == true
		local amount = finiteNumber(rawBond[g.id], 0)
		if amount < 0 then amount = 0 end
		local bar = g.bondMax or BOND_MAX
		if amount > bar then amount = bar end
		bond[g.id] = amount
		mode[g.id] = rawMode[g.id] == "card" and "card" or "card"
		revealed[g.id] = rawRevealed[g.id] == true
	end
	met[STARTER] = true
	c.met, c.bond, c.mode, c.revealed = met, bond, mode, revealed
	local keptParty = {}
	for _, k in ipairs(orderedListIds(rawParty)) do
		local id = rawParty[k]
		-- Pass 58: a saved party may name a card not owned yet. Keep it only when the save proves
		-- she is met; never grant ownership from the party list itself.
		if type(id) == "string" and Roster.byId[id] and c.met[id] == true then
			table.insert(keptParty, id)
		end
	end
	c.party = cleanPartyList(keptParty, c.met)
	return c, Save
end
local function of(player)
	local savedOk, c = pcall(saved, player)
	if not savedOk then
		c = nil
	end
	if c ~= nil and type(c) ~= "table" then
		c = nil
	end
	if c then
		state[player] = c
		return c
	end
	local s = state[player]
	if not s then
		s = blank()
		state[player] = s
	end
	return s
end

local function persist(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false
	end
	local _, Save = saved(player)
	if Save then
		local saveOk = pcall(function()
			Save.push(player)
			Save.save(player)
		end)
		if not saveOk then
			return false
		end
		return true
	end
	return false
end

local revealEvent = nil
local changedEvent = nil

local function push(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	local okState, s = pcall(of, player)
	if not okState or type(s) ~= "table" then
		return
	end
	if type(s.party) ~= "table" then s.party = { STARTER } end
	if type(s.met) ~= "table" then s.met = {} end
	if type(s.bond) ~= "table" then s.bond = {} end
	if type(s.mode) ~= "table" then s.mode = {} end
	local cleanParty = {}
	for _, id in ipairs(s.party) do
		if type(id) == "string" and id ~= "" then
			table.insert(cleanParty, id)
		end
	end
	if #cleanParty == 0 then
		cleanParty = { STARTER }
	end
	s.party = cleanParty
	s.party = cleanPartyList(s.party, s.met)
	local function setAttr(name, value)
		pcall(function()
			player:SetAttribute(name, value)
		end)
	end
	setAttr("Cards_party", table.concat(s.party, ","))
	setAttr("Cards_active", s.party[1] or STARTER)
	for _, g in ipairs(Roster.all) do
		setAttr("Cards_bond_" .. g.id, finiteNumber(s.bond[g.id], 0))
		setAttr("Cards_met_" .. g.id, s.met[g.id] and true or false)
		setAttr("Cards_mode_" .. g.id, s.mode[g.id] == "card" and "card" or "card")
	end
	if changedEvent then
		pcall(function()
			changedEvent:FireClient(player, Cards.state(player))
		end)
	end
end

local function refreshFindPrompt(player)
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then
		setFindPrompt(player, nil)
		return
	end
	local s = of(player)
	local best, bestDist = nil, math.huge
	for _, f in ipairs(findSpots) do
		local zone = Roster.zones[f.girl.zone]
		if zone and zone.built and s.met[f.girl.id] ~= true and (root.Position - f.pos).Magnitude < MEET_RADIUS then
			local dist = (root.Position - f.pos).Magnitude
			if dist < bestDist then
				best = f
				bestDist = dist
			end
		end
	end
	setFindPrompt(player, best)
end

function Cards.snapshot(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return { met = {}, party = {}, bond = {}, revealed = {} }
	end
	local s = of(player)
	if type(s.party) ~= "table" then s.party = { STARTER } end
	if type(s.met) ~= "table" then s.met = {} end
	if type(s.bond) ~= "table" then s.bond = {} end
	if type(s.revealed) ~= "table" then s.revealed = {} end
	s.party = cleanPartyList(s.party, s.met)
	local met = {}
	local cleanBond, cleanRevealed = {}, {}
	for _, g in ipairs(Roster.all) do
		if s.met[g.id] == true then
			table.insert(met, g.id)
		end
		local bar = g.bondMax or BOND_MAX
		local amount = finiteNumber(s.bond[g.id], 0)
		if amount < 0 then amount = 0 end
		if amount > bar then amount = bar end
		cleanBond[g.id] = amount
		cleanRevealed[g.id] = s.revealed[g.id] == true
	end
	s.bond = cleanBond
	s.revealed = cleanRevealed
	return { met = met, party = table.clone(s.party), bond = table.clone(s.bond), revealed = table.clone(s.revealed) }
end

function Cards.state(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return { girls = {}, party = {}, max = BOND_MAX, partyMax = PARTY_MAX, total = #Roster.all, counts = Roster.counts }
	end
	local s = of(player)
	if type(s.party) ~= "table" then s.party = { STARTER } end
	if type(s.met) ~= "table" then s.met = {} end
	if type(s.bond) ~= "table" then s.bond = {} end
	s.party = cleanPartyList(s.party, s.met)
	local girls = {}
	for _, g in ipairs(Roster.all) do
		local seat = 0
		for i, pid in ipairs(s.party) do
			if pid == g.id then
				seat = i
			end
		end
		local bar = g.bondMax or BOND_MAX
		local safeBond = finiteNumber(s.bond[g.id], 0)
		if safeBond < 0 then safeBond = 0 end
		if safeBond > bar then safeBond = bar end
		table.insert(girls, {
			id = g.id,
			name = g.name,
			family = g.family,
			rarity = g.rarity,
			role = g.role,
			ability = g.ability,
			zoneName = g.zoneName,
			rank = g.rank,
			level = g.level,
			line = g.line,
			met = s.met[g.id] == true,
			bond = safeBond,
		bondMax = bar,
			revealed = s.revealed[g.id] and true or false,
			mode = s.mode[g.id] == "card" and "card" or "card",
			seat = seat,
		})
	end
	return { girls = girls, party = table.clone(s.party), max = BOND_MAX, partyMax = PARTY_MAX, total = #Roster.all, counts = Roster.counts }
end

-- Bond, the real one. A cut and a fight both call this, and the card is the reward.
function Cards.addBond(player: Player, girlId: string, amount, source: string)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return 0
	end
	local s = of(player)
	local g = Roster.byId[girlId]
	if not g then
		return 0
	end
	if not s.met[girlId] then
		s.met[girlId] = true
		print(string.format("[Cards] met %s (%s)", g.name, tostring(source)))
	end
	if amount == nil then
		amount = (source == "fight") and g.fightBond or g.cutBond
	end
	local bar = g.bondMax or BOND_MAX
	local before = s.bond[girlId] or 0
	local delta = tonumber(amount) or 0
	if delta ~= delta or delta == math.huge or delta == -math.huge then
		delta = 0
	end
	local after = math.clamp(before + delta, 0, bar)
	s.bond[girlId] = after
	print(string.format("[Cards] bond %s %d -> %d of %d src=%s player=%s",
		g.name, before, after, bar, tostring(source), player.Name))
	push(player)
	if after >= bar and not s.revealed[girlId] then
		s.revealed[girlId] = true
		print(string.format("[Cards] reveal %s fires once, card is now hers", g.name))
		if revealEvent then
			local revealOk, revealErr = pcall(function()
				revealEvent:FireClient(player, Cards.state(player), girlId)
			end)
			if not revealOk then
				print("[Cards] reveal failed: " .. tostring(revealErr))
			end
		end
	end
	-- Pass 12 round 6: one persist helper owns the push and save after a bond change too.
	persist(player)
	return after
end

-- Pass 59: first find pays Shards and EXP through the Wallet once. A repeat find never calls this.
local function awardFirstFind(player, g)
	local okWallet, Wallet = pcall(function()
		return require(script.Parent:WaitForChild("Wallet", 5))
	end)
	if not okWallet or type(Wallet) ~= "table" or type(Wallet.add) ~= "function" then
		print("[Cards] first find award skipped: no Wallet")
		return false
	end
	local source = "first find " .. tostring(g.id)
	local okShards, shardResult, shardErr = pcall(function()
		return Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)
	end)
	if not okShards then
		print("[Cards] first find shards failed: " .. tostring(shardResult))
	end
	local okExp, expResult, expErr = pcall(function()
		return Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)
	end)
	if not okExp then
		print("[Cards] first find exp failed: " .. tostring(expResult))
	end
	return okShards and okExp
end

function Cards.meet(player: Player, girlId: string)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false
	end
	local s = of(player)
	local g = Roster.byId[girlId]
	if not g then
		return false
	end
	-- Pass 53: a duplicate meet is a no-op, so there is one unlock, one count and one save.
	if s.met[girlId] == true then
		return true
	end
	s.met[girlId] = true
	print(string.format("[Cards] met %s at the %s", g.name, g.zoneName))
	awardFirstFind(player, g)
	push(player)
	persist(player)
	-- Pass 66: after a find is taken, pick the next nearest un-met girl at once so the next prompt
	-- appears on the same tap without walking away and back.
	refreshFindPrompt(player)
	return true
end

function Cards.takeFind(player, girlId)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false
	end
	local s = of(player)
	local g = Roster.byId[girlId]
	if not g or s.met[girlId] == true then
		return false
	end
	-- Pass 67: take the girl the tap names. Never reject on a stale prompt id: the watcher can
	-- flip HG_FindPrompt between the client reading its label and this call. The un-met and radius
	-- checks below still guard the take, and setFindPrompt clears then advances the prompt.
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local spot = nil
	for _, f in ipairs(findSpots) do
		if f.girl.id == girlId then
			spot = f
		end
	end
	if not root or not spot then
		return false
	end
	if (root.Position - spot.pos).Magnitude >= MEET_RADIUS then
		return false
	end
	setFindPrompt(player, nil)
	return Cards.meet(player, girlId)
end

function Cards.setParty(player: Player, list)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false, "No player."
	end
	local s = of(player)
	if type(list) ~= "table" then
		return false, "A party needs at least one girl."
	end
	local nextParty = cleanPartyList(list, s.met, false)
	if #nextParty == 0 then
		return false, "A party needs at least one girl."
	end
	if type(s.party) ~= "table" then s.party = { STARTER } end
	local same = #nextParty == #s.party
	if same then
		for i = 1, #nextParty do
			if nextParty[i] ~= s.party[i] then
				same = false
				break
			end
		end
	end
	if same then
		return true
	end
	s.party = nextParty
	push(player)
	persist(player)
	print(string.format("[Cards] party %s", table.concat(nextParty, ", ")))
	return true
end

function Cards.setMode(player: Player, girlId: string, mode: string)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return false, "No player."
	end
	local s = of(player)
	-- PASS 200: a girl shows as her card, and only as her card. The shoulder companion is gone.
	if mode ~= "card" then
		return false, "Only a card."
	end
	-- Pass 12 round 17: refuse an unknown girl id before the met check and the print index nil.
	local g = Roster.byId[girlId]
	if not g then
		return false, "No such girl."
	end
	if not s.met[girlId] then
		return false, "You have not met her yet."
	end
	s.mode[girlId] = mode
	push(player)
	persist(player)
	print(string.format("[Cards] %s shows as a %s", g.name, mode))
	return true
end

-- ---------------------------------------------------------------- the world
local function hideGirlModels()
	local folder = workspace:FindFirstChild("DeepWellGirls")
	if not folder then
		return 0
	end
	local hid = 0
	for _, model in ipairs(folder:GetChildren()) do
		if model:IsA("Model") and model.Name:sub(1, 5) == "Girl_" then
			hid += 1
			for _, d in ipairs(model:GetDescendants()) do
				if d:IsA("BasePart") then
					d.Transparency = 1
					d.CanCollide = false
					d.CanQuery = false
					d.CanTouch = false
				elseif d:IsA("PointLight") or d:IsA("SpotLight") or d:IsA("BillboardGui") then
					d.Enabled = false
				end
			end
			local humanoid = model:FindFirstChildOfClass("Humanoid")
			if humanoid then
				humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
				humanoid.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
			end
		end
	end
	return hid
end

-- a find spot per placed girl: a low plinth, her crest, her name. Walk close and you meet her.

local function makeFind(g, pos)
	local plinth = Instance.new("Part")
	plinth.Name = "Find " .. g.id
	plinth.Anchored = true
	plinth.CanCollide = false
	plinth.CanQuery = true
	plinth.CanTouch = false
	plinth.Size = Vector3.new(FIND_PLINTH_SIZE, FIND_PLINTH_HEIGHT, FIND_PLINTH_SIZE)
	plinth.Color = Color3.fromRGB(132, 126, 116)
	plinth.Material = Enum.Material.Slate
	plinth.CFrame = CFrame.new(pos + Vector3.new(0, FIND_PLINTH_LIFT, 0))
	plinth.CanCollide = true
	plinth.Parent = workspace

	-- Pass 79: the plinth needs ground. A player placed here used to fall to -363 and respawn.
	local ground = Instance.new("Part")
	ground.Name = "Find ground " .. g.id
	ground.Anchored = true
	ground.CanCollide = true
	ground.CanQuery = true
	ground.CanTouch = false
	ground.Size = Vector3.new(FIND_GROUND_SIZE, FIND_GROUND_HEIGHT, FIND_GROUND_SIZE)
	ground.CFrame = CFrame.new(pos + Vector3.new(0, -FIND_GROUND_LIFT, 0))
	ground.Color = Color3.fromRGB(74, 70, 66)
	ground.Material = Enum.Material.Slate
	ground.Parent = workspace

	local gem = Instance.new("Part")
	gem.Name = "Crest " .. g.id
	gem.Anchored = true
	gem.CanCollide = false
	gem.CanQuery = false
	gem.Size = Vector3.new(0.55, 0.55, 0.55)
	gem.Color = g.familyColour
	gem.Material = Enum.Material.Glass
	gem.CFrame = CFrame.new(pos + Vector3.new(0, FIND_CREST_LIFT, 0)) * CFrame.Angles(0, math.rad(45), math.rad(45))
	gem.Parent = workspace

	local light = Instance.new("PointLight")
	light.Color = g.familyColour
	light.Brightness = 0.7
	light.Range = FIND_LIGHT_RANGE
	light.Parent = gem

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "Find label"
	billboard.Size = UDim2.fromScale(5, 1.4)
	billboard.StudsOffset = Vector3.new(0, FIND_LABEL_LIFT, 0)
	billboard.MaxDistance = 60
	billboard.LightInfluence = 0
	billboard.Adornee = gem
	billboard.Parent = gem
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Color3.fromRGB(246, 240, 230)
	label.TextStrokeTransparency = 0.4
			label.Text = g.name .. "  -  " .. g.rank .. " " .. g.rarity
	label.Parent = billboard

	table.insert(findSpots, { girl = g, pos = pos, gem = gem })
end

local function clearFinds()
	for _, g in ipairs(Roster.placed()) do
		for _, name in ipairs({ "Find " .. g.id, "Find ground " .. g.id, "Crest " .. g.id }) do
			local old = workspace:FindFirstChild(name)
			if old then
				old:Destroy()
			end
		end
	end
end

local function buildFinds()
	clearFinds()
	findSpots = {}
	local placed = Roster.placed()
	for _, g in ipairs(placed) do
		local pos = Roster.spot(g)
		if pos then
			makeFind(g, pos)
		end
	end
	print(string.format("[Cards] finds: %d placed in the world, %d waiting on a route",
		#findSpots, #Roster.unplaced()))
	local unplaced = {}
	for _, g in ipairs(Roster.unplaced()) do
		table.insert(unplaced, g.name)
	end
	if #unplaced > 0 then
		print("[Cards] not placed yet: " .. table.concat(unplaced, ", ") .. " (Great Tree route)")
	end
end

local watcherTicks = 0

function Cards.ticks()
	return watcherTicks
end

-- Pass 65: one find prompt per player, naming only the nearest un-met girl in radius. Nothing auto-collects.
local function watchFinds()
	task.spawn(function()
		while true do
			task.wait(0.6)
			watcherTicks += 1
			for _, player in ipairs(Players:GetPlayers()) do
				local ch = player.Character
				local root = ch and ch:FindFirstChild("HumanoidRootPart")
				if root then
					local s = of(player)
					local currentId = findPrompts[player]
					local currentSpot, currentDist = nil, math.huge
					local best, bestDist = nil, math.huge
					for _, f in ipairs(findSpots) do
						local zone = Roster.zones[f.girl.zone]
						if zone and zone.built and s.met[f.girl.id] ~= true and (root.Position - f.pos).Magnitude < MEET_RADIUS then
							local dist = (root.Position - f.pos).Magnitude
							if f.girl.id == currentId then
								currentSpot, currentDist = f, dist
							end
							if dist < bestDist then
								best = f
								bestDist = dist
							end
						end
					end
					-- Pass 66: no prompt flicker. Keep the current girl unless the other is clearly closer.
					if currentSpot and best and currentSpot ~= best and bestDist + PROMPT_SWITCH_MARGIN >= currentDist then
						best = currentSpot
					end
					setFindPrompt(player, best)
				end
			end
		end
	end)
end

-- Pass 78: the find spots are the one source of truth. Anything that draws a plinth reads this.
function Cards.finds()
	-- a live reload of this module clears the table, so refill it before anyone reads it
	if #findSpots == 0 then
		buildFinds()
	end
	local rows = {}
	for _, f in ipairs(findSpots) do
		table.insert(rows, { id = f.girl.id, name = f.girl.name, rank = f.girl.rank, rarity = f.girl.rarity, pos = f.pos, gem = f.gem })
	end
	return rows
end

-- Pass 79: a live reload of this module killed the watcher task, so it now starts itself.
task.spawn(function()
	task.wait(2)
	if watcherTicks == 0 then
		if #findSpots == 0 then
			buildFinds()
		end
		watchFinds()
		print("[Cards] watcher restarted after a reload")
	end
end)

function Cards.table()
	local rows = {}
	for _, g in ipairs(Roster.all) do
		table.insert(rows, string.format("%s|%s|%s|%s", g.id, g.name, g.rarity, g.family))
	end
	local counts = {}
	for _, t in ipairs(Roster.tiers) do
		table.insert(counts, string.format("%s=%d", t, Roster.countOf(t)))
	end
	print(string.format("[Cards] roster: %d girls, %s", #Roster.all, table.concat(counts, " ")))
	for _, line in ipairs(rows) do
		print("[Cards] row " .. line)
	end
	return #Roster.all
end

function Cards.start()
	-- Pass 127: a second start must not pull the remotes out from under a client that is already waiting.
	local folder = ReplicatedStorage:FindFirstChild("GirlCardRemotes")
	if folder and folder:FindFirstChild("State") and folder:FindFirstChild("SetParty") and folder:FindFirstChild("SetMode") and folder:FindFirstChild("Reveal") and folder:FindFirstChild("Changed") and folder:FindFirstChild("TakeFind") then
		revealEvent = folder:FindFirstChild("Reveal")
		changedEvent = folder:FindFirstChild("Changed")
		print("[Cards] remotes already in place, start skipped")
		return "Cards already started."
	end
	if folder then
		folder:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "GirlCardRemotes"

	local function failedState(line: string)
		return { girls = {}, party = {}, max = BOND_MAX, partyMax = PARTY_MAX, total = #Roster.all, counts = Roster.counts,
		ok = false,
		line = line, }
	end

	local stateFn = Instance.new("RemoteFunction")
	stateFn.Name = "State"
	stateFn.Parent = folder
	stateFn.OnServerInvoke = function(player)
		local ok, result = pcall(function()
			return Cards.state(player)
		end)
		if ok and type(result) == "table" then
			return result
		end
		return failedState("Cards state failed.")
	end

	local partyFn = Instance.new("RemoteFunction")
	partyFn.Name = "SetParty"
	partyFn.Parent = folder
	partyFn.OnServerInvoke = function(player, list)
		local ok, result = pcall(function()
			local partyOk, line = Cards.setParty(player, list)
			local s = Cards.state(player)
			s.ok = partyOk
			s.line = line
			return s
		end)
		if ok and type(result) == "table" then
			if result.ok == nil then result.ok = false end
			if result.line == nil then result.line = "Cards party failed." end
			return result
		end
		return failedState("Cards party failed.")
	end

	local modeFn = Instance.new("RemoteFunction")
	modeFn.Name = "SetMode"
	modeFn.Parent = folder
	modeFn.OnServerInvoke = function(player, girlId, mode)
		local ok, result = pcall(function()
			local modeOk, line = Cards.setMode(player, tostring(girlId), tostring(mode))
			local s = Cards.state(player)
			s.ok = modeOk
			s.line = line
			return s
		end)
		if ok and type(result) == "table" then
			if result.ok == nil then result.ok = false end
			if result.line == nil then result.line = "Cards mode failed." end
			return result
		end
		return failedState("Cards mode failed.")
	end

	revealEvent = Instance.new("RemoteEvent")
	revealEvent.Name = "Reveal"
	revealEvent.Parent = folder

	local takeFindFn = Instance.new("RemoteFunction")
	takeFindFn.Name = "TakeFind"
	takeFindFn.Parent = folder
	takeFindFn.OnServerInvoke = function(player, girlId)
		local ok, result = pcall(function()
			return Cards.takeFind(player, tostring(girlId))
		end)
		local fresh = Cards.state(player)
		fresh.taken = ok and result == true
		return fresh
	end

	changedEvent = Instance.new("RemoteEvent")
	changedEvent.Name = "Changed"
	changedEvent.Parent = folder
	-- Pass 57: parent the folder only after all five remotes exist so a cold client never sees a partial set.
	folder.Parent = ReplicatedStorage

	Players.PlayerAdded:Connect(function(player)
		of(player)
		push(player)
	end)
	Players.PlayerRemoving:Connect(function(player)
		-- Pass 67: persist before clearing so a disconnect right after a find keeps the met girl,
		-- party and save on rejoin with no double payment and no lost girl.
		pcall(persist, player)
		state[player] = nil
		findPrompts[player] = nil
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		of(player)
		push(player)
	end

	-- Pass 84: the floors were only ever built by a test probe, so a normal boot had holes under the
	-- seams and the player fell out of the world. Build them with the rest of the world.
	pcall(function()
		require(script.Parent:WaitForChild("SeamFloor")).start()
	end)
	pcall(function()
		require(script.Parent:WaitForChild("HoleGrid")).start()
	end)
	pcall(function()
		require(script.Parent:WaitForChild("Hoverboard")).start()
	end)
	-- Pass 93: my own edit had put this inside the Hoverboard pcall, so a raise there skipped it.
	pcall(function()
		require(script.Parent:WaitForChild("FallSave")).start()
	end)
	-- Pass 98: the fall test rig, in clean air far from the map, kept for regression tests.
	pcall(function()
		require(script.Parent:WaitForChild("FallRig")).start()
	end)
	-- Pass 115: a real player died a second after every spawn. The rig repair and the spawn check now run on every
	-- server for every player, not only on the owner's Studio session.
	pcall(function()
		require(script.Parent:WaitForChild("ServerGuard")).start()
	end)
	-- Pass 103: the walk tests need a character that lives. Studio only.
	pcall(function()
		require(script.Parent:WaitForChild("TestHarness")).start()
	end)
	-- Pass 101: the forest, rebuilt from one path. Old tree parts are hidden, never deleted.
		pcall(function()
		require(script.Parent:WaitForChild("BlockyBody")).start()
	end)
	pcall(function()
		require(script.Parent:WaitForChild("TreeDepth")).start()
	end)

	local hid = hideGirlModels()
	local mapInfo = ReplicatedStorage:FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		print("[Cards] map place " .. tostring(mapKey.Value) .. ": BETA find plinths skipped")
	else
		buildFinds()
	end
	watchFinds()

	-- Studio hooks, the same pattern as the rest of the build
	local old = ServerStorage:FindFirstChild("CardsControl")
	if old then
		old:Destroy()
	end
	local control = Instance.new("Folder")
	control.Name = "CardsControl"
	local function hook(name, fn)
		local f = Instance.new("BindableFunction")
		f.Name = name
		f.OnInvoke = function(...)
			local ok, result = pcall(fn, ...)
			if ok then
				return result
			end
			return "error: " .. tostring(result)
		end
		f.Parent = control
	end
	hook("Bond", function(girlId, amount, source)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		return tostring(Cards.addBond(player, tostring(girlId), tonumber(amount), tostring(source or "hook")))
	end)
	hook("Meet", function(girlId)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		return tostring(Cards.meet(player, tostring(girlId)))
	end)
	hook("Party", function(list)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local ok = Cards.setParty(player, list)
		return tostring(ok) .. " " .. table.concat(Cards.state(player).party, ",")
	end)
	hook("Mode", function(girlId, mode)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local ok, line = Cards.setMode(player, tostring(girlId), tostring(mode))
		return tostring(ok) .. " " .. tostring(line)
	end)
	hook("State", function()
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local s = Cards.state(player)
		local bits = {}
		for _, g in ipairs(s.girls) do
			if g.seat > 0 then
				table.insert(bits, string.format("%s bond=%d seat=%d", g.name, g.bond, g.seat))
			end
		end
		local met = 0
		for _, g in ipairs(s.girls) do
			if g.met then
				met += 1
			end
		end
		return string.format("met %d/%d | %s", met, s.total, table.concat(bits, " | "))
	end)
	hook("Table", function()
		return tostring(Cards.table())
	end)
	control.Parent = ServerStorage

	print(string.format("[Cards] %d modelled companions hidden, cards on, party of %d, bond 0..%d",
		hid, PARTY_MAX, BOND_MAX))
	Cards.table()
	return
end

return Cards

