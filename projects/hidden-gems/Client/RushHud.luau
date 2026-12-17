--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/RushHud
-- One line for the Seam Rush announcement and one line while a heavy core is carried.
-- It reads only what the server already set: Rush_Open, Rush_Name, Rush_Left, Rush_Tier,
-- Rush_Carry, Rush_CarryText. No sound, no popup, nothing else on the screen changes.

local Players = game:GetService("Players")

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

local function finiteNumber(value, fallback)
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function clampedWidth(cap: number): number
	local camera = workspace.CurrentCamera
	-- A missing camera early in load must not assume a 1280 screen: a 320 phone then gets 296 px lines.
	local screen = camera and camera.ViewportSize.X or 320
	screen = finiteNumber(screen, 320)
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
-- Pass 8 round 19: the carry line sits below the field guide button (y 320 to 352).
carry.Position = UDim2.fromOffset(12, 384)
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
	-- Walk-around pass 16 round 2: the rush line sat at a fixed y 302 and covered the FIELD GUIDE
	-- button (y 320..352) and the bottom of the quest panel. Place it under the button when the
	-- screen is tall enough, otherwise beside the button on the same row, and keep the carry line
	-- under it.
	local camera = workspace.CurrentCamera
	local screenW = finiteNumber(camera and camera.ViewportSize.X or 320, 320)
	local screenH = finiteNumber(camera and camera.ViewportSize.Y or 600, 600)
	local bx, by, bw, bh = 12, 320, 150, 32
	local guide = playerGui:FindFirstChild("GuideHud")
	local button = guide and guide:IsA("ScreenGui") and guide.Enabled and guide:FindFirstChild("GuideButton", true)
	if button and button:IsA("GuiObject") and button.Visible then
		bx, by, bw, bh = button.AbsolutePosition.X, button.AbsolutePosition.Y, button.AbsoluteSize.X, button.AbsoluteSize.Y
	end
	local width = clampedWidth(566)
	local x, y = 12, by + bh + 6
	if y + 42 > screenH - 8 then
		x = bx + bw + 8
		y = by
		width = math.min(width, math.max(120, screenW - x - 12))
	end
	line.Position = UDim2.fromOffset(x, y)
	line.Size = UDim2.fromOffset(width, 42)
	carry.Position = UDim2.fromOffset(x, y + 48)
	carry.Size = UDim2.fromOffset(math.min(clampedWidth(430), width), 38)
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
		viewportConnection:Disconnect()
		viewportConnection = nil
	end
	boundCamera = camera
	if camera then
		viewportConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)
	end
	layout()
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()


-- Pass 169: event driven. The attributes call refresh(); one 4 Hz tick only runs while the
-- banner is open and writes text only when the whole-second string changes.
local open = false
local lastLine = nil
local lastSpark = nil
local lastCarry = nil
local lastCarryText = nil
local lastLineVisible = false
local lastGuideOpen = false

-- Pass 9 round 6: the carry line gives way while the field guide panel is open over it.
local function guideOpen(): boolean
	local guide = playerGui:FindFirstChild("GuideHud")
	if not guide then return false end
	if not guide:IsA("ScreenGui") or guide.Enabled ~= true then return false end
	if guide:GetAttribute("FieldGuide") == true then return true end
	local field = guide:FindFirstChild("FieldGuide")
	return field ~= nil and field.Visible == true
end

local function drawLine()
	local left = player:GetAttribute("Rush_Left")
	local name = player:GetAttribute("Rush_Name")
	local finite = type(left) == "number" and left == left and left ~= math.huge and left ~= -math.huge
	local secs = if finite then math.max(0, math.floor(left)) else 0
	local text = if type(name) == "string"
		then string.format("%s   -   %d s left   -   triple Shards", name, secs)
		else ""
	if text ~= lastLine then
		lastLine = text
		lineText.Text = text
	end
	local colour = if secs <= 15 then Color3.fromRGB(255, 120, 96) else GOLD
	if colour ~= lastSpark then
		lastSpark = colour
		spark.BackgroundColor3 = colour
	end
end

local function refresh()
	local nowOpen = player:GetAttribute("Rush_Open") == true
	if nowOpen ~= open then
		open = nowOpen
		if open then
			drawLine()
		end
	end
	local edge = playerGui:GetAttribute("EdgeMenu")
	local blocked = guideOpen() or (type(edge) == "string" and edge ~= "")
	local showLine = open and not blocked
	if showLine ~= lastLineVisible then
		lastLineVisible = showLine
		line.Visible = showLine
	end
	if showLine then
		drawLine()
	end
	local hasCore = player:GetAttribute("Rush_Carry") == true
	lastGuideOpen = blocked
	local showCarry = hasCore and not blocked
	if showCarry ~= lastCarry then
		lastCarry = showCarry
		carry.Visible = showCarry
	end
	if hasCore and not blocked then
		local text = tostring(player:GetAttribute("Rush_CarryText") or "HEAVY CORE")
		if text ~= lastCarryText then
			lastCarryText = text
			carryText.Text = text
		end
	end
end

local guideBound = nil
local function watchGuide()
	local guide = playerGui:FindFirstChild("GuideHud")
	if guide and guide ~= guideBound then
		guideBound = guide
		guide:GetAttributeChangedSignal("FieldGuide"):Connect(refresh)
	end
end

for _, name in ipairs({ "Rush_Open", "Rush_Left", "Rush_Name", "Rush_Carry", "Rush_CarryText" }) do
	player:GetAttributeChangedSignal(name):Connect(refresh)
end
watchGuide()
playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(refresh)
refresh()

task.spawn(function()
	while true do
		task.wait(0.25)
		watchGuide()
		if guideOpen() ~= lastGuideOpen then
			refresh()
		end
		if open then
			drawLine()
		end
	end
end)

print("[Rush] rush hud up")

