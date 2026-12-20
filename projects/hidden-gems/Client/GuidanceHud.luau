--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/GuidanceHud
-- The quest panel under NEXT, the field-work panel, the one world marker and the idle pulse.
-- Every number comes from attributes the server already set. This script decides nothing.
-- The marker is built on this client only, so each player sees only their own.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))
local HudLayout = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("HudLayout"))

local GOLD = Color3.fromRGB(255, 214, 120)
local INK = Color3.fromRGB(18, 20, 26)
local PALE = Color3.fromRGB(226, 230, 238)
local DIM = Color3.fromRGB(150, 160, 176)
local GREEN = Color3.fromRGB(138, 226, 166)

local gui = Instance.new("ScreenGui")
gui.Name = "GuideHud"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.Parent = playerGui

local function corner(parent, radius)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local function stroke(parent, thick, color)
	local s = Instance.new("UIStroke")
	s.Thickness = thick
	s.Color = color
	s.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	s.Parent = parent
end

local function label(parent, name, text, size, pos, font, textSize, color, align)
	local l = Instance.new("TextLabel")
	l.Name = name
	l.BackgroundTransparency = 1
	l.Text = text
	l.Size = size
	l.Position = pos
	l.Font = font
	l.TextSize = textSize
	l.TextColor3 = color
	l.TextXAlignment = align or Enum.TextXAlignment.Left
	l.TextYAlignment = Enum.TextYAlignment.Center
	l.Parent = parent
	return l
end

-- 1. THE TRACKED QUEST, under NEXT: title, one line, progress, reward on the right
local panel = Instance.new("Frame")
panel.Name = "QuestPanel"
-- Pass 83: the wallet row owns 174 to 208, so the quest panel starts below it
panel.Position = UDim2.fromOffset(12, 214)
panel.Size = UDim2.fromOffset(566, 96)
panel.BackgroundColor3 = INK
panel.BackgroundTransparency = 0.12
panel.Parent = gui
corner(panel, 12)
stroke(panel, 3, Color3.fromRGB(0, 0, 0))

local questTitle = label(panel, "Title", "BREAK YOUR FIRST SEAM", UDim2.new(1, -170, 0, 26), UDim2.fromOffset(16, 8),
	Enum.Font.GothamBlack, 22, Color3.fromRGB(255, 255, 255))
local questLine = label(panel, "Line", "A seam glows close to the spawn. Walk up and swing.", UDim2.new(1, -186, 0, 20),
	UDim2.fromOffset(16, 36), Enum.Font.GothamMedium, 16, PALE)
local questProg = label(panel, "Progress", "0 of 5", UDim2.fromOffset(120, 24), UDim2.fromOffset(16, 62),
	Enum.Font.GothamBold, 17, GOLD)

local rewardChip = Instance.new("Frame")
rewardChip.Name = "Reward"
rewardChip.AnchorPoint = Vector2.new(1, 0.5)
rewardChip.Position = UDim2.new(1, -12, 0.5, 0)
rewardChip.Size = UDim2.fromOffset(150, 42)
rewardChip.BackgroundColor3 = Color3.fromRGB(58, 44, 22)
rewardChip.Parent = panel
corner(rewardChip, 10)
stroke(rewardChip, 2, GOLD)

local rewardLabel = label(rewardChip, "Text", "+10 Shards", UDim2.fromScale(1, 1), UDim2.fromScale(0, 0),
	Enum.Font.GothamBold, 18, Color3.fromRGB(255, 232, 180), Enum.TextXAlignment.Center)
rewardLabel.BackgroundTransparency = 1

local stepDot = Instance.new("Frame")
stepDot.Name = "StepDot"
stepDot.AnchorPoint = Vector2.new(1, 0)
stepDot.Position = UDim2.new(1, -12, 0, 10)
stepDot.Size = UDim2.fromOffset(10, 10)
stepDot.BackgroundColor3 = GOLD
stepDot.Parent = panel
corner(stepDot, 100)

-- 2. FIELD WORK, three timed tasks. Hidden until the chain is done.
local field = Instance.new("Frame")
field.Name = "FieldPanel"
field.Position = UDim2.fromOffset(12, 176)
field.Size = UDim2.fromOffset(566, 118)
field.BackgroundColor3 = INK
field.BackgroundTransparency = 0.2
field.Visible = false
field.Parent = gui
corner(field, 12)
stroke(field, 2, Color3.fromRGB(0, 0, 0))

label(field, "Head", "FIELD WORK", UDim2.new(1, -24, 0, 20), UDim2.fromOffset(16, 8),
	Enum.Font.GothamBlack, 15, DIM)

local rows = {}
for index = 1, 3 do
	local y = 30 + (index - 1) * 28
	local row = Instance.new("Frame")
	row.Name = "Task" .. index
	row.BackgroundTransparency = 1
	row.Position = UDim2.fromOffset(16, y)
	row.Size = UDim2.new(1, -32, 0, 26)
	row.Parent = field
	rows[index] = {
		row = row,
		text = label(row, "Text", "BREAK 20 SEAMS", UDim2.new(0, 240, 1, 0), UDim2.fromOffset(0, 0),
			Enum.Font.GothamBold, 16, PALE),
		prog = label(row, "Prog", "0/20", UDim2.new(0, 90, 1, 0), UDim2.fromOffset(250, 0),
			Enum.Font.GothamBold, 16, GOLD),
		time = label(row, "Time", "resets in 12 min", UDim2.new(0, 210, 1, 0), UDim2.fromOffset(340, 0),
			Enum.Font.GothamMedium, 15, DIM, Enum.TextXAlignment.Right),
	}
end

-- 3. THE FIELD GUIDE: a real open and close control. The button opens it, its CLOSE shuts it.
-- The lines are plain play advice, and the three field tasks are added when the server runs them.
local guideButton = Instance.new("TextButton")
guideButton.Name = "GuideButton"
guideButton.AnchorPoint = Vector2.new(0, 0)
guideButton.Position = UDim2.fromOffset(12, 320)
guideButton.Size = UDim2.fromOffset(150, 32)
guideButton.BackgroundColor3 = Color3.fromRGB(58, 44, 22)
guideButton.Text = "FIELD GUIDE"
guideButton.Font = Enum.Font.GothamBold
guideButton.TextSize = 15
guideButton.TextColor3 = Color3.fromRGB(255, 232, 180)
guideButton.Parent = gui
corner(guideButton, 10)
stroke(guideButton, 2, GOLD)

local guidePanel = Instance.new("Frame")
guidePanel.Name = "FieldGuide"
guidePanel.Position = UDim2.fromOffset(12, 360)
guidePanel.Size = UDim2.fromOffset(566, 250)
guidePanel.BackgroundColor3 = INK
guidePanel.BackgroundTransparency = 0.08
guidePanel.Visible = false
guidePanel.Parent = gui
corner(guidePanel, 12)
stroke(guidePanel, 3, GOLD)

label(guidePanel, "Head", "FIELD GUIDE", UDim2.new(1, -28, 0, 24), UDim2.fromOffset(16, 8),
	Enum.Font.GothamBlack, 17, GOLD)

local guideLines = Instance.new("Frame")
guideLines.Name = "Lines"
guideLines.BackgroundTransparency = 1
guideLines.Position = UDim2.fromOffset(16, 38)
guideLines.Size = UDim2.new(1, -32, 0, 160)
guideLines.Parent = guidePanel

-- Pass 144: the one close button, 100 x 26 in the top right corner, from Shared/CloseButton
local guideClose = CloseButton.make(guidePanel)

-- Round 13: fit the three panels inside a 320 px phone, wrap narrow quest text and rebind on
-- camera swaps and viewport changes (some devices did not fire ViewportSize on rotate).
-- Pass 63 target 1: layout runs before hintBanner is built, so keep a forward reference to it.
local hintBannerRef = nil
local hintBannerRect = nil
local guideHidden = false
-- Pass 64 target 1: clear the published rect when no banner is on screen.
local function clearHintBanner()
	gui:SetAttribute("HintBannerActive", false)
	gui:SetAttribute("HintBannerX", 0)
	gui:SetAttribute("HintBannerY", 0)
	gui:SetAttribute("HintBannerW", 0)
	gui:SetAttribute("HintBannerH", 0)
end
-- Pass 64 target 2: the published rect always comes from the live banner layout.
local function bannerRectNow()
	local camera = workspace.CurrentCamera
	local viewport = camera and camera.ViewportSize or Vector2.new(320, 568)
	local vp = HudLayout.viewport(viewport.X, viewport.Y)
	local width = HudLayout.guidePanel(vp).w
	local hbw = math.min(420, math.max(240, width - 24))
	return { x = (vp.w - hbw) / 2, y = 64, w = hbw, h = 30 }
end
-- Pass 63 target 1: publish the banner rect on GuideHud for the talk box to read.
local function publishHintBanner(hb)
	-- Pass 64 target 1: only a banner that is actually drawn publishes a live rect.
	if not hintBannerRef or not hintBannerRef.Visible or not gui.Enabled or guideHidden then
		clearHintBanner()
		return
	end
	gui:SetAttribute("HintBannerActive", true)
	gui:SetAttribute("HintBannerX", hb.x)
	gui:SetAttribute("HintBannerY", hb.y)
	gui:SetAttribute("HintBannerW", hb.w)
	gui:SetAttribute("HintBannerH", hb.h)
end
clearHintBanner()
local function layout()
	local camera = workspace.CurrentCamera
	local viewport = camera and camera.ViewportSize or Vector2.new(320, 568)
	local vp = HudLayout.viewport(viewport.X, viewport.Y)
	local gp = HudLayout.guidePanel(vp)
	local width = gp.w
	local narrow = width < 460
	local guideHeight = math.min(250, math.max(150, viewport.Y - 360 - 12))
	local guideY = math.min(360, math.max(12, viewport.Y - guideHeight - 12))
	panel.Position = UDim2.fromOffset(gp.x, gp.y)
	panel.Size = UDim2.fromOffset(width, gp.h)
	guideButton.Position = UDim2.fromOffset(gp.x, gp.y + gp.h + 4)
	field.Position = UDim2.fromOffset(gp.x, if narrow then math.max(8, gp.y - 126) else 176)
	field.Size = UDim2.fromOffset(width, 118)
	guidePanel.Position = UDim2.fromOffset(gp.x, guideY)
	guidePanel.Size = UDim2.fromOffset(width, guideHeight)
	guideLines.Size = UDim2.new(1, -32, 0, math.min(160, math.max(80, guideHeight - 50)))
	-- Pass 63 target 1: GuidanceHud owns and publishes its banner rect so the talk box and banner never overlap.
	local hbw = math.min(420, math.max(240, width - 24))
	local hb = { x = (vp.w - hbw) / 2, y = 64, w = hbw, h = 30 }
	hintBannerRect = hb
	publishHintBanner(hb)
	if hintBannerRef then
		hintBannerRef.Size = UDim2.fromOffset(hb.w, hb.h)
		hintBannerRef.Position = UDim2.fromOffset(hb.x + hb.w / 2, hb.y)
	end
	if narrow then
		questTitle.Position = UDim2.fromOffset(14, 8)
		questTitle.Size = UDim2.new(1, -136, 0, 28)
		questTitle.TextScaled = true
		questLine.Position = UDim2.fromOffset(14, 40)
		questLine.Size = UDim2.new(1, -28, 0, 34)
		questLine.TextWrapped = true
		questLine.TextSize = 14
		questProg.Position = UDim2.fromOffset(14, 82)
		rewardChip.AnchorPoint = Vector2.new(1, 0)
		rewardChip.Position = UDim2.new(1, -10, 0, 10)
		rewardChip.Size = UDim2.fromOffset(104, 32)
		rewardLabel.TextSize = 15
		stepDot.Position = UDim2.new(1, -8, 0, 48)
	else
		questTitle.Position = UDim2.fromOffset(16, 8)
		questTitle.Size = UDim2.new(1, -170, 0, 26)
		questTitle.TextScaled = false
		questLine.Position = UDim2.fromOffset(16, 36)
		questLine.Size = UDim2.new(1, -186, 0, 20)
		questLine.TextWrapped = false
		questLine.TextSize = 16
		questProg.Position = UDim2.fromOffset(16, 62)
		rewardChip.AnchorPoint = Vector2.new(1, 0.5)
		rewardChip.Position = UDim2.new(1, -12, 0.5, 0)
		rewardChip.Size = UDim2.fromOffset(150, 42)
		rewardLabel.TextSize = 18
		stepDot.Position = UDim2.new(1, -12, 0, 10)
	end
	for _, row in ipairs(rows) do
		if narrow then
			row.text.Size = UDim2.new(0, 108, 1, 0)
			row.prog.Position = UDim2.fromOffset(112, 0)
			row.prog.Size = UDim2.new(0, 56, 1, 0)
			row.time.Position = UDim2.fromOffset(208, 0)
			row.time.Size = UDim2.new(0, 137, 1, 0)
			row.time.Visible = false
		else
			row.text.Size = UDim2.new(0, 240, 1, 0)
			row.prog.Position = UDim2.fromOffset(250, 0)
			row.prog.Size = UDim2.new(0, 90, 1, 0)
			row.time.Position = UDim2.fromOffset(340, 0)
			row.time.Size = UDim2.new(0, 210, 1, 0)
			row.time.Visible = true
		end
	end
end

-- Pass 57 target 3: one short Guidance hint banner. Two hints that want the same moment never
-- overlap: the first shows, the second waits in a queue and shows next. No hint is dropped.
local hintBanner = Instance.new("TextLabel")
hintBanner.Name = "HintBanner"
hintBanner.AnchorPoint = Vector2.new(0.5, 0)
hintBanner.Position = UDim2.new(0.5, 0, 0, 64)
hintBanner.Size = UDim2.fromOffset(420, 30)
hintBanner.BackgroundColor3 = INK
hintBanner.BackgroundTransparency = 0.12
hintBanner.Font = Enum.Font.GothamBold
hintBanner.TextSize = 15
hintBanner.TextColor3 = GOLD
hintBanner.TextWrapped = true
hintBanner.Text = ""
hintBanner.Visible = false
hintBanner.Parent = gui
-- Pass 63 target 1: the layout function can now drive and publish the real banner rect.
hintBannerRef = hintBanner
corner(hintBanner, 10)
stroke(hintBanner, 2, GOLD)

local HINT_SHOW_SECONDS = 2.6
local hintQueue: { string } = {}
local hintBusy = false
local hintSerial = 0

-- Pass 58 target 1: a clear cancels the visible banner and every queued hint, with no ghost.
local function clearHints()
	hintQueue = {}
	hintSerial += 1
	hintBusy = false
	hintBanner.Text = ""
	hintBanner.Visible = false
	-- Pass 64 target 1: no banner is up, so the published rect is cleared.
	clearHintBanner()
	pcall(function()
		gui:SetAttribute("HintText", "")
	end)
end

-- Pass 65 target 3: the card page is the card binder or a card reveal overlay.
local function cardPageOpen(): boolean
	local edge = playerGui:GetAttribute("EdgeMenu")
	if type(edge) == "string" and edge ~= "" then
		return true
	end
	local ok, reveal = pcall(function()
		return playerGui:GetAttribute("HG_RevealCardOpen") == true
	end)
	return ok and reveal == true
end
local function hintsBlockedNow(): boolean
	if not gui.Enabled then
		return true
	end
	return guideHidden or cardPageOpen()
end

local function showNextHint()
	if hintBusy or #hintQueue == 0 then
		return
	end
	-- Pass 65 target 3: while the card page is open hints wait in the queue; no banner is drawn under it.
	if hintsBlockedNow() then
		return
	end
	hintBusy = true
	hintSerial += 1
	local serial = hintSerial
	local text = table.remove(hintQueue, 1)
	hintBanner.Text = text
	hintBanner.Visible = true
	-- Pass 64 target 2: publish the shown banner's rect, never a queued hint's stale rect.
	publishHintBanner(hintBannerRect or bannerRectNow())
	pcall(function()
		gui:SetAttribute("HintText", text)
	end)
	if not task or type(task.delay) ~= "function" then
		hintBusy = false
		return
	end
	task.delay(HINT_SHOW_SECONDS, function()
		if hintSerial ~= serial then
			return
		end
		hintBanner.Visible = false
		hintBusy = false
		-- Pass 64 target 1: the banner is down until the next queued hint shows.
		clearHintBanner()
		showNextHint()
	end)
end

local function queueHintText(text: any)
	if type(text) ~= "string" then
		return
	end
	if text == "" then
		clearHints()
		return
	end
	if hintBusy and hintBanner.Text == text then
		return
	end
	if not hintBusy and hintBanner.Visible and hintBanner.Text == text then
		return
	end
	for _, queued in ipairs(hintQueue) do
		if queued == text then
			return
		end
	end
	table.insert(hintQueue, text)
	showNextHint()
end

pcall(function()
	player:GetAttributeChangedSignal("Q_NpcHint"):Connect(function()
		queueHintText(player:GetAttribute("Q_NpcHint"))
	end)
end)
queueHintText(player:GetAttribute("Q_NpcHint"))

local lastViewport = Vector2.new(-1, -1)
local boundCamera = nil
local cameraConnection = nil
local function checkViewport()
	local camera = workspace.CurrentCamera
	local viewport = camera and camera.ViewportSize or Vector2.new(320, 568)
	if viewport.X ~= lastViewport.X or viewport.Y ~= lastViewport.Y then
		lastViewport = viewport
		layout()
	end
end
local function bindCamera()
	local camera = workspace.CurrentCamera
	if camera == boundCamera and cameraConnection then
		checkViewport()
		return
	end
	if cameraConnection then
		cameraConnection:Disconnect()
		cameraConnection = nil
	end
	boundCamera = camera
	if camera and camera.GetPropertyChangedSignal then
		cameraConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(checkViewport)
	end
	if camera then
		lastViewport = camera.ViewportSize
	end
	layout()
end
if workspace.GetPropertyChangedSignal then
	workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
end
bindCamera()
RunService.Heartbeat:Connect(checkViewport)

local GUIDE_LINES = {
	"1. Swing at a seam three times to break it.",
	"2. A revealed core: E cuts it for Shards, Q takes it whole.",
	"3. The bench at the town centre cuts a core you carry.",
	"4. Tools: BAG then TOOLS, or tap the tool in the row.",
	"5. Cards come from bond. Cut, and the chip shows who is close.",
}

local function fillGuide()
	for _, child in ipairs(guideLines:GetChildren()) do
		child:Destroy()
	end
	local rows = {}
	for index, text in ipairs(GUIDE_LINES) do
		rows[index] = text
	end
	if player:GetAttribute("Q_Daily") == true then
		for index = 1, 3 do
			local task = player:GetAttribute("Q_D" .. index .. "_Text")
			local prog = player:GetAttribute("Q_D" .. index .. "_Prog")
			if type(task) == "string" and task ~= "" then
				table.insert(rows, string.format("Field: %s %s", task, tostring(prog or "")))
			end
		end
	end
	for index, text in ipairs(rows) do
		local line = Instance.new("TextLabel")
		line.BackgroundTransparency = 1
		line.Position = UDim2.fromOffset(0, (index - 1) * 26)
		line.Size = UDim2.new(1, 0, 0, 24)
		line.Font = Enum.Font.GothamMedium
		line.TextSize = 15
		line.TextXAlignment = Enum.TextXAlignment.Left
		line.TextYAlignment = Enum.TextYAlignment.Center
		line.TextColor3 = PALE
		line.Text = text
		line.TextWrapped = false
		line.Parent = guideLines
	end
end

local guideOpen = false
local function setGuide(open: boolean)
	if open then
		fillGuide()
	end
	guideOpen = open
	guidePanel.Visible = open
	gui:SetAttribute("FieldGuide", open)
	print(string.format("[Guide] field guide %s", if open then "opened" else "closed"))
end

guideButton.Activated:Connect(function()
	setGuide(not guidePanel.Visible)
end)
guideClose.Activated:Connect(function()
	setGuide(false)
end)

-- 4. THE WORLD MARKER: a soft gold column and a ground ring, on this client only
local marker = Instance.new("Folder")
marker.Name = "GuideMarker"
marker.Parent = workspace

local function markerPart(name, size, color, transparency, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Color = color
	p.Material = material or Enum.Material.Neon
	p.Transparency = transparency
	p.Parent = marker
	return p
end

local column = markerPart("Column", Vector3.new(1.3, 24, 1.3), GOLD, 0.6)
local ring = markerPart("Ring", Vector3.new(8.4, 0.22, 8.4), GOLD, 0.45)
ring.Shape = Enum.PartType.Cylinder
local board = markerPart("Board", Vector3.new(8.4, 2.1, 0.24), Color3.fromRGB(20, 20, 26), 0.15)
board.Material = Enum.Material.SmoothPlastic
local glow = Instance.new("PointLight")
glow.Color = GOLD
glow.Range = 22
glow.Brightness = 1.4
glow.Parent = column

local textGui = Instance.new("SurfaceGui")
textGui.Name = "BoardText"
textGui.Face = Enum.NormalId.Front
textGui.CanvasSize = Vector2.new(560, 140)
textGui.Parent = board

local boardText = Instance.new("TextLabel")
boardText.BackgroundTransparency = 1
boardText.Size = UDim2.fromScale(1, 1)
boardText.Font = Enum.Font.GothamBlack
boardText.TextScaled = true
boardText.TextColor3 = GOLD
boardText.Text = "THE SEAM"
boardText.Parent = textGui

-- 4. the drawing loop
local shownTarget = nil
local beamParts = {}
local beamHome: any = {}

local function beamFor(name: string)
	local holder = workspace:FindFirstChild("WellmouthWayfinding") or workspace:FindFirstChild("VillageCavern")
	local way = holder
	if holder and holder.Name == "VillageCavern" then
		way = holder:FindFirstChild("Wayfinding")
	end
	if not way then
		return {}
	end
	local out = {}
	for _, partName in ipairs({ name, name .. " cap" }) do
		local p = way:FindFirstChild(partName)
		if p and p:IsA("BasePart") then
			table.insert(out, p)
		end
	end
	return out
end

local idle = 0
local lastPos = nil
local pulsing = false
local pulseBeat = 0

local function setIdlePulse(text: string)
	gui:SetAttribute("IdlePulse", text)
end

local function setBeam(name: string)
	if next(beamParts) and beamHome.name == name then
		return
	end
	for part, home in pairs(beamHome) do
		-- Pass 8 round 18: the sentinel key is part == "name", not the value of the name key.
		if part ~= "name" and part.Parent then
			part.Transparency = home.transparency
			part.Size = home.size
		end
	end
	beamParts = {}
	beamHome = { name = name }
	if name == "" or name == "mine" then
		return
	end
	for _, p in ipairs(beamFor("Beam well")) do
		table.insert(beamParts, p)
		beamHome[p] = { transparency = p.Transparency, size = p.Size }
	end
end

local lastQuest = {}
local function setQuestText(key, label, value)
	if lastQuest[key] ~= value then
		lastQuest[key] = value
		label.Text = value
	end
end

RunService.RenderStepped:Connect(function(dt)
	local ch = player.Character
	local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)
	local camera = workspace.CurrentCamera

	-- the panel, from the server's attributes
	local title = player:GetAttribute("Q_Title")
	local state = player:GetAttribute("Q_State")
	if type(title) == "string" then
		setQuestText("title", questTitle, title)
		setQuestText("line", questLine, tostring(player:GetAttribute("Q_Line") or ""))
		setQuestText("prog", questProg, tostring(player:GetAttribute("Q_Prog") or ""))
		setQuestText("reward", rewardLabel, tostring(player:GetAttribute("Q_Reward") or ""))
		local accepted = player:GetAttribute("Q_Accepted") ~= false
		if lastQuest.accepted ~= accepted then
			lastQuest.accepted = accepted
			questProg.TextColor3 = if accepted then GOLD else DIM
			rewardChip.BackgroundColor3 = if accepted then Color3.fromRGB(58, 44, 22) else Color3.fromRGB(40, 40, 46)
		end
		local stateKey = tostring(state) .. "|" .. tostring(accepted)
		if lastQuest.state ~= stateKey then
			lastQuest.state = stateKey
			stepDot.BackgroundColor3 = if state == "done" then GREEN else if accepted then GOLD else DIM
		end
	end
	local edge = playerGui:GetAttribute("EdgeMenu")
	local hideGuide = type(edge) == "string" and edge ~= ""
	-- Pass 65 target 3: the card page overlay also hides the guide and holds hint banners.
	if cardPageOpen() then
		hideGuide = true
	end
	-- Pass 64 target 1: when the guide is hidden, the banner is down and its rect is cleared.
	guideHidden = hideGuide
	local bannerVisible = hintBusy and not hideGuide and gui.Enabled
	if hintBannerRef and hintBannerRef.Visible ~= bannerVisible then
		hintBannerRef.Visible = bannerVisible
		if bannerVisible then
			publishHintBanner(hintBannerRect or bannerRectNow())
		else
			clearHintBanner()
		end
	end
	panel.Visible = not hideGuide
	guideButton.Visible = not hideGuide
	guidePanel.Visible = guideOpen and not hideGuide
	local daily = player:GetAttribute("Q_Daily") == true
	field.Visible = daily and not hideGuide
	if daily then
		for index = 1, 3 do
			local row = rows[index]
			setQuestText("d" .. index .. "text", row.text, tostring(player:GetAttribute("Q_D" .. index .. "_Text") or ""))
			setQuestText("d" .. index .. "prog", row.prog, tostring(player:GetAttribute("Q_D" .. index .. "_Prog") or ""))
			setQuestText("d" .. index .. "time", row.time, tostring(player:GetAttribute("Q_D" .. index .. "_Time") or ""))
		end
	end

	-- the marker, on the exact spot the server points at
	local target = player:GetAttribute("Q_Target")
	local where = player:GetAttribute("Q_Where")
	local beam = player:GetAttribute("Q_Beam")
	setBeam(if type(beam) == "string" then beam else "")
	if typeof(target) == "Vector3" then
		shownTarget = if shownTarget then shownTarget:Lerp(target, math.min(1, dt * 6)) else target
		column.CFrame = CFrame.new(shownTarget + Vector3.new(0, 12, 0))
		ring.CFrame = CFrame.new(shownTarget + Vector3.new(0, 0.18, 0)) * CFrame.Angles(0, 0, math.rad(90))
		local boardAt = shownTarget + Vector3.new(0, 25.5, 0)
		if camera then
			local look = camera.CFrame.Position
			board.CFrame = CFrame.lookAt(boardAt, Vector3.new(look.X, boardAt.Y, look.Z))
		else
			board.CFrame = CFrame.new(boardAt)
		end
		local boardWords = if type(where) == "string" and where ~= "" then where else "HERE"
		if lastQuest.board ~= boardWords then
			lastQuest.board = boardWords
			boardText.Text = boardWords
		end
		marker.Parent = workspace
	else
		column.CFrame = CFrame.new(0, -400, 0)
		ring.CFrame = CFrame.new(0, -400, 0)
		board.CFrame = CFrame.new(0, -400, 0)
	end

	-- the lost player: no movement for 30 seconds makes the marker and its beam pulse harder
	if root then
		local here = (root :: BasePart).Position
		if not lastPos or (here - lastPos).Magnitude > 0.6 then
			lastPos = here
			idle = 0
			if pulsing then
				pulsing = false
				setIdlePulse("stopped on movement")
				print("[Guide] idle pulse stopped, the player moved")
			end
		else
			idle += dt
			if idle > 30 and not pulsing then
				pulsing = true
				local stamp = os.date("%H:%M:%S")
				setIdlePulse("fired at " .. stamp .. " after 30 s")
				print("[Guide] idle pulse fired after 30 s at " .. stamp)
			end
		end
	end

	if pulsing then
		pulseBeat += dt
		local k = 0.5 + 0.5 * math.sin(pulseBeat * 5.2)
		column.Transparency = 0.15 + 0.35 * k
		column.Size = Vector3.new(1.3 + 0.9 * k, 24, 1.3 + 0.9 * k)
		ring.Transparency = 0.1 + 0.4 * (1 - k)
		ring.Size = Vector3.new(8.4 + 2.6 * k, 0.22, 8.4 + 2.6 * k)
		glow.Brightness = 1.4 + 3.2 * k
		for _, p in ipairs(beamParts) do
			if p.Parent then
				p.Transparency = 0.05 + 0.35 * k
			end
		end
	else
		column.Transparency = 0.6
		column.Size = Vector3.new(1.3, 24, 1.3)
		ring.Transparency = 0.45
		ring.Size = Vector3.new(8.4, 0.22, 8.4)
		glow.Brightness = 1.4
		for _, p in ipairs(beamParts) do
			local home = beamHome[p]
			if home and home ~= "name" and p.Parent then
				p.Transparency = home.transparency
			end
		end
	end
	-- Pass 65 target 3: when the card page closes, queued hints show one at a time.
	if not hideGuide then
		showNextHint()
	end
end)

setIdlePulse("waiting")
print("[Guide] guidance hud up")
