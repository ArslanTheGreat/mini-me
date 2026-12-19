--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/SprintBar (LocalScript)
-- PASS 333: THE STAMINA BAR BESIDE THE PLAYER. Its own LocalScript under BetaClient; it does not edit
-- HudClient, HudLayout, Config or any other restored file.
--   * 4 x 48 px white bar at 720 x 1280, 2.2 studs right of the player and 0.4 studs up, so it
--     floats beside the character and not in a corner.
--   * No fill animation: the fill height is set straight from the stamina value every frame.
--   * One small seconds label beside the bar uses the HUD text style: BuilderSansBold at 14 px (the
--     12 px floor in docs/UI-CONTRACT.md), white text on the HUD chip dark colour (22, 19, 22) and HudLayout.Radius.
--   * The bar reads HG_Stamina, HG_StaminaSeconds and the lock attributes from PlayerMoves.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local HudLayout = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("HudLayout"))
local SprintStamina = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SprintStamina"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local SprintBar = {}

SprintBar.CONFIG = {
	width = 4,
	height = 48,
	offsetRight = 2.2,
	offsetUp = 0.4,
	white = Color3.fromRGB(255, 255, 255),
	track = Color3.fromRGB(0, 0, 0),
	trackTransparency = 0.65,
	-- the label follows the existing HUD chip text style, not a new one
	font = Enum.Font.BuilderSansBold,
	textSize = 14,
	textColour = Color3.fromRGB(255, 255, 255),
	textBackground = Color3.fromRGB(22, 19, 22),
	textBackgroundTransparency = 0.15,
	textCorner = HudLayout.Radius,
	textGap = 4,
	labelWidth = 44,
	labelHeight = 18,
	secondsFormat = "%.1fs",
}

local CONFIG = SprintBar.CONFIG
local RAW_SECONDS = if type(SprintStamina.CONFIG) == "table" then SprintStamina.CONFIG.sprintSeconds else nil
local MAX_SECONDS = if type(RAW_SECONDS) == "number" and RAW_SECONDS == RAW_SECONDS and RAW_SECONDS ~= math.huge and RAW_SECONDS ~= -math.huge and RAW_SECONDS > 0 then RAW_SECONDS else 8.0

local gui = Instance.new("ScreenGui")
gui.Name = "HG_SprintBar"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.DisplayOrder = 6
gui.Parent = playerGui

local billboard = Instance.new("BillboardGui")
billboard.Name = "StaminaBar"
billboard.Size = UDim2.fromOffset(CONFIG.width, CONFIG.height)
billboard.StudsOffset = Vector3.new(CONFIG.offsetRight, CONFIG.offsetUp, 0)
billboard.AlwaysOnTop = true
billboard.LightInfluence = 0
billboard.Parent = gui

local track = Instance.new("Frame")
track.Name = "Track"
track.AnchorPoint = Vector2.new(0.5, 0.5)
track.Position = UDim2.fromScale(0.5, 0.5)
track.Size = UDim2.new(1, 0, 1, 0)
track.BackgroundColor3 = CONFIG.track
track.BackgroundTransparency = CONFIG.trackTransparency
track.BorderSizePixel = 0
track.Parent = billboard

local fill = Instance.new("Frame")
fill.Name = "Fill"
fill.AnchorPoint = Vector2.new(0, 1)
fill.Position = UDim2.new(0, 0, 1, 0)
fill.Size = UDim2.new(1, 0, 1, 0)
fill.BackgroundColor3 = CONFIG.white
fill.BorderSizePixel = 0
fill.Parent = track

local label = Instance.new("TextLabel")
label.Name = "Seconds"
label.Font = CONFIG.font
label.TextSize = CONFIG.textSize
label.TextColor3 = CONFIG.textColour
label.BackgroundColor3 = CONFIG.textBackground
label.BackgroundTransparency = CONFIG.textBackgroundTransparency
label.BorderSizePixel = 0
label.AnchorPoint = Vector2.new(0, 0.5)
label.Position = UDim2.new(0, CONFIG.width + CONFIG.textGap, 0.5, 0)
label.Size = UDim2.fromOffset(CONFIG.labelWidth, CONFIG.labelHeight)
label.Text = string.format(CONFIG.secondsFormat, MAX_SECONDS)
label.Parent = billboard
local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, CONFIG.textCorner)
corner.Parent = label

local lastAdornee = nil
local lastValue = -1
local lastText = ""

local function finiteNumber(value, fallback)
	if type(fallback) ~= "number" or fallback ~= fallback or math.abs(fallback) == math.huge then fallback = 0 end
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return fallback
end

local function update()
	local character = player.Character
	local okChar, root = pcall(function()
		return character and character:FindFirstChild("HumanoidRootPart")
	end)
	if not okChar then
		root = nil
	end
	if root and not root:IsA("BasePart") then
		root = nil
	end
	if lastAdornee ~= root then
		lastAdornee = root
		billboard.Adornee = root
	end
	if not root then
		return
	end
	local function show(value, seconds)
		value = math.clamp(value, 0, 1)
		if lastValue ~= value then
			lastValue = value
			fill.Size = UDim2.new(1, 0, value, 0)
		end
		seconds = math.clamp(seconds, 0, MAX_SECONDS)
		local text = string.format(CONFIG.secondsFormat, seconds)
		if lastText ~= text then
			lastText = text
			label.Text = text
		end
	end
	local rawStamina = player:GetAttribute("HG_Stamina")
	local rawSeconds = player:GetAttribute("HG_StaminaSeconds")
	if (type(rawStamina) == "number" or type(rawStamina) == "string")
		and (type(rawSeconds) == "number" or type(rawSeconds) == "string") then
		local value = finiteNumber(tonumber(player:GetAttribute("HG_Stamina")), 1)
		local seconds = finiteNumber(tonumber(player:GetAttribute("HG_StaminaSeconds")), value * MAX_SECONDS)
		show(value, seconds)
		return
	end
	local value
	if type(rawStamina) == "number" or type(rawStamina) == "string" then
		value = finiteNumber(tonumber(player:GetAttribute("HG_Stamina")), 1)
	else
		value = 1
	end
	local seconds
	if type(rawSeconds) == "number" or type(rawSeconds) == "string" then
		seconds = finiteNumber(tonumber(player:GetAttribute("HG_StaminaSeconds")), value * MAX_SECONDS)
	else
		seconds = value * MAX_SECONDS
	end
	show(value, seconds)
end

RunService.RenderStepped:Connect(update)
update()

print(string.format("[SprintBar] on: %d x %d px white bar, %.1f studs right and %.1f studs up, label %s %.0f px",
	CONFIG.width, CONFIG.height, CONFIG.offsetRight, CONFIG.offsetUp, tostring(CONFIG.font), CONFIG.textSize))

return SprintBar
