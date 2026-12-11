--!nonstrict
-- ServerScriptService/BetaServer/GirlCards
-- Pass 59: the gem girls are cards, not models. This module owns who is met, how far her bond has
-- run, which three ride in the party, and whether she shows as a card or as a chibi on the shoulder.
-- Bond rises from a cut and from a fight. At full bond she reveals her card once, and the reveal is
-- a remote the client plays as a short cinematic. Nothing here sells a card.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

local Cards = {}

local GIRL_ORDER = { "miner", "fighter", "tavi" }
local GIRL_NAMES = { miner = "Mica Vale", fighter = "Pippa Posy", tavi = "Tavi Flint" }
local BOND_MAX = 100
local PARTY_MAX = 3

local state = {} -- player -> { met, bond, party, mode, revealed }

local function Cards_()
	local ok, mod = pcall(function()
		return require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CardArt"))
	end)
	return ok and mod or nil
end

local function blank()
	return {
		met = { miner = true, fighter = false, tavi = false },
		bond = { miner = 0, fighter = 0, tavi = 0 },
		party = { "miner" },
		mode = { miner = "chibi", fighter = "chibi", tavi = "chibi" },
		revealed = { miner = false, fighter = false, tavi = false },
	}
end

local function saved(player)
	local ok, Save = pcall(function()
		return require(script.Parent:WaitForChild("Save"))
	end)
	if not ok then
		return nil, nil
	end
	local profile = Save.profile(player)
	profile.cards = profile.cards or blank()
	local c = profile.cards
	c.met = c.met or blank().met
	c.bond = c.bond or blank().bond
	c.party = c.party or { "miner" }
	c.mode = c.mode or blank().mode
	c.revealed = c.revealed or blank().revealed
	return c, Save
end

local function of(player)
	local c = saved(player)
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

local revealEvent = nil
local changedEvent = nil

local function push(player)
	local s = of(player)
	local party = table.concat(s.party, ",")
	player:SetAttribute("Cards_party", party)
	player:SetAttribute("Cards_active", s.party[1] or "miner")
	for _, id in ipairs(GIRL_ORDER) do
		player:SetAttribute("Cards_bond_" .. id, s.bond[id] or 0)
		player:SetAttribute("Cards_met_" .. id, s.met[id] and true or false)
		player:SetAttribute("Cards_mode_" .. id, s.mode[id] or "chibi")
	end
	if changedEvent then
		pcall(function()
			changedEvent:FireClient(player, Cards.state(player))
		end)
	end
end

function Cards.state(player)
	local s = of(player)
	local art = Cards_()
	local girls = {}
	for _, id in ipairs(GIRL_ORDER) do
		local data = (art and art.byId[id]) or { id = id, name = GIRL_NAMES[id] or id, rank = "C", level = 1, family = "?", role = "?", line = "" }
		local seat = 0
		for i, pid in ipairs(s.party) do
			if pid == id then
				seat = i
			end
		end
		table.insert(girls, {
			id = id,
			name = data.name,
			family = data.family,
			role = data.role,
			rank = data.rank,
			level = data.level,
			line = data.line,
			met = s.met[id] and true or false,
			bond = s.bond[id] or 0,
			revealed = s.revealed[id] and true or false,
			mode = s.mode[id] or "chibi",
			seat = seat,
		})
	end
	return { girls = girls, party = s.party, max = BOND_MAX, partyMax = PARTY_MAX }
end

-- Bond, the real one. A cut and a fight both call this, and the card is the reward.
function Cards.addBond(player: Player, girlId: string, amount: number, source: string)
	local s = of(player)
	if not s.met[girlId] then
		s.met[girlId] = true
		print(string.format("[Cards] met %s (%s)", GIRL_NAMES[girlId] or girlId, tostring(source)))
	end
	local before = s.bond[girlId] or 0
	local after = math.clamp(before + (tonumber(amount) or 0), 0, BOND_MAX)
	s.bond[girlId] = after
	print(string.format("[Cards] bond %s %d -> %d of %d src=%s player=%s",
		GIRL_NAMES[girlId] or girlId, before, after, BOND_MAX, tostring(source), player.Name))
	push(player)
	if after >= BOND_MAX and not s.revealed[girlId] then
		s.revealed[girlId] = true
		print(string.format("[Cards] reveal %s fires once, card is now hers", GIRL_NAMES[girlId] or girlId))
		if revealEvent then
			revealEvent:FireClient(player, Cards.state(player), girlId)
		end
	end
	local _, Save = saved(player)
	if Save then
		Save.push(player)
		Save.save(player)
	end
	return after
end

function Cards.meet(player: Player, girlId: string)
	local s = of(player)
	if not s.met[girlId] then
		s.met[girlId] = true
		print(string.format("[Cards] met %s out in the world", GIRL_NAMES[girlId] or girlId))
	end
	push(player)
	return s.met[girlId]
end

function Cards.setParty(player: Player, list)
	local s = of(player)
	local nextParty, seen = {}, {}
	for _, id in ipairs(list or {}) do
		if s.met[id] and not seen[id] and #nextParty < PARTY_MAX then
			seen[id] = true
			table.insert(nextParty, id)
		end
	end
	if #nextParty == 0 then
		return false, "A party needs at least one girl."
	end
	s.party = nextParty
	push(player)
	print(string.format("[Cards] party %s", table.concat(nextParty, ", ")))
	return true
end

function Cards.setMode(player: Player, girlId: string, mode: string)
	local s = of(player)
	if mode ~= "card" and mode ~= "chibi" then
		return false, "Only a card or a chibi."
	end
	if not s.met[girlId] then
		return false, "You have not met her yet."
	end
	s.mode[girlId] = mode
	push(player)
	print(string.format("[Cards] %s shows as a %s", GIRL_NAMES[girlId] or girlId, mode))
	return true
end

-- ---------------------------------------------------------------- the world
-- The modelled companions are gone. The card is the companion.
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

function Cards.start()
	local folder = ReplicatedStorage:FindFirstChild("GirlCardRemotes")
	if folder then
		folder:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "GirlCardRemotes"
	folder.Parent = ReplicatedStorage

	local stateFn = Instance.new("RemoteFunction")
	stateFn.Name = "State"
	stateFn.Parent = folder
	stateFn.OnServerInvoke = function(player)
		return Cards.state(player)
	end

	local partyFn = Instance.new("RemoteFunction")
	partyFn.Name = "SetParty"
	partyFn.Parent = folder
	partyFn.OnServerInvoke = function(player, list)
		local ok, line = Cards.setParty(player, list)
		local s = Cards.state(player)
		s.ok = ok
		s.line = line
		return s
	end

	local modeFn = Instance.new("RemoteFunction")
	modeFn.Name = "SetMode"
	modeFn.Parent = folder
	modeFn.OnServerInvoke = function(player, girlId, mode)
		local ok, line = Cards.setMode(player, tostring(girlId), tostring(mode))
		local s = Cards.state(player)
		s.ok = ok
		s.line = line
		return s
	end

	revealEvent = Instance.new("RemoteEvent")
	revealEvent.Name = "Reveal"
	revealEvent.Parent = folder

	changedEvent = Instance.new("RemoteEvent")
	changedEvent.Name = "Changed"
	changedEvent.Parent = folder

	Players.PlayerAdded:Connect(function(player)
		of(player)
		push(player)
	end)
	Players.PlayerRemoving:Connect(function(player)
		state[player] = nil
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		of(player)
		push(player)
	end

	local hid = hideGirlModels()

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
		f.OnInvoke = fn
		f.Parent = control
	end
	hook("Bond", function(girlId, amount, source)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		return tostring(Cards.addBond(player, tostring(girlId), tonumber(amount) or 1, tostring(source or "hook")))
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
			table.insert(bits, string.format("%s met=%s bond=%d mode=%s seat=%d", g.name, tostring(g.met), g.bond, g.mode, g.seat))
		end
		return table.concat(bits, " | ")
	end)
	control.Parent = ServerStorage

	print(string.format("[Cards] %d modelled companions hidden, cards on, party of %d, bond 0..%d", hid, PARTY_MAX, BOND_MAX))
end

return Cards
