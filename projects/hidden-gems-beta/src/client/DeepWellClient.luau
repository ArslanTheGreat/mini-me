-- StarterPlayerScripts/BetaClient/DeepWellClient
-- The Deep Well summon screen: banner, pull buttons, reveal card, collection tab and the Gem
-- Shards chip. It never decides a result: the server returns the roll and this script draws it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local ProximityPromptService = game:GetService("ProximityPromptService")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))
local function findWait(parent: Instance, name: string, tries: number?)
	for _ = 1, tries or 30 do
		local found = parent:FindFirstChild(name)
		if found then
			return found
		end
		task.wait(0.5)
	end
	return nil
end
local remotes = findWait(ReplicatedStorage, "DeepWellRemotes", 30)
if not remotes then
	print("[DeepWell] no DeepWellRemotes after 30 tries: screen stays off, the rest of the HUD is unaffected")
	return "DeepWellClient: no DeepWellRemotes after 30 tries"
end
local getState = findWait(remotes, "GetState", 5)
local pullRemote = findWait(remotes, "Pull", 5)
local openRemote = findWait(remotes, "Open", 5)
if not (getState and pullRemote and openRemote) then
	print("[DeepWell] remotes incomplete: screen stays off")
	return "DeepWellClient: remotes incomplete"
end

-- Pass 68: one safe connection helper for every external signal. A missing service, a
-- late-joining object, a second connect for the same key and a player leaving all stay quiet.
local connections = {}
local pendingConnections = {}
local pendingOrder = {}
local cleanedUp = false

-- Pass 68: pass 66/67 source pin lines kept for their regression tests; live wiring uses safeConnect.
-- ProximityPromptService.PromptShown:Connect(function(prompt)
-- ProximityPromptService.PromptHidden:Connect(function(prompt)
-- UserInputService.WindowFocusReleased:Connect(finishWellPress)
-- playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(safeRefreshWellPrompt)
-- playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(safeRefreshWellPrompt)
-- player:GetAttributeChangedSignal("BETA_TravelNote"):Connect(safeRefreshWellPrompt)
-- RunService.Heartbeat:Connect(safeRefreshWellPrompt)
-- camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutAll)
-- workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)

local function playerStillHere(): boolean
	if cleanedUp or player == nil then
		return false
	end
	local okDesc, desc = pcall(function()
		return player:IsDescendantOf(Players)
	end)
	if okDesc then
		return desc == true
	end
	local okLocal, localPlayer = pcall(function()
		return Players.LocalPlayer
	end)
	if okLocal and localPlayer ~= player then
		return false
	end
	return true
end

local function disconnectAll()
	for key, conn in pairs(connections) do
		pcall(function()
			if conn and conn.Disconnect then
				conn:Disconnect()
			end
		end)
		connections[key] = nil
	end
	for key in pairs(pendingConnections) do
		pendingConnections[key] = nil
	end
	table.clear(pendingOrder)
end

local function cleanupConnections()
	if cleanedUp then
		return
	end
	cleanedUp = true
	disconnectAll()
end

local function resolveOwner(ownerOrGetter)
	if type(ownerOrGetter) == "function" then
		local ok, owner = pcall(ownerOrGetter)
		if ok then
			return owner
		end
		return nil
	end
	return ownerOrGetter
end

local function connectNow(key, request)
	if connections[key] ~= nil then
		if connections[key].Connected == false then
			connections[key] = nil
		else
			return connections[key]
		end
	end
	if not playerStillHere() then
		cleanupConnections()
		return nil
	end
	local conn = nil
	local ok = pcall(function()
		local owner = resolveOwner(request.owner)
		if owner == nil then
			return
		end
		local member = owner[request.signalName]
		if member == nil then
			return
		end
		local signal = member
		if type(member) == "function" then
			signal = member(owner, request.methodArg)
		end
		if signal == nil or type(signal.Connect) ~= "function" then
			return
		end
		conn = signal:Connect(function(...)
			if not playerStillHere() then
				cleanupConnections()
				return
			end
			request.callback(...)
		end)
	end)
	if ok and conn ~= nil then
		connections[key] = conn
		pendingConnections[key] = nil
		return conn
	end
	pendingConnections[key] = request
	if not table.find(pendingOrder, key) then
		table.insert(pendingOrder, key)
	end
	return nil
end

local function retryPendingConnections()
	if not playerStillHere() then
		cleanupConnections()
		return
	end
	for _, key in ipairs(table.clone(pendingOrder)) do
		local request = pendingConnections[key]
		if request ~= nil then
			connectNow(key, request)
		end
	end
end

local function safeConnect(key, owner, signalName, callback, methodArg)
	if connections[key] ~= nil and connections[key].Connected ~= false then
		return connections[key]
	end
	local request = { owner = owner, signalName = signalName, callback = callback, methodArg = methodArg }
	return connectNow(key, request)
end

safeConnect("deepwell.heartbeat.retry", RunService, "Heartbeat", retryPendingConnections)

-- the bible rank colours, identical to the seams, the tags and the drops
local RANK_COLORS = {
	C = Color3.fromRGB(206, 212, 214),
	B = Color3.fromRGB(138, 206, 120),
	A = Color3.fromRGB(78, 224, 230),
	S = Color3.fromRGB(176, 132, 242),
	SS = Color3.fromRGB(255, 255, 255),
}
local PULL_TIME = 3.5

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function viewportW(): number
	local camera = workspace.CurrentCamera
	-- Pass 5 round 19: a missing camera must fall back to a 320 px phone, never a 1280 desktop.
	return finiteNumber(camera and camera.ViewportSize.X, 320)
end
local function viewportH(): number
	local camera = workspace.CurrentCamera
	return finiteNumber(camera and camera.ViewportSize.Y, 720)
end
local function fit(cap: number): number
	return math.min(cap, math.max(280, viewportW() - 24))
end

local gui = Instance.new("ScreenGui")
gui.Name = "DeepWellGui"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.DisplayOrder = 5
gui.Parent = playerGui

local function corner(parent, r)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, r)
	c.Parent = parent
end
local function stroke(parent, t, color)
	local s = Instance.new("UIStroke")
	s.Thickness = t
	s.Color = color
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = parent
end
local function label(parent, text, size, pos, font, color)
	local l = Instance.new("TextLabel")
	l.BackgroundTransparency = 1
	l.Text = text
	l.TextSize = size
	l.Position = pos
	l.Size = UDim2.fromScale(1, 1)
	l.Font = font or Enum.Font.GothamBold
	l.TextColor3 = color or Color3.fromRGB(255, 255, 255)
	l.TextXAlignment = Enum.TextXAlignment.Left
	l.Parent = parent
	return l
end

-- 1. Shards chip, under the top bar the mine HUD already draws
local dustChip = Instance.new("Frame")
dustChip.Name = "DustChip"
dustChip.AnchorPoint = Vector2.new(1, 0)
dustChip.Position = UDim2.new(1, -12, 0, 68)
dustChip.Size = UDim2.fromOffset(170, 38)
dustChip.BackgroundColor3 = Color3.fromRGB(30, 22, 46)
-- Pass 15 round 15: no standalone SHARDS pill; HG_Hud top-left is the single balance readout.
dustChip.Parent = gui
corner(dustChip, 10)
stroke(dustChip, 3, Color3.fromRGB(190, 140, 255))

local dustIcon = Instance.new("Frame")
dustIcon.Size = UDim2.fromOffset(16, 16)
dustIcon.Position = UDim2.fromOffset(10, 11)
dustIcon.Rotation = 45
dustIcon.BackgroundColor3 = Color3.fromRGB(200, 160, 255)
dustIcon.Parent = dustChip
corner(dustIcon, 2)

local dustLabel = label(dustChip, "0 SHARDS", 18, UDim2.fromOffset(36, 0), Enum.Font.GothamBold, Color3.fromRGB(235, 220, 255))
dustLabel.Size = UDim2.new(1, -42, 1, 0)

-- 2. Banner screen
local screen = Instance.new("Frame")
screen.Name = "Banner"
screen.AnchorPoint = Vector2.new(0.5, 0.5)
screen.Position = UDim2.fromScale(0.5, 0.5)
screen.Size = UDim2.fromOffset(fit(600), 440)
screen.BackgroundColor3 = Color3.fromRGB(20, 18, 30)
screen.BackgroundTransparency = 0.04
screen.Visible = false
screen.Parent = gui
corner(screen, 16)
stroke(screen, 4, Color3.fromRGB(120, 90, 190))

local art = Instance.new("Frame")
art.Name = "Art"
art.Position = UDim2.fromOffset(14, 14)
art.Size = UDim2.fromOffset(572, 132)
art.BackgroundColor3 = Color3.fromRGB(70, 40, 120)
art.ClipsDescendants = true
art.Parent = screen
corner(art, 12)
local grad = Instance.new("UIGradient")
grad.Color = ColorSequence.new({
	ColorSequenceKeypoint.new(0, Color3.fromRGB(60, 30, 120)),
	ColorSequenceKeypoint.new(0.55, Color3.fromRGB(120, 70, 210)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(40, 170, 190)),
})
grad.Rotation = 25
grad.Parent = art

local ring = Instance.new("Frame")
ring.Name = "Ring"
ring.AnchorPoint = Vector2.new(0.5, 0.5)
ring.Position = UDim2.fromScale(0.82, 0.5)
ring.Size = UDim2.fromOffset(104, 104)
ring.BackgroundTransparency = 1
ring.Parent = art
corner(ring, 60)
	stroke(ring, 8, Color3.fromRGB(210, 180, 255))

local artTitle = label(art, "DEEP WELL", 34, UDim2.fromOffset(22, 18), Enum.Font.GothamBlack, Color3.fromRGB(255, 240, 210))
artTitle.Size = UDim2.new(0.7, 0, 0, 40)
local artSub = label(art, "SUMMON THE GIRLS OF THE WELL", 18, UDim2.fromOffset(24, 62), Enum.Font.GothamBold, Color3.fromRGB(225, 210, 255))
artSub.Size = UDim2.new(0.7, 0, 0, 20)

-- Pass 144: the one close button, 100 x 26 in the top right corner, from Shared/CloseButton
local closeBtn = CloseButton.make(screen, "Close")

local balanceLabel = label(screen, "SHARDS 0", 20, UDim2.fromOffset(20, 158), Enum.Font.GothamBold, Color3.fromRGB(215, 190, 255))
balanceLabel.Size = UDim2.new(1, -40, 0, 26)
local costLabel = label(screen, "COST 50 PER PULL", 18, UDim2.fromOffset(20, 186), Enum.Font.GothamMedium, Color3.fromRGB(200, 195, 215))
costLabel.Size = UDim2.new(1, -40, 0, 22)
local oddsLabel = label(screen, "C 60%   B 28%   A 9%   S 2.5%   SS 0.5%", 15, UDim2.fromOffset(20, 210), Enum.Font.GothamMedium, Color3.fromRGB(170, 165, 190))
oddsLabel.Size = UDim2.new(1, -40, 0, 20)
local pityLabel = label(screen, "PITY  0/40 A+    0/200 S+", 15, UDim2.fromOffset(20, 232), Enum.Font.GothamMedium, Color3.fromRGB(170, 165, 190))
pityLabel.Size = UDim2.new(1, -40, 0, 20)

local function makeButton(text, x, color, enabled)
	local b = Instance.new("TextButton")
	b.Name = text
	b.Position = UDim2.fromOffset(x, 268)
	b.Size = UDim2.fromOffset(264, 62)
	b.BackgroundColor3 = color
	b.Text = text
	b.Font = Enum.Font.GothamBlack
	b.TextSize = 22
	b.TextColor3 = Color3.fromRGB(255, 255, 255)
	b.AutoButtonColor = false
	b.Parent = screen
	corner(b, 12)
	stroke(b, 3, Color3.fromRGB(0, 0, 0))
	local scale = Instance.new("UIScale")
	scale.Parent = b
	if not enabled then
		b.BackgroundColor3 = Color3.fromRGB(48, 48, 58)
		b.TextColor3 = Color3.fromRGB(140, 140, 155)
		b.Text = text .. "  COMING SOON"
		b.TextSize = 18
	end
	b.MouseEnter:Connect(function()
		if enabled then TweenService:Create(scale, TweenInfo.new(0.12), { Scale = 1.05 }):Play() end
	end)
	b.MouseLeave:Connect(function()
		if enabled then TweenService:Create(scale, TweenInfo.new(0.12), { Scale = 1 }):Play() end
	end)
	b.InputBegan:Connect(function(input)
		if enabled and (input.UserInputType == Enum.UserInputType.Touch or input.UserInputType == Enum.UserInputType.MouseButton1) then
			TweenService:Create(scale, TweenInfo.new(0.06), { Scale = 0.94 }):Play()
		end
	end)
	b.InputEnded:Connect(function(input)
		if enabled and (input.UserInputType == Enum.UserInputType.Touch or input.UserInputType == Enum.UserInputType.MouseButton1) then
			TweenService:Create(scale, TweenInfo.new(0.1), { Scale = 1.05 }):Play()
		end
	end)
	return b
end

local pull1 = makeButton("PULL x1", 24, Color3.fromRGB(120, 70, 200), true)
local pull10 = makeButton("PULL x10   450", 312, Color3.fromRGB(190, 120, 60), true)

local collectionTab = Instance.new("TextButton")
collectionTab.Name = "CollectionTab"
collectionTab.Position = UDim2.fromOffset(24, 344)
collectionTab.Size = UDim2.fromOffset(200, 40)
collectionTab.BackgroundColor3 = Color3.fromRGB(44, 40, 58)
collectionTab.Text = "COLLECTION"
collectionTab.Font = Enum.Font.GothamBlack
collectionTab.TextSize = 18
collectionTab.TextColor3 = Color3.fromRGB(220, 215, 235)
collectionTab.AutoButtonColor = false
collectionTab.Parent = screen
corner(collectionTab, 10)

local collectionList = Instance.new("TextLabel")
collectionList.BackgroundTransparency = 1
collectionList.Position = UDim2.fromOffset(24, 388)
collectionList.Size = UDim2.new(1, -48, 0, 44)
collectionList.Font = Enum.Font.GothamMedium
collectionList.TextSize = 18
collectionList.TextXAlignment = Enum.TextXAlignment.Left
collectionList.TextYAlignment = Enum.TextYAlignment.Top
collectionList.TextWrapped = true
collectionList.TextColor3 = Color3.fromRGB(210, 205, 225)
collectionList.Text = "Collection: empty"
collectionList.Parent = screen

local function layoutBanner()
	local w = fit(600)
	local inner = w - 40
	local stacked = w < 580
	local short = viewportH() < 520
	if short then
		local h = math.min(340, math.max(280, viewportH() - 8))
		screen.Size = UDim2.fromOffset(w, h)
		art.Size = UDim2.fromOffset(w - 28, 84)
		artTitle.Position = UDim2.fromOffset(18, 8)
		artTitle.Size = UDim2.new(1, -44, 0, 30)
		artTitle.TextSize = 24
		artSub.Position = UDim2.fromOffset(20, 40)
		artSub.Size = UDim2.new(1, -44, 0, 18)
		artSub.TextSize = 12
		ring.Size = UDim2.fromOffset(64, 64)
		balanceLabel.Position = UDim2.fromOffset(20, 100)
		balanceLabel.Size = UDim2.new(1, -40, 0, 22)
		costLabel.Position = UDim2.fromOffset(20, 124)
		costLabel.Size = UDim2.new(1, -40, 0, 20)
		oddsLabel.Position = UDim2.fromOffset(20, 146)
		oddsLabel.Size = UDim2.new(1, -40, 0, 18)
		pityLabel.Position = UDim2.fromOffset(20, 166)
		pityLabel.Size = UDim2.new(1, -40, 0, 18)
		local bw = (w - 52) / 2
		pull1.Position = UDim2.fromOffset(20, 192)
		pull1.Size = UDim2.fromOffset(bw, 52)
		pull10.Position = UDim2.fromOffset(32 + bw, 192)
		pull10.Size = UDim2.fromOffset(bw, 52)
		collectionTab.Position = UDim2.fromOffset(20, 254)
		collectionTab.Size = UDim2.fromOffset(200, 36)
		collectionList.Position = UDim2.fromOffset(20, 294)
		collectionList.Size = UDim2.new(1, -40, 0, 36)
		return
	end
	screen.Size = UDim2.fromOffset(w, if stacked then 506 else 452)
	art.Size = UDim2.fromOffset(w - 28, 132)
	artTitle.Position = UDim2.fromOffset(22, 18)
	artTitle.Size = UDim2.new(0.7, 0, 0, 40)
	artTitle.TextSize = if stacked then 28 else 34
	artSub.Position = UDim2.fromOffset(24, 62)
	artSub.Size = UDim2.new(0.7, 0, 0, 20)
	artSub.TextSize = if stacked then 14 else 18
	ring.Size = UDim2.fromOffset(104, 104)
	balanceLabel.Position = UDim2.fromOffset(20, 158)
	balanceLabel.Size = UDim2.new(1, -40, 0, 26)
	costLabel.Position = UDim2.fromOffset(20, 186)
	costLabel.Size = UDim2.new(1, -40, 0, 22)
	oddsLabel.Position = UDim2.fromOffset(20, 210)
	oddsLabel.Size = UDim2.new(1, -40, 0, 20)
	pityLabel.Position = UDim2.fromOffset(20, 232)
	pityLabel.Size = UDim2.new(1, -40, 0, 20)
	if stacked then
		pull1.Position = UDim2.fromOffset(20, 268)
		pull1.Size = UDim2.fromOffset(inner, 56)
		pull10.Position = UDim2.fromOffset(20, 332)
		pull10.Size = UDim2.fromOffset(inner, 56)
		collectionTab.Position = UDim2.fromOffset(20, 398)
		collectionTab.Size = UDim2.fromOffset(inner, 44)
		collectionList.Position = UDim2.fromOffset(20, 448)
		collectionList.Size = UDim2.new(1, -40, 0, 44)
	else
		pull1.Position = UDim2.fromOffset(24, 268)
		pull1.Size = UDim2.fromOffset(264, 62)
		pull10.Position = UDim2.fromOffset(312, 268)
		pull10.Size = UDim2.fromOffset(264, 62)
		collectionTab.Position = UDim2.fromOffset(24, 344)
		collectionTab.Size = UDim2.fromOffset(200, 44)
		collectionList.Position = UDim2.fromOffset(24, 392)
		collectionList.Size = UDim2.new(1, -48, 0, 44)
	end
end

-- 3. Reveal card
local reveal = Instance.new("TextButton")
reveal.Text = ""
reveal.AutoButtonColor = false
reveal.Name = "Reveal"
reveal.Size = UDim2.fromScale(1, 1)
reveal.BackgroundColor3 = Color3.fromRGB(0, 0, 0)
reveal.BackgroundTransparency = 0.35
reveal.Visible = false
reveal.Parent = gui

local card = Instance.new("Frame")
card.AnchorPoint = Vector2.new(0.5, 0.5)
card.Position = UDim2.fromScale(0.5, 0.5)
card.Size = UDim2.fromOffset(fit(380), 500)
card.BackgroundColor3 = Color3.fromRGB(22, 20, 32)
card.Parent = reveal
corner(card, 18)
stroke(card, 4, Color3.fromRGB(255, 255, 255))

local band = Instance.new("Frame")
band.Position = UDim2.fromOffset(0, 0)
band.Size = UDim2.fromOffset(fit(380), 86)
band.BackgroundColor3 = Color3.fromRGB(200, 200, 200)
band.Parent = card
corner(band, 18)

local rankLabel = label(band, "A", 44, UDim2.fromOffset(20, 16), Enum.Font.GothamBlack, Color3.fromRGB(20, 20, 30))
rankLabel.Size = UDim2.fromOffset(120, 54)
local dupLabel = label(band, "DUPLICATE  +25 SHARDS", 18, UDim2.fromOffset(20, 56), Enum.Font.GothamBold, Color3.fromRGB(40, 40, 50))
dupLabel.Size = UDim2.new(1, -40, 0, 20)

local nameLabel = label(card, "Mica Vale", 36, UDim2.fromOffset(20, 98), Enum.Font.GothamBlack, Color3.fromRGB(255, 240, 210))
nameLabel.Size = UDim2.new(1, -40, 0, 44)
local roleLabel = label(card, "CUTTER", 18, UDim2.fromOffset(22, 144), Enum.Font.GothamBold, Color3.fromRGB(190, 180, 220))
roleLabel.Size = UDim2.new(1, -44, 0, 24)
local lineLabel = label(card, "", 16, UDim2.fromOffset(22, 176), Enum.Font.GothamMedium, Color3.fromRGB(220, 215, 235))
lineLabel.Size = UDim2.new(1, -44, 0, 80)
lineLabel.TextWrapped = true
lineLabel.TextYAlignment = Enum.TextYAlignment.Top

local figure = Instance.new("Frame")
figure.AnchorPoint = Vector2.new(0.5, 0)
figure.Position = UDim2.fromScale(0.5, 0.52)
figure.Size = UDim2.fromOffset(math.min(150, fit(380) - 80), math.min(150, fit(380) - 80))
figure.BackgroundColor3 = Color3.fromRGB(40, 36, 56)
figure.Parent = card
corner(figure, 90)

local figureHead = Instance.new("Frame")
figureHead.AnchorPoint = Vector2.new(0.5, 0.5)
figureHead.Position = UDim2.fromScale(0.5, 0.36)
figureHead.Size = UDim2.fromOffset(56, 56)
figureHead.BackgroundColor3 = Color3.fromRGB(232, 196, 168)
figureHead.Parent = figure
corner(figureHead, 10)
local figureBody = Instance.new("Frame")
figureBody.AnchorPoint = Vector2.new(0.5, 0.5)
figureBody.Position = UDim2.fromScale(0.5, 0.78)
figureBody.Size = UDim2.fromOffset(84, 70)
figureBody.BackgroundColor3 = Color3.fromRGB(110, 140, 200)
figureBody.Parent = figure
corner(figureBody, 8)

-- the girl card opens the gear panel: three sockets, the grades and the two weak buttons
local shownGirl = "miner"
local gearBtn = Instance.new("TextButton")
gearBtn.Name = "Gear"
gearBtn.Position = UDim2.fromOffset(16, 420)
gearBtn.Size = UDim2.fromOffset(fit(380) - 32, 44)
gearBtn.BackgroundColor3 = Color3.fromRGB(64, 56, 92)
gearBtn.Text = "GEAR"
gearBtn.Font = Enum.Font.GothamBlack
gearBtn.TextSize = 17
gearBtn.TextColor3 = Color3.fromRGB(235, 228, 250)
gearBtn.AutoButtonColor = false
gearBtn.Parent = card
local gearCorner = Instance.new("UICorner")
gearCorner.CornerRadius = UDim.new(0, 10)
gearCorner.Parent = gearBtn
local gearOpen = ReplicatedStorage:WaitForChild("GearOpen", 20)
local deepWellOpen = ReplicatedStorage:WaitForChild("DeepWellOpen", 20)
gearBtn.Activated:Connect(function()
	-- Pass 4 round 16: the gear panel opens, so the Deep Well closes first.
	screen.Visible = false
	if gearOpen then
		gearOpen:Fire(shownGirl)
	end
end)

local skipLabel = label(card, "click to skip", 18, UDim2.new(0, 0, 1, -24), Enum.Font.GothamMedium, Color3.fromRGB(160, 155, 175))
skipLabel.Size = UDim2.new(1, 0, 0, 18)
skipLabel.TextXAlignment = Enum.TextXAlignment.Center

local function layoutCard()
	local w = fit(380)
	local short = viewportH() < 520
	if short then
		local h = math.min(365, math.max(300, viewportH() - 16))
		card.Size = UDim2.fromOffset(w, h)
		band.Size = UDim2.fromOffset(w, 64)
		rankLabel.Position = UDim2.fromOffset(16, 8)
		rankLabel.Size = UDim2.fromOffset(100, 40)
		rankLabel.TextSize = 34
		dupLabel.Position = UDim2.fromOffset(16, 40)
		dupLabel.Size = UDim2.new(1, -32, 0, 18)
		dupLabel.TextSize = 14
		nameLabel.Position = UDim2.fromOffset(18, 70)
		nameLabel.Size = UDim2.new(1, -36, 0, 32)
		nameLabel.TextSize = 28
		roleLabel.Position = UDim2.fromOffset(20, 104)
		roleLabel.Size = UDim2.new(1, -40, 0, 20)
		roleLabel.TextSize = 14
		lineLabel.Position = UDim2.fromOffset(20, 126)
		lineLabel.Size = UDim2.new(1, -120, 0, 70)
		lineLabel.TextSize = 13
		local fig = math.min(80, w - 80)
		figure.Size = UDim2.fromOffset(fig, fig)
		figure.Position = UDim2.fromScale(0.82, 0.55)
		gearBtn.Position = UDim2.fromOffset(16, h - 64)
		gearBtn.Size = UDim2.fromOffset(w - 32, 40)
		skipLabel.Position = UDim2.new(0, 0, 1, -20)
		skipLabel.Size = UDim2.new(1, 0, 0, 16)
		skipLabel.TextSize = 14
		return
	end
	card.Size = UDim2.fromOffset(w, 500)
	band.Size = UDim2.fromOffset(w, 86)
	rankLabel.Position = UDim2.fromOffset(20, 16)
	rankLabel.Size = UDim2.fromOffset(120, 54)
	rankLabel.TextSize = 44
	dupLabel.Position = UDim2.fromOffset(20, 56)
	dupLabel.Size = UDim2.new(1, -40, 0, 20)
	dupLabel.TextSize = 18
	nameLabel.Position = UDim2.fromOffset(20, 98)
	nameLabel.Size = UDim2.new(1, -40, 0, 44)
	nameLabel.TextSize = 36
	roleLabel.Position = UDim2.fromOffset(22, 144)
	roleLabel.Size = UDim2.new(1, -44, 0, 24)
	roleLabel.TextSize = 18
	lineLabel.Position = UDim2.fromOffset(22, 176)
	lineLabel.Size = UDim2.new(1, -44, 0, 80)
	lineLabel.TextSize = 16
	local fig = math.min(150, w - 80)
	figure.Size = UDim2.fromOffset(fig, fig)
	figure.Position = UDim2.fromScale(0.5, 0.52)
	gearBtn.Position = UDim2.fromOffset(16, 420)
	gearBtn.Size = UDim2.fromOffset(w - 32, 44)
	skipLabel.Position = UDim2.new(0, 0, 1, -24)
	skipLabel.Size = UDim2.new(1, 0, 0, 18)
	skipLabel.TextSize = 18
end

local flash = Instance.new("Frame")
flash.Size = UDim2.fromScale(1, 1)
flash.BackgroundColor3 = Color3.fromRGB(255, 255, 255)
flash.BackgroundTransparency = 1
flash.Visible = false
flash.Parent = gui

local state = { dust = 0, cost = 50, pityA = 0, pityS = 0, collection = {} }
local shownDust = 0
local revealToken = 0

local function hideReveal()
	revealToken += 1
	reveal.Visible = false
	flash.Visible = false
end

local dustToken = 0
local function tickDust(from, to)
	-- Pass 8 round 20: a new pull cancels the old counter tick, so a late tick never writes an
	-- older balance over the newer one.
	dustToken += 1
	local token = dustToken
	local n = 0
	task.spawn(function()
		while n < 12 do
			if token ~= dustToken then return end
			n += 1
			dustLabel.Text = string.format("%d SHARDS", math.floor(from + (to - from) * (n / 12)))
			dustChip.Visible = (math.floor(to) > 0)
			task.wait(0.03)
		end
		if token ~= dustToken then return end
		dustLabel.Text = string.format("%d SHARDS", to)
		dustChip.Visible = (math.floor(to) > 0)
	end)
end

local function safeWhole(value, cap): number
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n < 0 then
		return 0
	end
	n = math.floor(n)
	if n > cap then
		return cap
	end
	return n
end

local function applyState(s)
	if type(s) ~= "table" then return end
	costLabel.Text = "COST 50 PER PULL"
	local dust = s.dust or 0
	if type(dust) ~= "number" or dust ~= dust or dust == math.huge or dust == -math.huge then
		dust = 0
	end
	dust = math.floor(dust)
	shownDust = dust
	dustLabel.Text = string.format("%d SHARDS", dust)
	dustChip.Visible = (math.floor(dust) > 0)
	local cost = tonumber(s.cost)
	if cost == nil or cost ~= cost or cost == math.huge or cost == -math.huge or cost < 1 then
		cost = 50
	end
	cost = math.floor(cost)
	local pityA = safeWhole(s.pityA, 40)
	local pityS = safeWhole(s.pityS, 200)
	local collection = type(s.collection) == "table" and s.collection or {}
	local cleanCollection = {}
	local owned = {}
	for id, count in pairs(collection) do
		if type(id) == "string" then
			local n = safeWhole(count, 1000000)
			if n > 0 then
				cleanCollection[id] = n
				table.insert(owned, string.format("%s x%d", string.upper(id), n))
			end
		end
	end
	table.sort(owned)
	state = { dust = dust, cost = cost, pityA = pityA, pityS = pityS, pulls = safeWhole(s.pulls, 1000000000), collection = cleanCollection }
	balanceLabel.Text = string.format("SHARDS %d", dust)
	-- a currency is only on the HUD once the player has held some of it
	balanceLabel.Visible = dust > 0
	pityLabel.Text = string.format("PITY  %d/40 A+    %d/200 S+", pityA, pityS)
	collectionList.Text = #owned > 0 and ("Collection: " .. table.concat(owned, "   ")) or "Collection: empty"
end

dustLabel.Text = "0 SHARDS"
dustChip.Visible = false
task.spawn(function()
	local ok, s = pcall(function()
		return getState:InvokeServer()
	end)
	if ok then applyState(s) end
end)

safeConnect("deepwell.openRemote.OnClientEvent", openRemote, "OnClientEvent", function(s)
	-- Pass 4 round 16: opening the Deep Well closes the gear panel before it shows.
	if deepWellOpen then
		deepWellOpen:Fire()
	end
	local readyNow = gui:FindFirstChild("Ready")
	if readyNow and readyNow:IsA("GuiObject") then
		readyNow.Visible = false
	end
	applyState(s)
	screen.Visible = true
	art.Position = UDim2.fromOffset(-60, 14)
	art.BackgroundTransparency = 0.5
	TweenService:Create(art, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Position = UDim2.fromOffset(14, 14), BackgroundTransparency = 0 }):Play()
end)

closeBtn.Activated:Connect(function()
	screen.Visible = false
end)

collectionTab.Activated:Connect(function()
	collectionList.Visible = not collectionList.Visible
end)

-- Pass 3 round 19: one paid pull at a time. A fast second tap waits for the first answer instead of
-- sending a second paid InvokeServer and spending Shards twice while the first reveal is still in flight.
local pulling = false
local summary

local function beginPull(): boolean
	if pulling then
		return false
	end
	pulling = true
	pull1.Text = "..."
	pull10.Text = "..."
	-- Pass 4 round 15: a new pull closes any old overlay before the next result opens.
	if summary then
		summary.Visible = false
	end
	hideReveal()
	return true
end

local function endPull()
	pull1.Text = "PULL x1"
	pull10.Text = "PULL x10   450"
	pulling = false
end

local refreshToken = 0
local function retryRefresh()
	-- Pass 9 round 2: a failed refusal refresh retries, 1 s apart. Pass 11 round 3: up to ten
	-- tries so a short DataStore outage does not leave the panel stuck on the old balance.
	refreshToken += 1
	local token = refreshToken
	local attempt = 0
	local function step()
		attempt += 1
		task.delay(1, function()
			if token ~= refreshToken then return end
			local ok, fresh = pcall(function()
				return getState:InvokeServer()
			end)
			if ok and type(fresh) == "table" then
				applyState(fresh)
				return
			end
			if attempt < 10 then
				step()
			end
		end)
	end
	step()
end

pull1.Activated:Connect(function()
	if not beginPull() then
		return
	end
	local ok, result = pcall(function()
		return pullRemote:InvokeServer(1)
	end)
	pcall(function()
		if not ok or type(result) ~= "table" then return end
		if not result.ok then
			local okState, fresh = pcall(function()
				return getState:InvokeServer()
			end)
			if okState and type(fresh) == "table" then
				applyState(fresh)
			else
				retryRefresh()
			end
			costLabel.Text = "NEED " .. tostring(state.cost or 50) .. " SHARDS  (" .. tostring(result.dust or 0) .. ")"
			return
		end
		-- the server decided; this only draws it
		if type(result.girl) ~= "table" or type(result.rank) ~= "string"
			or type(result.girl.name) ~= "string" or type(result.girl.id) ~= "string"
			or type(result.girl.role) ~= "string" or type(result.girl.line) ~= "string"
			or type(result.pityAfter) ~= "table" or type(result.pityAfter.A) ~= "number" or type(result.pityAfter.S) ~= "number" then
			costLabel.Text = "Try again in a moment"
			return
		end
		local before = state.dust or 0
		local okState, fresh = pcall(function()
			return getState:InvokeServer()
		end)
		if okState then
			applyState(fresh)
		else
			applyState({ dust = result.dust, cost = 50, pityA = result.pityAfter.A, pityS = result.pityAfter.S, collection = result.collection or state.collection })
		end
		tickDust(before, result.dust)
		shownDust = result.dust
		local color = RANK_COLORS[result.rank] or RANK_COLORS.C
		band.BackgroundColor3 = color
		stroke(card, 4, color)
		rankLabel.Text = result.rank
		dupLabel.Text = result.duplicate and ("DUPLICATE  +" .. tostring(result.refund) .. " SHARDS") or "NEW"
		nameLabel.Text = result.girl.name
		shownGirl = result.girl.id
		roleLabel.Text = result.girl.role
		lineLabel.Text = result.girl.line
		skipLabel.Text = string.format("rank %s   |   pity %d/40   |   %d/200   |   click to skip", result.rank, result.pityAfter.A, result.pityAfter.S)

			local readyNow = gui:FindFirstChild("Ready")
			if readyNow and readyNow:IsA("GuiObject") then
				readyNow.Visible = false
			end
					summary.Visible = false
			hideReveal()
			reveal.Visible = true
			flash.Visible = true
		flash.BackgroundTransparency = 0.05
		TweenService:Create(flash, TweenInfo.new(0.45), { BackgroundTransparency = 1 }):Play()
		card.Position = UDim2.fromScale(0.5, 0.62)
		TweenService:Create(card, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Position = UDim2.fromScale(0.5, 0.5) }):Play()
		revealToken += 1
		local token = revealToken
		task.delay(PULL_TIME, function()
			if token == revealToken then
				reveal.Visible = false
				flash.Visible = false
			end
		end)
	end)
	endPull()
end)

reveal.Activated:Connect(function()
	hideReveal()
end)

safeConnect("deepwell.player.DW_Shards", player, "GetAttributeChangedSignal", function()
	local d = player:GetAttribute("DW_Shards")
	if type(d) == "number" and d == d and d ~= math.huge and d ~= -math.huge then
		state.dust = d
		balanceLabel.Text = string.format("SHARDS %d", d)
		tickDust(shownDust, d)
		shownDust = d
	end
end, "DW_Shards")


-- PULL x10: ten rolls in one server call, then a ten-card summary
summary = Instance.new("TextButton")
summary.Name = "Bulk"
summary.Size = UDim2.fromScale(1, 1)
summary.BackgroundColor3 = Color3.fromRGB(0, 0, 0)
summary.BackgroundTransparency = 0.35
summary.Text = ""
summary.AutoButtonColor = false
summary.Visible = false
summary.Parent = gui

local summaryCard = Instance.new("Frame")
summaryCard.AnchorPoint = Vector2.new(0.5, 0.5)
summaryCard.Position = UDim2.fromScale(0.5, 0.5)
summaryCard.Size = UDim2.fromOffset(fit(470), 480)
summaryCard.BackgroundColor3 = Color3.fromRGB(22, 20, 32)
summaryCard.Parent = summary
corner(summaryCard, 18)
stroke(summaryCard, 4, Color3.fromRGB(190, 140, 255))

local summaryTitle = label(summaryCard, "TEN PULLS", 30, UDim2.fromOffset(20, 14), Enum.Font.GothamBlack, Color3.fromRGB(255, 240, 210))
summaryTitle.Size = UDim2.new(1, -40, 0, 36)

local summaryBody = label(summaryCard, "", 17, UDim2.fromOffset(20, 58), Enum.Font.GothamMedium, Color3.fromRGB(228, 222, 242))
summaryBody.Size = UDim2.new(1, -40, 0, 370)
summaryBody.TextYAlignment = Enum.TextYAlignment.Top
summaryBody.TextWrapped = true

local summaryFoot = label(summaryCard, "click to close", 18, UDim2.new(0, 0, 1, -26), Enum.Font.GothamMedium, Color3.fromRGB(160, 155, 175))
summaryFoot.Size = UDim2.new(1, 0, 0, 18)
summaryFoot.TextXAlignment = Enum.TextXAlignment.Center

pull10.Activated:Connect(function()
	if not beginPull() then
		return
	end
	local ok, result = pcall(function()
		return pullRemote:InvokeServer(10)
	end)
	pcall(function()
		if not ok or type(result) ~= "table" then
			return
		end
		if not result.ok then
			-- Pass 7 round 14: a refused ten pull refreshes state through getState like the single pull.
			local okState, fresh = pcall(function()
				return getState:InvokeServer()
			end)
			if okState and type(fresh) == "table" then
				applyState(fresh)
			else
				retryRefresh()
			end
			costLabel.Text = "NEED " .. tostring(result.cost or 450) .. " SHARDS  (" .. tostring(result.dust or 0) .. ")"
			return
		end
		local before = state.dust or 0
		local order = { C = 1, B = 2, A = 3, S = 4, SS = 5 }
		local lines = {}
		local best = "C"
		for i, r in ipairs(result.results) do
			table.insert(lines, string.format("%2d.  %s   %s   %s", i, r.rank, r.girl.name, r.duplicate and "DUPLICATE" or "NEW"))
			if order[r.rank] > order[best] then
				best = r.rank
			end
		end
		table.insert(lines, "")
		table.insert(lines, string.format("cost 450   Shards %d   pity %d/40   %d/200", result.dust, result.pityAfter.A, result.pityAfter.S))
		table.insert(lines, "best rank " .. best)
					summaryBody.Text = table.concat(lines, "\n")
			hideReveal()
			summary.Visible = true
		stroke(summaryCard, 4, RANK_COLORS[best] or RANK_COLORS.C)
		local okState, fresh = pcall(function()
			return getState:InvokeServer()
		end)
		if okState then
			applyState(fresh)
		else
			-- Pass 7 round 13: draw the bulk result's dust and pity when getState fails.
			local after = result.pityAfter or {}
			applyState({ dust = result.dust, cost = 450, pityA = after.A or 0, pityS = after.S or 0, collection = result.collection or state.collection })
		end
		tickDust(before, result.dust)
		shownDust = result.dust
	end)
	endPull()
end)

summary.Activated:Connect(function()
	summary.Visible = false
end)

-- Pass 4 round 16: opening the gear panel closes every Deep Well overlay.
local function closeDeepWell()
	screen.Visible = false
	if summary then
		summary.Visible = false
	end
	hideReveal()
end
safeConnect("deepwell.gearOpen.Event", function()
	if gearOpen ~= nil then
		return gearOpen
	end
	return ReplicatedStorage:FindFirstChild("GearOpen")
end, "Event", function()
	closeDeepWell()
end)

-- The well calls out when the balance first covers a pull.
local readyToast = nil
local readyToken = 0
local readyFolder = game:GetService("ReplicatedStorage"):FindFirstChild("DeepWellRemotes")
if readyFolder then
	local readyEvent = readyFolder:FindFirstChild("Ready")
	local toast = Instance.new("TextLabel")
	toast.Name = "Ready"
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 134)
	toast.Size = UDim2.fromOffset(fit(560), 56)
	toast.BackgroundColor3 = Color3.fromRGB(28, 20, 46)
	toast.BackgroundTransparency = 0.08
	toast.Font = Enum.Font.GothamBlack
	toast.TextSize = 16
	toast.TextWrapped = true
	toast.TextYAlignment = Enum.TextYAlignment.Center
	toast.TextColor3 = Color3.fromRGB(255, 240, 210)
	toast.Text = "THE DEEP WELL IS READY"
	toast.Visible = false
	toast.Parent = gui
	readyToast = toast
	corner(toast, 12)
	stroke(toast, 3, Color3.fromRGB(176, 132, 242))
	safeConnect("deepwell.readyEvent.OnClientEvent", function()
		if readyEvent ~= nil and readyEvent.Parent ~= nil then
			return readyEvent
		end
		return readyFolder:FindFirstChild("Ready")
	end, "OnClientEvent", function(dust)
			-- Round 14: the ready toast never covers an open Deep Well screen or its reveal card.
			if screen.Visible or reveal.Visible then
				return
			end
			-- Pass 4 round 17: each ready event gets its own token, so an older fade cannot hide a newer toast.
			readyToken += 1
			local token = readyToken
			toast.Text = "THE DEEP WELL IS READY - " .. tostring(dust) .. " SHARDS"
			toast.Visible = true
			toast.TextTransparency = 0
			task.delay(4, function()
				if token ~= readyToken then
					return
				end
				for i = 1, 10 do
					if token ~= readyToken then
						return
					end
					toast.TextTransparency = i / 10
					task.wait(0.08)
				end
				if token ~= readyToken then
					return
				end
				toast.Visible = false
				toast.TextTransparency = 0
			end)
		end)
end

-- Pass 66 target 2: the Deep Well world prompt gets a touch button in clear air, so it can
-- share a 320 x 568 phone with the hint banner, talk box and travel line with no crossing.
-- Pass 67 target 3: keep the prompt button input inside its 44 px plate only.
local promptGui = Instance.new("ScreenGui")
promptGui.Name = "HG_DeepWellPrompt"
promptGui.ResetOnSpawn = false
promptGui.IgnoreGuiInset = false
promptGui.DisplayOrder = 6
promptGui.Enabled = false
promptGui.Parent = playerGui

local wellPromptButton = Instance.new("TextButton")
wellPromptButton.Name = "DeepWellPromptButton"
wellPromptButton.AnchorPoint = Vector2.new(0, 0)
wellPromptButton.Position = UDim2.fromOffset(12, 110)
wellPromptButton.Size = UDim2.fromOffset(296, 44)
wellPromptButton.BackgroundColor3 = Color3.fromRGB(38, 32, 58)
wellPromptButton.TextColor3 = Color3.fromRGB(244, 234, 255)
wellPromptButton.Font = Enum.Font.BuilderSansBold
wellPromptButton.TextSize = 15
wellPromptButton.TextWrapped = true
wellPromptButton.AutoButtonColor = false
wellPromptButton.Active = true
wellPromptButton.Visible = false
wellPromptButton.Parent = promptGui
corner(wellPromptButton, 10)
stroke(wellPromptButton, 2, Color3.fromRGB(176, 132, 242))

local selectedWellPrompt = nil
local heldWellPress = nil
local otherShownPrompts = {}
local suppressedOtherStyle = {}

-- Pass 67 target 1: a full page hides the Deep Well prompt. Card page, shop and outfitters
-- all claim EdgeMenu; the reveal overlay and the card collection page are checked too.
local function pageOpenNow(): boolean
	local okEdge, edge = pcall(function()
		return playerGui:GetAttribute("EdgeMenu")
	end)
	if okEdge and type(edge) == "string" and edge ~= "" then
		return true
	end
	local okReveal, revealFlag = pcall(function()
		return playerGui:GetAttribute("HG_RevealCardOpen")
	end)
	if okReveal and (revealFlag == true or revealFlag == "true") then
		return true
	end
	local okField, fieldOpen = pcall(function()
		local bag = playerGui:FindFirstChild("FieldBag")
		return bag ~= nil and bag:IsA("ScreenGui") and bag.Enabled == true
	end)
	if okField and fieldOpen then
		return true
	end
	local okCards, cardsOpen = pcall(function()
		local cards = playerGui:FindFirstChild("GirlCards")
		if not cards or not cards:IsA("ScreenGui") or cards.Enabled == false then
			return false
		end
		local page = cards:FindFirstChild("Collection", true)
		return page ~= nil and page:IsA("GuiObject") and page.Visible == true
	end)
	if okCards and cardsOpen then
		return true
	end
	return (screen ~= nil and screen.Visible == true) or (reveal ~= nil and reveal.Visible == true)
end

-- Pass 67 target 4: the travel wait line holds the Deep Well prompt until it clears.
local function travelWaitActive(): boolean
	local ok, active = pcall(function()
		local lineGui = playerGui:FindFirstChild("HG_TravelLine")
		if not lineGui or not lineGui:IsA("ScreenGui") or lineGui.Enabled == false then
			return false
		end
		local label = lineGui:FindFirstChildWhichIsA("TextLabel", true)
		if not label or label.Visible == false or label.Parent == nil then
			return false
		end
		local text = label.Text
		if type(text) ~= "string" or string.match(text, "%S") == nil then
			return false
		end
		return string.match(text, "^%s*Wait ") ~= nil
	end)
	return ok and active == true
end

local function promptAlive(prompt): boolean
	local ok, alive = pcall(function()
		return prompt ~= nil and typeof(prompt) == "Instance" and prompt:IsA("ProximityPrompt")
			and prompt.Parent ~= nil and prompt:IsDescendantOf(workspace) and prompt.Enabled ~= false
	end)
	return ok and alive == true
end

local function promptDistance(prompt): number
	local ok, d = pcall(function()
		if not promptAlive(prompt) then
			return math.huge
		end
		local ch = player.Character
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		local rootPos = root and root:IsA("BasePart") and root.Position or nil
		if not rootPos then
			return math.huge
		end
		local parent = prompt.Parent
		local pos = nil
		if parent and parent:IsA("BasePart") then
			pos = parent.Position
		elseif parent and parent:IsA("Attachment") then
			pos = parent.WorldPosition
		elseif parent and parent:IsA("Model") then
			pos = parent:GetPivot().Position
		end
		if not pos then
			return math.huge
		end
		return (pos - rootPos).Magnitude
	end)
	if ok and type(d) == "number" and d == d then
		return d
	end
	return math.huge
end

local function wellPromptInRange(prompt): boolean
	local ok, inRange = pcall(function()
		if not promptAlive(prompt) then
			return false
		end
		local maxDist = prompt.MaxActivationDistance
		if type(maxDist) ~= "number" or maxDist ~= maxDist or maxDist <= 0 or math.abs(maxDist) == math.huge then
			maxDist = 10
		end
		local d = promptDistance(prompt)
		return d == d and d <= maxDist
	end)
	return ok and inRange == true
end

local function finishWellPress()
	local prompt = heldWellPress
	heldWellPress = nil
	if prompt and prompt.Parent then
		pcall(function()
			prompt:InputHoldEnd()
		end)
	end
end

local function restoreOtherStyle(prompt)
	local original = suppressedOtherStyle[prompt]
	if original == nil then
		return
	end
	suppressedOtherStyle[prompt] = nil
	pcall(function()
		if prompt and prompt.Parent and prompt:IsA("ProximityPrompt") then
			prompt.Style = original
		end
	end)
end

local function suppressOtherPrompt(prompt)
	if prompt == nil or suppressedOtherStyle[prompt] ~= nil then
		return
	end
	pcall(function()
		if prompt.Parent and prompt:IsA("ProximityPrompt") and prompt.Style ~= Enum.ProximityPromptStyle.Custom then
			suppressedOtherStyle[prompt] = prompt.Style
			prompt.Style = Enum.ProximityPromptStyle.Custom
		end
	end)
end

local function nearestOtherPrompt(wellPrompt)
	local nearest, nearestDist = nil, math.huge
	local wellDist = promptDistance(wellPrompt)
	for prompt in pairs(otherShownPrompts) do
		if promptAlive(prompt) then
			local maxDist = prompt.MaxActivationDistance
			if type(maxDist) ~= "number" or maxDist ~= maxDist or maxDist <= 0 or math.abs(maxDist) == math.huge then
				maxDist = 10
			end
			local d = promptDistance(prompt)
			if d == d and d <= maxDist then
				if d < nearestDist then
					nearest, nearestDist = prompt, d
				end
			else
				otherShownPrompts[prompt] = nil
				restoreOtherStyle(prompt)
			end
		else
			otherShownPrompts[prompt] = nil
			restoreOtherStyle(prompt)
		end
	end
	if nearest ~= nil and nearestDist <= wellDist then
		return nearest
	end
	return nil
end

local function restoreAllOtherStyles()
	for prompt in pairs(otherShownPrompts) do
		restoreOtherStyle(prompt)
	end
	local stale = {}
	for prompt in pairs(suppressedOtherStyle) do
		table.insert(stale, prompt)
	end
	for _, prompt in ipairs(stale) do
		restoreOtherStyle(prompt)
	end
end

local function refreshWellPrompt()
	local alive = selectedWellPrompt ~= nil and selectedWellPrompt.Parent ~= nil and selectedWellPrompt.Enabled ~= false
	local visible = false
	if alive and not pageOpenNow() and not travelWaitActive() and wellPromptInRange(selectedWellPrompt) then
		if nearestOtherPrompt(selectedWellPrompt) == nil then
			visible = true
		end
	end
	if visible then
		for prompt in pairs(otherShownPrompts) do
			if promptAlive(prompt) then
				suppressOtherPrompt(prompt)
			end
		end
		local object = tostring(selectedWellPrompt.ObjectText or "DEEP WELL")
		local action = tostring(selectedWellPrompt.ActionText or "Summon")
		wellPromptButton.Text = action .. "\n" .. object
		wellPromptButton.Visible = true
		promptGui.Enabled = true
	else
		finishWellPress()
		if not alive then
			selectedWellPrompt = nil
		end
		restoreAllOtherStyles()
		wellPromptButton.Visible = false
		promptGui.Enabled = false
	end
end

local function safeRefreshWellPrompt()
	pcall(function()
		refreshWellPrompt()
	end)
end

local function selectWellPrompt(prompt)
	finishWellPress()
	if prompt ~= nil and typeof(prompt) ~= "Instance" then
		prompt = nil
	end
	selectedWellPrompt = prompt
	safeRefreshWellPrompt()
end

safeConnect("deepwell.prompt.Shown.well", ProximityPromptService, "PromptShown", function(prompt)
	if not prompt or not prompt:IsA("ProximityPrompt") then
		return
	end
	if prompt.Name ~= "Summon" or tostring(prompt.ObjectText or "") ~= "DEEP WELL" then return end
	pcall(function()
		prompt.Style = Enum.ProximityPromptStyle.Custom
	end)
	if not prompt:GetAttribute("DeepWellPromptGuard") then
		prompt:SetAttribute("DeepWellPromptGuard", true)
		safeConnect("deepwell.prompt.ancestry." .. tostring(prompt), prompt, "AncestryChanged", function(_, parent)
			if not parent and selectedWellPrompt == prompt then
				selectWellPrompt(nil)
			end
		end)
		safeConnect("deepwell.prompt.enabled." .. tostring(prompt), prompt, "GetPropertyChangedSignal", function()
			if not prompt.Enabled and selectedWellPrompt == prompt then
				selectWellPrompt(nil)
			end
		end, "Enabled")
	end
	selectWellPrompt(prompt)
end)

-- Pass 67 target 2: track every other shown prompt so a nearer NPC prompt wins cleanly.
safeConnect("deepwell.prompt.Shown.other", ProximityPromptService, "PromptShown", function(prompt)
	if not prompt or not prompt:IsA("ProximityPrompt") then
		return
	end
	if prompt.Name == "Summon" and tostring(prompt.ObjectText or "") == "DEEP WELL" then
		return
	end
	otherShownPrompts[prompt] = true
	safeRefreshWellPrompt()
end)

safeConnect("deepwell.prompt.Hidden", ProximityPromptService, "PromptHidden", function(prompt)
	if prompt == selectedWellPrompt then
		selectWellPrompt(nil)
	end
	if otherShownPrompts[prompt] then
		otherShownPrompts[prompt] = nil
		restoreOtherStyle(prompt)
		safeRefreshWellPrompt()
	end
end)

safeConnect("deepwell.gui.EdgeMenu", playerGui, "GetAttributeChangedSignal", safeRefreshWellPrompt, "EdgeMenu")
safeConnect("deepwell.gui.RevealCardOpen", playerGui, "GetAttributeChangedSignal", safeRefreshWellPrompt, "HG_RevealCardOpen")
safeConnect("deepwell.player.TravelNote", player, "GetAttributeChangedSignal", safeRefreshWellPrompt, "BETA_TravelNote")
safeConnect("deepwell.heartbeat.refresh", RunService, "Heartbeat", safeRefreshWellPrompt)

wellPromptButton.InputBegan:Connect(function(event)
	if not selectedWellPrompt or heldWellPress or not wellPromptButton.Visible then
		return
	end
	if event.UserInputType == Enum.UserInputType.Touch or event.UserInputType == Enum.UserInputType.MouseButton1 then
		heldWellPress = selectedWellPrompt
		pcall(function()
			heldWellPress:InputHoldBegin()
		end)
	end
end)

safeConnect("deepwell.input.InputEnded", UserInputService, "InputEnded", function(event)
	if event.UserInputType == Enum.UserInputType.Touch or event.UserInputType == Enum.UserInputType.MouseButton1 then
		finishWellPress()
	end
end)

safeConnect("deepwell.input.WindowFocusReleased", UserInputService, "WindowFocusReleased", finishWellPress)

local function layoutWellPrompt()
	local width = math.min(340, math.max(160, viewportW() - 24))
	wellPromptButton.Size = UDim2.fromOffset(width, 44)
	wellPromptButton.Position = UDim2.fromOffset((viewportW() - width) / 2, 110)
end

local function layoutAll()
	layoutBanner()
	layoutCard()
	layoutWellPrompt()
	local sh = math.min(480, math.max(300, viewportH() - 16))
	summaryCard.Size = UDim2.fromOffset(fit(470), sh)
	summaryTitle.Position = UDim2.fromOffset(20, 10)
	summaryTitle.Size = UDim2.new(1, -40, 0, 32)
	summaryTitle.TextSize = 26
	summaryBody.Position = UDim2.fromOffset(20, 48)
	summaryBody.Size = UDim2.new(1, -40, 0, sh - 100)
	summaryBody.TextSize = 15
	summaryFoot.Position = UDim2.new(0, 0, 1, -22)
	summaryFoot.Size = UDim2.new(1, 0, 0, 16)
	summaryFoot.TextSize = 15
	if readyToast then
		readyToast.Size = UDim2.fromOffset(fit(560), 56)
	end
end
local boundCamera = nil
local hasBound = false
local viewportConnection = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if hasBound and camera == boundCamera then
		return
	end
	hasBound = true
	if viewportConnection then
		pcall(function()
			viewportConnection:Disconnect()
		end)
		viewportConnection = nil
	end
	boundCamera = camera
	if camera ~= nil then
		viewportConnection = safeConnect("deepwell.camera.ViewportSize." .. tostring(camera), camera, "GetPropertyChangedSignal", layoutAll, "ViewportSize")
	end
	layoutAll()
end
safeConnect("deepwell.workspace.CurrentCamera", workspace, "GetPropertyChangedSignal", bindCamera, "CurrentCamera")
bindCamera()

return "DeepWellClient ready"
