--!strict
-- StarterPlayer/StarterPlayerScripts/VillageReveal
-- The reveal card. It reads only what the server already said: BETA_Toast carries the core label
-- from MiningService, and BETA_Cores carries the count. Nothing is decided on this side.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local Mining = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Mining"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local TIER_COLORS = {
	Color3.fromRGB(150, 240, 200),
	Color3.fromRGB(120, 220, 210),
	Color3.fromRGB(170, 130, 255),
	Color3.fromRGB(255, 176, 96),
	Color3.fromRGB(255, 104, 96),
}
local GRADE_COLORS = {
	Color3.fromRGB(198, 206, 214),
	Color3.fromRGB(150, 220, 190),
	Color3.fromRGB(140, 190, 255),
	Color3.fromRGB(206, 160, 255),
	Color3.fromRGB(255, 206, 120),
}

local gui = Instance.new("ScreenGui")
gui.Name = "VillageReveal"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.Parent = playerGui

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function cardWidth(): number
	local camera = workspace.CurrentCamera
	local screen = finiteNumber(camera and camera.ViewportSize.X or 320, 320)
	return math.min(320, math.max(240, screen - 24))
end

local card = Instance.new("Frame")
card.Name = "Card"
card.AnchorPoint = Vector2.new(0.5, 0.5)
card.Position = UDim2.fromScale(0.5, 0.38)
card.Size = UDim2.fromOffset(cardWidth(), 132)
card.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
card.BackgroundTransparency = 1
card.BorderSizePixel = 0
card.Visible = false
card.Parent = gui

local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 14)
corner.Parent = card

local stroke = Instance.new("UIStroke")
stroke.Thickness = 2
stroke.Color = Color3.fromRGB(120, 220, 210)
stroke.Transparency = 1
stroke.Parent = card

local portrait = Instance.new("Frame")
portrait.Name = "Portrait"
portrait.Position = UDim2.fromOffset(14, 14)
portrait.Size = UDim2.fromOffset(104, 104)
portrait.BackgroundColor3 = Color3.fromRGB(60, 70, 78)
portrait.BorderSizePixel = 0
portrait.BackgroundTransparency = 1
portrait.Parent = card

local portraitCorner = Instance.new("UICorner")
portraitCorner.CornerRadius = UDim.new(0, 10)
portraitCorner.Parent = portrait

local portraitGradient = Instance.new("UIGradient")
portraitGradient.Rotation = 135
portraitGradient.Color = ColorSequence.new(Color3.fromRGB(120, 220, 210), Color3.fromRGB(40, 48, 58))
portraitGradient.Parent = portrait

local portraitStone = Instance.new("Frame")
portraitStone.Name = "Stone"
portraitStone.AnchorPoint = Vector2.new(0.5, 0.5)
portraitStone.Position = UDim2.fromScale(0.5, 0.5)
portraitStone.Size = UDim2.fromOffset(46, 62)
portraitStone.Rotation = 12
portraitStone.BackgroundColor3 = Color3.fromRGB(30, 34, 40)
portraitStone.BorderSizePixel = 0
portraitStone.BackgroundTransparency = 1
portraitStone.Parent = portrait

local stoneCorner = Instance.new("UICorner")
stoneCorner.CornerRadius = UDim.new(0, 8)
stoneCorner.Parent = portraitStone

local title = Instance.new("TextLabel")
title.Name = "Title"
title.BackgroundTransparency = 1
title.Position = UDim2.fromOffset(132, 18)
title.Size = UDim2.new(1, -146, 0, 22)
title.Font = Enum.Font.GothamBold
title.TextSize = 18
title.TextXAlignment = Enum.TextXAlignment.Left
title.TextColor3 = Color3.fromRGB(238, 242, 250)
title.Text = ""
title.TextTransparency = 1
title.Parent = card

local grade = Instance.new("TextLabel")
grade.Name = "Grade"
grade.BackgroundTransparency = 1
grade.Position = UDim2.fromOffset(132, 42)
grade.Size = UDim2.new(1, -146, 0, 20)
grade.Font = Enum.Font.GothamMedium
grade.TextSize = 14
grade.TextTruncate = Enum.TextTruncate.AtEnd
grade.TextXAlignment = Enum.TextXAlignment.Left
grade.TextColor3 = Color3.fromRGB(198, 206, 214)
grade.Text = ""
grade.TextTransparency = 1
grade.Parent = card

local odds = Instance.new("TextLabel")
odds.Name = "Odds"
odds.BackgroundTransparency = 1
odds.Position = UDim2.fromOffset(132, 64)
odds.Size = UDim2.new(1, -146, 0, 18)
odds.Font = Enum.Font.Gotham
odds.TextSize = 18
odds.TextXAlignment = Enum.TextXAlignment.Left
odds.TextColor3 = Color3.fromRGB(150, 165, 190)
odds.Text = ""
odds.TextTransparency = 1
odds.Parent = card

local running = Instance.new("TextLabel")
running.Name = "Running"
running.BackgroundTransparency = 1
running.Position = UDim2.fromOffset(132, 86)
running.Size = UDim2.new(1, -146, 0, 20)
running.Font = Enum.Font.GothamMedium
running.TextSize = 18
running.TextXAlignment = Enum.TextXAlignment.Left
running.TextColor3 = Color3.fromRGB(120, 220, 210)
running.Text = "Cores 0"
running.TextTransparency = 1
running.Parent = card

local boundCamera = nil
local viewportConnection = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if camera == boundCamera then
		return
	end
	if viewportConnection then
		viewportConnection:Disconnect()
		viewportConnection = nil
	end
	boundCamera = camera
	if camera and camera.GetPropertyChangedSignal then
		viewportConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
			card.Size = UDim2.fromOffset(cardWidth(), 132)
		end)
	end
	card.Size = UDim2.fromOffset(cardWidth(), 132)
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()

local hiding = false
local toastToken = 0
local pendingText: string? = nil
local fades = {}

local function cancelFades()
	for _, tween in ipairs(fades) do
		tween:Cancel()
	end
	table.clear(fades)
end

local function fade(instance: Instance, duration: number, goals: { [string]: any })
	local tween = TweenService:Create(instance, TweenInfo.new(duration), goals)
	tween:Play()
	table.insert(fades, tween)
end

local function hide(token: number)
	if token ~= toastToken or hiding then
		return
	end
	hiding = true
	cancelFades()
	fade(card, 0.45, { BackgroundTransparency = 1 })
	fade(stroke, 0.45, { Transparency = 1 })
	for _, label in ipairs({ title, grade, odds, running }) do
		fade(label :: TextLabel, 0.45, { TextTransparency = 1 })
	end
	fade(portrait, 0.45, { BackgroundTransparency = 1 })
	fade(portraitStone, 0.45, { BackgroundTransparency = 1 })
	task.delay(0.5, function()
		if token ~= toastToken then
			return
		end
		card.Visible = false
		hiding = false
	end)
end

local function coreCount(): number
	local value = player:GetAttribute("BETA_Cores")
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return 0
	end
	return math.max(0, math.floor(value))
end

local function show(text: string)
	if type(text) ~= "string" then return end
	if playerGui:GetAttribute("HG_RevealCardOpen") == true then
		pendingText = text
		return
	end
	local tierText, gradeText = string.match(text, "Tier (%d+) core %((%w+)%)")
	local tier = tierText and tonumber(tierText) or 1
	if type(tier) ~= "number" or tier ~= tier or tier == math.huge or tier == -math.huge then
		tier = 1
	end
	local tierWeights = if type(Config.tierWeights) == "table" then Config.tierWeights else {}
	tier = math.clamp(math.floor(tier), 1, math.min(#TIER_COLORS, math.max(1, #tierWeights)))
	local tierColor = TIER_COLORS[tier]
	local gradeNames = if type(Config.gradeNames) == "table" then Config.gradeNames else {}
	local gradeRung = 1
	for index, name in ipairs(gradeNames) do
		if name == gradeText then
			gradeRung = index
			break
		end
	end
	local gradeColor = GRADE_COLORS[math.clamp(gradeRung, 1, #GRADE_COLORS)]
	local oneIn = Mining.oddsOneIn(tier)

	title.Text = "Tier " .. tier .. " core"
	title.TextColor3 = Color3.fromRGB(238, 242, 250)
	grade.Text = "Grade " .. tostring(gradeText or "I") .. " of " .. tostring(#gradeNames) .. "  -  " .. string.format("tier %d of %d", tier, #tierWeights)
	grade.TextColor3 = gradeColor
		odds.Text = string.format("1 in %.1f cores", oneIn)

	running.Text = "Cores " .. tostring(coreCount())
	running.TextColor3 = tierColor
	stroke.Color = tierColor
	portraitGradient.Color = ColorSequence.new(tierColor, Color3.fromRGB(34, 38, 46))
	portraitStone.BackgroundColor3 = tierColor

	toastToken += 1
	local token = toastToken
	hiding = false
	cancelFades()
	card.Visible = true
	card.BackgroundTransparency = 0.12
	stroke.Transparency = 0.1
	portrait.BackgroundTransparency = 0.05
	portraitStone.BackgroundTransparency = 0.35
	for _, label in ipairs({ title, grade, odds, running }) do
		(label :: TextLabel).TextTransparency = 0
	end
	fade(card, 0.2, { BackgroundTransparency = 0.05 })

	task.delay(3.4, function()
		hide(token)
	end)
end

-- Pass 3 round 12: only the drop toast opens the reveal card. Taking a core, stepping on a loose core,
-- tapping CUT with an empty bag and a failed cut all carry the word core and must not pop the card.
local function isDropToast(text: any): boolean
	return type(text) == "string" and string.find(text, "^Found a Tier %d+ core %(%w+%)$") ~= nil
end

player.AttributeChanged:Connect(function(name)
	if name == "BETA_Toast" then
		local text = player:GetAttribute("BETA_Toast")
		if isDropToast(text) then
			show(text)
		end
	elseif name == "BETA_Cores" then
		running.Text = "Cores " .. tostring(coreCount())
	end
end)

running.Text = "Cores " .. tostring(coreCount())

-- One listener for the card-open gate; connected once at script load, never per reveal.
playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(function()
	if playerGui:GetAttribute("HG_RevealCardOpen") == true then
		if card.Visible then
			hide(toastToken)
		end
	elseif pendingText then
		local text = pendingText
		pendingText = nil
		show(text)
	end
end)

