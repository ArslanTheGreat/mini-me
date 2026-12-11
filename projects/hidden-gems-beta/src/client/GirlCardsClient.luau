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
local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))
local remotes = ReplicatedStorage:WaitForChild("GirlCardRemotes")
local StateFn = remotes:WaitForChild("State")
local PartyFn = remotes:WaitForChild("SetParty")
local ModeFn = remotes:WaitForChild("SetMode")
local ChangedEv = remotes:WaitForChild("Changed")
local RevealEv = remotes:WaitForChild("Reveal")

local state = { girls = {}, party = { "mica" } }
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
	return girlById(state.party[1] or "mica") or state.girls[1]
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
	-- Pass 60: the companion is GirlCompanions now: a chibi on the shoulder and her card trailing.
	-- This module keeps the collection, the edge stack and the reveal.
	return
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
-- Grouped by rarity, top tier first, with a family filter and a count per tier. Phone first.
local page = Instance.new("Frame")
page.Name = "Collection"
page.Size = UDim2.fromScale(1, 1)
page.BackgroundColor3 = Color3.fromRGB(14, 12, 16)
page.BackgroundTransparency = 0
page.Visible = false
page.ZIndex = 30
page.Parent = gui

local pageTitle = Instance.new("TextLabel")
pageTitle.BackgroundTransparency = 1
pageTitle.Position = UDim2.new(0, 16, 0, 12)
pageTitle.Size = UDim2.new(1, -220, 0, 30)
pageTitle.Font = Enum.Font.GothamBold
pageTitle.TextSize = 22
pageTitle.TextXAlignment = Enum.TextXAlignment.Left
pageTitle.TextColor3 = Color3.fromRGB(246, 240, 230)
pageTitle.Text = "YOUR CARDS"
pageTitle.ZIndex = 31
pageTitle.Parent = page

local countLabel = Instance.new("TextLabel")
countLabel.Name = "Count"
countLabel.BackgroundTransparency = 1
countLabel.AnchorPoint = Vector2.new(1, 0)
countLabel.Position = UDim2.new(1, -16, 0, 14)
countLabel.Size = UDim2.new(0, 190, 0, 26)
countLabel.Font = Enum.Font.GothamBold
countLabel.TextSize = 16
countLabel.TextXAlignment = Enum.TextXAlignment.Right
countLabel.TextColor3 = Color3.fromRGB(186, 146, 84)
countLabel.Text = "0 / 43"
countLabel.ZIndex = 31
countLabel.Parent = page

local pageHint = Instance.new("TextLabel")
pageHint.BackgroundTransparency = 1
pageHint.Position = UDim2.new(0, 16, 0, 40)
pageHint.Size = UDim2.new(1, -32, 0, 18)
pageHint.Font = Enum.Font.Gotham
pageHint.TextSize = 12
pageHint.TextXAlignment = Enum.TextXAlignment.Left
pageHint.TextColor3 = Color3.fromRGB(186, 146, 84)
pageHint.Text = "tap a card to lead with her  ·  [C] to close"
pageHint.ZIndex = 31
pageHint.Parent = page

-- family filter
local filterBar = Instance.new("Frame")
filterBar.Name = "Filters"
filterBar.Position = UDim2.new(0, 16, 0, 62)
filterBar.Size = UDim2.new(1, -32, 0, 34)
filterBar.BackgroundTransparency = 1
filterBar.ZIndex = 31
filterBar.Parent = page
local filterLayout = Instance.new("UIListLayout")
filterLayout.FillDirection = Enum.FillDirection.Horizontal
filterLayout.Padding = UDim.new(0, 6)
filterLayout.Parent = filterBar

local familyFilter = "ALL"
local filterButtons = {}

local function makeFilter(name, label)
	local b = Instance.new("TextButton")
	b.Name = "Filter " .. name
	b.Size = UDim2.new(0, 84, 0, 32)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.BackgroundTransparency = 0.15
	b.Font = Enum.Font.GothamBold
	b.TextSize = 12
	b.TextColor3 = Color3.fromRGB(214, 201, 176)
	b.Text = label
	b.ZIndex = 32
	b.Parent = filterBar
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 6)
	c.Parent = b
	local st = Instance.new("UIStroke")
	st.Color = (name == "ALL") and Color3.fromRGB(186, 146, 84) or Color3.fromRGB(70, 62, 58)
	st.Thickness = 1.2
	st.Parent = b
	b.Activated:Connect(function()
		familyFilter = name
		for fname, fb in pairs(filterButtons) do
			local stroke = fb:FindFirstChildOfClass("UIStroke")
			if stroke then
				stroke.Color = (fname == familyFilter) and Color3.fromRGB(186, 146, 84) or Color3.fromRGB(70, 62, 58)
			end
		end
		drawPage()
	end)
	filterButtons[name] = b
	return b
end

makeFilter("ALL", "ALL")
for _, fam in ipairs(Roster.families) do
	makeFilter(fam, string.upper(fam))
end

local scroll = Instance.new("ScrollingFrame")
scroll.Name = "Scroll"
scroll.Position = UDim2.new(0, 12, 0, 104)
scroll.Size = UDim2.new(1, -24, 1, -116)
scroll.BackgroundTransparency = 0.25
scroll.BorderSizePixel = 0
scroll.BackgroundColor3 = Color3.fromRGB(10, 9, 12)
scroll.ScrollBarThickness = 6
scroll.ScrollBarImageColor3 = Color3.fromRGB(120, 104, 88)
scroll.AutomaticCanvasSize = Enum.AutomaticSize.Y
scroll.CanvasSize = UDim2.new(0, 0, 0, 0)
scroll.ZIndex = 31
scroll.Parent = page
local scrollList = Instance.new("UIListLayout")
scrollList.Padding = UDim.new(0, 12)
scrollList.SortOrder = Enum.SortOrder.LayoutOrder
scrollList.Parent = scroll

local function drawPage()
	for _, c in ipairs(scroll:GetChildren()) do
		if c:IsA("Frame") then
			c:Destroy()
		end
	end
	local byId = {}
	for _, g in ipairs(state.girls) do
		byId[g.id] = g
	end
	local metCount, total = 0, 0
	for _, g in ipairs(state.girls) do
		if g.met then
			metCount += 1
		end
		total += 1
	end
	countLabel.Text = string.format("%d / %d met", metCount, total)

	local order = 0
	for _, tier in ipairs(Roster.tiers) do
		local group = {}
		for _, g in ipairs(state.girls) do
			if g.rarity == tier and (familyFilter == "ALL" or g.family == familyFilter) then
				table.insert(group, g)
			end
		end
		if #group > 0 then
			order += 1
			-- owned / total for the tier, from the full roster
			local owned, ofTier = 0, 0
			for _, g in ipairs(state.girls) do
				if g.rarity == tier then
					ofTier += 1
					if g.met then
						owned += 1
					end
				end
			end
			local block = Instance.new("Frame")
			block.Name = "Tier " .. tier
			block.LayoutOrder = order
			block.BackgroundTransparency = 1
			block.Parent = scroll

			local head = Instance.new("TextLabel")
			head.Name = "Header"
			head.BackgroundTransparency = 1
			head.Size = UDim2.new(1, 0, 0, 26)
			head.Font = Enum.Font.GothamBold
			head.TextSize = 15
			head.TextXAlignment = Enum.TextXAlignment.Left
			head.TextColor3 = CardArt.rarityInk[tier] or Color3.fromRGB(214, 201, 176)
			head.Text = string.format("%s   %d / %d", string.upper(tier), owned, ofTier)
			head.Parent = block

			local gridFrame = Instance.new("Frame")
			gridFrame.Name = "Grid"
			gridFrame.Position = UDim2.new(0, 0, 0, 28)
			gridFrame.BackgroundTransparency = 1
			gridFrame.Parent = block
			local cols = math.max(2, math.floor(math.max(scroll.AbsoluteSize.X, 600) / 142))
			local rows = math.ceil(#group / cols)
			gridFrame.Size = UDim2.new(1, 0, 0, rows * 208)
			block.Size = UDim2.new(1, 0, 0, 28 + rows * 208)
			local layout = Instance.new("UIGridLayout")
			layout.CellSize = UDim2.new(0, 132, 0, 198)
			layout.CellPadding = UDim2.new(0, 10, 0, 10)
			layout.SortOrder = Enum.SortOrder.LayoutOrder
			layout.Parent = gridFrame

			for i, girl in ipairs(group) do
				local slot = Instance.new("Frame")
				slot.Name = "Card slot " .. girl.id
				slot.LayoutOrder = i
				slot.BackgroundTransparency = 1
				slot.Parent = gridFrame
				local inner = Instance.new("Frame")
				inner.Size = UDim2.fromScale(1, 1)
				inner.BackgroundTransparency = 1
				inner.Parent = slot
				CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = (girl.bond or 0) / 100 })
				if girl.met then
					local button = Instance.new("TextButton")
					button.Size = UDim2.fromScale(1, 1)
					button.BackgroundTransparency = 1
					button.Text = ""
					button.Parent = slot
					button.Activated:Connect(function()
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
		end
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
