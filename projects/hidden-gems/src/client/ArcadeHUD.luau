--!strict
-- A compact arcade strip under the existing stats panel: LUCK, DEPTH and STREAK.
-- It never draws in the middle of the screen and it hides while a rare reveal or a
-- cutscene runs. All numbers are local copies of server attributes; this module
-- writes nothing back.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Atlas = require(Shared:WaitForChild("Atlas"))
local Configs = require(Shared:WaitForChild("Configs"))
local Showcase = require(Shared:WaitForChild("Showcase"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local ArcadeHUD = {}

type Chip = {
	frame: Frame,
	value: TextLabel,
	label: TextLabel,
	stroke: UIStroke,
	scale: UIScale,
	tween: NumberValue,
}

local started = false
local screen: ScreenGui? = nil
local root: Frame? = nil
local reachLabel: TextLabel? = nil
local reachFill: Frame? = nil
local luckChip: Chip? = nil
local depthChip: Chip? = nil
local streakChip: Chip? = nil
local connections: { RBXScriptConnection } = {}
local streak = 0
local lastFindClock = 0
local lastSerial = 0
local hudEnabled = false

local INK = Color3.fromRGB(10, 14, 24)
local MUTED = Color3.fromRGB(150, 175, 190)
local WHITE = Color3.fromRGB(238, 244, 248)

local function connect(signal: RBXScriptSignal, handler: (...any) -> ()): ()
	table.insert(connections, signal:Connect(handler))
end

local function rgb(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

local function number_attribute(name: string, fallback: number): number
	local value = player:GetAttribute(name)
	if typeof(value) == "number" then
		return value
	end
	return fallback
end

local function make_chip(parent: Instance, name: string, x: number, width: number): Chip
	local frame = Instance.new("Frame")
	frame.Name = name
	frame.Position = UDim2.fromOffset(x, 0)
	frame.Size = UDim2.fromOffset(width, 40)
	frame.BackgroundColor3 = INK
	frame.BackgroundTransparency = 0.18
	frame.BorderSizePixel = 0
	frame.Parent = parent
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = frame
	local stroke = Instance.new("UIStroke")
	stroke.Color = MUTED
	stroke.Transparency = 0.6
	stroke.Thickness = 1
	stroke.Parent = frame
	local scale = Instance.new("UIScale")
	scale.Parent = frame
	local label = Instance.new("TextLabel")
	label.Name = "ChipName"
	label.Position = UDim2.fromOffset(9, 3)
	label.Size = UDim2.new(1, -12, 0, 12)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBold
	label.Text = name
	label.TextColor3 = MUTED
	label.TextSize = 9
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.Parent = frame
	local value = Instance.new("TextLabel")
	value.Name = "ChipValue"
	value.Position = UDim2.fromOffset(9, 15)
	value.Size = UDim2.new(1, -12, 0, 21)
	value.BackgroundTransparency = 1
	value.Font = Enum.Font.GothamBold
	value.Text = "—"
	value.TextColor3 = WHITE
	value.TextSize = 15
	value.TextXAlignment = Enum.TextXAlignment.Left
	value.Parent = frame
	local tween = Instance.new("NumberValue")
	tween.Value = 0
	tween.Parent = frame
	return {
		frame = frame,
		value = value,
		label = label,
		stroke = stroke,
		scale = scale,
		tween = tween,
	}
end

local function pop(chip: Chip): ()
	chip.scale.Scale = 1.09
	TweenService:Create(chip.scale, TweenInfo.new(0.24, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
end

local function animate(chip: Chip, value: number, format: (number) -> string): ()
	if math.abs(chip.tween.Value - value) < 0.005 then
		chip.value.Text = format(value)
		return
	end
	TweenService:Create(chip.tween, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Value = value,
	}):Play()
	pop(chip)
end

local function set_luck(luck: number): ()
	local chip = luckChip
	if not chip then
		return
	end
	local tier = Showcase.luck_tier(luck)
	local color = rgb(tier.color)
	chip.stroke.Color = color
	chip.stroke.Transparency = 0.25
	chip.label.TextColor3 = color
	chip.label.Text = string.upper(if tier.label == "FOUND" then "STEADY" else tier.label) .. " LUCK"
	animate(chip, luck, function(value: number): string
		return string.format("x%.2f", value)
	end)
end

local function set_depth(depth: number): ()
	local chip = depthChip
	if not chip then
		return
	end
	chip.stroke.Color = if depth >= 100 then Color3.fromRGB(255, 140, 96) else MUTED
	chip.stroke.Transparency = if depth >= 100 then 0.35 else 0.6
	animate(chip, depth, function(value: number): string
		return string.format("%dm", math.floor(value))
	end)
end

local function set_reach(pickaxe: number): ()
	local label = reachLabel
	if not label then
		return
	end
	local nextGate: any = nil
	for _, territory in Atlas.list() do
		if territory.level > pickaxe and (nextGate == nil or territory.level < nextGate.level) then
			nextGate = territory
		end
	end
	if nextGate then
		label.Text = string.format("REACH %dm   ·   NEXT Lv %d %s", Configs.mineRange, nextGate.level, string.upper(nextGate.name))
	else
		label.Text = string.format("REACH %dm   ·   ALL GATES OPEN", Configs.mineRange)
	end
	if reachFill then
		local target = if nextGate then math.clamp(pickaxe / nextGate.level, 0, 1) else 1
		TweenService:Create(reachFill, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = UDim2.fromScale(target, 1),
		}):Play()
	end
end

local function set_streak(count: number): ()
	local chip = streakChip
	if not chip then
		return
	end
	if count <= 1 then
		chip.value.Text = "—"
		chip.stroke.Color = MUTED
		chip.stroke.Transparency = 0.7
		return
	end
	local tier = Showcase.tier_for_rarity(if count >= 8 then "Transcendent" elseif count >= 5 then "Legendary" elseif count >= 3 then "Epic" else "Rare")
	chip.stroke.Color = rgb(tier.color)
	chip.stroke.Transparency = 0.2
	chip.label.TextColor3 = rgb(tier.color)
	chip.value.Text = string.format("x%d", count)
	pop(chip)
end

local function refresh_visible(): ()
	if not root then
		return
	end
	local reveal = player:GetAttribute("RevealActive") == true
	local cutscene = player:GetAttribute("CutsceneActive") == true
	root.Visible = hudEnabled and not reveal and not cutscene
end

function ArcadeHUD.start(): ()
	if started then
		return
	end
	started = true

	local hud = playerGui:WaitForChild("HiddenGemsHUD", 10)
	screen = Instance.new("ScreenGui")
	screen.Name = "HiddenGemsArcade"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = false
	screen.DisplayOrder = 12
	screen.Parent = playerGui

	root = Instance.new("Frame")
	root.Name = "Chips"
	-- Bottom-left, beside the depth map: the top-left card already owns the primary
	-- stats, so the secondary chips stay out of the first-person view.
	root.AnchorPoint = Vector2.new(0, 1)
	root.Position = UDim2.new(0, 118, 1, -46)
	root.Size = UDim2.fromOffset(300, 66)
	root.BackgroundTransparency = 1
	root.Visible = false
	root.Parent = screen

	-- Shrink the block on narrow screens so the STREAK chip and reach bar stay on
	-- screen on a phone, while a desktop keeps the full 300 px rail.
	local uiScale = Instance.new("UIScale")
	uiScale.Name = "ResponsiveScale"
	uiScale.Parent = root
	local function fit_scale(): ()
		local camera = workspace.CurrentCamera
		local viewportWidth = if camera then camera.ViewportSize.X else 1280
		uiScale.Scale = math.clamp(viewportWidth / 1600, 0.72, 1)
	end
	fit_scale()
	local camera = workspace.CurrentCamera
	if camera then
		connect(camera:GetPropertyChangedSignal("ViewportSize"), fit_scale)
	end

	reachLabel = Instance.new("TextLabel")
	reachLabel.Name = "Reach"
	reachLabel.Position = UDim2.fromOffset(2, 42)
	reachLabel.Size = UDim2.fromOffset(300, 12)
	reachLabel.BackgroundTransparency = 1
	reachLabel.Font = Enum.Font.GothamBold
	reachLabel.Text = string.format("REACH %dm", Configs.mineRange)
	reachLabel.TextColor3 = MUTED
	reachLabel.TextSize = 9
	reachLabel.TextXAlignment = Enum.TextXAlignment.Left
	reachLabel.Parent = root

	local reachTrack = Instance.new("Frame")
	reachTrack.Name = "ReachTrack"
	reachTrack.Position = UDim2.fromOffset(2, 58)
	reachTrack.Size = UDim2.fromOffset(300, 4)
	reachTrack.BackgroundColor3 = INK
	reachTrack.BackgroundTransparency = 0.15
	reachTrack.BorderSizePixel = 0
	reachTrack.Parent = root
	local trackCorner = Instance.new("UICorner")
	trackCorner.CornerRadius = UDim.new(1, 0)
	trackCorner.Parent = reachTrack

	reachFill = Instance.new("Frame")
	reachFill.Name = "ReachFill"
	reachFill.Size = UDim2.fromScale(0, 1)
	reachFill.BackgroundColor3 = Color3.fromRGB(122, 220, 190)
	reachFill.BorderSizePixel = 0
	reachFill.Parent = reachTrack
	local fillCorner = Instance.new("UICorner")
	fillCorner.CornerRadius = UDim.new(1, 0)
	fillCorner.Parent = reachFill

	luckChip = make_chip(root, "LUCK", 0, 112)
	depthChip = make_chip(root, "DEPTH", 118, 82)
	streakChip = make_chip(root, "STREAK", 206, 94)

	-- The NumberValue is the single source for the digits, so a tween and an attribute
	-- change cannot fight over the text.
	local function bind(chip: Chip, format: (number) -> string)
		chip.tween.Changed:Connect(function()
			chip.value.Text = format(chip.tween.Value)
		end)
	end
	bind(luckChip, function(value: number): string
		return string.format("x%.2f", value)
	end)
	bind(depthChip, function(value: number): string
		return string.format("%dm", math.floor(value))
	end)

	connect(player:GetAttributeChangedSignal("LuckBonus"), function()
		set_luck(number_attribute("LuckBonus", 1))
	end)
	connect(player:GetAttributeChangedSignal("DepthLevel"), function()
		set_depth(number_attribute("DepthLevel", 0))
	end)
	connect(player:GetAttributeChangedSignal("Pickaxe"), function()
		set_reach(number_attribute("Pickaxe", 1))
	end)
	connect(player:GetAttributeChangedSignal("RevealActive"), refresh_visible)
	connect(player:GetAttributeChangedSignal("CutsceneActive"), refresh_visible)
	connect(player:GetAttributeChangedSignal("LastFindEvent"), function()
		local raw = player:GetAttribute("LastFindEvent")
		if typeof(raw) ~= "string" then
			return
		end
		local serial = tonumber(string.match(raw, "^(%d+)|") or "")
		if not serial or serial == lastSerial then
			return
		end
		lastSerial = serial
		streak += 1
		lastFindClock = os.clock()
		set_streak(streak)
	end)

	-- One cheap heartbeat only resets the streak; it does no other work.
	connect(RunService.Heartbeat, function()
		if streak > 0 and os.clock() - lastFindClock > 9 then
			streak = 0
			set_streak(0)
		end
	end)

	if hud and hud:IsA("ScreenGui") then
		hudEnabled = hud.Enabled
		connect(hud:GetPropertyChangedSignal("Enabled"), function()
			hudEnabled = hud.Enabled
			refresh_visible()
		end)
	end

	-- Populate before the panel appears so the first numbers do not ease from zero.
	set_luck(number_attribute("LuckBonus", 1))
	set_depth(number_attribute("DepthLevel", 0))
	if luckChip then
		luckChip.tween.Value = number_attribute("LuckBonus", 1)
	end
	if depthChip then
		depthChip.tween.Value = number_attribute("DepthLevel", 0)
	end
	set_reach(number_attribute("Pickaxe", 1))
	if reachFill then
		reachFill.Size = UDim2.fromScale(0, 1)
	end
	set_streak(0)
	refresh_visible()
end

function ArcadeHUD.stop(): ()
	started = false
	for _, connection in connections do
		connection:Disconnect()
	end
	connections = {}
	if screen then
		screen:Destroy()
		screen = nil
	end
	root = nil
	luckChip = nil
	depthChip = nil
	streakChip = nil
end

return ArcadeHUD
