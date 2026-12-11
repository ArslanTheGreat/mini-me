-- Snipe-For-Animals HUD for the Hidden Gems mine.
-- Reads real seams from workspace.BETA_Nodes. Never writes to the server.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local BANDS = {
	timber = { label = "COMMON", color = Color3.fromRGB(150, 205, 220) },
	dark = { label = "RARE", color = Color3.fromRGB(140, 240, 200) },
	vault = { label = "LEGENDARY", color = Color3.fromRGB(200, 150, 255) },
}
local REACH = 12
local TAG_RANGE = 26

local gui = Instance.new("ScreenGui")
gui.Name = "SnipeHud"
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

-- 1. TOP BAR: NEXT: <zone> x/y and the pickaxe chip
local top = Instance.new("Frame")
top.Name = "TopBar"
top.Size = UDim2.new(1, -24, 0, 52)
top.Position = UDim2.fromOffset(12, 10)
top.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
top.BackgroundTransparency = 0.12
top.Parent = gui
corner(top, 12)
stroke(top, 3, Color3.fromRGB(0, 0, 0))

local nextLabel = Instance.new("TextLabel")
nextLabel.Name = "Next"
nextLabel.BackgroundTransparency = 1
nextLabel.Position = UDim2.fromOffset(16, 0)
nextLabel.Size = UDim2.new(1, -140, 1, 0)
nextLabel.Font = Enum.Font.GothamBold
nextLabel.TextSize = 26
nextLabel.TextXAlignment = Enum.TextXAlignment.Left
nextLabel.TextColor3 = Color3.fromRGB(255, 255, 255)
nextLabel.Text = "NEXT: TIMBER WORKINGS 0/8"
nextLabel.Parent = top

local pickChip = Instance.new("Frame")
pickChip.Name = "PickaxeChip"
pickChip.AnchorPoint = Vector2.new(1, 0.5)
pickChip.Position = UDim2.new(1, -12, 0.5, 0)
pickChip.Size = UDim2.fromOffset(112, 34)
pickChip.BackgroundColor3 = Color3.fromRGB(60, 44, 20)
pickChip.Parent = top
corner(pickChip, 10)
stroke(pickChip, 3, Color3.fromRGB(255, 214, 140))

local pickLabel = Instance.new("TextLabel")
pickLabel.BackgroundTransparency = 1
pickLabel.Size = UDim2.fromScale(1, 1)
pickLabel.Font = Enum.Font.GothamBold
pickLabel.TextSize = 20
pickLabel.TextColor3 = Color3.fromRGB(255, 232, 180)
pickLabel.Text = "PICK  I"
pickLabel.Parent = pickChip

-- 2. BOTTOM ROW: six buttons
local row = Instance.new("Frame")
row.Name = "BottomRow"
row.AnchorPoint = Vector2.new(0.5, 1)
row.Position = UDim2.new(0.5, 0, 1, -12)
row.Size = UDim2.fromOffset(660, 68)
row.BackgroundTransparency = 1
row.Parent = gui

local rowLayout = Instance.new("UIListLayout")
rowLayout.FillDirection = Enum.FillDirection.Horizontal
rowLayout.HorizontalAlignment = Enum.HorizontalAlignment.Center
rowLayout.Padding = UDim.new(0, 8)
rowLayout.SortOrder = Enum.SortOrder.LayoutOrder
rowLayout.Parent = row

local CLICK = "rbxassetid://6895079853"
local BUTTONS = {
	{ "BAG", "B", Color3.fromRGB(210, 170, 110) },
	{ "GEMS", "*", Color3.fromRGB(140, 235, 200) },
	{ "PARTY", "P", Color3.fromRGB(150, 190, 240) },
	{ "MAP", "M", Color3.fromRGB(200, 200, 160) },
	{ "SHOP", "$", Color3.fromRGB(240, 190, 120) },
	{ "SET", "S", Color3.fromRGB(190, 190, 200) },
}

for i, spec in ipairs(BUTTONS) do
	local name, glyph, tint = spec[1], spec[2], spec[3]
	local btn = Instance.new("TextButton")
	btn.Name = name
	btn.LayoutOrder = i
	btn.Size = UDim2.fromOffset(96, 60)
	btn.BackgroundColor3 = Color3.fromRGB(24, 27, 34)
	btn.Text = glyph .. "  " .. name
	btn.Font = Enum.Font.GothamBold
	btn.TextSize = 16
	btn.TextColor3 = tint
	btn.AutoButtonColor = false
	btn.Parent = row
	corner(btn, 12)
	stroke(btn, 3, Color3.fromRGB(0, 0, 0))

	local scale = Instance.new("UIScale")
	scale.Parent = btn

	local function tweenTo(target)
		TweenService:Create(scale, TweenInfo.new(0.12, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Scale = target }):Play()
	end

	btn.MouseEnter:Connect(function() tweenTo(1.06) end)
	btn.MouseLeave:Connect(function() tweenTo(1) end)
	btn.MouseButton1Down:Connect(function() tweenTo(0.94) end)
	btn.MouseButton1Up:Connect(function() tweenTo(1.06) end)
	btn.Activated:Connect(function()
		local sound = Instance.new("Sound")
		sound.SoundId = CLICK
		sound.Volume = 0.35
		sound.Parent = btn
		sound:Play()
		task.delay(1, function() sound:Destroy() end)
	end)
end

-- 3. SPOT MODE: header, real seam tags, TOO FAR
local spot = Instance.new("TextLabel")
spot.Name = "SpotHeader"
spot.AnchorPoint = Vector2.new(0.5, 0)
spot.Position = UDim2.new(0.5, 0, 0, 74)
spot.Size = UDim2.fromOffset(560, 54)
spot.BackgroundColor3 = Color3.fromRGB(150, 30, 30)
spot.BackgroundTransparency = 0.05
spot.Font = Enum.Font.GothamBlack
spot.TextSize = 30
spot.TextColor3 = Color3.fromRGB(255, 245, 230)
spot.Text = "BREAK THE SEAM!"
spot.Visible = false
spot.Parent = gui
corner(spot, 12)
stroke(spot, 3, Color3.fromRGB(0, 0, 0))

local far = Instance.new("TextLabel")
far.Name = "TooFar"
far.AnchorPoint = Vector2.new(0.5, 0)
far.Position = UDim2.new(0.5, 0, 0, 74)
far.Size = UDim2.fromOffset(260, 44)
far.BackgroundColor3 = Color3.fromRGB(40, 40, 46)
far.BackgroundTransparency = 0.1
far.Font = Enum.Font.GothamBold
far.TextSize = 22
far.TextColor3 = Color3.fromRGB(230, 230, 235)
far.Text = "TOO FAR"
far.Visible = false
far.Parent = gui
corner(far, 10)
stroke(far, 3, Color3.fromRGB(0, 0, 0))

local tagHolder = Instance.new("Frame")
tagHolder.Name = "Tags"
tagHolder.Size = UDim2.fromScale(1, 1)
tagHolder.BackgroundTransparency = 1
tagHolder.Parent = gui

local tags = {}
local function tagFor(index)
	if tags[index] then return tags[index] end
	local tag = Instance.new("TextLabel")
	tag.Name = "Tag" .. index
	tag.AnchorPoint = Vector2.new(0.5, 1)
	tag.Size = UDim2.fromOffset(126, 26)
	tag.BackgroundColor3 = Color3.fromRGB(20, 22, 28)
	tag.BackgroundTransparency = 0.1
	tag.Font = Enum.Font.GothamBold
	tag.TextSize = 15
	tag.TextColor3 = Color3.fromRGB(255, 255, 255)
	tag.Visible = false
	tag.Parent = tagHolder
	corner(tag, 8)
	stroke(tag, 2, Color3.fromRGB(255, 255, 255))
	tags[index] = tag
	return tag
end

local function zoneForY(y)
	if y > -55 then return "TIMBER WORKINGS", "timber" end
	if y > -97 then return "DARK BASALT", "dark" end
	return "THE VAULT", "vault"
end

local seamList = {}
task.spawn(function()
	while gui.Parent do
		seamList = {}
		local nodes = workspace:FindFirstChild("BETA_Nodes")
		if nodes then
			for _, m in ipairs(nodes:GetChildren()) do
				if m:IsA("Model") and m:GetAttribute("Cavern") and not m:GetAttribute("Spent") then
					table.insert(seamList, m)
				end
			end
		end
		task.wait(0.5)
	end
end)

local smoothed = { zone = "TIMBER WORKINGS" }
RunService.RenderStepped:Connect(function()
	local ch = player.Character
	local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)
	local camera = workspace.CurrentCamera
	if not root or not camera then return end
	local origin = root.Position

	local zoneName, zoneKey = zoneForY(origin.Y)
	smoothed.zone = zoneName
	local total, mined = 0, 0
	for _, m in ipairs(seamList) do
		if m:GetAttribute("SeamTier") == zoneKey then
			total += 1
		elseif zoneKey == "timber" and (m:GetAttribute("SeamTier") or "timber") == "timber" then
			total += 1
		end
	end
	nextLabel.Text = string.format("NEXT: %s %d/%d", zoneName, math.min(mined, total), math.max(total, 1))

	local nearest, nearestDist = nil, math.huge
	local shown = 0
	for _, m in ipairs(seamList) do
		local pos = m:GetPivot().Position
		local d = (pos - origin).Magnitude
		if d < nearestDist then nearest, nearestDist = m, d end
		if d <= TAG_RANGE and shown < 10 then
			local screen = camera:WorldToViewportPoint(pos + Vector3.new(0, 3, 0))
			local tag = tagFor(shown + 1)
			if screen.Z > 0 then
				local tierId = m:GetAttribute("SeamTier") or "timber"
				local band = BANDS[tierId] or BANDS.timber
				tag.Text = band.label
				tag.TextColor3 = band.color
				local s = tag:FindFirstChildOfClass("UIStroke")
				if s then s.Color = band.color end
				tag.Position = UDim2.fromOffset(screen.X, screen.Y)
				tag.Visible = true
				shown += 1
			else
				tag.Visible = false
			end
		end
	end
	for i = shown + 1, #tags do tags[i].Visible = false end

	spot.Visible = nearestDist <= REACH
	far.Visible = nearestDist > REACH and nearestDist <= TAG_RANGE
end)

-- 4. MOBILE TAB STRIP: same six entries, thumb sized, when the viewport is narrow
local strip = Instance.new("Frame")
strip.Name = "MobileStrip"
strip.AnchorPoint = Vector2.new(0.5, 1)
strip.Position = UDim2.new(0.5, 0, 1, -8)
strip.Size = UDim2.fromOffset(360, 56)
strip.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
strip.BackgroundTransparency = 0.1
strip.Visible = false
strip.Parent = gui
corner(strip, 14)
stroke(strip, 3, Color3.fromRGB(0, 0, 0))

local stripLayout = Instance.new("UIListLayout")
stripLayout.FillDirection = Enum.FillDirection.Horizontal
stripLayout.HorizontalAlignment = Enum.HorizontalAlignment.Center
stripLayout.VerticalAlignment = Enum.VerticalAlignment.Center
stripLayout.Padding = UDim.new(0, 6)
stripLayout.Parent = strip

for i, spec in ipairs(BUTTONS) do
	local tab = Instance.new("TextButton")
	tab.Name = "Tab" .. spec[1]
	tab.Size = UDim2.fromOffset(50, 44)
	tab.BackgroundColor3 = Color3.fromRGB(34, 38, 48)
	tab.Font = Enum.Font.GothamBold
	tab.TextSize = 20
	tab.TextColor3 = spec[3]
	tab.Text = spec[2]
	tab.AutoButtonColor = false
	tab.Parent = strip
	corner(tab, 10)
end

local function updateLayout()
	local narrow = gui.AbsoluteSize.X < 640
	row.Visible = not narrow
	strip.Visible = narrow
	nextLabel.TextSize = narrow and 18 or 26
	top.Size = UDim2.new(1, -24, 0, narrow and 44 or 52)
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(updateLayout)
updateLayout()

return "SnipeHud built"
