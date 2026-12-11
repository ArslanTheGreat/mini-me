-- Snipe-For-Animals HUD for the Hidden Gems mine.
-- Reads real seams from workspace.BETA_Nodes and the real pick from BETA_Pick.
-- Draws every icon from frames: no letters, no uploaded images. Never writes to the server.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

-- the same rank colours the seams, cards and drops use
local BANDS = {
	timber = { label = "COMMON", color = Color3.fromRGB(206, 212, 214) },
	dark = { label = "RARE", color = Color3.fromRGB(138, 206, 120) },
	vault = { label = "LEGENDARY", color = Color3.fromRGB(176, 132, 242) },
}
local REACH = 12
local TAG_RANGE = 26
local ROMAN = { "I", "II", "III", "IV", "V" }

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

local function box(parent, name, size, pos, color, radius, outline)
	local f = Instance.new("Frame")
	f.Name = name
	f.Size = size
	f.Position = pos
	f.BackgroundColor3 = color
	f.BorderSizePixel = 0
	f.Parent = parent
	if radius then corner(f, radius) end
	if outline then stroke(f, 2, outline) end
	return f
end

-- Real drawn icons: bag, gems, party, map, shop, settings gear.
local function icon(parent, kind, tint)
	local holder = Instance.new("Frame")
	holder.Name = "Icon"
	holder.Size = UDim2.fromOffset(26, 26)
	holder.BackgroundTransparency = 1
	holder.Parent = parent
	local black = Color3.fromRGB(10, 10, 12)

	if kind == "BAG" then
		local handle = box(holder, "Handle", UDim2.fromOffset(12, 9), UDim2.fromOffset(7, 1), tint, 6, black)
		handle.BackgroundTransparency = 1
		box(holder, "Body", UDim2.fromOffset(24, 18), UDim2.fromOffset(1, 7), tint, 5, black)
		box(holder, "Flap", UDim2.fromOffset(24, 6), UDim2.fromOffset(1, 7), Color3.new(
			math.max(0, tint.R - 0.15), math.max(0, tint.G - 0.15), math.max(0, tint.B - 0.15)), 5, nil)
	elseif kind == "GEMS" then
		local gem = box(holder, "Gem", UDim2.fromOffset(13, 13), UDim2.fromOffset(6, 6), tint, 2, black)
		gem.Rotation = 45
		local spark = box(holder, "Spark", UDim2.fromOffset(5, 5), UDim2.fromOffset(10, 10), Color3.fromRGB(255, 255, 255), 1, nil)
		spark.Rotation = 45
	elseif kind == "PARTY" then
		box(holder, "Head", UDim2.fromOffset(11, 11), UDim2.fromOffset(7, 2), tint, 100, black)
		box(holder, "Left", UDim2.fromOffset(10, 10), UDim2.fromOffset(2, 14), tint, 100, black)
		box(holder, "Right", UDim2.fromOffset(10, 10), UDim2.fromOffset(14, 14), tint, 100, black)
	elseif kind == "MAP" then
		box(holder, "Sheet", UDim2.fromOffset(24, 18), UDim2.fromOffset(1, 4), tint, 2, black)
		box(holder, "Fold A", UDim2.fromOffset(1, 18), UDim2.fromOffset(8, 4), Color3.fromRGB(20, 20, 24), nil, nil).BackgroundTransparency = 0.55
		box(holder, "Fold B", UDim2.fromOffset(1, 18), UDim2.fromOffset(16, 4), Color3.fromRGB(20, 20, 24), nil, nil).BackgroundTransparency = 0.55
		box(holder, "Pin", UDim2.fromOffset(5, 5), UDim2.fromOffset(10, 9), Color3.fromRGB(255, 250, 240), 100, nil)
	elseif kind == "SHOP" then
		box(holder, "Awning", UDim2.fromOffset(26, 7), UDim2.fromOffset(0, 3), tint, 2, black)
		box(holder, "Body", UDim2.fromOffset(20, 14), UDim2.fromOffset(3, 10), Color3.new(
			math.max(0, tint.R - 0.25), math.max(0, tint.G - 0.25), math.max(0, tint.B - 0.25)), 2, black)
		box(holder, "Door", UDim2.fromOffset(7, 9), UDim2.fromOffset(9.5, 15), Color3.fromRGB(24, 18, 12), 1, nil)
	elseif kind == "SET" then
		for i = 1, 8 do
			-- a bar at the top of a square arm, the arm turns about the hub to make a tooth ring
			local arm = Instance.new("Frame")
			arm.Name = "Arm"
			arm.AnchorPoint = Vector2.new(0.5, 0.5)
			arm.Position = UDim2.fromOffset(13, 13)
			arm.Size = UDim2.fromOffset(7, 7)
			arm.Rotation = i * 45
			arm.BackgroundTransparency = 1
			arm.Parent = holder
			box(arm, "Tooth", UDim2.fromOffset(3, 6), UDim2.fromOffset(2, -1), tint, 1, nil)
		end
		box(holder, "Hub", UDim2.fromOffset(15, 15), UDim2.fromOffset(5.5, 5.5), tint, 100, black)
		box(holder, "Hole", UDim2.fromOffset(5, 5), UDim2.fromOffset(10.5, 10.5), Color3.fromRGB(16, 18, 22), 100, nil)
	end
	return holder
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
nextLabel.Size = UDim2.new(1, -160, 1, 0)
nextLabel.Font = Enum.Font.GothamBold
nextLabel.TextSize = 26
nextLabel.TextXAlignment = Enum.TextXAlignment.Left
nextLabel.TextColor3 = Color3.fromRGB(255, 255, 255)
nextLabel.Text = "NEXT: TIMBER WORKINGS 0/0"
nextLabel.Parent = top

local pickChip = Instance.new("Frame")
pickChip.Name = "PickaxeChip"
pickChip.AnchorPoint = Vector2.new(1, 0.5)
pickChip.Position = UDim2.new(1, -10, 0.5, 0)
pickChip.Size = UDim2.fromOffset(132, 38)
pickChip.BackgroundColor3 = Color3.fromRGB(60, 44, 20)
pickChip.Parent = top
corner(pickChip, 10)
stroke(pickChip, 3, Color3.fromRGB(255, 214, 140))

local pickIcon = Instance.new("Frame")
pickIcon.Name = "PickIcon"
pickIcon.Size = UDim2.fromOffset(30, 30)
pickIcon.Position = UDim2.fromOffset(8, 4)
pickIcon.BackgroundTransparency = 1
pickIcon.Parent = pickChip
local pickGrip = box(pickIcon, "Grip", UDim2.fromOffset(4, 24), UDim2.fromOffset(13, 5), Color3.fromRGB(220, 170, 110), 2, Color3.fromRGB(20, 14, 8))
pickGrip.Rotation = 22
local pickHead = box(pickIcon, "Head", UDim2.fromOffset(22, 5), UDim2.fromOffset(5, 3), Color3.fromRGB(255, 232, 180), 2, Color3.fromRGB(20, 14, 8))
pickHead.Rotation = -14

local pickLabel = Instance.new("TextLabel")
pickLabel.Name = "PickText"
pickLabel.BackgroundTransparency = 1
pickLabel.Position = UDim2.fromOffset(46, 0)
pickLabel.Size = UDim2.new(1, -50, 1, 0)
pickLabel.Font = Enum.Font.GothamBold
pickLabel.TextSize = 19
pickLabel.TextXAlignment = Enum.TextXAlignment.Left
pickLabel.TextColor3 = Color3.fromRGB(255, 232, 180)
pickLabel.Text = "PICK I"
pickLabel.Parent = pickChip

-- 2. BOTTOM ROW: six buttons with drawn icons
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
	{ "BAG", Color3.fromRGB(210, 170, 110) },
	{ "GEMS", Color3.fromRGB(140, 235, 200) },
	{ "PARTY", Color3.fromRGB(150, 190, 240) },
	{ "MAP", Color3.fromRGB(220, 215, 170) },
	{ "SHOP", Color3.fromRGB(240, 190, 120) },
	{ "SET", Color3.fromRGB(200, 200, 210) },
}

for i, spec in ipairs(BUTTONS) do
	local name, tint = spec[1], spec[2]
	local btn = Instance.new("TextButton")
	btn.Name = name
	btn.LayoutOrder = i
	btn.Size = UDim2.fromOffset(96, 64)
	btn.BackgroundColor3 = Color3.fromRGB(24, 27, 34)
	btn.Text = ""
	btn.AutoButtonColor = false
	btn.Parent = row
	corner(btn, 12)
	stroke(btn, 3, Color3.fromRGB(0, 0, 0))

	local holder = Instance.new("Frame")
	holder.Size = UDim2.fromOffset(26, 26)
	holder.AnchorPoint = Vector2.new(0.5, 0)
	holder.Position = UDim2.new(0.5, 0, 0, 5)
	holder.BackgroundTransparency = 1
	holder.Parent = btn
	local drawn = icon(holder, name, tint)
	drawn.Position = UDim2.fromOffset(0, 0)

	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = UDim2.fromOffset(0, 33)
	label.Size = UDim2.new(1, 0, 0, 16)
	label.Font = Enum.Font.GothamBold
	label.TextSize = 18
	label.TextColor3 = tint
	label.Text = name
	label.Parent = btn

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
spot.TextSize = 28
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
	tag.Size = UDim2.fromOffset(142, 28)
	tag.BackgroundColor3 = Color3.fromRGB(20, 22, 28)
	tag.BackgroundTransparency = 0.1
	tag.Font = Enum.Font.GothamBold
	tag.TextSize = 18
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

-- Real seam list, refreshed from the server's BETA_Nodes folder.
local seamList = {}
task.spawn(function()
	while gui.Parent do
		seamList = {}
		local nodes = workspace:FindFirstChild("BETA_Nodes")
		if nodes then
			for _, m in ipairs(nodes:GetChildren()) do
				if m:IsA("Model") and m:GetAttribute("Cavern") then
					table.insert(seamList, m)
				end
			end
		end
		task.wait(0.5)
	end
end)

RunService.RenderStepped:Connect(function()
	local ch = player.Character
	local root = ch and (ch:FindFirstChild("HumanoidRootPart") or ch.PrimaryPart)
	local camera = workspace.CurrentCamera
	if not root or not camera then return end
	local origin = root.Position

	local zoneName, zoneKey = zoneForY(origin.Y)
	local total, mined = 0, 0
	for _, m in ipairs(seamList) do
		local tierOfSeam = m:GetAttribute("SeamTier")
		-- the three outcrops at the spawn are the first timber seams a player meets
		if tierOfSeam == "village" then
			tierOfSeam = "timber"
		end
		if tierOfSeam == zoneKey and not m:GetAttribute("Pocket") then
			total += 1
			if m:GetAttribute("Spent") then
				mined += 1
			end
		end
	end
	nextLabel.Text = string.format("NEXT: %s %d/%d", zoneName, mined, total)

	local pick = player:GetAttribute("BETA_Pick")
	if type(pick) ~= "number" then pick = 1 end
	pickLabel.Text = "PICK " .. (ROMAN[math.clamp(pick, 1, 5)] or "I")

	local nearest, nearestDist = nil, math.huge
	local shown = 0
	for _, m in ipairs(seamList) do
		local pos = m:GetPivot().Position
		local d = (pos - origin).Magnitude
		if d < nearestDist then nearest, nearestDist = m, d end
		if d <= TAG_RANGE and not m:GetAttribute("Spent") and shown < 10 then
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

for _, spec in ipairs(BUTTONS) do
	local tab = Instance.new("TextButton")
	tab.Name = "Tab" .. spec[1]
	tab.Size = UDim2.fromOffset(52, 46)
	tab.BackgroundColor3 = Color3.fromRGB(34, 38, 48)
	tab.Text = ""
	tab.AutoButtonColor = false
	tab.Parent = strip
	corner(tab, 10)
	local holder = Instance.new("Frame")
	holder.Size = UDim2.fromOffset(26, 26)
	holder.AnchorPoint = Vector2.new(0.5, 0.5)
	holder.Position = UDim2.fromScale(0.5, 0.5)
	holder.BackgroundTransparency = 1
	holder.Parent = tab
	local drawn = icon(holder, spec[1], spec[2])
	drawn.Position = UDim2.fromOffset(0, 0)
end

local function updateLayout()
	-- a portrait phone is 720 or more wide with UI scaling, so width alone is not enough
	local narrow = gui.AbsoluteSize.X < 900 or gui.AbsoluteSize.Y > gui.AbsoluteSize.X
	row.Visible = not narrow
	strip.Visible = narrow
	nextLabel.TextSize = narrow and 18 or 26
	top.Size = UDim2.new(1, -24, 0, narrow and 44 or 52)
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(updateLayout)
updateLayout()

return "SnipeHud built"
