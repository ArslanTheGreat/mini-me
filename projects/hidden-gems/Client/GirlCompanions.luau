--!nonstrict
-- StarterPlayerScripts/BetaClient/GirlCompanions
-- Pass 60: her art card floats out to the right and trails behind with a slight lag, so it reads as a
-- companion showing her off. B switches the floating cards. Nothing here binds the right mouse button.
--
-- PASS 200: THE SHOULDER COMPANION IS GONE, BY THE OWNER'S WORD. This module drew a small character that rode
-- the right shoulder, its own parts, its own behaviour states and its own lantern light. All of that is removed,
-- and nothing else changes: the cards still float, trail, breathe and turn as they did.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local CardArt = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CardArt"))
local function findWait(parent: Instance, name: string)
	local found = parent:FindFirstChild(name)
	while not found do
		task.wait(0.5)
		found = parent:FindFirstChild(name)
	end
	return found
end
local remotes = findWait(ReplicatedStorage, "GirlCardRemotes")
local StateFn = findWait(remotes, "State")
local changedEvent = findWait(remotes, "Changed")

local state = { girls = {}, party = { "miner" } }
local cardsOn = false -- Pass 18 round 1: keep the shoulder card off during normal play; B still toggles it on.

local folder = Instance.new("Folder")
folder.Name = "GirlCompanions"
folder.Parent = workspace

-- floating cards live on their own parts, so they can trail and turn
local cards = {} -- { part, gui, girlId, offset (CFrame), slot, sig }
local smoothed = {} -- trail CFrame per card slot, cleared when cards rebuild
local lastParty = ""

local function tableOf(value)
	return if type(value) == "table" then value else {}
end

local function partyList()
	local party = {}
	for _, id in ipairs(tableOf(state.party)) do
		if type(id) == "string" or type(id) == "number" then
			table.insert(party, tostring(id))
		end
	end
	return party
end

local function sanitizeState()
	if type(state) ~= "table" then
		state = { girls = {}, party = { "miner" } }
	end
	state.girls = tableOf(state.girls)
	state.party = partyList()
end

local function girlById(id)
	for _, g in ipairs(tableOf(state.girls)) do
		if type(g) == "table" and g.id == id then
			return g
		end
	end
	return nil
end

local function root()
	local ch = player.Character
	return ch and ch:FindFirstChild("HumanoidRootPart")
end

-- ---------------------------------------------------------------- the floating cards
local function makeCard(slot, girl)
	local part = Instance.new("Part")
	part.Name = "Card anchor " .. slot
	part.Size = Vector3.new(0.2, 0.2, 0.2)
	part.Transparency = 1
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Parent = folder

	local gui = Instance.new("BillboardGui")
	gui.Name = "Card " .. slot
	gui.Size = UDim2.fromScale(2.6, 3.9)
	gui.AlwaysOnTop = false
	gui.LightInfluence = 0
	gui.MaxDistance = 120
	gui.Adornee = part
	gui.Parent = part
	local holder = Instance.new("Frame")
	holder.Name = "Card holder"
	holder.Size = UDim2.fromScale(1, 1)
	holder.BackgroundTransparency = 1
	holder.Parent = gui
	return { part = part, gui = gui, slot = slot, girlId = girl and girl.id or nil, sig = nil }
end

-- PASS 201: BEHIND THE SHOULDER, NOT IN FRONT OF THE FACE. `-Z` is the way the body looks, so three offsets at
-- `-4.4` and further out put the lead card straight over the face from any front view. They trail now: right, a
-- little high, and behind.
local OFFSETS = {
	[1] = CFrame.new(3.2, 3.4, 4.4),
	[2] = CFrame.new(4.4, 2.9, 6.6),
	[3] = CFrame.new(5.6, 2.5, 8.2),
}

local function rebuildCards()
	for _, c in ipairs(cards) do
		c.part:Destroy()
	end
	cards = {}
	table.clear(smoothed)
	sanitizeState()
	lastParty = table.concat(state.party or {}, ",")
	for i, id in ipairs(state.party) do
		local girl = girlById(id)
		if girl and i <= 3 then
			table.insert(cards, makeCard(i, girl))
		end
	end
end

-- Pass 169: cards are built once per party change and art is drawn once, only when the girl's state changes.
local function refreshCardArt()
	for _, c in ipairs(cards) do
		local girl = girlById(c.girlId)
		local holder = c.gui:FindFirstChild("Card holder")
		if girl and holder then
			local sig = tostring(girl.met) .. "|" .. tostring(girl.bond or 0)
			if sig ~= c.sig then
				c.sig = sig
				holder:ClearAllChildren()
				CardArt.draw(holder, CardArt.byId[girl.id] or girl, { met = girl.met, bond = (girl.bond or 0) / 100 })
			end
		end
	end
end

-- ---------------------------------------------------------------- refresh
-- Pass 11 round 20: a push already carries fresh state, so redraw it without a second State call.
local function redraw()
	sanitizeState()
	local key = table.concat(state.party or {}, ",")
	if key ~= lastParty or #cards == 0 then
		rebuildCards()
	end
	refreshCardArt()
	for _, c in ipairs(cards) do
		c.gui.Enabled = cardsOn
	end
end

local function refresh()
	local fresh = StateFn:InvokeServer()
	if type(fresh) == "table" then
		state = fresh
	end
	redraw()
end

-- ---------------------------------------------------------------- keys
UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
		return
	end
	if input.KeyCode == Enum.KeyCode.B then
		cardsOn = not cardsOn
		for _, c in ipairs(cards) do
			c.gui.Enabled = cardsOn
		end
		print(string.format("[Companions] floating cards %s", cardsOn and "on" or "off"))
	end
end)

changedEvent.OnClientEvent:Connect(function(fresh)
	if type(fresh) == "table" then
		state = fresh
	end
	redraw()
end)

player.CharacterAdded:Connect(function()
	task.wait(0.6)
	refresh()
end)

-- ---------------------------------------------------------------- the trail
task.spawn(function()
	lastParty = ""
	refresh()
	local t0 = os.clock()
	RunService.RenderStepped:Connect(function(dt)
		if not cardsOn then
			return
		end
		local r = root()
		if not r then
			return
		end
		local t = os.clock() - t0
		-- the card breathes, and only a met girl's card does
		for i, c in ipairs(cards) do
			local girl = girlById(c.girlId)
			if girl and girl.met then
				local breathe = 1 + math.sin(t * 1.1 + i) * 0.012
				c.gui.Size = UDim2.fromScale(2.6 * breathe, 3.9 * breathe)
			end
		end
		for i, c in ipairs(cards) do
			local target = r.CFrame * (OFFSETS[i] or OFFSETS[1])
			local bob = CFrame.new(0, math.sin(t * 1.5 + i) * 0.12, 0)
			target = target * bob
			local now = smoothed[c.slot]
			if not now then
				now = target
			else
				-- a slow lerp gives the card its lag and its turn as the player runs
				now = now:Lerp(target, math.clamp(dt * 9, 0, 1))
			end
			smoothed[c.slot] = now
			c.part.CFrame = now
		end
	end)
	print(string.format("[Companions] %d floating cards, cards %s", #cards, cardsOn and "on" or "off"))
end)
