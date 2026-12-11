--!nonstrict
-- StarterPlayerScripts/BetaClient/GirlCardsClient
-- Pass 59: the card is the companion. One card floats at the right shoulder and turns to the camera
-- by itself, a chibi can ride there instead if the player picks that, the rest of the party shows as
-- small cards at the right edge, and the collection is one page of cards.
-- Phone first: large type, calm panels, nothing new at the top right.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local CardArt = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CardArt"))
local remotes = ReplicatedStorage:WaitForChild("GirlCardRemotes")
local StateFn = remotes:WaitForChild("State")
local PartyFn = remotes:WaitForChild("SetParty")
local ModeFn = remotes:WaitForChild("SetMode")
local ChangedEv = remotes:WaitForChild("Changed")
local RevealEv = remotes:WaitForChild("Reveal")

local state = { girls = {}, party = { "miner" } }
local shown = {} -- drawn cards by key, so a redraw is cheap
local chibi = nil
local shoulder = nil

local gui = Instance.new("ScreenGui")
gui.Name = "GirlCards"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
gui.Parent = player:WaitForChild("PlayerGui")

local function girlById(id)
	for _, g in ipairs(state.girls) do
		if g.id == id then
			return g
		end
	end
	return nil
end

local function activeGirl()
	return girlById(state.party[1] or "miner") or state.girls[1]
end

-- ---------------------------------------------------------------- the shoulder card
local function makeShoulder()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return nil
	end
	if shoulder and shoulder.Parent then
		shoulder.Parent = nil
	end
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "ShoulderCard"
	billboard.Size = UDim2.fromScale(2.1, 3.15)
	billboard.StudsOffset = Vector3.new(2.2, 4.0, 0)
	billboard.AlwaysOnTop = false
	billboard.LightInfluence = 0
	billboard.MaxDistance = 60
	billboard.Adornee = root
	billboard.Parent = root
	local holder = Instance.new("Frame")
	holder.Name = "Card holder"
	holder.Size = UDim2.fromScale(1, 1)
	holder.BackgroundTransparency = 1
	holder.Parent = billboard
	shoulder = billboard
	return billboard
end

local function drawShoulder()
	local girl = activeGirl()
	if not girl or not shoulder then
		return
	end
	local holder = shoulder:FindFirstChild("Card holder")
	if not holder then
		return
	end
	holder:ClearAllChildren()
	CardArt.draw(holder, CardArt.byId[girl.id] or girl, {
		met = girl.met,
		bond = (girl.bond or 0) / 100,
	})
end

-- ---------------------------------------------------------------- the chibi
local function clearChibi()
	if chibi then
		for _, d in ipairs(chibi:GetDescendants()) do
			if d:IsA("BasePart") then
				d:Destroy()
			end
		end
		chibi:Destroy()
		chibi = nil
	end
end

local function part(parent, name, size, colour, cframe, shape)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = Enum.Material.SmoothPlastic
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Massless = true
	p.CFrame = cframe
	if shape then
		p.Shape = shape
	end
	p.Parent = parent
	return p
end

local function makeChibi(girl)
	clearChibi()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return
	end
	local data = CardArt.byId[girl.id] or girl
	local model = Instance.new("Model")
	model.Name = "ShoulderChibi"
	model.Parent = character
	chibi = model

	local base = root.CFrame * CFrame.new(1.6, 2.15, 0)
	local body = part(model, "Chibi body", Vector3.new(0.62, 0.68, 0.46), data.cloth or Color3.fromRGB(120, 96, 72), base)
	part(model, "Chibi skirt", Vector3.new(0.7, 0.3, 0.52), data.familyColour or Color3.fromRGB(80, 96, 72), base * CFrame.new(0, -0.4, 0))
	part(model, "Chibi leg", Vector3.new(0.19, 0.4, 0.19), data.skin or Color3.fromRGB(170, 132, 104), base * CFrame.new(-0.14, -0.62, 0))
	part(model, "Chibi leg", Vector3.new(0.19, 0.4, 0.19), data.skin or Color3.fromRGB(170, 132, 104), base * CFrame.new(0.14, -0.62, 0))
	local head = part(model, "Chibi head", Vector3.new(0.78, 0.78, 0.78), data.skin or Color3.fromRGB(170, 132, 104), base * CFrame.new(0, 0.58, 0), Enum.PartType.Ball)
	part(model, "Chibi hair", Vector3.new(0.8, 0.36, 0.8), data.hair or Color3.fromRGB(50, 40, 34), base * CFrame.new(0, 0.78, 0), Enum.PartType.Ball)
	part(model, "Chibi collar", Vector3.new(0.66, 0.12, 0.5), data.accent or Color3.fromRGB(220, 200, 160), base * CFrame.new(0, 0.28, 0))
	_ = body

	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") then
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = root
			weld.Part1 = d
			weld.Parent = d
		end
	end
	-- a small bob so the chibi reads alive
	local t0 = os.clock()
	local conn
	conn = RunService.Heartbeat:Connect(function()
		if not chibi or chibi ~= model or not model.Parent then
			conn:Disconnect()
			return
		end
		local t = os.clock() - t0
		head.CFrame = base * CFrame.new(0, 0.58 + math.sin(t * 2.2) * 0.05, 0)
	end)
end

local function refreshCompanion()
	local girl = activeGirl()
	if not girl then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return
	end
	-- keep the card off the road: further right and a little above the eye
	if shoulder then
		shoulder.StudsOffset = Vector3.new(2.2, 4.0, 0)
	end
	if girl.mode == "chibi" then
		if shoulder then
			shoulder.Enabled = false
		end
		makeChibi(girl)
	else
		clearChibi()
		if not shoulder or shoulder.Parent ~= root then
			makeShoulder()
		end
		if shoulder then
			shoulder.Enabled = true
		end
		drawShoulder()
	end
end

-- ---------------------------------------------------------------- the party edge
local edge = Instance.new("Frame")
edge.Name = "Party edge"
edge.AnchorPoint = Vector2.new(1, 0.5)
edge.Position = UDim2.new(1, -10, 0.5, 0)
edge.Size = UDim2.new(0, 62, 0, 168)
edge.BackgroundTransparency = 1
edge.Parent = gui

local edgeTitle = Instance.new("TextLabel")
edgeTitle.Name = "Title"
edgeTitle.BackgroundTransparency = 1
edgeTitle.Size = UDim2.new(1, 0, 0, 16)
edgeTitle.Font = Enum.Font.GothamBold
edgeTitle.TextSize = 10
edgeTitle.TextColor3 = Color3.fromRGB(214, 201, 176)
edgeTitle.Text = "PARTY  [Q]"
edgeTitle.Parent = edge

local edgeCards = {}

local function drawEdge()
	for _, f in ipairs(edgeCards) do
		f:Destroy()
	end
	edgeCards = {}
	local others = {}
	for i = 2, #state.party do
		local g = girlById(state.party[i])
		if g then
			table.insert(others, g)
		end
	end
	for i, girl in ipairs(others) do
		local slot = Instance.new("Frame")
		slot.Name = "Slot " .. girl.id
		slot.Position = UDim2.new(0, 0, 0, 20 + (i - 1) * 74)
		slot.Size = UDim2.new(0, 58, 0, 70)
		slot.BackgroundTransparency = 1
		slot.Parent = edge
		local inner = Instance.new("Frame")
		inner.Size = UDim2.fromScale(1, 1)
		inner.BackgroundTransparency = 1
		inner.Parent = slot
		CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = (girl.bond or 0) / 100 })
		local button = Instance.new("TextButton")
		button.Size = UDim2.fromScale(1, 1)
		button.BackgroundTransparency = 1
		button.Text = ""
		button.Parent = slot
		button.Activated:Connect(function()
			local list = table.clone(state.party)
			local mine = table.find(list, girl.id)
			if mine then
				list[1], list[mine] = list[mine], list[1]
				state = PartyFn:InvokeServer(list) or state
				refreshAll()
			end
		end)
		table.insert(edgeCards, slot)
	end
end

-- ---------------------------------------------------------------- the collection page
local page = Instance.new("Frame")
page.Name = "Collection"
page.Size = UDim2.fromScale(1, 1)
page.BackgroundColor3 = Color3.fromRGB(14, 12, 16)
page.BackgroundTransparency = 0.08
page.Visible = false
page.ZIndex = 30
page.Parent = gui

local pageTitle = Instance.new("TextLabel")
pageTitle.BackgroundTransparency = 1
pageTitle.Position = UDim2.new(0, 0, 0, 18)
pageTitle.Size = UDim2.new(1, 0, 0, 34)
pageTitle.Font = Enum.Font.GothamBold
pageTitle.TextSize = 24
pageTitle.TextColor3 = Color3.fromRGB(246, 240, 230)
pageTitle.Text = "YOUR CARDS"
pageTitle.Parent = page

local pageHint = Instance.new("TextLabel")
pageHint.BackgroundTransparency = 1
pageHint.Position = UDim2.new(0, 0, 0, 50)
pageHint.Size = UDim2.new(1, 0, 0, 20)
pageHint.Font = Enum.Font.Gotham
pageHint.TextSize = 13
pageHint.TextColor3 = Color3.fromRGB(186, 146, 84)
pageHint.Text = "tap a card to put her on your shoulder  ·  [C] to close"
pageHint.Parent = page

local grid = Instance.new("Frame")
grid.Name = "Grid"
grid.AnchorPoint = Vector2.new(0.5, 0)
grid.Position = UDim2.new(0.5, 0, 0, 84)
grid.Size = UDim2.new(0, 660, 0, 420)
grid.BackgroundTransparency = 1
grid.Parent = page
local layout = Instance.new("UIGridLayout")
layout.CellSize = UDim2.new(0, 200, 0, 300)
layout.CellPadding = UDim2.new(0, 16, 0, 16)
layout.SortOrder = Enum.SortOrder.LayoutOrder
layout.Parent = grid

local function drawPage()
	for _, c in ipairs(grid:GetChildren()) do
		if c:IsA("Frame") then
			c:Destroy()
		end
	end
	for i, girl in ipairs(state.girls) do
		local slot = Instance.new("Frame")
		slot.Name = "Card slot " .. girl.id
		slot.LayoutOrder = i
		slot.BackgroundTransparency = 1
		slot.Parent = grid
		local inner = Instance.new("Frame")
		inner.Size = UDim2.fromScale(1, 1)
		inner.BackgroundTransparency = 1
		inner.Parent = slot
		CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = (girl.bond or 0) / 100 })
		local button = Instance.new("TextButton")
		button.Size = UDim2.fromScale(1, 1)
		button.BackgroundTransparency = 1
		button.Text = ""
		button.Parent = slot
		button.Activated:Connect(function()
			if not girl.met then
				return
			end
			local list = { girl.id }
			for _, id in ipairs(state.party) do
				if id ~= girl.id and #list < 3 then
					table.insert(list, id)
				end
			end
			state = PartyFn:InvokeServer(list) or state
			refreshAll()
		end)
	end
end

-- ---------------------------------------------------------------- the reveal cinematic
local cinema = Instance.new("Frame")
cinema.Name = "Reveal"
cinema.Size = UDim2.fromScale(1, 1)
cinema.BackgroundColor3 = Color3.fromRGB(8, 6, 10)
cinema.BackgroundTransparency = 0.15
cinema.Visible = false
cinema.ZIndex = 40
cinema.Parent = gui

local cinemaCard = Instance.new("Frame")
cinemaCard.Name = "Card"
cinemaCard.AnchorPoint = Vector2.new(0.5, 0.5)
cinemaCard.Position = UDim2.fromScale(0.5, 0.46)
cinemaCard.Size = UDim2.new(0, 260, 0, 390)
cinemaCard.BackgroundTransparency = 1
cinemaCard.ZIndex = 41
cinemaCard.Parent = cinema

local cinemaName = Instance.new("TextLabel")
cinemaName.BackgroundTransparency = 1
cinemaName.Position = UDim2.new(0, 0, 1, -74)
cinemaName.Size = UDim2.new(1, 0, 0, 30)
cinemaName.Font = Enum.Font.GothamBold
cinemaName.TextSize = 26
cinemaName.TextColor3 = Color3.fromRGB(246, 240, 230)
cinemaName.ZIndex = 41
cinemaName.Parent = cinema

local cinemaLine = Instance.new("TextLabel")
cinemaLine.BackgroundTransparency = 1
cinemaLine.Position = UDim2.new(0, 0, 1, -42)
cinemaLine.Size = UDim2.new(1, 0, 0, 20)
cinemaLine.Font = Enum.Font.Gotham
cinemaLine.TextSize = 14
cinemaLine.TextColor3 = Color3.fromRGB(186, 146, 84)
cinemaLine.Text = "her card is yours  ·  tap to skip"
cinemaLine.ZIndex = 41
cinemaLine.Parent = cinema

local cinemaToken = 0
local cinemaConn = nil

local function endReveal()
	cinemaToken += 1
	cinema.Visible = false
	cinemaCard:ClearAllChildren()
	if cinemaConn then
		cinemaConn:Disconnect()
		cinemaConn = nil
	end
end

local function playReveal(girlId)
	local girl = girlById(girlId)
	if not girl then
		return
	end
	cinemaToken += 1
	local token = cinemaToken
	cinemaCard:ClearAllChildren()
	CardArt.draw(cinemaCard, CardArt.byId[girl.id] or girl, { met = true, bond = 1 })
	cinemaName.Text = string.upper(girl.name)
	cinema.Visible = true
	cinema.BackgroundTransparency = 0.85
	cinemaCard.Size = UDim2.new(0, 150, 0, 225)
	local t0 = os.clock()
	cinemaConn = RunService.Heartbeat:Connect(function()
		if token ~= cinemaToken then
			return
		end
		local t = os.clock() - t0
		local grow = math.min(1, t / 0.45)
		cinemaCard.Size = UDim2.new(0, 150 + 110 * grow, 0, 225 + 165 * grow)
		cinema.BackgroundTransparency = 0.85 - 0.7 * grow
		if t > 3 then
			endReveal()
		end
	end)
	local skip = UserInputService.InputBegan:Connect(function(input, processed)
		if processed then
			return
		end
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch
			or input.KeyCode == Enum.KeyCode.Space then
			skip:Disconnect()
			if token == cinemaToken then
				endReveal()
			end
		end
	end)
end

-- ---------------------------------------------------------------- wiring
local function refreshAll()
	state = StateFn:InvokeServer() or state
	refreshCompanion()
	drawEdge()
	drawPage()
end

local openButton = Instance.new("TextButton")
openButton.Name = "Cards button"
openButton.AnchorPoint = Vector2.new(0, 1)
openButton.Position = UDim2.new(0, 12, 1, -116)
openButton.Size = UDim2.new(0, 104, 0, 40)
openButton.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
openButton.BackgroundTransparency = 0.15
openButton.Font = Enum.Font.GothamBold
openButton.TextSize = 15
openButton.TextColor3 = Color3.fromRGB(246, 240, 230)
openButton.Text = "CARDS"
openButton.Parent = gui
local openCorner = Instance.new("UICorner")
openCorner.CornerRadius = UDim.new(0, 8)
openCorner.Parent = openButton
local openStroke = Instance.new("UIStroke")
openStroke.Color = Color3.fromRGB(186, 146, 84)
openStroke.Thickness = 1.4
openStroke.Parent = openButton

local function togglePage(on)
	page.Visible = (on ~= nil) and on or not page.Visible
	if page.Visible then
		drawPage()
	end
end

openButton.Activated:Connect(function()
	togglePage()
end)

UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.C then
		togglePage()
	elseif input.KeyCode == Enum.KeyCode.Q then
		if #state.party > 1 then
			local list = table.clone(state.party)
			local first = table.remove(list, 1)
			table.insert(list, first)
			state = PartyFn:InvokeServer(list) or state
			refreshAll()
		end
	end
end)

ChangedEv.OnClientEvent:Connect(function(fresh)
	if fresh then
		state = fresh
	end
	refreshAll()
end)

RevealEv.OnClientEvent:Connect(function(fresh, girlId)
	if fresh then
		state = fresh
	end
	refreshAll()
	playReveal(girlId)
end)

player.CharacterAdded:Connect(function()
	task.wait(0.6)
	shoulder = nil
	refreshAll()
end)

task.spawn(function()
	state = StateFn:InvokeServer() or state
	refreshCompanion()
	drawEdge()
	drawPage()
	-- gentle bob on the shoulder card, so it floats and never sits still
	local t0 = os.clock()
	RunService.Heartbeat:Connect(function()
		if shoulder and shoulder.Parent then
			local t = os.clock() - t0
			shoulder.StudsOffset = Vector3.new(2.2, 4.0 + math.sin(t * 1.8) * 0.09, 0)
		end
	end)
	print(string.format("[Cards] client ready: %d girls, party %s", #state.girls, table.concat(state.party, ",")))
end)
