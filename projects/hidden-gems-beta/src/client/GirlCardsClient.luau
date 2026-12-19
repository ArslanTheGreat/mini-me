--!nonstrict
-- StarterPlayerScripts/BetaClient/GirlCardsClient
-- GirlCompanions owns the floating party cards at the right shoulder. This module keeps the
-- collection page, the party edge stack and the reveal cinema.
-- Phone first: large type, calm panels, nothing new at the top right.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local HudLayout = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("HudLayout"))
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))
local CardArt = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CardArt"))
local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))
-- Pass 127: the server may start after this client, so wait with a timeout and keep asking. A single failed
-- boot must not leave the cards dead for the whole session.
local function functionOk(inst)
	return inst ~= nil and inst:IsA("RemoteFunction")
end
local function eventOk(inst)
	return inst ~= nil and inst:IsA("RemoteEvent")
end
local function waitForRemotes(timeout, tries)
	for attempt = 1, tries do
		local found = ReplicatedStorage:FindFirstChild("GirlCardRemotes")
		if found and functionOk(found:FindFirstChild("State")) and functionOk(found:FindFirstChild("SetParty")) and eventOk(found:FindFirstChild("Changed")) and eventOk(found:FindFirstChild("Reveal")) then
			print(string.format("[Cards] remotes found on attempt %d", attempt))
			return found
		end
		task.wait(timeout)
	end
	return nil
end

local remotes = waitForRemotes(1, 60)
if not remotes then
	print("[Cards] no GirlCardRemotes after 60 s: card controls stay off, the rest of the HUD is unaffected")
	return "GirlCardsClient: no remotes"
end
local StateFn = remotes:WaitForChild("State")
local PartyFn = remotes:WaitForChild("SetParty")
local ChangedEv = remotes:WaitForChild("Changed")
local RevealEv = remotes:WaitForChild("Reveal")
local TakeFindFn = remotes:WaitForChild("TakeFind")

local state = { girls = {}, party = { "mica" } }
local playerGui = player:WaitForChild("PlayerGui")

-- Forward declarations: makeFilter and the edge cards are built above these two, so the calls
-- inside those closures need the names in scope before the bodies are defined.
local refreshAllNow
local drawPageNow
local detail
local openDetail
local scrollTopForFilter
local clampCollectionScroll
local pendingPageRefresh = false

local gui = Instance.new("ScreenGui")
gui.Name = "GirlCards"
gui.ResetOnSpawn = false
-- Round 16: draw in the safe area like the bag and HUD so the collection page and edge card
-- are not shifted 58 px above the screen on a 320 px phone.
gui.IgnoreGuiInset = false
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
gui.Parent = player:WaitForChild("PlayerGui")

-- Round 16: the collection page and the reveal cinema are modal; they draw above the HUD and mark
-- EdgeMenu so the HUD hides while they are open (the same rule the bag and the shop use).
local page, cinema, closePage
local function syncLayer()
	gui.DisplayOrder = if (page and page.Visible) or (cinema and cinema.Visible) then 60 else 0
end

-- pass 46: a touch drag over a card scrolls the list instead of opening the card.
local TOUCH_DRAG_PX = 12
local function touchDragExceeded(position)
	if type(position) ~= "Vector3" then
		return false
	end
	if not touchDragStart then
		return false
	end
	local dx = position.X - touchDragStart.X
	local dy = position.Y - touchDragStart.Y
	return math.abs(dx) > TOUCH_DRAG_PX or math.abs(dy) > TOUCH_DRAG_PX
end
local touchDragStart = nil
local touchDragMoved = false
-- Pass 61: keep a short cooldown after a drag ends so a release tap never opens a card.
local TOUCH_TAP_COOLDOWN = 0.15
local touchDragInput = nil
local touchDragEndedAt = -math.huge
local function touchDragCooldown(): boolean
	if touchDragMoved then
		return true
	end
	return os.clock() - touchDragEndedAt < TOUCH_TAP_COOLDOWN
end
UserInputService.InputBegan:Connect(function(input, processed)
	if input.UserInputType == Enum.UserInputType.Touch or input.UserInputType == Enum.UserInputType.MouseButton1 then
		-- Pass 61: a second finger during a drag must not reset the drag start or moved flag.
		if touchDragStart == nil then
			touchDragStart = input.Position
			touchDragMoved = false
			touchDragInput = input
		end
	end
end)
UserInputService.InputChanged:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.Touch and touchDragStart and touchDragExceeded(input.Position) then
		touchDragMoved = true
	end
end)
UserInputService.InputEnded:Connect(function(input)
	if input.UserInputType == Enum.UserInputType.Touch then
		if touchDragMoved then
			touchDragEndedAt = os.clock()
		end
		touchDragStart = nil
		touchDragInput = nil
	end
end)

-- Pass 61: one card tap at a time, with a short debounce and an in-flight lock for slow phone taps.
local CARD_TAP_DEBOUNCE = 0.45
local cardTapBusy = false
local cardTapLastAt = -math.huge
local cardTapLastId = nil
local cardTapToken = 0
local function claimCardTap(girlId): boolean
	if cardTapBusy then
		return false
	end
	if detail and detail.Visible then
		return false
	end
	local now = os.clock()
	if girlId == cardTapLastId and now - cardTapLastAt < CARD_TAP_DEBOUNCE then
		return false
	end
	cardTapBusy = true
	cardTapLastAt = now
	cardTapLastId = girlId
	cardTapToken += 1
	local token = cardTapToken
	task.delay(1, function()
		if cardTapToken == token then
			cardTapBusy = false
		end
	end)
	return true
end
local function releaseCardTap()
	cardTapToken += 1
	cardTapBusy = false
end
-- Pass 61: close the talk prompt through its own hide path before the page draws.
local function closeTalkPrompt(): boolean
	local ok, talkBox = pcall(function()
		return require(script.Parent:WaitForChild("TalkBox", 0.5))
	end)
	if not ok or type(talkBox) ~= "table" or type(talkBox.hide) ~= "function" then
		return false
	end
	local hid = pcall(talkBox.hide)
	return hid
end

-- pass 46: an invisible 112 x 44 touch pad surrounds the visible 100 x 26 close button.
local function addClosePad(parent, button, zIndex, onTap)
	if typeof(parent) ~= "Instance" or typeof(button) ~= "Instance" then
		return nil
	end
	local pad = Instance.new("TextButton")
	pad.Name = tostring(button.Name) .. " touch pad"
	pad.AnchorPoint = button.AnchorPoint
	pad.Position = UDim2.new(button.Position.X.Scale, button.Position.X.Offset - 6, button.Position.Y.Scale, button.Position.Y.Offset - 9)
	pad.Size = UDim2.fromOffset(CloseButton.W + 12, CardArt.TOUCH_MIN)
	pad.BackgroundTransparency = 1
	pad.Text = ""
	pad.AutoButtonColor = false
	pad.Active = true
	pad.ZIndex = zIndex
	pad.Parent = parent
	pad.Activated:Connect(function()
		if type(onTap) == "function" then
			onTap()
		end
	end)
	return pad
end

local function girlById(id)
	local list = type(state.girls) == "table" and state.girls or {}
	for _, g in ipairs(list) do
		if type(g) == "table" and g.id == id then
			return g
		end
	end
	return nil
end


-- Pass 65: one find prompt at a time. It names the nearest un-met girl from the server attribute;
-- one tap sends TakeFind for that one girl only and hides the prompt while the request is in flight.
local findPrompt = Instance.new("TextButton")
findPrompt.Name = "Find prompt"
findPrompt.AnchorPoint = Vector2.new(0.5, 0)
findPrompt.Position = UDim2.new(0.5, 0, 1, -84)
findPrompt.Size = UDim2.fromOffset(260, 44)
findPrompt.BackgroundColor3 = Color3.fromRGB(26, 22, 20)
findPrompt.BackgroundTransparency = 0.08
findPrompt.BorderSizePixel = 0
findPrompt.Text = ""
findPrompt.AutoButtonColor = false
findPrompt.Active = true
findPrompt.Visible = false
findPrompt.ZIndex = 20
findPrompt.Parent = gui
local findPromptCorner = Instance.new("UICorner")
findPromptCorner.CornerRadius = UDim.new(0, 8)
findPromptCorner.Parent = findPrompt
local findPromptEdge = Instance.new("UIStroke")
findPromptEdge.Name = "Find prompt edge"
findPromptEdge.Color = Color3.fromRGB(110, 103, 92)
findPromptEdge.Thickness = 1
findPromptEdge.Transparency = 0.3
findPromptEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
findPromptEdge.Parent = findPrompt
local findPromptLabel = Instance.new("TextLabel")
findPromptLabel.Name = "Find prompt text"
findPromptLabel.BackgroundTransparency = 1
findPromptLabel.Position = UDim2.fromOffset(10, 4)
findPromptLabel.Size = UDim2.new(1, -20, 1, -8)
findPromptLabel.Font = Enum.Font.BuilderSansBold
findPromptLabel.TextSize = 14
findPromptLabel.TextScaled = false
findPromptLabel.TextColor3 = Color3.fromRGB(246, 240, 230)
findPromptLabel.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
findPromptLabel.TextStrokeTransparency = 0.5
findPromptLabel.TextXAlignment = Enum.TextXAlignment.Center
findPromptLabel.TextYAlignment = Enum.TextYAlignment.Center
findPromptLabel.TextTruncate = Enum.TextTruncate.None
findPromptLabel.Text = ""
findPromptLabel.ZIndex = 21
findPromptLabel.Parent = findPrompt
local findPromptId = nil
local findPromptBusy = false

local function refreshFindPrompt()
	local id = player:GetAttribute("HG_FindPrompt")
	local row = type(id) == "string" and CardArt.byId[id] or nil
	local live = type(id) == "string" and girlById(id) or nil
	if type(row) ~= "table" or type(id) ~= "string" or (live and live.met == true) then
		findPromptId = nil
		findPrompt.Visible = false
		findPromptLabel.Text = ""
		return
	end
	findPromptId = id
	findPromptLabel.Text = "Take " .. tostring(row.name) .. " - " .. tostring(row.rank) .. " " .. tostring(row.rarity)
	findPrompt.Visible = true
end

findPrompt.Activated:Connect(function()
	if findPromptBusy then
		return
	end
	local id = findPromptId
	if type(id) ~= "string" then
		return
	end
	findPromptBusy = true
	findPromptId = nil
	findPrompt.Visible = false
	local ok, fresh = pcall(function()
		return TakeFindFn:InvokeServer(id)
	end)
	if ok and type(fresh) == "table" then
		state = fresh
		refreshAllNow()
	end
	findPromptBusy = false
	refreshFindPrompt()
end)

player:GetAttributeChangedSignal("HG_FindPrompt"):Connect(refreshFindPrompt)

-- ---------------------------------------------------------------- the party edge
local edge = Instance.new("Frame")
edge.Name = "Party edge"
edge.AnchorPoint = Vector2.new(1, 0)
-- Round 16: below the FINAL/PICK top controls so the edge card never sits under them.
edge.Position = UDim2.new(1, -HudLayout.MARGIN, 0, 160)
-- pass 231: the edge stack follows the wider 96 x 140 card face
edge.Size = UDim2.new(0, CardArt.W + 4, 0, CardArt.H + 4)
edge.BackgroundTransparency = 1
edge.Visible = false
edge.Parent = gui

local edgeTitle = Instance.new("TextLabel")
edgeTitle.Name = "Title"
edgeTitle.BackgroundTransparency = 1
edgeTitle.Size = UDim2.new(1, 0, 0, 16)
edgeTitle.Font = Enum.Font.BuilderSansBold
edgeTitle.TextSize = 12
edgeTitle.TextColor3 = Color3.fromRGB(214, 201, 176)
-- Pass 123: a display name, never a raw key hint. HudLayout.displayName turns "Party [Q]" into "Party".
edgeTitle.Text = HudLayout.displayName("PARTY")
edgeTitle.TextTruncate = Enum.TextTruncate.AtEnd
edgeTitle.Parent = edge
edgeTitle.TextStrokeColor3 = Color3.fromRGB(20, 17, 15)
edgeTitle.TextStrokeTransparency = 0.5
local edgeRule = Instance.new("Frame")
edgeRule.Name = "Title rule"
edgeRule.Position = UDim2.new(0, 0, 0, 16)
edgeRule.Size = UDim2.new(1, 0, 0, 1)
edgeRule.BackgroundColor3 = Color3.fromRGB(110, 103, 92)
edgeRule.BackgroundTransparency = 0.35
edgeRule.BorderSizePixel = 0
edgeRule.ZIndex = 1
edgeRule.Parent = edge

local edgeCards = {}

local function drawEdge()
	for _, f in ipairs(edgeCards) do
		f:Destroy()
	end
	edgeCards = {}
	local others = {}
	local party = type(state.party) == "table" and state.party or {}
	for i = 2, #party do
		local g = girlById(party[i])
		-- Pass 60: a party swap that removed this girl cannot leave her edge card behind.
		if type(g) == "table" and g.id == party[i] then
			if type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge) then
				table.insert(others, g)
			end
		end
	end
	edge.Visible = #others > 0
	local camera = workspace.CurrentCamera
	local viewH = (camera and camera.ViewportSize.Y) or 0
	if viewH ~= viewH or viewH < 1 then
		viewH = 480
	end
	if math.abs(viewH) == math.huge then
		viewH = 480
	end
	local fitSlots = math.max(1, math.floor((viewH - 30) / (CardArt.H + 10)))
	while #others > fitSlots do
		table.remove(others)
	end
	local edgeTop = 96 + 20
	local maxFit = math.max(1, math.floor((viewH - edgeTop - CardArt.H) / (CardArt.H + 10)) + 1)
	while #others > maxFit do
		table.remove(others)
	end
	if maxFit > 3 then
		maxFit = 3
	end
	while #others > maxFit do
		table.remove(others)
	end
	local viewW = (camera and camera.ViewportSize.X) or 0
	if viewW ~= viewW or viewW < 1 then
		viewW = 320
	end
	if viewW == math.huge then
		viewW = 320
	end
	if viewW < CardArt.W + 4 + HudLayout.MARGIN then
		table.clear(others)
	end
	if viewH < edgeTop + CardArt.H then
		table.clear(others)
	end
	edge.Visible = #others > 0
	for i, girl in ipairs(others) do
		local slot = Instance.new("Frame")
		local slotId = tostring(girl.id)
		if type(girl.id) ~= "string" and type(girl.id) ~= "number" then
			slotId = "?"
		end
		if type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge) then
			slotId = "?"
		end
		slot.Name = "Slot " .. slotId
		if slotId == "" then
			slot.Name = "Slot ?"
		end
		if string.match(slotId, "%S") == nil then
			slot.Name = "Slot" .. " ?"
		end
		slot.Name = string.gsub(slot.Name, "%c+", " ")
		-- margin from the edge, gap between the cards: two never touch and never clip
		slot.AnchorPoint = Vector2.new(1, 0)
		slot.Position = UDim2.new(1, 0, 0, 20 + (i - 1) * (CardArt.H + 10))
		slot.Size = UDim2.fromOffset(CardArt.W, CardArt.H)
		slot.BackgroundTransparency = 1
		slot.Parent = edge
		local edgeMount = Instance.new("Frame")
		edgeMount.Name = "Edge mount"
		edgeMount.Position = UDim2.fromOffset(-2, -2)
		edgeMount.Size = UDim2.fromOffset(CardArt.W + 4, CardArt.H + 4)
		edgeMount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)
		edgeMount.BackgroundTransparency = 0.08
		edgeMount.BorderSizePixel = 0
		edgeMount.ZIndex = 0
		edgeMount.Parent = slot
		local edgeMountCorner = Instance.new("UICorner")
		edgeMountCorner.CornerRadius = UDim.new(0, 10)
		edgeMountCorner.Parent = edgeMount
		local edgeMountEdge = Instance.new("UIStroke")
		edgeMountEdge.Name = "Edge mount edge"
		edgeMountEdge.Color = Color3.fromRGB(110, 103, 92)
		edgeMountEdge.Thickness = 1
		edgeMountEdge.Transparency = 0.35
		edgeMountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		edgeMountEdge.Parent = edgeMount
		local edgeMountTop = Instance.new("Frame")
		edgeMountTop.Name = "Edge mount top"
		edgeMountTop.Position = UDim2.fromOffset(2, 1)
		edgeMountTop.Size = UDim2.new(1, -4, 0, 1)
		edgeMountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountTop.BackgroundTransparency = 0.65
		edgeMountTop.BorderSizePixel = 0
		edgeMountTop.ZIndex = 1
		edgeMountTop.Parent = edgeMount
		local edgeMountRailTop = Instance.new("Frame")
		edgeMountRailTop.Name = "Edge mount rail top"
		edgeMountRailTop.Position = UDim2.fromOffset(10, 3)
		edgeMountRailTop.Size = UDim2.new(1, -20, 0, 1)
		edgeMountRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountRailTop.BackgroundTransparency = 0.75
		edgeMountRailTop.BorderSizePixel = 0
		edgeMountRailTop.ZIndex = 1
		edgeMountRailTop.Parent = edgeMount
		local edgeMountRailCapLeft = Instance.new("Frame")
		edgeMountRailCapLeft.Name = "Edge mount rail cap left"
		edgeMountRailCapLeft.Position = UDim2.fromOffset(8, 2)
		edgeMountRailCapLeft.Size = UDim2.fromOffset(2, 3)
		edgeMountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountRailCapLeft.BackgroundTransparency = 0.65
		edgeMountRailCapLeft.BorderSizePixel = 0
		edgeMountRailCapLeft.ZIndex = 1
		edgeMountRailCapLeft.Parent = edgeMount
		local edgeMountRailCapRight = Instance.new("Frame")
		edgeMountRailCapRight.Name = "Edge mount rail cap right"
		edgeMountRailCapRight.Position = UDim2.new(1, -10, 0, 2)
		edgeMountRailCapRight.Size = UDim2.fromOffset(2, 3)
		edgeMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountRailCapRight.BackgroundTransparency = 0.65
		edgeMountRailCapRight.BorderSizePixel = 0
		edgeMountRailCapRight.ZIndex = 1
		edgeMountRailCapRight.Parent = edgeMount
		local edgeMountCornerTopLeft = Instance.new("Frame")
		edgeMountCornerTopLeft.Name = "Edge mount corner top left"
		edgeMountCornerTopLeft.Position = UDim2.fromOffset(1, 1)
		edgeMountCornerTopLeft.Size = UDim2.fromOffset(1, 1)
		edgeMountCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountCornerTopLeft.BackgroundTransparency = 0.65
		edgeMountCornerTopLeft.BorderSizePixel = 0
		edgeMountCornerTopLeft.ZIndex = 1
		edgeMountCornerTopLeft.Parent = edgeMount
		local edgeMountCornerTopRight = Instance.new("Frame")
		edgeMountCornerTopRight.Name = "Edge mount corner top right"
		edgeMountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)
		edgeMountCornerTopRight.Size = UDim2.fromOffset(1, 1)
		edgeMountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountCornerTopRight.BackgroundTransparency = 0.65
		edgeMountCornerTopRight.BorderSizePixel = 0
		edgeMountCornerTopRight.ZIndex = 1
		edgeMountCornerTopRight.Parent = edgeMount
		local edgeMountLip = Instance.new("Frame")
		edgeMountLip.Name = "Edge mount lip"
		edgeMountLip.Position = UDim2.fromOffset(2, 0)
		edgeMountLip.Size = UDim2.new(1, -4, 0, 2)
		edgeMountLip.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountLip.BackgroundTransparency = 0.45
		edgeMountLip.BorderSizePixel = 0
		edgeMountLip.ZIndex = 1
		edgeMountLip.Parent = edgeMount
		local edgeMountLipCapLeft = Instance.new("Frame")
		edgeMountLipCapLeft.Name = "Edge mount lip cap left"
		edgeMountLipCapLeft.Position = UDim2.new(0, 1, 0, 0)
		edgeMountLipCapLeft.Size = UDim2.fromOffset(1, 2)
		edgeMountLipCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountLipCapLeft.BackgroundTransparency = 0.5
		edgeMountLipCapLeft.BorderSizePixel = 0
		edgeMountLipCapLeft.ZIndex = 1
		edgeMountLipCapLeft.Parent = edgeMount
		local edgeMountLipCapRight = Instance.new("Frame")
		edgeMountLipCapRight.Name = "Edge mount lip cap right"
		edgeMountLipCapRight.Position = UDim2.new(1, -2, 0, 0)
		edgeMountLipCapRight.Size = UDim2.fromOffset(1, 2)
		edgeMountLipCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountLipCapRight.BackgroundTransparency = 0.5
		edgeMountLipCapRight.BorderSizePixel = 0
		edgeMountLipCapRight.ZIndex = 1
		edgeMountLipCapRight.Parent = edgeMount
		local edgeMountBase = Instance.new("Frame")
		edgeMountBase.Name = "Edge mount base"
		edgeMountBase.Position = UDim2.new(0, 2, 1, -2)
		edgeMountBase.Size = UDim2.new(1, -4, 0, 1)
		edgeMountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
		edgeMountBase.BackgroundTransparency = 0.55
		edgeMountBase.BorderSizePixel = 0
		edgeMountBase.ZIndex = 1
		edgeMountBase.Parent = edgeMount
		local edgeMountBaseCapLeft = Instance.new("Frame")
		edgeMountBaseCapLeft.Name = "Edge mount base cap left"
		edgeMountBaseCapLeft.Position = UDim2.new(0, 1, 1, -2)
		edgeMountBaseCapLeft.Size = UDim2.fromOffset(1, 2)
		edgeMountBaseCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountBaseCapLeft.BackgroundTransparency = 0.6
		edgeMountBaseCapLeft.BorderSizePixel = 0
		edgeMountBaseCapLeft.ZIndex = 1
		edgeMountBaseCapLeft.Parent = edgeMount
		local edgeMountBaseCapRight = Instance.new("Frame")
		edgeMountBaseCapRight.Name = "Edge mount base cap right"
		edgeMountBaseCapRight.Position = UDim2.new(1, -2, 1, -2)
		edgeMountBaseCapRight.Size = UDim2.fromOffset(1, 2)
		edgeMountBaseCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountBaseCapRight.BackgroundTransparency = 0.6
		edgeMountBaseCapRight.BorderSizePixel = 0
		edgeMountBaseCapRight.ZIndex = 1
		edgeMountBaseCapRight.Parent = edgeMount
		local edgeMountFoot = Instance.new("Frame")
		edgeMountFoot.Name = "Edge mount foot"
		edgeMountFoot.Position = UDim2.new(0, 2, 1, -2)
		edgeMountFoot.Size = UDim2.new(1, -4, 0, 2)
		edgeMountFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
		edgeMountFoot.BackgroundTransparency = 0.15
		edgeMountFoot.BorderSizePixel = 0
		edgeMountFoot.ZIndex = 1
		edgeMountFoot.Parent = edgeMount
		local edgeMountFootLine = Instance.new("Frame")
		edgeMountFootLine.Name = "Edge mount foot line"
		edgeMountFootLine.Position = UDim2.new(0, 4, 1, -4)
		edgeMountFootLine.Size = UDim2.new(1, -8, 0, 1)
		edgeMountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountFootLine.BackgroundTransparency = 0.75
		edgeMountFootLine.BorderSizePixel = 0
		edgeMountFootLine.ZIndex = 1
		edgeMountFootLine.Parent = edgeMount
		local edgeMountFootEndLeft = Instance.new("Frame")
		edgeMountFootEndLeft.Name = "Edge mount foot end left"
		edgeMountFootEndLeft.Position = UDim2.new(0, 2, 1, -4)
		edgeMountFootEndLeft.Size = UDim2.fromOffset(2, 1)
		edgeMountFootEndLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountFootEndLeft.BackgroundTransparency = 0.75
		edgeMountFootEndLeft.BorderSizePixel = 0
		edgeMountFootEndLeft.ZIndex = 1
		edgeMountFootEndLeft.Parent = edgeMount
		local edgeMountFootEndRight = Instance.new("Frame")
		edgeMountFootEndRight.Name = "Edge mount foot end right"
		edgeMountFootEndRight.Position = UDim2.new(1, -4, 1, -4)
		edgeMountFootEndRight.Size = UDim2.fromOffset(2, 1)
		edgeMountFootEndRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountFootEndRight.BackgroundTransparency = 0.75
		edgeMountFootEndRight.BorderSizePixel = 0
		edgeMountFootEndRight.ZIndex = 1
		edgeMountFootEndRight.Parent = edgeMount
		local edgeMountLeft = Instance.new("Frame")
		edgeMountLeft.Name = "Edge mount side left"
		edgeMountLeft.Position = UDim2.new(0, 1, 0, 2)
		edgeMountLeft.Size = UDim2.new(0, 1, 1, -4)
		edgeMountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountLeft.BackgroundTransparency = 0.7
		edgeMountLeft.BorderSizePixel = 0
		edgeMountLeft.ZIndex = 1
		edgeMountLeft.Parent = edgeMount
		local edgeMountSideFootLeft = Instance.new("Frame")
		edgeMountSideFootLeft.Name = "Edge mount side foot left"
		edgeMountSideFootLeft.Position = UDim2.new(0, 1, 1, -3)
		edgeMountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)
		edgeMountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountSideFootLeft.BackgroundTransparency = 0.7
		edgeMountSideFootLeft.BorderSizePixel = 0
		edgeMountSideFootLeft.ZIndex = 1
		edgeMountSideFootLeft.Parent = edgeMount
		local edgeMountRight = Instance.new("Frame")
		edgeMountRight.Name = "Edge mount side right"
		edgeMountRight.Position = UDim2.new(1, -2, 0, 2)
		edgeMountRight.Size = UDim2.new(0, 1, 1, -4)
		edgeMountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountRight.BackgroundTransparency = 0.7
		edgeMountRight.BorderSizePixel = 0
		edgeMountRight.ZIndex = 1
		edgeMountRight.Parent = edgeMount
		local edgeMountSideFootRight = Instance.new("Frame")
		edgeMountSideFootRight.Name = "Edge mount side foot right"
		edgeMountSideFootRight.Position = UDim2.new(1, -2, 1, -3)
		edgeMountSideFootRight.Size = UDim2.new(0, 1, 0, 1)
		edgeMountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountSideFootRight.BackgroundTransparency = 0.7
		edgeMountSideFootRight.BorderSizePixel = 0
		edgeMountSideFootRight.ZIndex = 1
		edgeMountSideFootRight.Parent = edgeMount
		local edgeMountCornerBottomLeft = Instance.new("Frame")
		edgeMountCornerBottomLeft.Name = "Edge mount corner bottom left"
		edgeMountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)
		edgeMountCornerBottomLeft.Size = UDim2.new(0, 1, 0, 2)
		edgeMountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountCornerBottomLeft.BackgroundTransparency = 0.65
		edgeMountCornerBottomLeft.BorderSizePixel = 0
		edgeMountCornerBottomLeft.ZIndex = 1
		edgeMountCornerBottomLeft.Parent = edgeMount
		local edgeMountCornerBottomRight = Instance.new("Frame")
		edgeMountCornerBottomRight.Name = "Edge mount corner bottom right"
		edgeMountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)
		edgeMountCornerBottomRight.Size = UDim2.new(0, 1, 0, 2)
		edgeMountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
		edgeMountCornerBottomRight.BackgroundTransparency = 0.65
		edgeMountCornerBottomRight.BorderSizePixel = 0
		edgeMountCornerBottomRight.ZIndex = 1
		edgeMountCornerBottomRight.Parent = edgeMount
		local inner = Instance.new("Frame")
		inner.Size = UDim2.fromScale(1, 1)
		inner.BackgroundTransparency = 1
		inner.Parent = slot
		CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })
		local button = Instance.new("TextButton")
		button.Size = UDim2.fromScale(1, 1)
		button.BackgroundTransparency = 1
		button.Text = ""
		button.AutoButtonColor = false
		button.Parent = slot
		button.Active = true
		button.ZIndex = 40
		button.Activated:Connect(function()
			if not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) then
				return
			end
			if touchDragMoved then
				return
			end
			if touchDragCooldown() then
				return
			end
			if not claimCardTap(girl.id) then
				return
			end
			local list = table.clone(type(state.party) == "table" and state.party or {})
			local mine = table.find(list, girl.id)
			if mine then
				list[1], list[mine] = list[mine], list[1]
				local previousState = state
				local partyOk = pcall(function()
					state = PartyFn:InvokeServer(list) or state
				end)
				if not partyOk then
					state = previousState
				end
				if type(state) ~= "table" then
					state = previousState
				end
				if type(state) == "table" and state.ok == false then
					state = previousState
				end
				refreshAllNow()
				openDetail(girl)
				releaseCardTap()
			end
		end)
		table.insert(edgeCards, slot)
	end
end

-- ---------------------------------------------------------------- the collection page
-- Grouped by rarity, top tier first, with a family filter and a count per tier. Phone first.
page = Instance.new("Frame")
page.Name = "Collection"
page.Size = UDim2.fromScale(1, 1)
page.BackgroundColor3 = Color3.fromRGB(14, 12, 16)
page.BackgroundTransparency = 0
page.Active = true
page.Visible = false
page.ZIndex = 30
page.Parent = gui
local pageGrad = Instance.new("UIGradient")
pageGrad.Name = "Binder depth"
pageGrad.Color = ColorSequence.new(Color3.fromRGB(18, 15, 18), Color3.fromRGB(10, 9, 12))
pageGrad.Rotation = 90
pageGrad.Parent = page

local pageTitle = Instance.new("TextLabel")
pageTitle.BackgroundTransparency = 1
-- docs/CARD-UI-SPEC.md: the page title is 16 px BuilderSansBold, 20 px tall, 12 px from the top
pageTitle.Position = UDim2.new(0, HudLayout.MARGIN, 0, 12)
-- Pass 3 round 5: leave room for the shared 100 px CLOSE button at 6 px inside the right edge.
pageTitle.Size = UDim2.new(1, -(HudLayout.MARGIN + CloseButton.W + CloseButton.INSET + 6), 0, 20)
pageTitle.Font = Enum.Font.BuilderSansBold
pageTitle.TextSize = 16
pageTitle.TextScaled = false
pageTitle.TextXAlignment = Enum.TextXAlignment.Left
pageTitle.TextColor3 = Color3.fromRGB(246, 240, 230)
pageTitle.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
pageTitle.TextStrokeTransparency = 0.5
pageTitle.Text = "YOUR CARDS"
pageTitle.ZIndex = 31
pageTitle.Parent = page

local countLabel = Instance.new("TextLabel")
countLabel.Name = "Count"
countLabel.BackgroundTransparency = 1
countLabel.AnchorPoint = Vector2.new(1, 0)
-- Pass 3 round 5: the count shares the hint row at 320 px so it never runs under CLOSE.
countLabel.Position = UDim2.new(1, -HudLayout.MARGIN, 0, 33)
countLabel.Size = UDim2.new(0, 100, 0, 16)
countLabel.Font = Enum.Font.BuilderSansBold
countLabel.TextSize = 12
countLabel.TextScaled = false
countLabel.TextXAlignment = Enum.TextXAlignment.Right
countLabel.TextColor3 = Color3.fromRGB(214, 201, 176)
countLabel.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
countLabel.TextStrokeTransparency = 0.5
countLabel.Text = "0 / 43 met"
countLabel.ZIndex = 31
countLabel.Parent = page

local pageHint = Instance.new("TextLabel")
pageHint.BackgroundTransparency = 1
pageHint.Position = UDim2.new(0, HudLayout.MARGIN, 0, 34)
pageHint.Size = UDim2.new(1, -(HudLayout.MARGIN * 2 + 108), 0, 16)
pageHint.Font = Enum.Font.BuilderSans
pageHint.TextSize = 12
pageHint.TextScaled = false
pageHint.TextTruncate = Enum.TextTruncate.AtEnd
pageHint.TextXAlignment = Enum.TextXAlignment.Left
pageHint.TextColor3 = Color3.fromRGB(214, 201, 176)
pageHint.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
pageHint.TextStrokeTransparency = 0.5
pageHint.Text = "tap a card to flip"
pageHint.ZIndex = 31
pageHint.Parent = page
local binderRule = Instance.new("Frame")
binderRule.Name = "Binder rule"
binderRule.Position = UDim2.new(0, HudLayout.MARGIN, 0, 51)
binderRule.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, 1)
binderRule.BackgroundColor3 = Color3.fromRGB(70, 62, 58)
binderRule.BackgroundTransparency = 0.5
binderRule.BorderSizePixel = 0
binderRule.ZIndex = 31
binderRule.Parent = page
local binderRuleCapLeft = Instance.new("Frame")
binderRuleCapLeft.Name = "Binder rule cap left"
binderRuleCapLeft.Position = UDim2.new(0, 0, 0, -1)
binderRuleCapLeft.Size = UDim2.fromOffset(1, 3)
binderRuleCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
binderRuleCapLeft.BackgroundTransparency = 0.55
binderRuleCapLeft.BorderSizePixel = 0
binderRuleCapLeft.ZIndex = 31
binderRuleCapLeft.Parent = binderRule
local binderRuleCapRight = Instance.new("Frame")
binderRuleCapRight.Name = "Binder rule cap right"
binderRuleCapRight.Position = UDim2.new(1, -1, 0, -1)
binderRuleCapRight.Size = UDim2.fromOffset(1, 3)
binderRuleCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
binderRuleCapRight.BackgroundTransparency = 0.55
binderRuleCapRight.BorderSizePixel = 0
binderRuleCapRight.ZIndex = 31
binderRuleCapRight.Parent = binderRule
local binderBand = Instance.new("Frame")
binderBand.Name = "Binder band"
binderBand.Position = UDim2.new(0, HudLayout.MARGIN, 0, 49)
binderBand.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, 2)
binderBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
binderBand.BackgroundTransparency = 0.45
binderBand.BorderSizePixel = 0
binderBand.ZIndex = 31
binderBand.Parent = page
local binderBandCapLeft = Instance.new("Frame")
binderBandCapLeft.Name = "Binder band cap left"
binderBandCapLeft.Position = UDim2.new(0, 0, 0, -1)
binderBandCapLeft.Size = UDim2.fromOffset(2, 4)
binderBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
binderBandCapLeft.BackgroundTransparency = 0.55
binderBandCapLeft.BorderSizePixel = 0
binderBandCapLeft.ZIndex = 31
binderBandCapLeft.Parent = binderBand
local binderBandCapRight = Instance.new("Frame")
binderBandCapRight.Name = "Binder band cap right"
binderBandCapRight.Position = UDim2.new(1, -2, 0, -1)
binderBandCapRight.Size = UDim2.fromOffset(2, 4)
binderBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
binderBandCapRight.BackgroundTransparency = 0.55
binderBandCapRight.BorderSizePixel = 0
binderBandCapRight.ZIndex = 31
binderBandCapRight.Parent = binderBand

-- Pass 3 round 5: the bag's CARDS page opens full screen and C now cycles stance, so a phone needs
-- the one shared CLOSE button, 100 x 26, top right, 6 px inside.
local pageClose = CloseButton.make(page)
pageClose.ZIndex = 32
pageClose.Active = true
pageClose.Activated:Connect(function()
	closePage()
end)
pageClose.Activated:Connect(function()
	detailGirlId = nil
	if detail then
		detail.Visible = false
	end
end)
addClosePad(page, pageClose, 33, function()
	closePage()
	detailGirlId = nil
	if detail then
		detail.Visible = false
	end
end)

-- tier filter
local tierBar = Instance.new("Frame")
tierBar.Name = "Tier filters"
tierBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52)
tierBar.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, 44)
tierBar.BackgroundTransparency = 1
tierBar.ZIndex = 31
tierBar.Parent = page
local FILTER_H = 44
local FILTER_GAP = 6
local FILTER_MIN_W = 58
local FILTER_LABEL_MIN_W = 69
local tierLayout = Instance.new("UIGridLayout")
tierLayout.FillDirection = Enum.FillDirection.Horizontal
tierLayout.SortOrder = Enum.SortOrder.LayoutOrder
tierLayout.CellSize = UDim2.fromOffset(84, FILTER_H)
tierLayout.CellPadding = UDim2.fromOffset(FILTER_GAP, FILTER_GAP)
tierLayout.Parent = tierBar
local tierFilter = "ALL"
local tierButtons = {}
local tierOrder = {}
local FILTER_STONE = Color3.new(214 / 255, 201 / 255, 176 / 255)
local function makeTier(name, label)
	if name ~= "ALL" then
		local tierTotal = 0
		for _, row in ipairs(Roster.all) do
			if row.rarity == name then
				tierTotal += 1
			end
		end
		label = string.format("%s %d", label, tierTotal)
	end
	local tierButton = Instance.new("TextButton")
	tierButton.Name = "Tier " .. name
	tierButton.Size = UDim2.fromOffset(84, FILTER_H)
	tierButton.LayoutOrder = #tierOrder + 1
	tierButton.TextTruncate = Enum.TextTruncate.AtEnd
	tierButton.BackgroundColor3 = if name == "ALL" then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)
	tierButton.BackgroundTransparency = 0.15
	tierButton.Font = if name == "ALL" then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans
	tierButton.TextSize = 11
	tierButton.TextScaled = false
	tierButton.TextColor3 = FILTER_STONE
	tierButton.Text = label
	tierButton.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
	tierButton.TextStrokeTransparency = 0.5
	tierButton.ZIndex = 32
	tierButton.Parent = tierBar
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 6)
	c.Parent = tierButton
	local st = Instance.new("UIStroke")
	st.Color = (name == "ALL") and FILTER_STONE or Color3.fromRGB(70, 62, 58)
	st.Thickness = 1.2
	st.Parent = tierButton
	local mark = Instance.new("Frame")
	mark.Name = "Tier mark"
	mark.AnchorPoint = Vector2.new(0.5, 1)
	mark.Position = UDim2.new(0.5, 0, 1, -4)
	mark.Size = UDim2.new(1, -16, 0, 3)
	mark.BackgroundColor3 = Color3.fromRGB(246, 240, 230)
	mark.BackgroundTransparency = 0.2
	mark.BorderSizePixel = 0
	mark.Visible = (name == "ALL")
	mark.ZIndex = 33
	mark.Parent = tierButton
	tierButton.Activated:Connect(function()
		tierFilter = name
		scrollTopForFilter()
		for fname, fb in pairs(tierButtons) do
			local stroke = fb:FindFirstChildOfClass("UIStroke")
			if stroke then
				stroke.Color = (fname == tierFilter) and FILTER_STONE or Color3.fromRGB(70, 62, 58)
			end
			fb.Font = if fname == tierFilter then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans
			fb.BackgroundColor3 = if fname == tierFilter then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)
			local mark = fb:FindFirstChild("Tier mark")
			if mark then
				mark.Visible = (fname == tierFilter)
			end
		end
		drawPageNow()
	end)
	tierButtons[name] = tierButton
	table.insert(tierOrder, tierButton)
	return tierButton
end
makeTier("ALL", "ALL")
for _, tier in ipairs(Roster.tiers) do
	makeTier(tier, string.upper(tier))
end

-- Pass 62: ALL and every rank count are recomputed from the real roster on every draw and filter switch.
local function refreshTierCounts()
	local total = #Roster.all
	for name, button in pairs(tierButtons) do
		local count = total
		if name ~= "ALL" then
			count = 0
			for _, row in ipairs(Roster.all) do
				if row.rarity == name then
					count += 1
				end
			end
		end
		button.Text = if name == "ALL" then string.format("ALL %d", total) else string.format("%s %d", string.upper(name), count)
		button:SetAttribute("RosterCount", count)
		button:SetAttribute("RosterTotal", total)
	end
end

-- family filter
local filterBar = Instance.new("Frame")
filterBar.Name = "Filters"
-- the filter row: 12 px BuilderSans, a 44 px tap height, 6 px gaps
filterBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52)
filterBar.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, 44)
filterBar.BackgroundTransparency = 1
filterBar.ZIndex = 31
filterBar.Parent = page
-- Pass 3 round 5: seven 84 px buttons in one row need 600 px. A grid wraps them so every family
-- stays reachable at 320 px wide, with 44 px of tap height and at least 58 px of width.
local filterLayout = Instance.new("UIGridLayout")
filterLayout.FillDirection = Enum.FillDirection.Horizontal
filterLayout.SortOrder = Enum.SortOrder.LayoutOrder
filterLayout.CellSize = UDim2.fromOffset(84, FILTER_H)
filterLayout.CellPadding = UDim2.fromOffset(FILTER_GAP, FILTER_GAP)
filterLayout.Parent = filterBar

local familyFilter = "ALL"
local filterButtons = {}
local filterOrder = {}

local function makeFilter(name, label)
	if name ~= "ALL" then
		local familyTotal = 0
		for _, row in ipairs(Roster.all) do
			if row.family == name then
				familyTotal += 1
			end
		end
		local knownFamilyTotal = type(Roster.familyCounts) == "table" and Roster.familyCounts[name] or nil
		if type(knownFamilyTotal) == "number" and knownFamilyTotal == knownFamilyTotal and knownFamilyTotal >= 0 then
			familyTotal = knownFamilyTotal
		end
		label = string.format("%s %d", label, familyTotal)
	end
	local b = Instance.new("TextButton")
	b.Name = "Filter " .. name
	b.Size = UDim2.fromOffset(84, FILTER_H)
	b.LayoutOrder = #filterOrder + 1
	b.TextTruncate = Enum.TextTruncate.AtEnd
	b.BackgroundColor3 = if name == "ALL" then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)
	b.BackgroundTransparency = 0.15
	b.Font = if name == "ALL" then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans
	b.TextSize = 12
	b.TextScaled = false
	b.TextColor3 = Color3.fromRGB(214, 201, 176)
	b.Text = label
	b.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
	b.TextStrokeTransparency = 0.5
	b.ZIndex = 32
	b.Parent = filterBar
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 6)
	c.Parent = b
	local st = Instance.new("UIStroke")
	st.Color = (name == "ALL") and Color3.fromRGB(214, 201, 176) or Color3.fromRGB(70, 62, 58)
	st.Thickness = 1.2
	st.Parent = b
	local mark = Instance.new("Frame")
	mark.Name = "Filter mark"
	mark.AnchorPoint = Vector2.new(0.5, 1)
	mark.Position = UDim2.new(0.5, 0, 1, -4)
	mark.Size = UDim2.new(1, -16, 0, 3)
	mark.BackgroundColor3 = Color3.fromRGB(246, 240, 230)
	mark.BackgroundTransparency = 0.2
	mark.BorderSizePixel = 0
	mark.Visible = (name == "ALL")
	mark.ZIndex = 33
	mark.Parent = b
	b.Activated:Connect(function()
		familyFilter = name
		scrollTopForFilter()
		for fname, fb in pairs(filterButtons) do
			local stroke = fb:FindFirstChildOfClass("UIStroke")
			if stroke then
				stroke.Color = (fname == familyFilter) and Color3.fromRGB(214, 201, 176) or Color3.fromRGB(70, 62, 58)
			end
			fb.Font = if fname == familyFilter then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans
			fb.BackgroundColor3 = if fname == familyFilter then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)
			local mark = fb:FindFirstChild("Filter mark")
			if mark then
				mark.Visible = (fname == familyFilter)
			end
		end
		drawPageNow()
	end)
	filterButtons[name] = b
	table.insert(filterOrder, b)
	return b
end

makeFilter("ALL", "ALL")
for _, fam in ipairs(Roster.families) do
	makeFilter(fam, string.upper(fam))
end

-- Pass 60: reapply the chosen tier and family chip styles when the page reopens.
local function refreshFilterStyles()
	refreshTierCounts()
	for fname, fb in pairs(tierButtons) do
		local stroke = fb:FindFirstChildOfClass("UIStroke")
		if stroke then
			stroke.Color = (fname == tierFilter) and FILTER_STONE or Color3.fromRGB(70, 62, 58)
		end
		fb.Font = if fname == tierFilter then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans
		fb.BackgroundColor3 = if fname == tierFilter then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)
		local mark = fb:FindFirstChild("Tier mark")
		if mark then
			mark.Visible = (fname == tierFilter)
		end
	end
	for fname, fb in pairs(filterButtons) do
		local stroke = fb:FindFirstChildOfClass("UIStroke")
		if stroke then
			stroke.Color = if fname == familyFilter then Color3.new(214 / 255, 201 / 255, 176 / 255) else Color3.fromRGB(70, 62, 58)
		end
		local filterFont = if fname == familyFilter then Enum.Font.BuilderSansBold else Enum.Font.BuilderSans
		fb.Font = filterFont
		local filterFill = if fname == familyFilter then Color3.fromRGB(40, 34, 30) else Color3.fromRGB(26, 22, 26)
		fb.BackgroundColor3 = filterFill
		local mark = fb:FindFirstChild("Filter mark")
		if mark then
			mark.Visible = (fname == familyFilter)
		end
	end
end

local scroll = Instance.new("ScrollingFrame")
scroll.Name = "Scroll"
-- the grid: 12 px margins, a 60 px clear band at the bottom for the bar, a 4 px scroll bar
scroll.Position = UDim2.new(0, HudLayout.MARGIN, 0, 100)
scroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 1, -160)
scroll.BackgroundTransparency = 0.25
scroll.BorderSizePixel = 0
scroll.BackgroundColor3 = Color3.fromRGB(10, 9, 12)
scroll.ScrollBarThickness = 4
scroll.ScrollingDirection = Enum.ScrollingDirection.Y
scroll.ScrollingEnabled = true
scroll.ElasticBehavior = Enum.ElasticBehavior.Never
scroll.ScrollBarImageColor3 = Color3.fromRGB(110, 103, 92)
local scrollPad = Instance.new("UIPadding")
scrollPad.PaddingRight = UDim.new(0, 6)
scrollPad.PaddingBottom = UDim.new(0, 12)
scrollPad.Parent = scroll
scroll.ScrollBarImageColor3 = Color3.fromRGB(110, 103, 92)
scroll.AutomaticCanvasSize = Enum.AutomaticSize.Y
scroll.CanvasSize = UDim2.new(0, 0, 0, 0)
scroll.ZIndex = 31
scroll.Parent = page
local scrollRim = Instance.new("UIStroke")
scrollRim.Name = "Scroll rim"
scrollRim.Color = Color3.fromRGB(110, 103, 92)
scrollRim.Thickness = 1
scrollRim.Transparency = 0.6
scrollRim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
scrollRim.Parent = scroll
local scrollList = Instance.new("UIListLayout")
scrollList.Padding = UDim.new(0, 12)
scrollList.SortOrder = Enum.SortOrder.LayoutOrder
scrollList.Parent = scroll

-- Pass 58: filter chips jump back to the top and every redraw clamps the scroll to the new content.
scrollTopForFilter = function()
	if scroll then
		scroll.CanvasPosition = Vector2.zero
	end
end
clampCollectionScroll = function()
	if not scroll then
		return
	end
	local canvasH = (scroll.CanvasSize and scroll.CanvasSize.Y and scroll.CanvasSize.Y.Offset) or 0
	local viewH = (scroll.AbsoluteSize and scroll.AbsoluteSize.Y) or 0
	local cur = scroll.CanvasPosition.Y
	if cur ~= cur or cur == math.huge or cur == -math.huge then
		cur = 0
	end
	scroll.CanvasPosition = Vector2.new(0, CardArt.scrollClamp(cur, canvasH, viewH))
end

local function layoutFilters()
	local camera = workspace.CurrentCamera
	local screenW = math.max(page.AbsoluteSize.X, (camera and camera.ViewportSize.X) or 320)
	if screenW ~= screenW then
		screenW = 320
	end
	if screenW < 1 or screenW == math.huge then
		screenW = 320
	end
	local width = math.max(FILTER_MIN_W, screenW - HudLayout.MARGIN * 2)
	local tierCount = math.max(1, #tierOrder)
	local tierCols = math.max(1, math.min(#tierOrder, math.floor((width + FILTER_GAP) / (FILTER_MIN_W + FILTER_GAP))))
	-- Pass 61: rank labels include their counts, so narrow phones take fewer wider rank cells.
	local labelCols = math.max(1, math.min(#tierOrder, math.floor((width + FILTER_GAP) / (FILTER_LABEL_MIN_W + FILTER_GAP))))
	if labelCols < tierCols then
		tierCols = labelCols
	end
	local tierCellW = math.floor((width - FILTER_GAP * (tierCols - 1)) / tierCols)
	-- Pass 61: pin the grid columns and keep each rank cell at or above the 69 px label minimum.
	tierLayout.FillDirectionMaxCells = tierCols
	if tierCellW < FILTER_LABEL_MIN_W then
		tierCellW = FILTER_LABEL_MIN_W
	end
	local tierRows = math.ceil(tierCount / tierCols)
	local tierBarH = tierRows * FILTER_H + (tierRows - 1) * FILTER_GAP
	tierLayout.CellSize = UDim2.fromOffset(tierCellW, FILTER_H)
	tierBar.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, tierBarH)
	for _, b in ipairs(tierOrder) do
		b.Size = UDim2.fromOffset(tierCellW, FILTER_H)
	end
	local fm = CardArt.filterLayoutMetrics(#filterOrder, screenW)
	local cols = fm.cols
	local cellW = fm.cellW
	local rows = fm.rows
	local barH = fm.barH
	-- Pass 61: pin the family grid columns so a narrow actual width cannot add an overlap row.
	filterLayout.FillDirectionMaxCells = cols
	filterLayout.CellSize = UDim2.fromOffset(cellW, FILTER_H)
	filterBar.Position = UDim2.new(0, HudLayout.MARGIN, 0, 52 + tierBarH + 4)
	filterBar.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, barH)
	for _, b in ipairs(filterOrder) do
		b.Size = UDim2.fromOffset(cellW, FILTER_H)
	end
	local scrollY = 52 + tierBarH + 4 + barH + 4
	local screenH = math.max(page.AbsoluteSize.Y, (camera and camera.ViewportSize.Y) or 480)
	if screenH ~= screenH or screenH < 1 then
		screenH = 480
	end
	if screenH == math.huge then
		screenH = 480
	end
	local scrollH = math.max(80, screenH - scrollY - 60)
	local maxScrollY = math.max(52, screenH - 80 - 60)
	if scrollY > maxScrollY then
		scrollY = maxScrollY
		scrollH = math.max(80, screenH - scrollY - 60)
	end
	local minScrollH = math.max(24, screenH - scrollY - 16)
	if scrollH > minScrollH then
		scrollH = minScrollH
	end
	filterBar.Visible = scrollY >= 52 + barH + 4
	scroll.Position = UDim2.fromOffset(HudLayout.MARGIN, scrollY)
	scroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, scrollH)
	local canvasH = (scroll.CanvasSize and scroll.CanvasSize.Y and scroll.CanvasSize.Y.Offset) or 0
	local viewH = (scroll.AbsoluteSize and scroll.AbsoluteSize.Y) or 0
	local limit = math.max(0, canvasH - viewH)
	local cur = scroll.CanvasPosition.Y
	if cur ~= cur or cur == math.huge or cur == -math.huge then
		cur = 0
	end
	scroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(limit, cur)))
	scroll.CanvasPosition = Vector2.new(0, CardArt.scrollClamp(cur, limit, viewH))
end
local boundCamera = nil
local viewportConn = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if camera == boundCamera then
		return
	end
	boundCamera = camera
	if viewportConn then
		viewportConn:Disconnect()
		viewportConn = nil
	end
	if camera then
		viewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutFilters)
		layoutFilters()
	end
end

layoutFilters()
bindCamera()

task.spawn(function()
	bindCamera()
	workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
end)

-- ---------------------------------------------------------------- the card flip / description view
-- Pass 11: tap a card to flip open her full card above the expanded description page.
local DETAIL_MAX_W = 420
local DETAIL_MAX_H = 700
local DETAIL_MARGIN = 12
local DETAIL_PAD = 12
local DETAIL_HEADER_H = 36
local DETAIL_GAP = 8
local DETAIL_CARD_MAX = 260
local DETAIL_PAGE_MIN = 280
local DETAIL_PAGE_MAX = 360
local detailGirlId = nil
local detailPanel
local detailScroll
local detailContent
local detailMount
local detailCard
local detailPage
local layoutDetail

	detail = Instance.new("TextButton")
	detail.Name = "Card detail"
	detail.Text = ""
	detail.AutoButtonColor = false
	detail.Active = true
	detail.Modal = true
detail.Size = UDim2.fromScale(1, 1)
detail.BackgroundColor3 = Color3.fromRGB(8, 7, 9)
detail.BackgroundTransparency = 0.25
detail.Visible = false
detail.ZIndex = 36
detail.Parent = page
detail.Activated:Connect(function()
	detail.Visible = false
	detailGirlId = nil
end)

	detailPanel = Instance.new("TextButton")
	detailPanel.Name = "Card detail panel"
	detailPanel.Text = ""
	detailPanel.AutoButtonColor = false
	detailPanel.Active = true
	detailPanel.Modal = true
detailPanel.AnchorPoint = Vector2.new(0.5, 0.5)
detailPanel.Position = UDim2.fromScale(0.5, 0.5)
detailPanel.BackgroundColor3 = Color3.fromRGB(54, 47, 40)
detailPanel.BorderSizePixel = 0
detailPanel.ZIndex = 37
detailPanel.Parent = detail
detailPanel.Activated:Connect(function() end)
local detailCorner = Instance.new("UICorner")
detailCorner.CornerRadius = UDim.new(0, 8)
detailCorner.Parent = detailPanel
local detailRim = Instance.new("UIStroke")
detailRim.Name = "Detail rim"
detailRim.Color = Color3.fromRGB(110, 103, 92)
detailRim.Thickness = 2
detailRim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
detailRim.Parent = detailPanel
local detailBevel = Instance.new("UIGradient")
detailBevel.Name = "Detail bevel"
detailBevel.Color = ColorSequence.new(Color3.fromRGB(62, 54, 48), Color3.fromRGB(43, 37, 33))
detailBevel.Rotation = 90
detailBevel.Parent = detailPanel
local detailInner = Instance.new("Frame")
detailInner.Name = "Detail inner"
detailInner.Position = UDim2.fromOffset(2, 2)
detailInner.Size = UDim2.new(1, -4, 1, -4)
detailInner.BackgroundTransparency = 1
detailInner.ZIndex = 37
detailInner.Parent = detailPanel
local detailInnerLine = Instance.new("UIStroke")
detailInnerLine.Color = Color3.fromRGB(23, 19, 16)
detailInnerLine.Thickness = 1
detailInnerLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
detailInnerLine.Parent = detailInner
local detailTop = Instance.new("Frame")
detailTop.Name = "Detail top"
detailTop.Position = UDim2.fromOffset(2, 2)
detailTop.Size = UDim2.new(1, -4, 0, 1)
detailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTop.BackgroundTransparency = 0.6
detailTop.BorderSizePixel = 0
detailTop.ZIndex = 39
detailTop.Parent = detailPanel
local detailTopCornerLeft = Instance.new("Frame")
detailTopCornerLeft.Name = "Detail top corner left"
detailTopCornerLeft.Position = UDim2.fromOffset(0, 0)
detailTopCornerLeft.Size = UDim2.fromOffset(1, 3)
detailTopCornerLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTopCornerLeft.BackgroundTransparency = 0.6
detailTopCornerLeft.BorderSizePixel = 0
detailTopCornerLeft.ZIndex = 39
detailTopCornerLeft.Parent = detailTop
local detailTopCornerRight = Instance.new("Frame")
detailTopCornerRight.Name = "Detail top corner right"
detailTopCornerRight.Position = UDim2.new(1, -1, 0, 0)
detailTopCornerRight.Size = UDim2.fromOffset(1, 3)
detailTopCornerRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTopCornerRight.BackgroundTransparency = 0.6
detailTopCornerRight.BorderSizePixel = 0
detailTopCornerRight.ZIndex = 39
detailTopCornerRight.Parent = detailTop
local detailTopBand = Instance.new("Frame")
detailTopBand.Name = "Detail top band"
detailTopBand.Position = UDim2.fromOffset(2, 2)
detailTopBand.Size = UDim2.new(1, -4, 0, 2)
detailTopBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTopBand.BackgroundTransparency = 0.45
detailTopBand.BorderSizePixel = 0
detailTopBand.ZIndex = 39
detailTopBand.Parent = detailPanel
local detailTopBandCapLeft = Instance.new("Frame")
detailTopBandCapLeft.Name = "Detail top band cap left"
detailTopBandCapLeft.Position = UDim2.fromOffset(0, -1)
detailTopBandCapLeft.Size = UDim2.fromOffset(1, 4)
detailTopBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTopBandCapLeft.BackgroundTransparency = 0.55
detailTopBandCapLeft.BorderSizePixel = 0
detailTopBandCapLeft.ZIndex = 39
detailTopBandCapLeft.Parent = detailTopBand
local detailTopBandCapRight = Instance.new("Frame")
detailTopBandCapRight.Name = "Detail top band cap right"
detailTopBandCapRight.Position = UDim2.new(1, -1, 0, -1)
detailTopBandCapRight.Size = UDim2.fromOffset(1, 4)
detailTopBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTopBandCapRight.BackgroundTransparency = 0.55
detailTopBandCapRight.BorderSizePixel = 0
detailTopBandCapRight.ZIndex = 39
detailTopBandCapRight.Parent = detailTopBand
local detailSideLeft = Instance.new("Frame")
detailSideLeft.Name = "Detail side left"
detailSideLeft.Position = UDim2.fromOffset(2, DETAIL_HEADER_H + 4)
detailSideLeft.Size = UDim2.new(0, 1, 1, -(DETAIL_HEADER_H + 8))
detailSideLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailSideLeft.BackgroundTransparency = 0.7
detailSideLeft.BorderSizePixel = 0
detailSideLeft.ZIndex = 38
detailSideLeft.Parent = detailPanel
local detailSideRight = Instance.new("Frame")
detailSideRight.Name = "Detail side right"
detailSideRight.Position = UDim2.new(1, -3, 0, DETAIL_HEADER_H + 4)
detailSideRight.Size = UDim2.new(0, 1, 1, -(DETAIL_HEADER_H + 8))
detailSideRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailSideRight.BackgroundTransparency = 0.7
detailSideRight.BorderSizePixel = 0
detailSideRight.ZIndex = 38
detailSideRight.Parent = detailPanel

local detailSideCornerLeft = Instance.new("Frame")
detailSideCornerLeft.Name = "Detail side corner left"
detailSideCornerLeft.Position = UDim2.fromOffset(2, DETAIL_HEADER_H)
detailSideCornerLeft.Size = UDim2.fromOffset(1, 4)
detailSideCornerLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailSideCornerLeft.BackgroundTransparency = 0.7
detailSideCornerLeft.BorderSizePixel = 0
detailSideCornerLeft.ZIndex = 38
detailSideCornerLeft.Parent = detailPanel
local detailSideCornerRight = Instance.new("Frame")
detailSideCornerRight.Name = "Detail side corner right"
detailSideCornerRight.Position = UDim2.new(1, -3, 0, DETAIL_HEADER_H)
detailSideCornerRight.Size = UDim2.fromOffset(1, 4)
detailSideCornerRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailSideCornerRight.BackgroundTransparency = 0.7
detailSideCornerRight.BorderSizePixel = 0
detailSideCornerRight.ZIndex = 38
detailSideCornerRight.Parent = detailPanel
local detailTitle = Instance.new("TextLabel")
detailTitle.Name = "Detail title"
detailTitle.BackgroundTransparency = 1
detailTitle.Position = UDim2.fromOffset(DETAIL_PAD, 4)
detailTitle.Size = UDim2.new(1, -(DETAIL_PAD * 2 + CloseButton.W + CloseButton.INSET), 0, 27)
detailTitle.Font = Enum.Font.BuilderSansBold
detailTitle.TextSize = 12
detailTitle.TextScaled = false
detailTitle.TextXAlignment = Enum.TextXAlignment.Left
detailTitle.TextColor3 = Color3.fromRGB(246, 240, 230)
detailTitle.Text = "CARD"
detailTitle.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
detailTitle.TextStrokeTransparency = 0.5
detailTitle.TextTruncate = Enum.TextTruncate.AtEnd
detailTitle.TextWrapped = true
detailTitle.ZIndex = 39
detailTitle.Parent = detailPanel
local detailTitlePlate = Instance.new("Frame")
detailTitlePlate.Name = "Detail title plate"
detailTitlePlate.Position = UDim2.fromOffset(DETAIL_PAD - 4, 4)
detailTitlePlate.Size = UDim2.new(1, -(DETAIL_PAD * 2 + CloseButton.W + CloseButton.INSET - 4), 0, 27)
detailTitlePlate.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
detailTitlePlate.BackgroundTransparency = 0.35
detailTitlePlate.BorderSizePixel = 0
detailTitlePlate.ZIndex = 38
detailTitlePlate.Parent = detailPanel
local detailTitlePlateRailTop = Instance.new("Frame")
detailTitlePlateRailTop.Name = "Detail title plate rail top"
detailTitlePlateRailTop.Position = UDim2.fromOffset(6, 2)
detailTitlePlateRailTop.Size = UDim2.new(1, -12, 0, 1)
detailTitlePlateRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateRailTop.BackgroundTransparency = 0.7
detailTitlePlateRailTop.BorderSizePixel = 0
detailTitlePlateRailTop.ZIndex = 39
detailTitlePlateRailTop.Parent = detailTitlePlate
local detailTitlePlateRailBottom = Instance.new("Frame")
detailTitlePlateRailBottom.Name = "Detail title plate rail bottom"
detailTitlePlateRailBottom.Position = UDim2.new(0, 6, 1, -2)
detailTitlePlateRailBottom.Size = UDim2.new(1, -12, 0, 1)
detailTitlePlateRailBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateRailBottom.BackgroundTransparency = 0.7
detailTitlePlateRailBottom.BorderSizePixel = 0
detailTitlePlateRailBottom.ZIndex = 39
detailTitlePlateRailBottom.Parent = detailTitlePlate
local detailTitlePlateRailLeft = Instance.new("Frame")
detailTitlePlateRailLeft.Name = "Detail title plate rail left"
detailTitlePlateRailLeft.Position = UDim2.fromOffset(6, 3)
detailTitlePlateRailLeft.Size = UDim2.new(0, 1, 1, -6)
detailTitlePlateRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateRailLeft.BackgroundTransparency = 0.7
detailTitlePlateRailLeft.BorderSizePixel = 0
detailTitlePlateRailLeft.ZIndex = 39
detailTitlePlateRailLeft.Parent = detailTitlePlate
local detailTitlePlateRailRight = Instance.new("Frame")
detailTitlePlateRailRight.Name = "Detail title plate rail right"
detailTitlePlateRailRight.Position = UDim2.new(1, -7, 0, 3)
detailTitlePlateRailRight.Size = UDim2.new(0, 1, 1, -6)
detailTitlePlateRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateRailRight.BackgroundTransparency = 0.7
detailTitlePlateRailRight.BorderSizePixel = 0
detailTitlePlateRailRight.ZIndex = 39
detailTitlePlateRailRight.Parent = detailTitlePlate
local detailTitlePlateCornerTopLeft = Instance.new("Frame")
detailTitlePlateCornerTopLeft.Name = "Detail title plate corner top left"
detailTitlePlateCornerTopLeft.Position = UDim2.new(0, 6, 0, 2)
detailTitlePlateCornerTopLeft.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerTopLeft.BackgroundTransparency = 0.7
detailTitlePlateCornerTopLeft.BorderSizePixel = 0
detailTitlePlateCornerTopLeft.ZIndex = 39
detailTitlePlateCornerTopLeft.Parent = detailTitlePlate
local detailTitlePlateCornerTopRight = Instance.new("Frame")
detailTitlePlateCornerTopRight.Name = "Detail title plate corner top right"
detailTitlePlateCornerTopRight.Position = UDim2.new(1, -7, 0, 2)
detailTitlePlateCornerTopRight.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerTopRight.BackgroundTransparency = 0.7
detailTitlePlateCornerTopRight.BorderSizePixel = 0
detailTitlePlateCornerTopRight.ZIndex = 39
detailTitlePlateCornerTopRight.Parent = detailTitlePlate
local detailTitlePlateCornerBottomLeft = Instance.new("Frame")
detailTitlePlateCornerBottomLeft.Name = "Detail title plate corner bottom left"
detailTitlePlateCornerBottomLeft.Position = UDim2.new(0, 6, 1, -3)
detailTitlePlateCornerBottomLeft.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerBottomLeft.BackgroundTransparency = 0.7
detailTitlePlateCornerBottomLeft.BorderSizePixel = 0
detailTitlePlateCornerBottomLeft.ZIndex = 39
detailTitlePlateCornerBottomLeft.Parent = detailTitlePlate
local detailTitlePlateCornerBottomRight = Instance.new("Frame")
detailTitlePlateCornerBottomRight.Name = "Detail title plate corner bottom right"
detailTitlePlateCornerBottomRight.Position = UDim2.new(1, -7, 1, -3)
detailTitlePlateCornerBottomRight.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerBottomRight.BackgroundTransparency = 0.7
detailTitlePlateCornerBottomRight.BorderSizePixel = 0
detailTitlePlateCornerBottomRight.ZIndex = 39
detailTitlePlateCornerBottomRight.Parent = detailTitlePlate
local detailRule = Instance.new("Frame")
detailRule.Name = "Detail rule"
detailRule.Position = UDim2.fromOffset(DETAIL_PAD, DETAIL_HEADER_H - 1)
detailRule.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 1)
detailRule.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
detailRule.BackgroundTransparency = 0.55
detailRule.BorderSizePixel = 0
detailRule.ZIndex = 39
detailRule.Parent = detailPanel
local detailRuleCapLeft = Instance.new("Frame")
detailRuleCapLeft.Name = "Detail rule cap left"
detailRuleCapLeft.Position = UDim2.fromOffset(0, -1)
detailRuleCapLeft.Size = UDim2.fromOffset(3, 3)
detailRuleCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailRuleCapLeft.BackgroundTransparency = 0.55
detailRuleCapLeft.BorderSizePixel = 0
detailRuleCapLeft.ZIndex = 39
detailRuleCapLeft.Parent = detailRule
local detailRuleCapRight = Instance.new("Frame")
detailRuleCapRight.Name = "Detail rule cap right"
detailRuleCapRight.Position = UDim2.new(1, -3, 0, -1)
detailRuleCapRight.Size = UDim2.fromOffset(3, 3)
detailRuleCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailRuleCapRight.BackgroundTransparency = 0.55
detailRuleCapRight.BorderSizePixel = 0
detailRuleCapRight.ZIndex = 39
detailRuleCapRight.Parent = detailRule
local detailRuleBold = Instance.new("Frame")
detailRuleBold.Name = "Detail rule bold"
detailRuleBold.Position = UDim2.fromOffset(DETAIL_PAD, DETAIL_HEADER_H - 3)
detailRuleBold.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 2)
detailRuleBold.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailRuleBold.BackgroundTransparency = 0.45
detailRuleBold.BorderSizePixel = 0
detailRuleBold.ZIndex = 39
detailRuleBold.Parent = detailPanel
local detailRuleBoldCapLeft = Instance.new("Frame")
detailRuleBoldCapLeft.Name = "Detail rule bold cap left"
detailRuleBoldCapLeft.Position = UDim2.fromOffset(0, -1)
detailRuleBoldCapLeft.Size = UDim2.fromOffset(3, 4)
detailRuleBoldCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailRuleBoldCapLeft.BackgroundTransparency = 0.55
detailRuleBoldCapLeft.BorderSizePixel = 0
detailRuleBoldCapLeft.ZIndex = 39
detailRuleBoldCapLeft.Parent = detailRuleBold
local detailRuleBoldCapRight = Instance.new("Frame")
detailRuleBoldCapRight.Name = "Detail rule bold cap right"
detailRuleBoldCapRight.Position = UDim2.new(1, -3, 0, -1)
detailRuleBoldCapRight.Size = UDim2.fromOffset(3, 4)
detailRuleBoldCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailRuleBoldCapRight.BackgroundTransparency = 0.55
detailRuleBoldCapRight.BorderSizePixel = 0
detailRuleBoldCapRight.ZIndex = 39
detailRuleBoldCapRight.Parent = detailRuleBold
local detailFoot = Instance.new("Frame")
detailFoot.Name = "Detail foot"
detailFoot.AnchorPoint = Vector2.new(0.5, 1)
detailFoot.Position = UDim2.new(0.5, 0, 1, -4)
detailFoot.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 1)
detailFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
detailFoot.BackgroundTransparency = 0.6
detailFoot.BorderSizePixel = 0
detailFoot.ZIndex = 39
detailFoot.Parent = detailPanel
local detailFootBand = Instance.new("Frame")
detailFootBand.Name = "Detail foot band"
detailFootBand.AnchorPoint = Vector2.new(0.5, 1)
detailFootBand.Position = UDim2.new(0.5, 0, 1, -7)
detailFootBand.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 2)
detailFootBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootBand.BackgroundTransparency = 0.45
detailFootBand.BorderSizePixel = 0
detailFootBand.ZIndex = 39
detailFootBand.Parent = detailPanel
local detailFootBandCapLeft = Instance.new("Frame")
detailFootBandCapLeft.Name = "Detail foot band cap left"
detailFootBandCapLeft.Position = UDim2.fromOffset(0, -1)
detailFootBandCapLeft.Size = UDim2.fromOffset(1, 4)
detailFootBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootBandCapLeft.BackgroundTransparency = 0.6
detailFootBandCapLeft.BorderSizePixel = 0
detailFootBandCapLeft.ZIndex = 39
detailFootBandCapLeft.Parent = detailFootBand
local detailFootBandCapRight = Instance.new("Frame")
detailFootBandCapRight.Name = "Detail foot band cap right"
detailFootBandCapRight.Position = UDim2.new(1, -(DETAIL_PAD + 3), 1, -7)
detailFootBandCapRight.Size = UDim2.fromOffset(3, 2)
detailFootBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootBandCapRight.BackgroundTransparency = 0.45
detailFootBandCapRight.BorderSizePixel = 0
detailFootBandCapRight.ZIndex = 39
detailFootBandCapRight.Parent = detailPanel

local detailFootCornerLeft = Instance.new("Frame")
detailFootCornerLeft.Name = "Detail foot corner left"
detailFootCornerLeft.Position = UDim2.new(0, 2, 1, -9)
detailFootCornerLeft.Size = UDim2.fromOffset(10, 1)
detailFootCornerLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootCornerLeft.BackgroundTransparency = 0.7
detailFootCornerLeft.BorderSizePixel = 0
detailFootCornerLeft.ZIndex = 38
detailFootCornerLeft.Parent = detailPanel
local detailFootCornerRight = Instance.new("Frame")
detailFootCornerRight.Name = "Detail foot corner right"
detailFootCornerRight.Position = UDim2.new(1, -12, 1, -9)
detailFootCornerRight.Size = UDim2.fromOffset(10, 1)
detailFootCornerRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootCornerRight.BackgroundTransparency = 0.7
detailFootCornerRight.BorderSizePixel = 0
detailFootCornerRight.ZIndex = 38
detailFootCornerRight.Parent = detailPanel
local detailClose = CloseButton.make(detailPanel)
detailClose.Name = "Detail close"
detailClose.ZIndex = 39
detailClose.Active = true
detailClose.Activated:Connect(function()
	detail.Visible = false
	detailGirlId = nil
end)
addClosePad(detailPanel, detailClose, 40, function()
	detail.Visible = false
	detailGirlId = nil
	drawPageNow()
end)
drawPageNow()

detailScroll = Instance.new("ScrollingFrame")
detailScroll.Name = "Detail scroll"
detailScroll.Position = UDim2.fromOffset(0, DETAIL_HEADER_H)
detailScroll.Size = UDim2.new(1, 0, 1, -DETAIL_HEADER_H)
detailScroll.BackgroundTransparency = 1
detailScroll.BorderSizePixel = 0
detailScroll.ScrollBarThickness = 4
detailScroll.ScrollBarImageColor3 = Color3.fromRGB(110, 103, 92)
detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y
detailScroll.ScrollingEnabled = true
detailScroll.ElasticBehavior = Enum.ElasticBehavior.Never
detailScroll.CanvasSize = UDim2.new(0, 0, 0, 0)
detailScroll.ZIndex = 38
detailScroll.Parent = detailPanel

detailContent = Instance.new("Frame")
detailContent.Name = "Detail content"
detailContent.BackgroundTransparency = 1
detailContent.Position = UDim2.fromOffset(DETAIL_PAD, 0)
detailContent.ZIndex = 38
detailContent.Parent = detailScroll

detailMount = Instance.new("Frame")
detailMount.Name = "Detail mount"
detailMount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)
detailMount.BackgroundTransparency = 0.08
detailMount.BorderSizePixel = 0
detailMount.ZIndex = 37
detailMount.Parent = detailContent
local detailMountCorner = Instance.new("UICorner")
detailMountCorner.CornerRadius = UDim.new(0, 10)
detailMountCorner.Parent = detailMount
local detailMountEdge = Instance.new("UIStroke")
detailMountEdge.Name = "Detail mount edge"
detailMountEdge.Color = Color3.fromRGB(110, 103, 92)
detailMountEdge.Thickness = 1
detailMountEdge.Transparency = 0.35
detailMountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
detailMountEdge.Parent = detailMount
local detailMountTop = Instance.new("Frame")
detailMountTop.Name = "Detail mount top"
detailMountTop.Position = UDim2.fromOffset(2, 1)
detailMountTop.Size = UDim2.new(1, -4, 0, 1)
detailMountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountTop.BackgroundTransparency = 0.65
detailMountTop.BorderSizePixel = 0
detailMountTop.ZIndex = 38
detailMountTop.Parent = detailMount
local detailMountTopCapLeft = Instance.new("Frame")
detailMountTopCapLeft.Name = "Detail mount top cap left"
detailMountTopCapLeft.Position = UDim2.fromOffset(1, 1)
detailMountTopCapLeft.Size = UDim2.fromOffset(1, 1)
detailMountTopCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountTopCapLeft.BackgroundTransparency = 0.60
detailMountTopCapLeft.BorderSizePixel = 0
detailMountTopCapLeft.ZIndex = 38
detailMountTopCapLeft.Parent = detailMount
local detailMountTopCapRight = Instance.new("Frame")
detailMountTopCapRight.Name = "Detail mount top cap right"
detailMountTopCapRight.Position = UDim2.new(1, -2, 0, 1)
detailMountTopCapRight.Size = UDim2.fromOffset(1, 1)
detailMountTopCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountTopCapRight.BackgroundTransparency = 0.60
detailMountTopCapRight.BorderSizePixel = 0
detailMountTopCapRight.ZIndex = 38
detailMountTopCapRight.Parent = detailMount
local detailMountLip = Instance.new("Frame")
detailMountLip.Name = "Detail mount lip"
detailMountLip.Position = UDim2.fromOffset(2, 0)
detailMountLip.Size = UDim2.new(1, -4, 0, 2)
detailMountLip.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountLip.BackgroundTransparency = 0.45
detailMountLip.BorderSizePixel = 0
detailMountLip.ZIndex = 38
detailMountLip.Parent = detailMount
local detailMountRail = Instance.new("Frame")
detailMountRail.Name = "Detail mount rail top"
detailMountRail.Position = UDim2.fromOffset(10, 3)
detailMountRail.Size = UDim2.new(1, -20, 0, 1)
detailMountRail.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountRail.BackgroundTransparency = 0.75
detailMountRail.BorderSizePixel = 0
detailMountRail.ZIndex = 38
detailMountRail.Parent = detailMount
local detailMountRailCapLeft = Instance.new("Frame")
detailMountRailCapLeft.Name = "Detail mount rail cap left"
detailMountRailCapLeft.Position = UDim2.fromOffset(8, 2)
detailMountRailCapLeft.Size = UDim2.fromOffset(2, 3)
detailMountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountRailCapLeft.BackgroundTransparency = 0.65
detailMountRailCapLeft.BorderSizePixel = 0
detailMountRailCapLeft.ZIndex = 38
detailMountRailCapLeft.Parent = detailMount
local detailMountRailCapRight = Instance.new("Frame")
detailMountRailCapRight.Name = "Detail mount rail cap right"
detailMountRailCapRight.Position = UDim2.new(1, -10, 0, 2)
detailMountRailCapRight.Size = UDim2.fromOffset(2, 3)
detailMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountRailCapRight.BackgroundTransparency = 0.65
detailMountRailCapRight.BorderSizePixel = 0
detailMountRailCapRight.ZIndex = 38
detailMountRailCapRight.Parent = detailMount
local detailMountBase = Instance.new("Frame")
detailMountBase.Name = "Detail mount base"
detailMountBase.Position = UDim2.new(0, 2, 1, -2)
detailMountBase.Size = UDim2.new(1, -4, 0, 1)
detailMountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
detailMountBase.BackgroundTransparency = 0.55
detailMountBase.BorderSizePixel = 0
detailMountBase.ZIndex = 38
detailMountBase.Parent = detailMount
local detailMountFoot = Instance.new("Frame")
detailMountFoot.Name = "Detail mount foot"
detailMountFoot.Position = UDim2.new(0, 2, 1, -2)
detailMountFoot.Size = UDim2.new(1, -4, 0, 2)
detailMountFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
detailMountFoot.BackgroundTransparency = 0.15
detailMountFoot.BorderSizePixel = 0
detailMountFoot.ZIndex = 38
detailMountFoot.Parent = detailMount
local detailMountFootLine = Instance.new("Frame")
detailMountFootLine.Name = "Detail mount foot line"
detailMountFootLine.Position = UDim2.new(0, 4, 1, -4)
detailMountFootLine.Size = UDim2.new(1, -8, 0, 1)
detailMountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountFootLine.BackgroundTransparency = 0.75
detailMountFootLine.BorderSizePixel = 0
detailMountFootLine.ZIndex = 38
detailMountFootLine.Parent = detailMount
local detailMountFootEndLeft = Instance.new("Frame")
detailMountFootEndLeft.Name = "Detail mount foot line end left"
detailMountFootEndLeft.Position = UDim2.new(0, 2, 1, -4)
detailMountFootEndLeft.Size = UDim2.fromOffset(2, 1)
detailMountFootEndLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountFootEndLeft.BackgroundTransparency = 0.75
detailMountFootEndLeft.BorderSizePixel = 0
detailMountFootEndLeft.ZIndex = 38
detailMountFootEndLeft.Parent = detailMount
local detailMountFootEndRight = Instance.new("Frame")
detailMountFootEndRight.Name = "Detail mount foot line end right"
detailMountFootEndRight.Position = UDim2.new(1, -4, 1, -4)
detailMountFootEndRight.Size = UDim2.fromOffset(2, 1)
detailMountFootEndRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountFootEndRight.BackgroundTransparency = 0.75
detailMountFootEndRight.BorderSizePixel = 0
detailMountFootEndRight.ZIndex = 38
detailMountFootEndRight.Parent = detailMount
local detailMountLeft = Instance.new("Frame")
detailMountLeft.Name = "Detail mount left"
detailMountLeft.Position = UDim2.new(0, 1, 0, 2)
detailMountLeft.Size = UDim2.new(0, 1, 1, -4)
detailMountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountLeft.BackgroundTransparency = 0.7
detailMountLeft.BorderSizePixel = 0
detailMountLeft.ZIndex = 38
detailMountLeft.Parent = detailMount
local detailMountRight = Instance.new("Frame")
detailMountRight.Name = "Detail mount right"
detailMountRight.Position = UDim2.new(1, -2, 0, 2)
detailMountRight.Size = UDim2.new(0, 1, 1, -4)
detailMountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountRight.BackgroundTransparency = 0.7
detailMountRight.BorderSizePixel = 0
detailMountRight.ZIndex = 38
detailMountRight.Parent = detailMount
local detailMountSideFootLeft = Instance.new("Frame")
detailMountSideFootLeft.Name = "Detail mount side foot left"
detailMountSideFootLeft.Position = UDim2.new(0, 1, 1, -3)
detailMountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)
detailMountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountSideFootLeft.BackgroundTransparency = 0.7
detailMountSideFootLeft.BorderSizePixel = 0
detailMountSideFootLeft.ZIndex = 38
detailMountSideFootLeft.Parent = detailMount

local detailMountSideFootRight = Instance.new("Frame")
detailMountSideFootRight.Name = "Detail mount side foot right"
detailMountSideFootRight.Position = UDim2.new(1, -2, 1, -3)
detailMountSideFootRight.Size = UDim2.new(0, 1, 0, 1)
detailMountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountSideFootRight.BackgroundTransparency = 0.7
detailMountSideFootRight.BorderSizePixel = 0
detailMountSideFootRight.ZIndex = 38
detailMountSideFootRight.Parent = detailMount
local detailMountCornerTopLeft = Instance.new("Frame")
detailMountCornerTopLeft.Name = "Detail mount corner top left"
detailMountCornerTopLeft.Position = UDim2.new(0, 1, 0, 1)
detailMountCornerTopLeft.Size = UDim2.fromOffset(1, 1)
detailMountCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountCornerTopLeft.BackgroundTransparency = 0.6
detailMountCornerTopLeft.BorderSizePixel = 0
detailMountCornerTopLeft.ZIndex = 38
detailMountCornerTopLeft.Parent = detailMount
local detailMountCornerTopRight = Instance.new("Frame")
detailMountCornerTopRight.Name = "Detail mount corner top right"
detailMountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)
detailMountCornerTopRight.Size = UDim2.fromOffset(1, 1)
detailMountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountCornerTopRight.BackgroundTransparency = 0.6
detailMountCornerTopRight.BorderSizePixel = 0
detailMountCornerTopRight.ZIndex = 38
detailMountCornerTopRight.Parent = detailMount
local detailMountCornerBottomLeft = Instance.new("Frame")
detailMountCornerBottomLeft.Name = "Detail mount corner bottom left"
detailMountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)
detailMountCornerBottomLeft.Size = UDim2.fromOffset(1, 2)
detailMountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountCornerBottomLeft.BackgroundTransparency = 0.6
detailMountCornerBottomLeft.BorderSizePixel = 0
detailMountCornerBottomLeft.ZIndex = 38
detailMountCornerBottomLeft.Parent = detailMount
local detailMountCornerBottomRight = Instance.new("Frame")
detailMountCornerBottomRight.Name = "Detail mount corner bottom right"
detailMountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)
detailMountCornerBottomRight.Size = UDim2.fromOffset(1, 2)
detailMountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailMountCornerBottomRight.BackgroundTransparency = 0.6
detailMountCornerBottomRight.BorderSizePixel = 0
detailMountCornerBottomRight.ZIndex = 38
detailMountCornerBottomRight.Parent = detailMount
for _, bracket in ipairs({
	{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(16, 2) },
	{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(2, 16) },
	{ UDim2.new(1, -16, 0, 0), UDim2.fromOffset(16, 2) },
	{ UDim2.new(1, -2, 0, 0), UDim2.fromOffset(2, 16) },
	{ UDim2.new(0, 0, 1, -2), UDim2.fromOffset(16, 2) },
	{ UDim2.new(0, 0, 1, -16), UDim2.fromOffset(2, 16) },
	{ UDim2.new(1, -16, 1, -2), UDim2.fromOffset(16, 2) },
	{ UDim2.new(1, -2, 1, -16), UDim2.fromOffset(2, 16) },
}) do
	local detailBracket = Instance.new("Frame")
	detailBracket.Name = "Detail mount bracket"
	detailBracket.Position = bracket[1]
	detailBracket.Size = bracket[2]
	detailBracket.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	detailBracket.BackgroundTransparency = 0.35
	detailBracket.BorderSizePixel = 0
	detailBracket.ZIndex = 38
	detailBracket.Parent = detailMount
end

detailCard = Instance.new("Frame")
detailCard.Name = "Card holder"
detailCard.BackgroundTransparency = 1
detailCard.ZIndex = 38
detailCard.Parent = detailContent

detailPage = Instance.new("Frame")
detailPage.Name = "Page holder"
detailPage.BackgroundTransparency = 1
detailPage.ZIndex = 38
detailPage.Parent = detailContent

local function finiteViewport(viewW, viewH)
	local w = tonumber(viewW) or 320
	local h = tonumber(viewH) or 480
	if w ~= w or w < 1 or w == math.huge or w == -math.huge then
		w = 320
	end
	if h ~= h or h < 1 or h == math.huge or h == -math.huge then
		h = 480
	end
	return w, h
end

local function detailMetrics(viewW, viewH)
	if type(viewW) ~= "number" or viewW ~= viewW or viewW < 1 or viewW == math.huge then
		viewW = 320
	end
	if type(viewH) ~= "number" or viewH ~= viewH or viewH < 1 or viewH == math.huge then
		viewH = 480
	end
	viewW, viewH = finiteViewport(viewW, viewH)
	local panelW = math.min(DETAIL_MAX_W, math.max(200, viewW - DETAIL_MARGIN * 2))
	local panelH = math.max(160, math.min(DETAIL_MAX_H, viewH - DETAIL_MARGIN * 2))
	local innerW = panelW - DETAIL_PAD * 2 - 4
	local cardW = math.clamp(math.floor(innerW * 0.62), CardArt.W, DETAIL_CARD_MAX)
	local maxCardW = math.max(CardArt.W, math.min(DETAIL_CARD_MAX, innerW))
	cardW = math.clamp(cardW, CardArt.W, maxCardW)
	local cardH = math.floor(cardW * CardArt.H / CardArt.W + 0.5)
	local pageH = math.min(DETAIL_PAGE_MAX, math.max(DETAIL_PAGE_MIN, math.floor(innerW * 0.85)))
	local pageY = DETAIL_PAD + cardH + DETAIL_GAP
	local contentH = pageY + pageH + DETAIL_PAD
	local maxScroll = math.max(0, contentH - (panelH - DETAIL_HEADER_H))
	local cardX = math.max(0, math.floor((innerW - cardW) / 2))
	local cardY = DETAIL_PAD
	return {
		viewW = viewW,
		viewH = viewH,
		panelW = panelW,
		panelH = panelH,
		innerW = innerW,
		maxCardW = maxCardW,
		cardX = cardX,
		cardY = cardY,
		cardW = cardW,
		cardH = cardH,
		pageH = pageH,
		pageY = pageY,
		contentH = contentH,
		maxScroll = maxScroll,
	}
end

local function clampDetailScroll(value, maxScroll)
	local y = tonumber(value) or 0
	if y ~= y or y == math.huge or y == -math.huge then
		y = 0
	end
	local limit = tonumber(maxScroll) or 0
	if limit ~= limit or limit < 0 or limit == math.huge then
		limit = 0
	end
	return math.max(0, math.min(limit, y))
end

layoutDetail = function()
	local camera = workspace.CurrentCamera
	local viewW = (camera and camera.ViewportSize.X) or 320
	local viewH = (camera and camera.ViewportSize.Y) or 480
	local m = detailMetrics(viewW, viewH)
	detailPanel.Size = UDim2.fromOffset(m.panelW, m.panelH)
	detailScroll.Size = UDim2.new(1, 0, 1, -DETAIL_HEADER_H)
	detailContent.Size = UDim2.fromOffset(m.innerW, m.contentH)
	detailScroll.CanvasSize = UDim2.new(0, 0, 0, m.contentH)
	detailScroll.ScrollingDirection = Enum.ScrollingDirection.Y
	detailScroll.ScrollingEnabled = true
	local maxScroll = math.max(0, m.contentH - (m.panelH - DETAIL_HEADER_H))
	if type(m.maxScroll) == "number" and m.maxScroll == m.maxScroll and m.maxScroll >= 0 then
		maxScroll = m.maxScroll
	end
	local scrollY = detailScroll.CanvasPosition.Y
	if scrollY ~= scrollY or scrollY == math.huge or scrollY == -math.huge then
		scrollY = 0
	end
	scrollY = clampDetailScroll(scrollY, maxScroll)
	scrollY = CardArt.scrollClamp(scrollY, detailScroll.CanvasSize.Y.Offset, detailScroll.AbsoluteSize.Y)
	detailScroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(maxScroll, scrollY)))
	detailMount.Position = UDim2.fromOffset(math.floor((m.innerW - m.cardW) / 2) - 2, DETAIL_PAD - 2)
	detailMount.Size = UDim2.fromOffset(m.cardW + 4, m.cardH + 4)
	detailCard.Position = UDim2.fromOffset(math.floor((m.innerW - m.cardW) / 2), DETAIL_PAD)
	detailCard.Size = UDim2.fromOffset(m.cardW, m.cardH)
	detailPage.Position = UDim2.fromOffset(0, m.pageY)
	detailPage.Size = UDim2.fromOffset(m.innerW, m.pageH)
end

page:GetPropertyChangedSignal("AbsoluteSize"):Connect(function()
	if detail and detail.Visible then
		layoutDetail()
	end
end)

local detailViewportConn = nil
local detailBoundCamera = nil
local function bindDetailViewport()
	local camera = workspace.CurrentCamera
	if camera == detailBoundCamera then
		return
	end
	detailBoundCamera = camera
	if detailViewportConn then
		detailViewportConn:Disconnect()
		detailViewportConn = nil
	end
	if camera then
		detailViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
			if detail and detail.Visible then
				layoutDetail()
			end
		end)
	end
end
bindDetailViewport()
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindDetailViewport)

openDetail = function(target)
	if cinema and cinema.Visible then
		return false
	end
	local girl = nil
	if type(target) == "table" then
		girl = target
	elseif type(target) == "string" or type(target) == "number" then
		girl = girlById(target)
	end
	local id = type(girl) == "table" and girl.id or nil
	local idOk = type(id) == "string" or (type(id) == "number" and id == id and id ~= math.huge and id ~= -math.huge)
	if type(id) == "string" and (string.match(id, "%S") == nil or string.find(id, "%c")) then
		idOk = false
	end
	if type(girl) ~= "table" or id == nil or not idOk then
		detailGirlId = nil
		if detailTitle then
			detailTitle.Text = "CARD"
		end
		if detail then
			detail.Visible = false
		end
		if detailCard then detailCard:ClearAllChildren() end
		if detailPage then detailPage:ClearAllChildren() end
		return
	end
	local row = CardArt.byId[girl.id] or girl
	if type(row) ~= "table" then
		detailGirlId = nil
		if detailTitle ~= nil then
			detailTitle.Text = "CARD"
		end
		if detail then
			detail.Visible = false
		end
		if detailCard then detailCard:ClearAllChildren() end
		if detailPage then detailPage:ClearAllChildren() end
		return
	end
	row = CardArt.liveRow(girl, row)
	local sameGirl = detail.Visible and detailGirlId == girl.id
	detailGirlId = girl.id
	local detailName = type(girl.name) == "string" and string.gsub(girl.name, "%c+", " ") or ""
	if string.match(detailName, "%S") == nil then
		local detailFallback = (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) and tostring(girl.id) or ""
		detailName = string.gsub(detailFallback, "%c+", " ")
	end
	if string.match(detailName, "%S") == nil then
		detailTitle.Text = "CARD"
	else
		detailTitle.Text = "CARD - " .. detailName
	end
	if not girl.met then
		detailTitle.Text = CardArt.LOCKED_TITLE
	end
	detail.Visible = true
	local keepDetailY = nil
	if not sameGirl then
		detailScroll.CanvasPosition = Vector2.zero
	end
	if sameGirl then
		local sameY = detailScroll.CanvasPosition.Y
		if sameY ~= sameY or sameY == math.huge or sameY == -math.huge then
			detailScroll.CanvasPosition = Vector2.new(0, 0)
		end
		keepDetailY = detailScroll.CanvasPosition.Y
	end
	layoutDetail()
	local bondValue = CardArt.bondFraction(girl.bond)
	CardArt.draw(detailCard, row, { met = girl.met, bond = bondValue, count = girl.level })
	CardArt.page(detailPage, row, { met = girl.met, bond = bondValue, count = girl.level })
	if keepDetailY ~= nil then
		detailScroll.CanvasPosition = Vector2.new(0, math.max(0, math.min(math.max(0, detailScroll.CanvasSize.Y.Offset - detailScroll.AbsoluteSize.Y), keepDetailY)))
	end
	drawPageNow()
end

function drawPageNow()
	refreshTierCounts()
	for _, c in ipairs(scroll:GetChildren()) do
		if c:IsA("Frame") then
			c:Destroy()
		end
	end
	local list = type(state.girls) == "table" and state.girls or {}
	local girls = {}
	for _, g in ipairs(list) do
		if type(g) == "table" then
			table.insert(girls, g)
		end
	end
	local byId = {}
	for _, g in ipairs(girls) do
		if g.id ~= nil and not (type(g.id) == "number" and g.id ~= g.id) then
			byId[g.id] = g
		end
	end
	for id in pairs(byId) do
		if type(id) == "number" and (id ~= id or id == math.huge or id == -math.huge) then
			byId[id] = nil
		end
	end
	for id, _ in pairs(byId) do
		if type(id) ~= "string" and type(id) ~= "number" then
			byId[id] = nil
		end
	end
	-- Pass 58: the page is the canonical 43-girl roster with state overlaid by id. Unknown,
	-- duplicate or malformed state rows cannot add, drop or reorder a card, and the count is 43.
	local canonical = {}
	for _, row in ipairs(Roster.all) do
		local g = byId[row.id]
		local merged = table.clone(row)
		if type(g) == "table" then
			merged = table.clone(g)
			merged.id = row.id
			merged.name = row.name
			merged.family = row.family
			merged.rarity = row.rarity
			merged.role = row.role
			merged.ability = row.ability
			merged.zoneName = row.zoneName
			merged.rank = row.rank
			merged.level = row.level
			merged.line = row.line
			merged.bondMax = row.bondMax or merged.bondMax
			merged.met = g.met == true
			merged.bond = tonumber(g.bond) or 0
			merged.revealed = g.revealed == true
			merged.seat = tonumber(g.seat) or 0
		else
			merged.met = false
			merged.bond = 0
			merged.revealed = false
			merged.seat = 0
		end
		merged.mode = "card"
		table.insert(canonical, merged)
	end
	girls = canonical
	local metCount, total = 0, 0
	for _, g in ipairs(girls) do
		if g.met then
			metCount += 1
		end
		total += 1
	end
	countLabel.Text = string.format("%d / %d met", metCount, total)
	countLabel.Text = CardArt.binderSummary(metCount, total)
	local leadId = type(state.party) == "table" and state.party[1] or nil
	local visibleMet, visibleTotal = 0, 0
	for _, visibleGirl in ipairs(girls) do
		if (familyFilter == "ALL" or visibleGirl.family == familyFilter) and (tierFilter == "ALL" or visibleGirl.rarity == tierFilter) then
			if visibleGirl.met then
				visibleMet += 1
			end
			visibleTotal += 1
		end
	end
	countLabel.Text = CardArt.binderSummary(visibleMet, visibleTotal)
	countLabel:SetAttribute("Complete", total > 0 and metCount == total and visibleTotal > 0 and visibleMet == visibleTotal)
	countLabel:SetAttribute("RosterTotal", #Roster.all)
	countLabel:SetAttribute("FoundCount", metCount)
	countLabel:SetAttribute("FilteredMet", visibleMet)
	countLabel:SetAttribute("FilteredTotal", visibleTotal)
	countLabel:SetAttribute("TierFilter", tierFilter)
	countLabel:SetAttribute("FamilyFilter", familyFilter)

	local order = 0
	for _, tier in ipairs(Roster.tiers) do
		local group = {}
		for _, g in ipairs(girls) do
			if g.rarity == tier and (tierFilter == "ALL" or g.rarity == tierFilter) and (familyFilter == "ALL" or g.family == familyFilter) then
				table.insert(group, g)
			end
		end
		if #group > 0 then
			order += 1
			-- owned / total for the tier, from the full roster
			local owned, ofTier = 0, 0
			for _, g in ipairs(girls) do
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
			-- the section header: 12 px BuilderSansBold, 18 px tall, 8 px above the grid
			head.Size = UDim2.new(1, 0, 0, 18)
			head.Font = Enum.Font.BuilderSansBold
			head.TextSize = 12
			head.TextScaled = false
			head.TextXAlignment = Enum.TextXAlignment.Left
			head.TextColor3 = CardArt.rarityInk[tier] or Color3.fromRGB(214, 201, 176)
			head.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
			head.TextStrokeTransparency = 0.5
			head.Text = string.format("%s   %d / %d", string.upper(tier), owned, ofTier)
			head.TextTruncate = Enum.TextTruncate.AtEnd
			head.Parent = block
			local headRule = Instance.new("Frame")
			headRule.Name = "Header rule"
			headRule.Position = UDim2.new(0, 0, 0, 20)
			headRule.Size = UDim2.new(1, 0, 0, 1)
			headRule.BackgroundColor3 = Color3.fromRGB(70, 62, 58)
			headRule.BackgroundTransparency = 0.25
			headRule.BorderSizePixel = 0
			headRule.ZIndex = 31
			headRule.Parent = block
			local headerBold = Instance.new("Frame")
			headerBold.Name = "Header line bold"
			headerBold.Position = UDim2.new(0, 0, 0, 20)
			headerBold.Size = UDim2.new(1, 0, 0, 2)
			headerBold.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
			headerBold.BackgroundTransparency = 0.45
			headerBold.BorderSizePixel = 0
			headerBold.ZIndex = 32
			headerBold.Parent = block
			local headerCapLeft = Instance.new("Frame")
			headerCapLeft.Name = "Header line cap left"
			headerCapLeft.Position = UDim2.fromOffset(0, -1)
			headerCapLeft.Size = UDim2.fromOffset(3, 3)
			headerCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
			headerCapLeft.BackgroundTransparency = 0.55
			headerCapLeft.BorderSizePixel = 0
			headerCapLeft.ZIndex = 31
			headerCapLeft.Parent = headRule
			local headerCapRight = Instance.new("Frame")
			headerCapRight.Name = "Header line cap right"
			headerCapRight.Position = UDim2.new(1, -3, 0, -1)
			headerCapRight.Size = UDim2.fromOffset(3, 3)
			headerCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
			headerCapRight.BackgroundTransparency = 0.55
			headerCapRight.BorderSizePixel = 0
			headerCapRight.ZIndex = 31
			headerCapRight.Parent = headRule

			local gridFrame = Instance.new("Frame")
			gridFrame.Name = "Grid"
			gridFrame.Position = UDim2.new(0, 0, 0, 26)
			gridFrame.BackgroundTransparency = 1
			gridFrame.Parent = block
			-- pass 231: cells are the wider 96 x 140 card with 6 px gaps; 2 columns at 320, 3 at 360,
			-- 4 at 480, 5 at 568; the grid is centred and a card is never drawn under its design size
			local camera = workspace.CurrentCamera
			local viewportW = (camera and camera.ViewportSize.X) or 0
			local gridW = math.max(scroll.AbsoluteSize.X, page.AbsoluteSize.X - 30, viewportW - HudLayout.MARGIN * 2 - 6)
			gridW = math.max(1, gridW)
			if scroll.AbsoluteSize.X > 6 then
				gridW = math.max(1, math.min(gridW, scroll.AbsoluteSize.X - 6))
			end
			if gridW ~= gridW or gridW == math.huge then
				gridW = 320
			end
			local cols = CardArt.columns(gridW, HudLayout.CARD_GAP)
			local cellW = math.clamp(math.floor((gridW - HudLayout.CARD_GAP * (cols - 1)) / cols), CardArt.W, 220)
			local cellH = math.floor(cellW * CardArt.H / CardArt.W + 0.5)
			local rows = math.ceil(#group / cols)
			local gridH = rows * (cellH + HudLayout.CARD_GAP) - HudLayout.CARD_GAP
			local gridMetrics = CardArt.gridMetrics(#group, gridW, HudLayout.CARD_GAP)
			cols, cellW, cellH, rows, gridH = gridMetrics.cols, gridMetrics.cellW, gridMetrics.cellH, gridMetrics.rows, gridMetrics.gridH
			gridFrame.Size = UDim2.new(1, 0, 0, gridH)
			block.Size = UDim2.new(1, 0, 0, 26 + gridH)
			local layout = Instance.new("UIGridLayout")
			layout.CellSize = UDim2.fromOffset(cellW, cellH)
			layout.CellSize = UDim2.fromOffset(gridMetrics.cellW, gridMetrics.cellH)
			layout.CellPadding = UDim2.fromOffset(HudLayout.CARD_GAP, HudLayout.CARD_GAP)
			layout.SortOrder = Enum.SortOrder.LayoutOrder
			layout.HorizontalAlignment = Enum.HorizontalAlignment.Center
			layout.Parent = gridFrame

			for i, girl in ipairs(group) do
				local slot = Instance.new("Frame")
				local slotId = tostring(girl.id)
				if type(girl.id) ~= "string" and type(girl.id) ~= "number" then
					slotId = "?"
				end
				if type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge) then
					slotId = "?"
				end
				slot.Name = "Card slot " .. slotId
				if slotId == "" then
					slot.Name = "Card slot ?"
				end
				if string.match(slotId, "%S") == nil then
					slot.Name = "Card slot" .. " ?"
				end
				local cleanCardSlotName = string.gsub(slot.Name, "%c+", " ")
				slot.Name = cleanCardSlotName
				slot.LayoutOrder = i
				slot.BackgroundTransparency = 1
				slot.Parent = gridFrame
				-- pass 11: a binder sleeve behind each card, with a brighter rim on the girl who leads
				local mount = Instance.new("Frame")
				mount.Name = "Card mount"
				mount.Position = UDim2.fromOffset(-2, -2)
				mount.Size = UDim2.fromOffset(CardArt.W + 4, CardArt.H + 4)
				mount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)
				mount.BackgroundTransparency = 0.08
				mount.BorderSizePixel = 0
				mount.ZIndex = 0
				mount.Parent = slot
				local mountCorner = Instance.new("UICorner")
				mountCorner.CornerRadius = UDim.new(0, 10)
				mountCorner.Parent = mount
				local mountEdge = Instance.new("UIStroke")
				mountEdge.Name = "Mount edge"
				mountEdge.Color = Color3.fromRGB(110, 103, 92)
				mountEdge.Thickness = 1
				mountEdge.Transparency = 0.35
				mountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
				mountEdge.Parent = mount
				local mountScale = Instance.new("UIScale")
				mountScale.Scale = cellW / CardArt.W
				mountScale.Parent = mount
				local mountBase = Instance.new("Frame")
				mountBase.Name = "Mount base"
				mountBase.Position = UDim2.fromOffset(2, CardArt.H + 2)
				mountBase.Size = UDim2.fromOffset(CardArt.W, 1)
				mountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
				mountBase.BackgroundTransparency = 0.55
				mountBase.BorderSizePixel = 0
				mountBase.ZIndex = 1
				mountBase.Parent = mount
				local mountBaseCapLeft = Instance.new("Frame")
				mountBaseCapLeft.Name = "Mount base cap left"
				mountBaseCapLeft.Position = UDim2.fromOffset(1, CardArt.H + 1)
				mountBaseCapLeft.Size = UDim2.fromOffset(1, 3)
				mountBaseCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountBaseCapLeft.BackgroundTransparency = 0.6
				mountBaseCapLeft.BorderSizePixel = 0
				mountBaseCapLeft.ZIndex = 1
				mountBaseCapLeft.Parent = mount
				local mountBaseCapRight = Instance.new("Frame")
				mountBaseCapRight.Name = "Mount base cap right"
				mountBaseCapRight.Position = UDim2.new(1, -3, 0, CardArt.H + 1)
				mountBaseCapRight.Size = UDim2.fromOffset(1, 3)
				mountBaseCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountBaseCapRight.BackgroundTransparency = 0.6
				mountBaseCapRight.BorderSizePixel = 0
				mountBaseCapRight.ZIndex = 1
				mountBaseCapRight.Parent = mount
				local mountFoot = Instance.new("Frame")
				mountFoot.Name = "Mount foot"
				mountFoot.Position = UDim2.fromOffset(2, CardArt.H + 2)
				mountFoot.Size = UDim2.fromOffset(CardArt.W, 2)
				mountFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
				mountFoot.BackgroundTransparency = 0.15
				mountFoot.BorderSizePixel = 0
				mountFoot.ZIndex = 1
				mountFoot.Parent = mount
				local mountFootLine = Instance.new("Frame")
				mountFootLine.Name = "Mount foot line"
				mountFootLine.Position = UDim2.new(0, 4, 1, -4)
				mountFootLine.Size = UDim2.new(1, -8, 0, 1)
				mountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountFootLine.BackgroundTransparency = 0.75
				mountFootLine.BorderSizePixel = 0
				mountFootLine.ZIndex = 1
				mountFootLine.Parent = mount
				local mountFootEndLeft = Instance.new("Frame")
				mountFootEndLeft.Name = "Mount foot end left"
				mountFootEndLeft.Position = UDim2.new(0, 2, 1, -4)
				mountFootEndLeft.Size = UDim2.fromOffset(2, 1)
				mountFootEndLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountFootEndLeft.BackgroundTransparency = 0.75
				mountFootEndLeft.BorderSizePixel = 0
				mountFootEndLeft.ZIndex = 1
				mountFootEndLeft.Parent = mount
				local mountFootEndRight = Instance.new("Frame")
				mountFootEndRight.Name = "Mount foot end right"
				mountFootEndRight.Position = UDim2.new(1, -4, 1, -4)
				mountFootEndRight.Size = UDim2.fromOffset(2, 1)
				mountFootEndRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountFootEndRight.BackgroundTransparency = 0.75
				mountFootEndRight.BorderSizePixel = 0
				mountFootEndRight.ZIndex = 1
				mountFootEndRight.Parent = mount
				local mountTop = Instance.new("Frame")
				mountTop.Name = "Mount top"
				mountTop.Position = UDim2.fromOffset(2, 1)
				mountTop.Size = UDim2.fromOffset(CardArt.W, 1)
				mountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountTop.BackgroundTransparency = 0.65
				mountTop.BorderSizePixel = 0
				mountTop.ZIndex = 1
				mountTop.Parent = mount
				local mountLip = Instance.new("Frame")
				mountLip.Name = "Mount lip"
				mountLip.Position = UDim2.fromOffset(2, 0)
				mountLip.Size = UDim2.fromOffset(CardArt.W, 2)
				mountLip.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountLip.BackgroundTransparency = 0.5
				mountLip.BorderSizePixel = 0
				mountLip.ZIndex = 1
				mountLip.Parent = mount
				local mountCornerTopLeft = Instance.new("Frame")
				mountCornerTopLeft.Name = "Mount corner top left"
				mountCornerTopLeft.Position = UDim2.new(0, 1, 0, 1)
				mountCornerTopLeft.Size = UDim2.fromOffset(1, 1)
				mountCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountCornerTopLeft.BackgroundTransparency = 0.6
				mountCornerTopLeft.BorderSizePixel = 0
				mountCornerTopLeft.ZIndex = 1
				mountCornerTopLeft.Parent = mount
				local mountCornerTopRight = Instance.new("Frame")
				mountCornerTopRight.Name = "Mount corner top right"
				mountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)
				mountCornerTopRight.Size = UDim2.fromOffset(1, 1)
				mountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountCornerTopRight.BackgroundTransparency = 0.6
				mountCornerTopRight.BorderSizePixel = 0
				mountCornerTopRight.ZIndex = 1
				mountCornerTopRight.Parent = mount
				local mountLipCapLeft = Instance.new("Frame")
				mountLipCapLeft.Name = "Mount lip cap left"
				mountLipCapLeft.Position = UDim2.new(0, 1, 0, 0)
				mountLipCapLeft.Size = UDim2.fromOffset(1, 2)
				mountLipCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountLipCapLeft.BackgroundTransparency = 0.5
				mountLipCapLeft.BorderSizePixel = 0
				mountLipCapLeft.ZIndex = 1
				mountLipCapLeft.Parent = mount
				local mountLipCapRight = Instance.new("Frame")
				mountLipCapRight.Name = "Mount lip cap right"
				mountLipCapRight.Position = UDim2.new(1, -2, 0, 0)
				mountLipCapRight.Size = UDim2.fromOffset(1, 2)
				mountLipCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountLipCapRight.BackgroundTransparency = 0.5
				mountLipCapRight.BorderSizePixel = 0
				mountLipCapRight.ZIndex = 1
				mountLipCapRight.Parent = mount
				local mountRail = Instance.new("Frame")
				mountRail.Name = "Mount rail top"
				mountRail.Position = UDim2.fromOffset(10, 3)
				mountRail.Size = UDim2.new(1, -20, 0, 1)
				mountRail.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountRail.BackgroundTransparency = 0.75
				mountRail.BorderSizePixel = 0
				mountRail.ZIndex = 1
				mountRail.Parent = mount
				local mountRailCapLeft = Instance.new("Frame")
				mountRailCapLeft.Name = "Mount rail cap left"
				mountRailCapLeft.Position = UDim2.fromOffset(8, 2)
				mountRailCapLeft.Size = UDim2.fromOffset(2, 3)
				mountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountRailCapLeft.BackgroundTransparency = 0.65
				mountRailCapLeft.BorderSizePixel = 0
				mountRailCapLeft.ZIndex = 1
				mountRailCapLeft.Parent = mount
				local mountRailCapRight = Instance.new("Frame")
				mountRailCapRight.Name = "Mount rail cap right"
				mountRailCapRight.Position = UDim2.new(1, -10, 0, 2)
				mountRailCapRight.Size = UDim2.fromOffset(2, 3)
				mountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountRailCapRight.BackgroundTransparency = 0.65
				mountRailCapRight.BorderSizePixel = 0
				mountRailCapRight.ZIndex = 1
				mountRailCapRight.Parent = mount
				local mountLeft = Instance.new("Frame")
				mountLeft.Name = "Mount left"
				mountLeft.Position = UDim2.new(0, 1, 0, 2)
				mountLeft.Size = UDim2.new(0, 1, 0, CardArt.H)
				mountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountLeft.BackgroundTransparency = 0.7
				mountLeft.BorderSizePixel = 0
				mountLeft.ZIndex = 1
				mountLeft.Parent = mount
				local mountSideFootLeft = Instance.new("Frame")
				mountSideFootLeft.Name = "Mount side foot left"
				mountSideFootLeft.Position = UDim2.new(0, 1, 1, -3)
				mountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)
				mountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountSideFootLeft.BackgroundTransparency = 0.7
				mountSideFootLeft.BorderSizePixel = 0
				mountSideFootLeft.ZIndex = 1
				mountSideFootLeft.Parent = mount
				local mountRight = Instance.new("Frame")
				mountRight.Name = "Mount right"
				mountRight.Position = UDim2.new(1, -2, 0, 2)
				mountRight.Size = UDim2.new(0, 1, 0, CardArt.H)
				mountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountRight.BackgroundTransparency = 0.7
				mountRight.BorderSizePixel = 0
				mountRight.ZIndex = 1
				mountRight.Parent = mount
				local mountSideFootRight = Instance.new("Frame")
				mountSideFootRight.Name = "Mount side foot right"
				mountSideFootRight.Position = UDim2.new(1, -2, 1, -3)
				mountSideFootRight.Size = UDim2.new(0, 1, 0, 1)
				mountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountSideFootRight.BackgroundTransparency = 0.7
				mountSideFootRight.BorderSizePixel = 0
				mountSideFootRight.ZIndex = 1
				mountSideFootRight.Parent = mount
				local mountCornerBottomLeft = Instance.new("Frame")
				mountCornerBottomLeft.Name = "Mount corner bottom left"
				mountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)
				mountCornerBottomLeft.Size = UDim2.fromOffset(1, 2)
				mountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountCornerBottomLeft.BackgroundTransparency = 0.6
				mountCornerBottomLeft.BorderSizePixel = 0
				mountCornerBottomLeft.ZIndex = 1
				mountCornerBottomLeft.Parent = mount
				local mountCornerBottomRight = Instance.new("Frame")
				mountCornerBottomRight.Name = "Mount corner bottom right"
				mountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)
				mountCornerBottomRight.Size = UDim2.fromOffset(1, 2)
				mountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
				mountCornerBottomRight.BackgroundTransparency = 0.6
				mountCornerBottomRight.BorderSizePixel = 0
				mountCornerBottomRight.ZIndex = 1
				mountCornerBottomRight.Parent = mount
				for _, bracket in ipairs({
					{ 0, 0, 16, 2 }, { 0, 0, 2, 16 },
					{ CardArt.W + 4 - 16, 0, 16, 2 }, { CardArt.W + 2, 0, 2, 16 },
					{ 0, CardArt.H + 2, 16, 2 }, { 0, CardArt.H + 4 - 16, 2, 16 },
					{ CardArt.W + 4 - 16, CardArt.H + 2, 16, 2 }, { CardArt.W + 2, CardArt.H + 4 - 16, 2, 16 },
				}) do
					local mountBracket = Instance.new("Frame")
					mountBracket.Name = "Mount bracket"
					mountBracket.Position = UDim2.fromOffset(bracket[1], bracket[2])
					mountBracket.Size = UDim2.fromOffset(bracket[3], bracket[4])
					mountBracket.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
					mountBracket.BackgroundTransparency = 0.4
					mountBracket.BorderSizePixel = 0
					mountBracket.ZIndex = 1
					mountBracket.Parent = mount
				end
				local selected = detail and detail.Visible and detailGirlId ~= nil and girl.id == detailGirlId
				slot:SetAttribute("CardSelected", selected)
				if leadId ~= nil and girl.id == leadId then
					mountEdge.Color = Color3.fromRGB(246, 240, 230)
					mountEdge.Thickness = 2
					mountEdge.Transparency = 0.05
					local leadCap = Instance.new("Frame")
					leadCap.Name = "Lead cap"
					leadCap.AnchorPoint = Vector2.new(0.5, 0)
					leadCap.Position = UDim2.new(0.5, 0, 0, 0)
					leadCap.Size = UDim2.new(1, -16, 0, 4)
					leadCap.BackgroundColor3 = Color3.fromRGB(246, 240, 230)
					leadCap.BackgroundTransparency = 0.15
					leadCap.BorderSizePixel = 0
					leadCap.ZIndex = 2
					leadCap.Parent = mount
					local leadFoot = Instance.new("Frame")
					leadFoot.Name = "Lead foot"
					leadFoot.AnchorPoint = Vector2.new(0.5, 1)
					leadFoot.Position = UDim2.new(0.5, 0, 1, 0)
					leadFoot.Size = UDim2.new(1, -16, 0, 4)
					leadFoot.BackgroundColor3 = Color3.fromRGB(246, 240, 230)
					leadFoot.BackgroundTransparency = 0.2
					leadFoot.BorderSizePixel = 0
					leadFoot.ZIndex = 2
					leadFoot.Parent = mount
				end
				if selected then
					mountEdge.Color = Color3.fromRGB(246, 240, 230)
					mountEdge.Thickness = 2
					mountEdge.Transparency = 0.05
					if not (leadId ~= nil and girl.id == leadId) then
						local selectedCap = Instance.new("Frame")
						selectedCap.Name = "Selected cap"
						selectedCap.AnchorPoint = Vector2.new(0.5, 0)
						selectedCap.Position = UDim2.new(0.5, 0, 0, 0)
						selectedCap.Size = UDim2.new(1, -16, 0, 4)
						selectedCap.BackgroundColor3 = Color3.fromRGB(246, 240, 230)
						selectedCap.BackgroundTransparency = 0.15
						selectedCap.BorderSizePixel = 0
						selectedCap.ZIndex = 2
						selectedCap.Parent = mount
						local selectedFoot = Instance.new("Frame")
						selectedFoot.Name = "Selected foot"
						selectedFoot.AnchorPoint = Vector2.new(0.5, 1)
						selectedFoot.Position = UDim2.new(0.5, 0, 1, 0)
						selectedFoot.Size = UDim2.new(1, -16, 0, 4)
						selectedFoot.BackgroundColor3 = Color3.fromRGB(246, 240, 230)
						selectedFoot.BackgroundTransparency = 0.2
						selectedFoot.BorderSizePixel = 0
						selectedFoot.ZIndex = 2
						selectedFoot.Parent = mount
					end
				end
				local inner = Instance.new("Frame")
				inner.Size = UDim2.fromScale(1, 1)
				inner.BackgroundTransparency = 1
				inner.Parent = slot
				CardArt.draw(inner, CardArt.byId[girl.id] or girl, { met = girl.met, bond = CardArt.bondFraction(girl.bond) })
				if girl.met and girl.id ~= nil and not (type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge)) then
					local button = Instance.new("TextButton")
					button.Size = UDim2.fromScale(1, 1)
					button.BackgroundTransparency = 1
					button.Text = ""
					button.AutoButtonColor = false
					button.Parent = slot
					button.Active = true
					button.ZIndex = 40
					button.Activated:Connect(function()
						if touchDragMoved then
							return
						end
						if touchDragCooldown() then
							return
						end
						if not (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) then
							return
						end
						if not claimCardTap(girl.id) then
							return
						end
						local list = { girl.id }
						local party = type(state.party) == "table" and state.party or {}
						for _, id in ipairs(party) do
							if id ~= girl.id and #list < 3 then
								table.insert(list, id)
							end
						end
						local previousState = state
						local partyOk = pcall(function()
							state = PartyFn:InvokeServer(list) or state
						end)
						if not partyOk then
							state = previousState
						end
						if type(state) ~= "table" then
							state = previousState
						end
						if type(state) == "table" and state.ok == false then
							state = previousState
						end
						refreshAllNow()
						openDetail(girl)
						releaseCardTap()
					end)
				end
				if not girl.met and girl.id ~= nil and not (type(girl.id) == "number" and (girl.id ~= girl.id or girl.id == math.huge or girl.id == -math.huge)) then
					local lockedButton = Instance.new("TextButton")
					lockedButton.Size = UDim2.fromScale(1, 1)
					lockedButton.BackgroundTransparency = 1
					lockedButton.Text = ""
					lockedButton.AutoButtonColor = false
					lockedButton.Parent = slot
					lockedButton.Active = true
					lockedButton.ZIndex = 40
					lockedButton.Activated:Connect(function()
						-- Pass 62: a locked card absorbs the tap and opens nothing.
						if touchDragMoved then
							return
						end
						if touchDragCooldown() then
							return
						end
						return
					end)
				end
			end
		end
	end
	clampCollectionScroll()
end

-- ---------------------------------------------------------------- the reveal cinematic
cinema = Instance.new("TextButton")
cinema.Name = "Reveal"
cinema.Text = ""
cinema.AutoButtonColor = false
cinema.Active = true
cinema.Modal = true
cinema.Size = UDim2.fromScale(1, 1)
cinema.BackgroundColor3 = Color3.fromRGB(8, 6, 10)
cinema.BackgroundTransparency = 0.15
cinema.Visible = false
cinema.ZIndex = 40
cinema.Parent = gui

-- pass 231: the reveal box keeps the 96 x 140 card aspect while it grows from 150 to 264 px wide
local CINEMA_START_W = 150
local CINEMA_FULL_W = 264

local cinemaMount = Instance.new("Frame")
cinemaMount.Name = "Reveal mount"
cinemaMount.AnchorPoint = Vector2.new(0.5, 0.5)
cinemaMount.Position = UDim2.fromScale(0.5, 0.46)
cinemaMount.Size = UDim2.new(0, CINEMA_FULL_W + 16, 0, (CINEMA_FULL_W + 16) * CardArt.H / CardArt.W)
cinemaMount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)
cinemaMount.BackgroundTransparency = 0.12
cinemaMount.BorderSizePixel = 0
cinemaMount.ZIndex = 40
cinemaMount.Parent = cinema
local cinemaMountCorner = Instance.new("UICorner")
cinemaMountCorner.CornerRadius = UDim.new(0, 12)
cinemaMountCorner.Parent = cinemaMount
local cinemaMountEdge = Instance.new("UIStroke")
cinemaMountEdge.Name = "Reveal mount edge"
cinemaMountEdge.Color = Color3.fromRGB(110, 103, 92)
cinemaMountEdge.Thickness = 1
cinemaMountEdge.Transparency = 0.25
cinemaMountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
cinemaMountEdge.Parent = cinemaMount
local cinemaMountTop = Instance.new("Frame")
cinemaMountTop.Name = "Reveal mount top"
cinemaMountTop.Position = UDim2.fromOffset(2, 1)
cinemaMountTop.Size = UDim2.new(1, -4, 0, 1)
cinemaMountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountTop.BackgroundTransparency = 0.65
cinemaMountTop.BorderSizePixel = 0
cinemaMountTop.ZIndex = 40
cinemaMountTop.Parent = cinemaMount
local cinemaMountTopCapLeft = Instance.new("Frame")
cinemaMountTopCapLeft.Name = "Reveal mount top cap left"
cinemaMountTopCapLeft.Position = UDim2.fromOffset(1, 1)
cinemaMountTopCapLeft.Size = UDim2.fromOffset(1, 1)
cinemaMountTopCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountTopCapLeft.BackgroundTransparency = 0.65
cinemaMountTopCapLeft.BorderSizePixel = 0
cinemaMountTopCapLeft.ZIndex = 40
cinemaMountTopCapLeft.Parent = cinemaMount
local cinemaMountTopCapRight = Instance.new("Frame")
cinemaMountTopCapRight.Name = "Reveal mount top cap right"
cinemaMountTopCapRight.Position = UDim2.new(1, -2, 0, 1)
cinemaMountTopCapRight.Size = UDim2.fromOffset(1, 1)
cinemaMountTopCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountTopCapRight.BackgroundTransparency = 0.60
cinemaMountTopCapRight.BorderSizePixel = 0
cinemaMountTopCapRight.ZIndex = 40
cinemaMountTopCapRight.Parent = cinemaMount
local cinemaMountRailTop = Instance.new("Frame")
cinemaMountRailTop.Name = "Reveal mount rail top"
cinemaMountRailTop.Position = UDim2.fromOffset(10, 3)
cinemaMountRailTop.Size = UDim2.new(1, -20, 0, 1)
cinemaMountRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountRailTop.BackgroundTransparency = 0.75
cinemaMountRailTop.BorderSizePixel = 0
cinemaMountRailTop.ZIndex = 40
cinemaMountRailTop.Parent = cinemaMount
local revealMountRailCapLeft = Instance.new("Frame")
revealMountRailCapLeft.Name = "Reveal mount rail cap left"
revealMountRailCapLeft.Position = UDim2.fromOffset(8, 2)
revealMountRailCapLeft.Size = UDim2.fromOffset(2, 3)
revealMountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountRailCapLeft.BackgroundTransparency = 0.65
revealMountRailCapLeft.BorderSizePixel = 0
revealMountRailCapLeft.ZIndex = 40
local revealMountRailCapRight = Instance.new("Frame")
revealMountRailCapRight.Name = "Reveal mount rail cap right"
revealMountRailCapRight.Position = UDim2.new(1, -10, 0, 2)
revealMountRailCapRight.Size = UDim2.fromOffset(2, 3)
revealMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountRailCapRight.BackgroundTransparency = 0.65
revealMountRailCapRight.BorderSizePixel = 0
revealMountRailCapRight.ZIndex = 40
revealMountRailCapRight.Parent = cinemaMount
revealMountRailCapLeft.Parent = cinemaMount
local cinemaTopBand = Instance.new("Frame")
cinemaTopBand.Name = "Reveal top band"
cinemaTopBand.Position = UDim2.new(0, 2, 0, 0)
cinemaTopBand.Size = UDim2.new(1, -4, 0, 2)
cinemaTopBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaTopBand.BackgroundTransparency = 0.45
cinemaTopBand.BorderSizePixel = 0
cinemaTopBand.ZIndex = 40
cinemaTopBand.Parent = cinemaMount
local cinemaTopBandCapLeft = Instance.new("Frame")
cinemaTopBandCapLeft.Name = "Reveal top band cap left"
cinemaTopBandCapLeft.Position = UDim2.fromOffset(1, 0)
cinemaTopBandCapLeft.Size = UDim2.fromOffset(1, 2)
cinemaTopBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaTopBandCapLeft.BackgroundTransparency = 0.55
cinemaTopBandCapLeft.BorderSizePixel = 0
cinemaTopBandCapLeft.ZIndex = 40
cinemaTopBandCapLeft.Parent = cinemaMount
local cinemaTopBandCapRight = Instance.new("Frame")
cinemaTopBandCapRight.Name = "Reveal top band cap right"
cinemaTopBandCapRight.Position = UDim2.new(1, -2, 0, 0)
cinemaTopBandCapRight.Size = UDim2.fromOffset(1, 2)
cinemaTopBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaTopBandCapRight.BackgroundTransparency = 0.50
cinemaTopBandCapRight.BorderSizePixel = 0
cinemaTopBandCapRight.ZIndex = 40
cinemaTopBandCapRight.Parent = cinemaMount
local cinemaMountBase = Instance.new("Frame")
cinemaMountBase.Name = "Reveal mount base"
cinemaMountBase.Position = UDim2.new(0, 2, 1, -2)
cinemaMountBase.Size = UDim2.new(1, -4, 0, 1)
cinemaMountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
cinemaMountBase.BackgroundTransparency = 0.55
cinemaMountBase.BorderSizePixel = 0
cinemaMountBase.ZIndex = 40
cinemaMountBase.Parent = cinemaMount
local cinemaMountFootLine = Instance.new("Frame")
cinemaMountFootLine.Name = "Reveal mount foot line"
cinemaMountFootLine.Position = UDim2.new(0, 4, 1, -4)
cinemaMountFootLine.Size = UDim2.new(1, -8, 0, 1)
cinemaMountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountFootLine.BackgroundTransparency = 0.75
cinemaMountFootLine.BorderSizePixel = 0
cinemaMountFootLine.ZIndex = 40
cinemaMountFootLine.Parent = cinemaMount
local revealMountFootEndLeft = Instance.new("Frame")
revealMountFootEndLeft.Name = "Reveal foot line end left"
revealMountFootEndLeft.Position = UDim2.new(0, 2, 1, -4)
revealMountFootEndLeft.Size = UDim2.fromOffset(2, 1)
revealMountFootEndLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountFootEndLeft.BackgroundTransparency = 0.75
revealMountFootEndLeft.BorderSizePixel = 0
revealMountFootEndLeft.ZIndex = 40
local revealMountFootEndRight = Instance.new("Frame")
revealMountFootEndRight.Name = "Reveal foot line end right"
revealMountFootEndRight.Position = UDim2.new(1, -4, 1, -4)
revealMountFootEndRight.Size = UDim2.fromOffset(2, 1)
revealMountFootEndRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountFootEndRight.BackgroundTransparency = 0.75
revealMountFootEndRight.BorderSizePixel = 0
revealMountFootEndRight.ZIndex = 40
revealMountFootEndRight.Parent = cinemaMount
revealMountFootEndLeft.Parent = cinemaMount
local cinemaFootBand = Instance.new("Frame")
cinemaFootBand.Name = "Reveal foot band"
cinemaFootBand.AnchorPoint = Vector2.new(0.5, 1)
cinemaFootBand.Position = UDim2.new(0.5, 0, 1, -2)
cinemaFootBand.Size = UDim2.new(1, -4, 0, 2)
cinemaFootBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaFootBand.BackgroundTransparency = 0.45
cinemaFootBand.BorderSizePixel = 0
cinemaFootBand.ZIndex = 40
cinemaFootBand.Parent = cinemaMount
local revealFootBandCapLeft = Instance.new("Frame")
revealFootBandCapLeft.Name = "Reveal foot band cap left"
revealFootBandCapLeft.Position = UDim2.fromOffset(0, -1)
revealFootBandCapLeft.Size = UDim2.fromOffset(1, 4)
revealFootBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealFootBandCapLeft.BackgroundTransparency = 0.55
revealFootBandCapLeft.BorderSizePixel = 0
revealFootBandCapLeft.ZIndex = 40
local revealFootBandCapRight = Instance.new("Frame")
revealFootBandCapRight.Name = "Reveal foot band cap right"
revealFootBandCapRight.Position = UDim2.new(1, -1, 0, -1)
revealFootBandCapRight.Size = UDim2.fromOffset(1, 4)
revealFootBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealFootBandCapRight.BackgroundTransparency = 0.55
revealFootBandCapRight.BorderSizePixel = 0
revealFootBandCapRight.ZIndex = 40
revealFootBandCapRight.Parent = cinemaFootBand
revealFootBandCapLeft.Parent = cinemaFootBand
local cinemaMountLeft = Instance.new("Frame")
cinemaMountLeft.Name = "Reveal mount left"
cinemaMountLeft.Position = UDim2.new(0, 2, 0, 2)
cinemaMountLeft.Size = UDim2.new(0, 1, 1, -4)
cinemaMountLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountLeft.BackgroundTransparency = 0.7
cinemaMountLeft.BorderSizePixel = 0
cinemaMountLeft.ZIndex = 40
cinemaMountLeft.Parent = cinemaMount
local cinemaMountRight = Instance.new("Frame")
cinemaMountRight.Name = "Reveal mount right"
cinemaMountRight.Position = UDim2.new(1, -2, 0, 2)
cinemaMountRight.Size = UDim2.new(0, 1, 1, -4)
cinemaMountRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountRight.BackgroundTransparency = 0.7
cinemaMountRight.BorderSizePixel = 0
cinemaMountRight.ZIndex = 40
cinemaMountRight.Parent = cinemaMount
local cinemaMountSideFootLeft = Instance.new("Frame")
cinemaMountSideFootLeft.Name = "Reveal mount side foot left"
cinemaMountSideFootLeft.Position = UDim2.new(0, 2, 1, -3)
cinemaMountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)
cinemaMountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountSideFootLeft.BackgroundTransparency = 0.7
cinemaMountSideFootLeft.BorderSizePixel = 0
cinemaMountSideFootLeft.ZIndex = 40
cinemaMountSideFootLeft.Parent = cinemaMount

local cinemaMountSideFootRight = Instance.new("Frame")
cinemaMountSideFootRight.Name = "Reveal mount side foot right"
cinemaMountSideFootRight.Position = UDim2.new(1, -2, 1, -3)
cinemaMountSideFootRight.Size = UDim2.new(0, 1, 0, 1)
cinemaMountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaMountSideFootRight.BackgroundTransparency = 0.7
cinemaMountSideFootRight.BorderSizePixel = 0
cinemaMountSideFootRight.ZIndex = 40
cinemaMountSideFootRight.Parent = cinemaMount
local revealMountCornerTopLeft = Instance.new("Frame")
revealMountCornerTopLeft.Name = "Reveal mount corner top left"
revealMountCornerTopLeft.Position = UDim2.new(0, 1, 0, 1)
revealMountCornerTopLeft.Size = UDim2.fromOffset(1, 1)
revealMountCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountCornerTopLeft.BackgroundTransparency = 0.6
revealMountCornerTopLeft.BorderSizePixel = 0
revealMountCornerTopLeft.ZIndex = 40
local revealMountCornerTopRight = Instance.new("Frame")
revealMountCornerTopRight.Name = "Reveal mount corner top right"
revealMountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)
revealMountCornerTopRight.Size = UDim2.fromOffset(1, 1)
revealMountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountCornerTopRight.BackgroundTransparency = 0.6
revealMountCornerTopRight.BorderSizePixel = 0
revealMountCornerTopRight.ZIndex = 40
local revealMountCornerBottomLeft = Instance.new("Frame")
revealMountCornerBottomLeft.Name = "Reveal mount corner bottom left"
revealMountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)
revealMountCornerBottomLeft.Size = UDim2.fromOffset(1, 2)
revealMountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountCornerBottomLeft.BackgroundTransparency = 0.6
revealMountCornerBottomLeft.BorderSizePixel = 0
revealMountCornerBottomLeft.ZIndex = 40
local revealMountCornerBottomRight = Instance.new("Frame")
revealMountCornerBottomRight.Name = "Reveal mount corner bottom right"
revealMountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)
revealMountCornerBottomRight.Size = UDim2.fromOffset(1, 2)
revealMountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealMountCornerBottomRight.BackgroundTransparency = 0.6
revealMountCornerBottomRight.BorderSizePixel = 0
revealMountCornerBottomRight.ZIndex = 40
revealMountCornerBottomRight.Parent = cinemaMount
revealMountCornerBottomLeft.Parent = cinemaMount
revealMountCornerTopRight.Parent = cinemaMount
revealMountCornerTopLeft.Parent = cinemaMount
for _, bracket in ipairs({
	{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(18, 2) },
	{ UDim2.new(0, 0, 0, 0), UDim2.fromOffset(2, 18) },
	{ UDim2.new(1, -18, 0, 0), UDim2.fromOffset(18, 2) },
	{ UDim2.new(1, -2, 0, 0), UDim2.fromOffset(2, 18) },
	{ UDim2.new(0, 0, 1, -2), UDim2.fromOffset(18, 2) },
	{ UDim2.new(0, 0, 1, -18), UDim2.fromOffset(2, 18) },
	{ UDim2.new(1, -18, 1, -2), UDim2.fromOffset(18, 2) },
	{ UDim2.new(1, -2, 1, -18), UDim2.fromOffset(2, 18) },
}) do
	local revealBracket = Instance.new("Frame")
	revealBracket.Name = "Reveal mount bracket"
	revealBracket.Position = bracket[1]
	revealBracket.Size = bracket[2]
	revealBracket.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	revealBracket.BackgroundTransparency = 0.35
	revealBracket.BorderSizePixel = 0
	revealBracket.ZIndex = 40
	revealBracket.Parent = cinemaMount
end
local cinemaCard = Instance.new("Frame")
cinemaCard.Name = "Card"
cinemaCard.AnchorPoint = Vector2.new(0.5, 0.5)
cinemaCard.Position = UDim2.fromScale(0.5, 0.46)
cinemaCard.Size = UDim2.new(0, CINEMA_FULL_W, 0, CINEMA_FULL_W * CardArt.H / CardArt.W)
cinemaCard.BackgroundTransparency = 1
cinemaCard.ZIndex = 41
cinemaCard.Parent = cinema

local cinemaName = Instance.new("TextLabel")
cinemaName.BackgroundTransparency = 1
cinemaName.Position = UDim2.new(0, 16, 1, -112)
cinemaName.Size = UDim2.new(1, -32, 0, 68)
cinemaName.Font = Enum.Font.BuilderSansBold
cinemaName.TextSize = 26
cinemaName.TextColor3 = Color3.fromRGB(246, 240, 230)
cinemaName.TextStrokeColor3 = Color3.fromRGB(8, 6, 10)
cinemaName.TextStrokeTransparency = 0.35
cinemaName.TextWrapped = true
cinemaName.TextTruncate = Enum.TextTruncate.AtEnd
cinemaName.TextXAlignment = Enum.TextXAlignment.Center
cinemaName.TextYAlignment = Enum.TextYAlignment.Bottom
cinemaName.ZIndex = 41
cinemaName.Parent = cinema
local cinemaNamePlate = Instance.new("Frame")
cinemaNamePlate.Name = "Reveal name plate"
cinemaNamePlate.Position = UDim2.new(0, 12, 1, -116)
cinemaNamePlate.Size = UDim2.new(1, -24, 0, 78)
cinemaNamePlate.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
cinemaNamePlate.BackgroundTransparency = 0.35
cinemaNamePlate.BorderSizePixel = 0
cinemaNamePlate.ZIndex = 40
cinemaNamePlate.Parent = cinema
local cinemaNameRailTop = Instance.new("Frame")
cinemaNameRailTop.Name = "Reveal name plate rail top"
cinemaNameRailTop.Position = UDim2.fromOffset(2, 2)
cinemaNameRailTop.Size = UDim2.new(1, -4, 0, 1)
cinemaNameRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameRailTop.BackgroundTransparency = 0.75
cinemaNameRailTop.BorderSizePixel = 0
cinemaNameRailTop.ZIndex = 40
cinemaNameRailTop.Parent = cinemaNamePlate

local cinemaNameRailBottom = Instance.new("Frame")
cinemaNameRailBottom.Name = "Reveal name plate rail bottom"
cinemaNameRailBottom.Position = UDim2.new(0, 2, 1, -3)
cinemaNameRailBottom.Size = UDim2.new(1, -4, 0, 1)
cinemaNameRailBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameRailBottom.BackgroundTransparency = 0.75
cinemaNameRailBottom.BorderSizePixel = 0
cinemaNameRailBottom.ZIndex = 40
cinemaNameRailBottom.Parent = cinemaNamePlate
local cinemaNameRailLeft = Instance.new("Frame")
cinemaNameRailLeft.Name = "Reveal name plate rail left"
cinemaNameRailLeft.Position = UDim2.fromOffset(2, 3)
cinemaNameRailLeft.Size = UDim2.new(0, 1, 1, -6)
cinemaNameRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameRailLeft.BackgroundTransparency = 0.75
cinemaNameRailLeft.BorderSizePixel = 0
cinemaNameRailLeft.ZIndex = 40
cinemaNameRailLeft.Parent = cinemaNamePlate
local cinemaNameRailRight = Instance.new("Frame")
cinemaNameRailRight.Name = "Reveal name plate rail right"
cinemaNameRailRight.Position = UDim2.new(1, -3, 0, 3)
cinemaNameRailRight.Size = UDim2.new(0, 1, 1, -6)
cinemaNameRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameRailRight.BackgroundTransparency = 0.75
cinemaNameRailRight.BorderSizePixel = 0
cinemaNameRailRight.ZIndex = 40
cinemaNameRailRight.Parent = cinemaNamePlate
local cinemaNameCornerTopLeft = Instance.new("Frame")
cinemaNameCornerTopLeft.Name = "Reveal name plate corner top left"
cinemaNameCornerTopLeft.Position = UDim2.fromOffset(2, 2)
cinemaNameCornerTopLeft.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerTopLeft.BackgroundTransparency = 0.75
cinemaNameCornerTopLeft.BorderSizePixel = 0
cinemaNameCornerTopLeft.ZIndex = 40
cinemaNameCornerTopLeft.Parent = cinemaNamePlate
local cinemaNameCornerTopRight = Instance.new("Frame")
cinemaNameCornerTopRight.Name = "Reveal name plate corner top right"
cinemaNameCornerTopRight.Position = UDim2.new(1, -3, 0, 2)
cinemaNameCornerTopRight.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerTopRight.BackgroundTransparency = 0.75
cinemaNameCornerTopRight.BorderSizePixel = 0
cinemaNameCornerTopRight.ZIndex = 40
cinemaNameCornerTopRight.Parent = cinemaNamePlate
local cinemaNameCornerBottomLeft = Instance.new("Frame")
cinemaNameCornerBottomLeft.Name = "Reveal name plate corner bottom left"
cinemaNameCornerBottomLeft.Position = UDim2.new(0, 2, 1, -3)
cinemaNameCornerBottomLeft.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerBottomLeft.BackgroundTransparency = 0.75
cinemaNameCornerBottomLeft.BorderSizePixel = 0
cinemaNameCornerBottomLeft.ZIndex = 40
cinemaNameCornerBottomLeft.Parent = cinemaNamePlate
local cinemaNameCornerBottomRight = Instance.new("Frame")
cinemaNameCornerBottomRight.Name = "Reveal name plate corner bottom right"
cinemaNameCornerBottomRight.Position = UDim2.new(1, -3, 1, -3)
cinemaNameCornerBottomRight.Size = UDim2.fromOffset(1, 1)
cinemaNameCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameCornerBottomRight.BackgroundTransparency = 0.75
cinemaNameCornerBottomRight.BorderSizePixel = 0
cinemaNameCornerBottomRight.ZIndex = 40
cinemaNameCornerBottomRight.Parent = cinemaNamePlate
local cinemaNameEdge = Instance.new("Frame")
cinemaNameEdge.Name = "Reveal name edge"
cinemaNameEdge.Position = UDim2.new(0, 12, 1, -116)
cinemaNameEdge.Size = UDim2.new(0, 2, 0, 78)
cinemaNameEdge.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameEdge.BackgroundTransparency = 0.45
cinemaNameEdge.BorderSizePixel = 0
cinemaNameEdge.ZIndex = 41
cinemaNameEdge.Parent = cinema
local cinemaNameEdgeRight = Instance.new("Frame")
cinemaNameEdgeRight.Name = "Reveal name edge right"
cinemaNameEdgeRight.Position = UDim2.new(1, -14, 1, -116)
cinemaNameEdgeRight.Size = UDim2.new(0, 2, 0, 78)
cinemaNameEdgeRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameEdgeRight.BackgroundTransparency = 0.45
cinemaNameEdgeRight.BorderSizePixel = 0
cinemaNameEdgeRight.ZIndex = 41
cinemaNameEdgeRight.Parent = cinema

local cinemaNameEdgeTop = Instance.new("Frame")
cinemaNameEdgeTop.Name = "Reveal name edge top"
cinemaNameEdgeTop.Position = UDim2.new(0, 12, 1, -116)
cinemaNameEdgeTop.Size = UDim2.new(1, -26, 0, 1)
cinemaNameEdgeTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameEdgeTop.BackgroundTransparency = 0.55
cinemaNameEdgeTop.BorderSizePixel = 0
cinemaNameEdgeTop.ZIndex = 41
cinemaNameEdgeTop.Parent = cinema
local cinemaNameEdgeBottom = Instance.new("Frame")
cinemaNameEdgeBottom.Name = "Reveal name edge bottom"
cinemaNameEdgeBottom.Position = UDim2.new(0, 12, 1, -39)
cinemaNameEdgeBottom.Size = UDim2.new(1, -26, 0, 1)
cinemaNameEdgeBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaNameEdgeBottom.BackgroundTransparency = 0.55
cinemaNameEdgeBottom.BorderSizePixel = 0
cinemaNameEdgeBottom.ZIndex = 41
cinemaNameEdgeBottom.Parent = cinema
local revealNameEdgeCapTopLeft = Instance.new("Frame")
revealNameEdgeCapTopLeft.Name = "Reveal name edge cap top left"
revealNameEdgeCapTopLeft.Position = UDim2.new(0, 12, 1, -116)
revealNameEdgeCapTopLeft.Size = UDim2.fromOffset(2, 2)
revealNameEdgeCapTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealNameEdgeCapTopLeft.BackgroundTransparency = 0.45
revealNameEdgeCapTopLeft.BorderSizePixel = 0
revealNameEdgeCapTopLeft.ZIndex = 42
revealNameEdgeCapTopLeft.Parent = cinema
local revealNameEdgeCapTopRight = Instance.new("Frame")
revealNameEdgeCapTopRight.Name = "Reveal name edge cap top right"
revealNameEdgeCapTopRight.Position = UDim2.new(1, -14, 1, -116)
revealNameEdgeCapTopRight.Size = UDim2.fromOffset(2, 2)
revealNameEdgeCapTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealNameEdgeCapTopRight.BackgroundTransparency = 0.45
revealNameEdgeCapTopRight.BorderSizePixel = 0
revealNameEdgeCapTopRight.ZIndex = 42
revealNameEdgeCapTopRight.Parent = cinema
local revealNameEdgeCapBottomLeft = Instance.new("Frame")
revealNameEdgeCapBottomLeft.Name = "Reveal name edge cap bottom left"
revealNameEdgeCapBottomLeft.Position = UDim2.new(0, 12, 1, -40)
revealNameEdgeCapBottomLeft.Size = UDim2.fromOffset(2, 2)
revealNameEdgeCapBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealNameEdgeCapBottomLeft.BackgroundTransparency = 0.45
revealNameEdgeCapBottomLeft.BorderSizePixel = 0
revealNameEdgeCapBottomLeft.ZIndex = 42
revealNameEdgeCapBottomLeft.Parent = cinema
local revealNameEdgeCapBottomRight = Instance.new("Frame")
revealNameEdgeCapBottomRight.Name = "Reveal name edge cap bottom right"
revealNameEdgeCapBottomRight.Position = UDim2.new(1, -14, 1, -40)
revealNameEdgeCapBottomRight.Size = UDim2.fromOffset(2, 2)
revealNameEdgeCapBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealNameEdgeCapBottomRight.BackgroundTransparency = 0.45
revealNameEdgeCapBottomRight.BorderSizePixel = 0
revealNameEdgeCapBottomRight.ZIndex = 42
revealNameEdgeCapBottomRight.Parent = cinema
local cinemaLine = Instance.new("TextLabel")
cinemaLine.BackgroundTransparency = 1
cinemaLine.Position = UDim2.new(0, 0, 1, -42)
cinemaLine.Size = UDim2.new(1, -32, 0, 20)
cinemaLine.Font = Enum.Font.BuilderSans
cinemaLine.TextSize = 14
cinemaLine.TextColor3 = Color3.fromRGB(214, 201, 176)
cinemaLine.Text = "her card is yours  -  tap to skip"
cinemaLine.TextXAlignment = Enum.TextXAlignment.Center
cinemaLine.TextTruncate = Enum.TextTruncate.AtEnd
cinemaLine.TextStrokeColor3 = Color3.fromRGB(8, 6, 10)
cinemaLine.TextStrokeTransparency = 0.4
cinemaLine.ZIndex = 41
cinemaLine.Parent = cinema
local cinemaLinePlate = Instance.new("Frame")
cinemaLinePlate.Name = "Reveal line plate"
cinemaLinePlate.Position = UDim2.new(0, 12, 1, -48)
cinemaLinePlate.Size = UDim2.new(1, -24, 0, 26)
cinemaLinePlate.BackgroundColor3 = Color3.fromRGB(23, 19, 16)
cinemaLinePlate.BackgroundTransparency = 0.4
cinemaLinePlate.BorderSizePixel = 0
cinemaLinePlate.ZIndex = 40
cinemaLinePlate.Parent = cinema
local cinemaLineEdge = Instance.new("Frame")
cinemaLineEdge.Name = "Reveal line edge"
cinemaLineEdge.Position = UDim2.fromOffset(6, 0)
cinemaLineEdge.Size = UDim2.new(1, -12, 0, 1)
cinemaLineEdge.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaLineEdge.BackgroundTransparency = 0.6
cinemaLineEdge.BorderSizePixel = 0
cinemaLineEdge.ZIndex = 41
cinemaLineEdge.Parent = cinemaLinePlate
local cinemaLineEdgeBottom = Instance.new("Frame")
cinemaLineEdgeBottom.Name = "Reveal line edge bottom"
cinemaLineEdgeBottom.Position = UDim2.fromOffset(6, 25)
cinemaLineEdgeBottom.Size = UDim2.new(1, -12, 0, 1)
cinemaLineEdgeBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaLineEdgeBottom.BackgroundTransparency = 0.65
cinemaLineEdgeBottom.BorderSizePixel = 0
cinemaLineEdgeBottom.ZIndex = 41
cinemaLineEdgeBottom.Parent = cinemaLinePlate
local cinemaLineEdgeLeft = Instance.new("Frame")
cinemaLineEdgeLeft.Name = "Reveal line edge left"
cinemaLineEdgeLeft.Position = UDim2.fromOffset(6, 1)
cinemaLineEdgeLeft.Size = UDim2.new(0, 1, 0, 24)
cinemaLineEdgeLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaLineEdgeLeft.BackgroundTransparency = 0.65
cinemaLineEdgeLeft.BorderSizePixel = 0
cinemaLineEdgeLeft.ZIndex = 41
cinemaLineEdgeLeft.Parent = cinemaLinePlate

local cinemaLineEdgeRight = Instance.new("Frame")
cinemaLineEdgeRight.Name = "Reveal line edge right"
cinemaLineEdgeRight.Position = UDim2.new(1, -7, 0, 1)
cinemaLineEdgeRight.Size = UDim2.new(0, 1, 0, 24)
cinemaLineEdgeRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
cinemaLineEdgeRight.BackgroundTransparency = 0.65
cinemaLineEdgeRight.BorderSizePixel = 0
cinemaLineEdgeRight.ZIndex = 41
cinemaLineEdgeRight.Parent = cinemaLinePlate
local revealLineCornerTopLeft = Instance.new("Frame")
revealLineCornerTopLeft.Name = "Reveal edge corner top left"
revealLineCornerTopLeft.Position = UDim2.fromOffset(6, 0)
revealLineCornerTopLeft.Size = UDim2.fromOffset(2, 2)
revealLineCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealLineCornerTopLeft.BackgroundTransparency = 0.6
revealLineCornerTopLeft.BorderSizePixel = 0
revealLineCornerTopLeft.ZIndex = 41
revealLineCornerTopLeft.Parent = cinemaLinePlate
local revealLineCornerTopRight = Instance.new("Frame")
revealLineCornerTopRight.Name = "Reveal edge corner top right"
revealLineCornerTopRight.Position = UDim2.new(1, -8, 0, 0)
revealLineCornerTopRight.Size = UDim2.fromOffset(2, 2)
revealLineCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealLineCornerTopRight.BackgroundTransparency = 0.6
revealLineCornerTopRight.BorderSizePixel = 0
revealLineCornerTopRight.ZIndex = 41
revealLineCornerTopRight.Parent = cinemaLinePlate
local revealLineCornerBottomLeft = Instance.new("Frame")
revealLineCornerBottomLeft.Name = "Reveal edge corner bottom left"
revealLineCornerBottomLeft.Position = UDim2.fromOffset(6, 24)
revealLineCornerBottomLeft.Size = UDim2.fromOffset(2, 2)
revealLineCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealLineCornerBottomLeft.BackgroundTransparency = 0.6
revealLineCornerBottomLeft.BorderSizePixel = 0
revealLineCornerBottomLeft.ZIndex = 41
revealLineCornerBottomLeft.Parent = cinemaLinePlate
local revealLineCornerBottomRight = Instance.new("Frame")
revealLineCornerBottomRight.Name = "Reveal edge corner bottom right"
revealLineCornerBottomRight.Position = UDim2.new(1, -8, 0, 24)
revealLineCornerBottomRight.Size = UDim2.fromOffset(2, 2)
revealLineCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
revealLineCornerBottomRight.BackgroundTransparency = 0.6
revealLineCornerBottomRight.BorderSizePixel = 0
revealLineCornerBottomRight.ZIndex = 41
revealLineCornerBottomRight.Parent = cinemaLinePlate

-- Pass 126: the full-screen reveal opened by itself at spawn and read as "the HUD is gone". A card now only
-- opens from a small chip in the bottom-right corner, and only when the player taps that chip.
local revealChip = Instance.new("TextButton")
revealChip.Name = "CardChip"
revealChip.AnchorPoint = Vector2.new(1, 1)
revealChip.Position = UDim2.new(1, -14, 1, -132)
revealChip.Size = UDim2.fromOffset(220, 42)
revealChip.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
revealChip.BackgroundTransparency = 0.1
revealChip.Font = Enum.Font.BuilderSansBold
revealChip.TextSize = 14
revealChip.TextColor3 = Color3.fromRGB(246, 240, 216)
revealChip.Text = "New card"
revealChip.TextTruncate = Enum.TextTruncate.AtEnd
revealChip.Visible = false
revealChip.ZIndex = 39
revealChip.Parent = gui
local chipCorner = Instance.new("UICorner")
chipCorner.CornerRadius = UDim.new(0, 10)
chipCorner.Parent = revealChip
local chipStroke = Instance.new("UIStroke")
chipStroke.Color = Color3.fromRGB(110, 103, 92)
chipStroke.Thickness = 1
chipStroke.Transparency = 0.25
chipStroke.Parent = revealChip

local chipRailTop = Instance.new("Frame")
chipRailTop.Name = "Reveal chip top rail"
chipRailTop.Position = UDim2.new(0, 8, 0, 2)
chipRailTop.Size = UDim2.new(1, -16, 0, 1)
chipRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipRailTop.BackgroundTransparency = 0.7
chipRailTop.BorderSizePixel = 0
chipRailTop.ZIndex = 40
chipRailTop.Parent = revealChip
local chipRailBottom = Instance.new("Frame")
chipRailBottom.Name = "Reveal chip bottom rail"
chipRailBottom.Position = UDim2.new(0, 8, 1, -3)
chipRailBottom.Size = UDim2.new(1, -16, 0, 1)
chipRailBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipRailBottom.BackgroundTransparency = 0.7
chipRailBottom.BorderSizePixel = 0
chipRailBottom.ZIndex = 40
chipRailBottom.Parent = revealChip
local chipRailLeft = Instance.new("Frame")
chipRailLeft.Name = "Reveal chip side rail left"
chipRailLeft.Position = UDim2.new(0, 6, 0, 10)
chipRailLeft.Size = UDim2.new(0, 1, 1, -20)
chipRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipRailLeft.BackgroundTransparency = 0.7
chipRailLeft.BorderSizePixel = 0
chipRailLeft.ZIndex = 40
chipRailLeft.Parent = revealChip
local chipRailRight = Instance.new("Frame")
chipRailRight.Name = "Reveal chip side rail right"
chipRailRight.Position = UDim2.new(1, -7, 0, 10)
chipRailRight.Size = UDim2.new(0, 1, 1, -20)
chipRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipRailRight.BackgroundTransparency = 0.7
chipRailRight.BorderSizePixel = 0
chipRailRight.ZIndex = 40
chipRailRight.Parent = revealChip
local chipCornerTopLeft = Instance.new("Frame")
chipCornerTopLeft.Name = "Reveal chip corner top left"
chipCornerTopLeft.Position = UDim2.new(0, 6, 0, 2)
chipCornerTopLeft.Size = UDim2.fromOffset(2, 2)
chipCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerTopLeft.BackgroundTransparency = 0.7
chipCornerTopLeft.BorderSizePixel = 0
chipCornerTopLeft.ZIndex = 40
chipCornerTopLeft.Parent = revealChip
local chipCornerTopRight = Instance.new("Frame")
chipCornerTopRight.Name = "Reveal chip corner top right"
chipCornerTopRight.Position = UDim2.new(1, -8, 0, 2)
chipCornerTopRight.Size = UDim2.fromOffset(2, 2)
chipCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerTopRight.BackgroundTransparency = 0.7
chipCornerTopRight.BorderSizePixel = 0
chipCornerTopRight.ZIndex = 40
chipCornerTopRight.Parent = revealChip
local chipCornerBottomLeft = Instance.new("Frame")
chipCornerBottomLeft.Name = "Reveal chip corner bottom left"
chipCornerBottomLeft.Position = UDim2.new(0, 6, 1, -10)
chipCornerBottomLeft.Size = UDim2.fromOffset(2, 7)
chipCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerBottomLeft.BackgroundTransparency = 0.7
chipCornerBottomLeft.BorderSizePixel = 0
chipCornerBottomLeft.ZIndex = 40
chipCornerBottomLeft.Parent = revealChip
local chipCornerBottomRight = Instance.new("Frame")
chipCornerBottomRight.Name = "Reveal chip corner bottom right"
chipCornerBottomRight.Position = UDim2.new(1, -8, 1, -10)
chipCornerBottomRight.Size = UDim2.fromOffset(2, 7)
chipCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
chipCornerBottomRight.BackgroundTransparency = 0.7
chipCornerBottomRight.BorderSizePixel = 0
chipCornerBottomRight.ZIndex = 40
chipCornerBottomRight.Parent = revealChip
-- Round 16: on a narrow phone the chip sits under the FINAL bar, clear of the field guide button.
local function placeRevealChip()
	local w = gui.AbsoluteSize.X
	if w ~= w or w == math.huge or w == -math.huge then
		w = 390
	end
	local px = gui.AbsolutePosition.X
	local py = gui.AbsolutePosition.Y
	if px ~= px or px == math.huge or px == -math.huge then
		px = 0
	end
	if py ~= py or py == math.huge or py == -math.huge then
		py = 0
	end
	if w > 0 and w < 390 then
		revealChip.AnchorPoint = Vector2.new(0, 0)
		revealChip.Position = UDim2.fromOffset(
			HudLayout.MARGIN - px,
			60 - py)
	else
		revealChip.AnchorPoint = Vector2.new(1, 1)
		revealChip.Position = UDim2.new(1, -14, 1, -132)
	end
end
placeRevealChip()
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(placeRevealChip)

local PENDING_TTL = 8
local pendingGirl = nil
local pendingAfter = {}
local pendingSince = nil
local playReveal -- defined below, after the reveal UI

local function pendingExpired()
	return pendingGirl ~= nil and pendingSince ~= nil and os.clock() - pendingSince > PENDING_TTL
end

local function syncRevealChip()
	revealChip.Visible = pendingGirl ~= nil and not cinema.Visible and not (page and page.Visible)
end

local function announceCard(girlId)
	if type(girlId) ~= "string" and type(girlId) ~= "number" then
		return
	end
	local girl = girlById(girlId)
	if type(girlId) == "number" and (girlId ~= girlId or girlId == math.huge or girlId == -math.huge) then
		return
	end
	if pendingExpired() then
		pendingGirl = nil
		pendingSince = nil
	end
	if pendingGirl == nil or pendingGirl == girlId then
		pendingGirl = girlId
		pendingSince = os.clock()
	end
	if pendingGirl ~= girlId then
		if not table.find(pendingAfter, girlId) then
			table.insert(pendingAfter, girlId)
		end
		syncRevealChip()
		return
	end
	placeRevealChip()
	-- pass 130: ASCII only. The middle dot rendered as two broken characters in the place (`-`).
	local chipName = girl and type(girl.name) == "string" and girl.name or ""
	chipName = string.gsub(chipName, "%c+", " ")
	if chipName == "" then
		chipName = tostring(girlId)
	end
	revealChip.Text = "New card: " .. chipName .. "  -  tap"
	if girl and type(girl.name) == "string" and not string.find(chipName, "%S") then
		local chipFallback = (type(girlId) == "string" or type(girlId) == "number") and tostring(girlId) or ""
		revealChip.Text = "New card: " .. chipFallback .. "  -  tap"
	end
	local chipFallbackClean = string.gsub(revealChip.Text, "%c+", " ")
	revealChip.Text = chipFallbackClean
	if not string.find(chipName, "%S") then
		local chipId = (type(girlId) == "string" or (type(girlId) == "number" and girlId == girlId and girlId ~= math.huge and girlId ~= -math.huge)) and tostring(girlId) or ""
		if not string.find(chipId, "%S") then
			chipId = "?"
		end
		revealChip.Text = "New card: " .. chipId .. "  -  tap"
	end
	if string.find(revealChip.Text, "%c") then
		revealChip.Text = string.gsub(revealChip.Text, "%c+", " ")
	end
	-- pass 27: clean control bytes before the fallback chip id visible check
	local chipDisplay = string.gsub(revealChip.Text, "%c+", " ")
	local chipRest = string.gsub(chipDisplay, "^New card:%s*", "")
	if not string.find(chipRest, "%S") or string.match(chipRest, "^%-%s*tap$") then
		revealChip.Text = "New card: ?  -  tap"
	end
	local chipViewW = (workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize.X) or 320
	if chipViewW ~= chipViewW or chipViewW < 1 then
		chipViewW = 320
	end
	local chipW = math.max(140, math.min(220, chipViewW - 28))
	-- Round 16: narrow phones use a 34 px chip in the gap between the wallet bar and ultimate bar.
	if chipViewW == math.huge then
		chipViewW = 320
	end
	revealChip.Size = UDim2.fromOffset(chipW, if chipViewW < 390 then 34 else 42)
	revealChip.Visible = not cinema.Visible
	syncRevealChip()
	local printId = string.gsub(tostring(girlId), "%c+", " ")
	if not string.find(printId, "%S") then
		printId = "?"
	end
	print("[Cards] " .. printId .. " ready, chip in the corner, nothing opened over the player")
end

local cinemaToken = 0
local cinemaConn = nil
local skipConn = nil

local function endReveal()
	cinemaToken += 1
	cinema.Visible = false
	cinemaCard:ClearAllChildren()
	if cinemaConn then
		cinemaConn:Disconnect()
		cinemaConn = nil
	end
	if skipConn then
		skipConn:Disconnect()
		skipConn = nil
	end
	playerGui:SetAttribute("HG_RevealCardOpen", false)
	syncLayer()
	revealChip.Visible = pendingGirl ~= nil
	syncRevealChip()
	-- Pass 60: a second find queued behind the first is promoted when the reveal ends.
	if pendingGirl == nil and #pendingAfter > 0 then
		local nextId = table.remove(pendingAfter, 1)
		announceCard(nextId)
	end
	if pendingPageRefresh then
		pendingPageRefresh = false
		refreshAllNow()
	end
end

playReveal = function(girlId)
	if not (type(girlId) == "string" or (type(girlId) == "number" and girlId == girlId and girlId ~= math.huge and girlId ~= -math.huge)) then
		return
	end
	local girl = girlById(girlId)
	if not girl then
		return false
	end
	if cinema.Visible then
		return false
	end
	cinemaToken += 1
	local token = cinemaToken
	if skipConn then
		skipConn:Disconnect()
		skipConn = nil
	end
	if cinemaConn then
		cinemaConn:Disconnect()
		cinemaConn = nil
	end
	cinemaCard:ClearAllChildren()
	CardArt.draw(cinemaCard, CardArt.byId[girl.id] or girl, { met = true, bond = 1 })
	local revealName = type(girl.name) == "string" and girl.name or ""
	revealName = string.gsub(revealName, "%c+", " ")
	cinemaName.Text = string.upper(revealName)
	if not string.find(revealName, "%S") then
		cinemaName.Text = string.upper(tostring(girl.id))
	end
	if string.match(revealName, "%S") == nil then
		local revealFallback = (type(girl.id) == "string" or (type(girl.id) == "number" and girl.id == girl.id and girl.id ~= math.huge and girl.id ~= -math.huge)) and tostring(girl.id) or ""
		revealFallback = string.gsub(revealFallback, "%c+", " ")
		if not string.find(revealFallback, "%S") then
			revealFallback = ""
		end
		cinemaName.Text = string.upper(revealFallback)
	end
	if cinemaName.Text == "" then
		cinemaName.Text = "?"
	end
	local camName = workspace.CurrentCamera
	local nameW = (camName and camName.ViewportSize.X) or 320
	if nameW ~= nameW or nameW < 1 then
		nameW = 320
	end
	cinemaName.TextSize = if nameW < 300 then 20 elseif nameW < 360 then 23 else 26
	if math.abs(nameW) == math.huge then
		nameW = 320
		cinemaName.TextSize = 23
	end
	revealChip.Visible = false
	playerGui:SetAttribute("HG_RevealCardOpen", true)
	cinema.Visible = true
	syncLayer()
	cinema.BackgroundTransparency = 0.85
	cinemaCard.Size = UDim2.new(0, CINEMA_START_W, 0, CINEMA_START_W * CardArt.H / CardArt.W)
	cinemaMount.Size = UDim2.new(0, CINEMA_START_W + 16, 0, (CINEMA_START_W + 16) * CardArt.H / CardArt.W)
	local t0 = os.clock()
	cinemaConn = RunService.Heartbeat:Connect(function()
		if token ~= cinemaToken then
			return
		end
		local t = os.clock() - t0
		local grow = math.min(1, t / 0.45)
		grow = 1 - (1 - grow) * (1 - grow)
		local growWidth = CINEMA_START_W + (CINEMA_FULL_W - CINEMA_START_W) * grow
		local cam = workspace.CurrentCamera
		local viewW = (cam and cam.ViewportSize.X) or 320
		local viewH = (cam and cam.ViewportSize.Y) or 480
		if viewW ~= viewW or viewW < 1 then viewW = 320 end
		if viewH ~= viewH or viewH < 1 then viewH = 480 end
		local maxWidth = math.min(CINEMA_FULL_W, math.max(CINEMA_START_W, viewW - 40), math.max(CINEMA_START_W, (viewH - 150) * CardArt.W / CardArt.H))
		growWidth = math.min(growWidth, maxWidth)
		cinemaCard.Size = UDim2.new(0, growWidth, 0, growWidth * CardArt.H / CardArt.W)
		if math.abs(viewW) == math.huge then viewW = 320 end
		if math.abs(viewH) == math.huge then viewH = 480 end
		cinemaMount.Size = UDim2.new(0, growWidth + 16, 0, (growWidth + 16) * CardArt.H / CardArt.W)
		cinema.BackgroundTransparency = 0.85 - 0.7 * grow
		if t > 3 then
			endReveal()
		end
	end)
	skipConn = UserInputService.InputBegan:Connect(function(input, processed)
		if processed or UserInputService:GetFocusedTextBox() ~= nil then
			return
		end
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch
			or input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.Escape then
			if token == cinemaToken then
				endReveal()
			end
		end
	end)
	return true
end

revealChip.Activated:Connect(function()
	-- Pass 59: a hidden chip ignores repeat or third taps after the reveal has opened.
	if not revealChip.Visible then
		return
	end
	revealChip.Visible = false
	local id = pendingGirl
	pendingGirl = nil
	local started = false
	if id then
		started = playReveal(id)
		if started == false then
			pendingGirl = id
		end
	end
	if started == true then
		pendingSince = nil
	end
	if pendingGirl ~= nil and pendingExpired() then
		print("[Cards] pending reveal timed out without girl data, skipped")
		pendingGirl = nil
		pendingSince = nil
	end
	if pendingGirl == nil and #pendingAfter > 0 then
		local nextId = table.remove(pendingAfter, 1)
		announceCard(nextId)
	end
	syncRevealChip()
end)

-- Tapping anywhere on the full-screen reveal dismisses it, and the tap never falls through to
-- HUD buttons or the card chip underneath.
cinema.Activated:Connect(function()
	if cinema.Visible then
		endReveal()
	end
end)

-- ---------------------------------------------------------------- wiring
function refreshAllNow()
	if cinema and cinema.Visible then
		pendingPageRefresh = true
		return
	end
	pendingPageRefresh = false
	local ok, fresh = pcall(function()
		local fresh = StateFn:InvokeServer()
		if type(fresh) == "table" then
			state = fresh
		end
		return fresh
	end)
	if not ok or type(fresh) ~= "table" then
		fresh = state
	end
	if ok and type(fresh) == "table" then
		state = fresh
	end
	local edgeOk = pcall(drawEdge)
	local pageOk = pcall(drawPageNow)
	-- Pass 60: a party swap or state push that removed the open detail girl closes her card cleanly.
	if detail and detail.Visible then
		local detailStillReal = false
		if type(detailGirlId) == "string" or (type(detailGirlId) == "number" and detailGirlId == detailGirlId and detailGirlId ~= math.huge and detailGirlId ~= -math.huge) then
			detailStillReal = girlById(detailGirlId) ~= nil
		end
		if not detailStillReal then
			detailGirlId = nil
			if detailTitle ~= false and detailTitle ~= nil then
				detailTitle.Text = "CARD"
			end
			detail.Visible = false
			if detailCard then
				detailCard:ClearAllChildren()
			end
			if detailPage then
				detailPage:ClearAllChildren()
			end
			if detailScroll then detailScroll.CanvasPosition = Vector2.new(0, 0) end
		end
	end
	if detail and detail.Visible and detailGirlId ~= nil and (type(detailGirlId) == "string" or (type(detailGirlId) == "number" and detailGirlId == detailGirlId and detailGirlId ~= math.huge and detailGirlId ~= -math.huge)) then
		openDetail(detailGirlId)
	end
end

-- Pass 90: the CARDS button is gone. C still opens the page, and the bag has a CARDS slot that calls this.
local function resetCollectionScroll()
	if scroll and scroll.CanvasPosition.Y ~= 0 then
		scroll.CanvasPosition = Vector2.new(0, 0)
	end
end

closePage = function()
	page.Visible = false
	syncRevealChip()
	if detail then
		detail.Visible = false
	end
	detailGirlId = nil
	if detailCard then detailCard:ClearAllChildren() end
	if detailPage then detailPage:ClearAllChildren() end
	if detailScroll then detailScroll.CanvasPosition = Vector2.zero end
	if scroll then scroll.CanvasPosition = Vector2.zero end
	resetCollectionScroll()
	pcall(function()
		if playerGui:GetAttribute("EdgeMenu") == "CARDS" then
			playerGui:SetAttribute("EdgeMenu", nil)
		end
	end)
	syncLayer()
end
local function openPage()
	if (cinema and cinema.Visible) or playerGui:GetAttribute("HG_RevealCardOpen") == true then
		return false
	end
	if type(_G.HG_closePanels) == "function" then
		pcall(_G.HG_closePanels)
	end
	if _G.HG_bagOpen and type(_G.HG_openBag) == "function" then
		pcall(_G.HG_openBag)
	end
	-- Pass 61: a talk prompt open behind the page closes cleanly through TalkBox.hide before drawing.
	closeTalkPrompt()
	playerGui:SetAttribute("EdgeMenu", "CARDS")
	page.Visible = true
	syncLayer()
	syncRevealChip()
	-- Pass 60: reopening always starts at the top with the chosen filter visibly selected.
	refreshFilterStyles()
	scrollTopForFilter()
	layoutFilters()
	drawPageNow()
end
local function reflowVisibleDetail()
	if page.Visible and detail and detail.Visible then
		layoutDetail()
	end
end

local function togglePage(on)
	local show = if type(on) == "boolean" then on else not page.Visible
	if show then
		if page.Visible then
			layoutFilters()
			drawPageNow()
			if detail and detail.Visible then
				layoutDetail()
			end
			reflowVisibleDetail()
		else
			openPage()
		end
	else
		closePage()
		if detail then
			detail.Visible = false
			detailGirlId = nil
		end
	end
end

-- Pass 90: the bag's CARDS slot calls this, and there is no button on the game view. C belongs to PlayerMoves
-- (crouch/prone/stand), so this client no longer listens for C.
_G.HG_openCards = togglePage

-- Pass 169: R rotates the party. Q belongs to the world TakePrompt alone.
UserInputService.InputBegan:Connect(function(input, processed)
	if processed or UserInputService:GetFocusedTextBox() ~= nil then
		return
	end
	if input.KeyCode == Enum.KeyCode.Escape then
		detailGirlId = nil
	end
	if input.KeyCode == Enum.KeyCode.Escape and detail and detail.Visible then
		detail.Visible = false
	elseif input.KeyCode == Enum.KeyCode.Escape and page.Visible then
		closePage()
		detailGirlId = nil
		if detail then
			detail.Visible = false
		end
	elseif input.KeyCode == Enum.KeyCode.R then
		if type(state.party) == "table" and #state.party > 1 then
			local list = table.clone(state.party)
			local first = table.remove(list, 1)
			table.insert(list, first)
			local previousState = state
			local partyOk = pcall(function()
				state = PartyFn:InvokeServer(list) or state
			end)
			if not partyOk then
				state = previousState
			end
			if type(state) ~= "table" then
				state = previousState
			end
			if type(state) == "table" and state.ok == false then
				state = previousState
			end
			refreshAllNow()
		end
	end
	if input.KeyCode == Enum.KeyCode.Escape then
		task.defer(function()
			drawPageNow()
		end)
	end
end)

ChangedEv.OnClientEvent:Connect(function(fresh)
	if type(fresh) == "table" then
		state = fresh
	end
	refreshAllNow()
end)

RevealEv.OnClientEvent:Connect(function(fresh, girlId)
	if type(fresh) == "table" then
		state = fresh
	end
	refreshAllNow()
	announceCard(girlId)
end)

player.CharacterAdded:Connect(function()
	task.wait(0.6)
	refreshAllNow()
end)

task.spawn(function()
	local ok, fresh = pcall(function()
		local fresh = StateFn:InvokeServer()
		if type(fresh) == "table" then
			state = fresh
		end
		return fresh
	end)
	if not ok or type(fresh) ~= "table" then
		fresh = state
	end
	if ok and type(fresh) == "table" then
		state = fresh
	end
	local edgeOk = pcall(drawEdge)
	local pageOk = pcall(drawPageNow)
	refreshFindPrompt()
	local girlCount = type(state.girls) == "table" and #state.girls or 0
	local partyParts = {}
	if type(state.party) == "table" then
		for _, id in ipairs(state.party) do
			if type(id) == "string" or type(id) == "number" then
				table.insert(partyParts, tostring(id))
			end
		end
	end
	print(string.format("[Cards] client ready: %d girls, party %s", girlCount, table.concat(partyParts, ",")))
end)
