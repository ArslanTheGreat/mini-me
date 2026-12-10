--!strict
-- Ember Isle heat readout. Survival owns the numbers and writes them on the Player as
-- VolcanoHeat (0-100), HeatWarning and HeatBurning, so this file only reads the state.
-- The warning shows before any damage starts, the pill pulses while the player burns,
-- and it clears in under a second when the player walks back down the trail.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local HeatHud = {}

local WARNING = Color3.fromRGB(255, 196, 92)
local BURNING = Color3.fromRGB(255, 84, 48)

local function build(): (ScreenGui, Frame, TextLabel, Frame)
	local gui = Instance.new("ScreenGui")
	gui.Name = "HiddenGemsHeat"
	gui.ResetOnSpawn = false
	gui.IgnoreGuiInset = true
	gui.DisplayOrder = 4

	local pill = Instance.new("Frame")
	pill.Name = "HeatPill"
	pill.AnchorPoint = Vector2.new(0.5, 1)
	pill.Position = UDim2.fromScale(0.5, 0.9)
	pill.Size = UDim2.fromOffset(250, 44)
	pill.BackgroundColor3 = Color3.fromRGB(24, 18, 16)
	pill.BackgroundTransparency = 0.25
	pill.BorderSizePixel = 0
	pill.Visible = false
	pill.Parent = gui

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = pill

	local stroke = Instance.new("UIStroke")
	stroke.Thickness = 1.5
	stroke.Color = WARNING
	stroke.Transparency = 0.3
	stroke.Parent = pill

	local label = Instance.new("TextLabel")
	label.Name = "HeatText"
	label.BackgroundTransparency = 1
	label.Position = UDim2.fromOffset(10, 4)
	label.Size = UDim2.new(1, -20, 0, 18)
	label.Font = Enum.Font.GothamBold
	label.TextSize = 14
	label.TextColor3 = WARNING
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.Text = "HEAT RISING"
	label.Parent = pill

	local bar = Instance.new("Frame")
	bar.Name = "HeatBar"
	bar.BackgroundColor3 = WARNING
	bar.BorderSizePixel = 0
	bar.Position = UDim2.fromOffset(10, 28)
	bar.Size = UDim2.new(0, 0, 0, 7)
	bar.Parent = pill

	local barCorner = Instance.new("UICorner")
	barCorner.CornerRadius = UDim.new(0, 4)
	barCorner.Parent = bar

	return gui, pill, label, bar
end

function HeatHud.start(): ()
	local player = Players.LocalPlayer
	local gui, pill, label, bar = build()

	local function mount(target: Instance): ()
		gui.Parent = target
	end

	if player:FindFirstChild("PlayerGui") then
		mount(player.PlayerGui)
	else
		player.ChildAdded:Connect(function(child)
			if child.Name == "PlayerGui" then
				mount(child)
			end
		end)
	end

	local pulse = 0
	RunService.RenderStepped:Connect(function(dt)
		local heat = tonumber(player:GetAttribute("VolcanoHeat")) or 0
		local warning = player:GetAttribute("HeatWarning") == true
		local burning = player:GetAttribute("HeatBurning") == true
		local visible = heat > 0 or warning or burning
		pill.Visible = visible
		if not visible then
			return
		end

		pulse += dt * (if burning then 7 else 3)
		local shake = if burning then 1 else 0
		bar.Size = UDim2.new(math.clamp(heat / 100, 0, 1), 0, 0, 7)
		if burning then
			label.Text = "BURNING — LEAVE THE CRATER"
			pill.BackgroundColor3 = Color3.fromRGB(46, 14, 10)
			label.TextColor3 = BURNING
			bar.BackgroundColor3 = BURNING
			pill.Position = UDim2.fromScale(0.5 + math.sin(pulse) * 0.0016 * shake, 0.9)
		elseif warning then
			label.Text = "HEAT RISING — STEP BACK"
			pill.BackgroundColor3 = Color3.fromRGB(38, 26, 14)
			label.TextColor3 = WARNING
			bar.BackgroundColor3 = WARNING
			pill.Position = UDim2.fromScale(0.5, 0.9)
		else
			label.Text = "COOLING"
			pill.BackgroundColor3 = Color3.fromRGB(20, 24, 26)
			label.TextColor3 = Color3.fromRGB(150, 190, 200)
			bar.BackgroundColor3 = Color3.fromRGB(150, 190, 200)
			pill.Position = UDim2.fromScale(0.5, 0.9)
		end
	end)
end

return HeatHud
