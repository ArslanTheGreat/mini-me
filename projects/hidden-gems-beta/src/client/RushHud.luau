--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/RushHud
-- One line for the Seam Rush announcement and one line while a heavy core is carried.
-- It reads only what the server already set: Rush_Open, Rush_Name, Rush_Left, Rush_Tier,
-- Rush_Carry, Rush_CarryText. No sound, no popup, nothing else on the screen changes.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local GOLD = Color3.fromRGB(255, 196, 96)
local CREAM = Color3.fromRGB(255, 236, 190)
local INK = Color3.fromRGB(24, 20, 16)

local gui = Instance.new("ScreenGui")
gui.Name = "RushHud"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.Parent = playerGui

local function clampedWidth(cap: number): number
	local camera = workspace.CurrentCamera
	local screen = camera and camera.ViewportSize.X or 1280
	return math.min(cap, math.max(220, screen - 24))
end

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

-- the announcement: one line under the field-work panel
local line = Instance.new("Frame")
line.Name = "RushLine"
line.Position = UDim2.fromOffset(12, 302)
line.Size = UDim2.fromOffset(clampedWidth(566), 42)
line.BackgroundColor3 = Color3.fromRGB(46, 32, 14)
line.BackgroundTransparency = 0.08
line.Visible = false
line.Parent = gui
corner(line, 10)
stroke(line, 3, GOLD)

local lineText = Instance.new("TextLabel")
lineText.BackgroundTransparency = 1
lineText.Size = UDim2.new(1, -20, 1, 0)
lineText.Position = UDim2.fromOffset(10, 0)
lineText.Font = Enum.Font.GothamBlack
lineText.TextSize = 20
lineText.TextXAlignment = Enum.TextXAlignment.Left
lineText.TextColor3 = CREAM
lineText.TextTruncate = Enum.TextTruncate.AtEnd
lineText.Text = ""
lineText.Parent = line

local function labelLike(parent)
	return parent
end

local spark = Instance.new("Frame")
spark.Name = "Spark"
spark.AnchorPoint = Vector2.new(1, 0.5)
spark.Position = UDim2.new(1, -10, 0.5, 0)
spark.Size = UDim2.fromOffset(14, 14)
spark.BackgroundColor3 = GOLD
spark.Rotation = 45
spark.Parent = line
corner(spark, 3)
_ = labelLike

-- the carry line: a heavy core in hand
local carry = Instance.new("Frame")
carry.Name = "CarryLine"
carry.Position = UDim2.fromOffset(12, 350)
carry.Size = UDim2.fromOffset(clampedWidth(430), 38)
carry.BackgroundColor3 = GOLD
carry.BackgroundTransparency = 0.05
carry.Visible = false
carry.Parent = gui
corner(carry, 10)
stroke(carry, 3, Color3.fromRGB(30, 22, 10))

local carryText = Instance.new("TextLabel")
carryText.BackgroundTransparency = 1
carryText.Size = UDim2.new(1, -18, 1, 0)
carryText.Position = UDim2.fromOffset(9, 0)
carryText.Font = Enum.Font.GothamBlack
carryText.TextSize = 18
carryText.TextXAlignment = Enum.TextXAlignment.Left
carryText.TextColor3 = INK
carryText.TextTruncate = Enum.TextTruncate.AtEnd
carryText.Text = ""
carryText.Parent = carry

local function layout()
	line.Size = UDim2.fromOffset(clampedWidth(566), 42)
	carry.Size = UDim2.fromOffset(clampedWidth(430), 38)
end
local camera = workspace.CurrentCamera
if camera then
	camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)
end


RunService.RenderStepped:Connect(function()
	local open = player:GetAttribute("Rush_Open") == true
	local left = player:GetAttribute("Rush_Left")
	local name = player:GetAttribute("Rush_Name")
	line.Visible = open
	if open and type(name) == "string" then
		local secs = if type(left) == "number" then math.max(0, math.floor(left)) else 0
		lineText.Text = string.format("%s   -   %d s left   -   triple Shards", name, secs)
		spark.BackgroundColor3 = if secs <= 15 then Color3.fromRGB(255, 120, 96) else GOLD
	end
	local hasCore = player:GetAttribute("Rush_Carry") == true
	carry.Visible = hasCore
	if hasCore then
		carryText.Text = tostring(player:GetAttribute("Rush_CarryText") or "HEAVY CORE")
	end
end)

print("[Rush] rush hud up")

