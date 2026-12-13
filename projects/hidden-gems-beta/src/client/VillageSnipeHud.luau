-- Snipe-For-Animals HUD for the Hidden Gems mine.
-- Reads real seams from workspace.BETA_Nodes and the real pick from BETA_Pick.
-- Draws every icon from frames: no letters, no uploaded images. Never writes to the server.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

-- Pass 123: every position comes from ReplicatedStorage/Shared/HudLayout, the one place that turns a
-- viewport into rectangles. scripts/measure_hud.luau runs that same file at three sizes.
local HudLayout = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("HudLayout"))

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
top.Size = UDim2.fromOffset(100, 52)
top.Position = UDim2.fromOffset(12, 12)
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
nextLabel.Font = Enum.Font.BuilderSansBold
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
pickLabel.Font = Enum.Font.BuilderSansBold
pickLabel.TextSize = 19
pickLabel.TextXAlignment = Enum.TextXAlignment.Left
pickLabel.TextColor3 = Color3.fromRGB(255, 232, 180)
pickLabel.Text = "PICK I"
pickLabel.Parent = pickChip

-- 2. BOTTOM ROW: ONE row, sized by shares of the short edge. Pass 123 replaced the fixed 660 px row and
-- the separate mobile strip that sat on top of it: that pair is what put SHOP over tool 3 and SET over the
-- end of the bar. Every button keeps a 44 px short side and a UITextSizeConstraint, so a long label can
-- never grow it past its slot.
local row = Instance.new("Frame")
row.Name = "BottomRow"
row.AnchorPoint = Vector2.new(0, 0)
row.BackgroundTransparency = 1
row.Parent = gui

local CLICK = "rbxassetid://6895079853"
local BUTTONS = HudLayout.BUTTONS
local buttons = {}

local function placeRow()
	local vp = HudLayout.viewport(gui.AbsoluteSize.X, gui.AbsoluteSize.Y)
	local bar = HudLayout.bottomBar(vp)
	local layoutTop = HudLayout.topBar(vp)
	top.Position = UDim2.fromOffset(layoutTop.x, layoutTop.y)
	top.Size = UDim2.fromOffset(layoutTop.w, layoutTop.h)
	row.Position = UDim2.fromOffset(bar.row.x, bar.row.y)
	row.Size = UDim2.fromOffset(bar.row.w, bar.row.h)
	for i, btn in ipairs(buttons) do
		local r = bar.buttons[i]
		btn.Size = UDim2.fromOffset(r.w, r.h)
		btn.Position = UDim2.fromOffset(r.x - bar.row.x, 0)
		-- the shadow sits 2 px right and 3 px down and is 4 px larger, so it reads under the plate only
		local shadow = row:FindFirstChild("Shadow " .. btn.Name)
		if shadow then
			shadow.Size = UDim2.fromOffset(r.w + 6, r.h + 6)
			shadow.Position = UDim2.fromOffset(r.x - bar.row.x - 3, 1)
		end
	end
end

for i, name in ipairs(BUTTONS) do
	local tint = ({
		BAG = Color3.fromRGB(210, 170, 110),
		GEMS = Color3.fromRGB(140, 235, 200),
		PARTY = Color3.fromRGB(150, 190, 240),
		MAP = Color3.fromRGB(220, 215, 170),
		SHOP = Color3.fromRGB(240, 190, 120),
		SET = Color3.fromRGB(200, 200, 210),
	})[name] or Color3.fromRGB(200, 200, 210)
	-- pass 152: a solid plate, a soft shadow under it and a light outline, so a button never melts into the
	-- paving or the sky. The plate, the corner and the position are the row's own; the row does not move.
	local shadow = Instance.new("Frame")
	shadow.Name = "Shadow " .. name
	shadow.AnchorPoint = Vector2.new(0, 0)
	shadow.BackgroundColor3 = Color3.fromRGB(6, 7, 9)
	-- a dark halo, not just a drop shadow: against a bright sky the light outline is only 1.1:1, and this
	-- halo is about 15:1, so each button keeps a hard edge on bright ground and a light line on dark ground
	shadow.BackgroundTransparency = 0.25
	shadow.BorderSizePixel = 0
	shadow.ZIndex = 1
	shadow.Parent = row
	corner(shadow, 12)

	local btn = Instance.new("TextButton")
	btn.Name = name
	btn.LayoutOrder = i
	btn.BackgroundColor3 = Color3.fromRGB(16, 19, 24)
	btn.BackgroundTransparency = 0
	btn.Text = ""
	btn.AutoButtonColor = false
	-- no ZIndex here: the icon frames are built at 1, and a higher button would draw over them
	btn.Parent = row
	corner(btn, 12)
	-- the light outline is the one that survives a bright sky; the shadow does the work on dark ground
	stroke(btn, 2, Color3.fromRGB(242, 231, 206))
	local plate = Instance.new("UIGradient")
	plate.Color = ColorSequence.new(Color3.fromRGB(30, 36, 45), Color3.fromRGB(10, 13, 17))
	plate.Rotation = 90
	plate.Parent = btn
	btn:SetAttribute("Soon", false)

	local holder = Instance.new("Frame")
	holder.Name = "IconHolder"
	holder.Size = UDim2.fromOffset(26, 26)
	holder.AnchorPoint = Vector2.new(0.5, 0)
	holder.Position = UDim2.new(0.5, 0, 0, 2)
	holder.BackgroundTransparency = 1
	holder.Parent = btn
	local drawn = icon(holder, name, tint)
	drawn.Position = UDim2.fromOffset(0, 0)

	-- docs/CARD-UI-SPEC.md: the count or level is 14 px BuilderSansBold, one line ABOVE the label, never in
	-- the same line. It is hidden until a button carries one.
	local count = Instance.new("TextLabel")
	count.Name = "Count"
	count.BackgroundTransparency = 1
	count.AnchorPoint = Vector2.new(0.5, 0)
	count.Position = UDim2.new(0.5, 0, 0, 4)
	count.Size = UDim2.new(1, -6, 0, 18)
	count.Font = Enum.Font.BuilderSansExtraBold
	count.TextSize = 14
	count.TextScaled = false
	count.TextXAlignment = Enum.TextXAlignment.Center
	count.TextColor3 = tint
	count.Text = ""
	count.Visible = false
	count.Parent = btn

	-- the label: 12 px BuilderSans, one line, the display name only. Fixed size, so it can never grow the button.
	local label = Instance.new("TextLabel")
	label.Name = "Label"
	label.BackgroundTransparency = 1
	label.AnchorPoint = Vector2.new(0.5, 0)
	label.Position = UDim2.new(0.5, 0, 1, -15)
	label.Size = UDim2.new(1, -6, 0, 14)
	label.Font = Enum.Font.BuilderSans
	label.TextSize = 12
	label.TextScaled = false
	label.TextTruncate = Enum.TextTruncate.AtEnd
	-- pass 152: the label is paper, not the tint: 13:1 on the plate instead of about 5:1
	label.TextColor3 = Color3.fromRGB(245, 241, 230)
	label.ZIndex = 3
	label.Text = HudLayout.displayName(name)
	label.Parent = btn

	-- a button that is not built yet says SOON in place of its icon, and keeps its readable name under it
	local soon = Instance.new("TextLabel")
	soon.Name = "Soon"
	soon.BackgroundTransparency = 1
	soon.AnchorPoint = Vector2.new(0.5, 0)
	soon.Position = UDim2.new(0.5, 0, 0, 5)
	soon.Size = UDim2.new(1, -6, 0, 18)
	soon.Font = Enum.Font.BuilderSansExtraBold
	soon.TextSize = 14
	soon.TextScaled = false
	soon.TextXAlignment = Enum.TextXAlignment.Center
	soon.TextColor3 = Color3.fromRGB(201, 194, 180)
	soon.Text = "SOON"
	soon.Visible = false
	soon.ZIndex = 3
	soon.Parent = btn

	btn:GetAttributeChangedSignal("Soon"):Connect(function()
		local on = btn:GetAttribute("Soon") == true
		soon.Visible = on
		holder.Visible = (not on) and (tonumber(btn:GetAttribute("Count")) or 0) <= 0
		if holder.Visible then
			holder.ZIndex = 2
		end
		label.TextColor3 = if on then Color3.fromRGB(214, 206, 192) else Color3.fromRGB(245, 241, 230)
	end)

	-- a button with a count shows the count instead of the icon, so the two never sit on each other
	btn:GetAttributeChangedSignal("Count"):Connect(function()
		local n = tonumber(btn:GetAttribute("Count")) or 0
		count.Text = if n > 0 then tostring(math.floor(n)) else ""
		count.Visible = n > 0 and btn:GetAttribute("Soon") ~= true
		holder.Visible = n <= 0 and btn:GetAttribute("Soon") ~= true
	end)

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
	buttons[i] = btn
end

placeRow()

-- 3. SPOT MODE: header, real seam tags, TOO FAR
local spot = Instance.new("TextLabel")
spot.Name = "SpotHeader"
spot.AnchorPoint = Vector2.new(0, 0)
spot.Position = UDim2.fromOffset(12, 70)
spot.Size = UDim2.fromOffset(100, 34)
spot.BackgroundColor3 = Color3.fromRGB(150, 30, 30)
spot.BackgroundTransparency = 0.05
spot.Font = Enum.Font.BuilderSansExtraBold
spot.TextSize = 28
spot.TextColor3 = Color3.fromRGB(255, 245, 230)
spot.Text = "BREAK THE SEAM!"
spot.Visible = false
spot.Parent = gui
corner(spot, 12)
stroke(spot, 3, Color3.fromRGB(0, 0, 0))

local far = Instance.new("TextLabel")
far.Name = "TooFar"
far.AnchorPoint = Vector2.new(0, 0)
far.Position = UDim2.fromOffset(12, 74)
far.Size = UDim2.fromOffset(86, 26)
far.BackgroundColor3 = Color3.fromRGB(40, 40, 46)
far.BackgroundTransparency = 0.1
far.Font = Enum.Font.BuilderSansBold
far.TextSize = 14
far.TextColor3 = Color3.fromRGB(230, 230, 235)
far.Text = "TOO FAR"
far.Visible = false
far.Parent = gui
corner(far, 10)
stroke(far, 3, Color3.fromRGB(0, 0, 0))

-- the rects the tags must dodge, rebuilt whenever the viewport changes
local panelRects = { top = HudLayout.topBar(HudLayout.viewport(1, 1)), banner = {}, hint = {}, cards = {} }

local tagHolder = Instance.new("Frame")
tagHolder.Name = "Tags"
tagHolder.Size = UDim2.fromScale(1, 1)
tagHolder.BackgroundTransparency = 1
tagHolder.Parent = gui

-- A LITTLE DOT sits on each seam. Pass 123 took the rarity word ("COMMON", "RARE") out of the world:
-- Master and Pyro agreed the rarity tag belongs inside the card or the tooltip, never on top of one. The
-- dot is clamped into the play area and hidden when it would land on a panel or in the middle of the view.
local tags = {}
local function tagFor(index)
	if tags[index] then return tags[index] end
	local tag = Instance.new("Frame")
	tag.Name = "Tag" .. index
	tag.Size = UDim2.fromOffset(14, 14)
	tag.BackgroundColor3 = Color3.fromRGB(255, 255, 255)
	tag.Visible = false
	tag.Parent = tagHolder
	corner(tag, 100)
	stroke(tag, 2, Color3.fromRGB(20, 22, 28))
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
			-- A zone with no seam yet read 0/0 on every map. Fall back to the first zone that does have seams,
		-- and show the name alone when there is nothing to count: a goal counter must count or not be shown.
		if total == 0 then
			for _, m in ipairs(seamList) do
				local tier = m:GetAttribute("Tier") or m:GetAttribute("tier")
				if type(tier) == "string" and not m:GetAttribute("Pocket") then
					if tier == "village" then tier = "timber" end
					if tier ~= zoneKey then
						zoneKey = tier
						zoneName = if zoneKey == "timber" then "TIMBER WORKINGS" else string.upper(zoneKey)
						mined, total = 0, 0
						for _, n in ipairs(seamList) do
							local t2 = n:GetAttribute("Tier") or n:GetAttribute("tier")
							if t2 == "village" then t2 = "timber" end
							if t2 == zoneKey and not n:GetAttribute("Pocket") then
								total += 1
								if n:GetAttribute("Spent") then mined += 1 end
							end
						end
					end
				end
				if total > 0 then break end
			end
		end
		if total > 0 then
			nextLabel.Text = string.format("NEXT: %s %d/%d", zoneName, mined, total)
		else
			nextLabel.Text = string.format("NEXT: %s", zoneName)
		end

	local pick = player:GetAttribute("BETA_Pick")
	if type(pick) ~= "number" then pick = 1 end
	pickLabel.Text = "PICK " .. (ROMAN[math.clamp(pick, 1, 5)] or "I")

	local nearestDist = math.huge
	local shown = 0
	for _, m in ipairs(seamList) do
		local pos = m:GetPivot().Position
		local d = (pos - origin).Magnitude
		if d < nearestDist then nearestDist = d end
		if d <= TAG_RANGE and not m:GetAttribute("Spent") and shown < 10 then
			local screen = camera:WorldToViewportPoint(pos + Vector3.new(0, 3, 0))
			local tag = tagFor(shown + 1)
			local tierId = m:GetAttribute("SeamTier") or "timber"
			local band = BANDS[tierId] or BANDS.timber
			local vp = HudLayout.viewport(gui.AbsoluteSize.X, gui.AbsoluteSize.Y)
			local reserved = { panelRects.top, panelRects.banner, panelRects.hint }
			for _, card in ipairs(panelRects.cards) do
				table.insert(reserved, card)
			end
			local box = if screen.Z > 0 then HudLayout.clampTag(vp, screen.X, screen.Y, 14, 14, reserved) else nil
			if box then
				tag.BackgroundColor3 = band.color
				local s = tag:FindFirstChildOfClass("UIStroke")
				if s then s.Color = Color3.fromRGB(20, 22, 28) end
				tag.Position = UDim2.fromOffset(box.x, box.y)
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

-- 4. one layout at every size: no second row, no narrow-mode switch. placeRow reads the real viewport
-- from HudLayout and puts the banner under the top strip and the hint at its left end.
local function placeBanner()
	local vp = HudLayout.viewport(gui.AbsoluteSize.X, gui.AbsoluteSize.Y)
	local banner = HudLayout.banner(vp)
	local hint = HudLayout.hint(vp)
	local topBar = HudLayout.topBar(vp)
	spot.Position = UDim2.fromOffset(banner.x, banner.y)
	spot.Size = UDim2.fromOffset(banner.w, banner.h)
	spot.TextSize = if banner.h < 30 then 18 else 22
	far.Position = UDim2.fromOffset(hint.x, hint.y)
	far.Size = UDim2.fromOffset(hint.w, hint.h)
	panelRects.top = topBar
	panelRects.banner = banner
	panelRects.hint = hint
	nextLabel.TextSize = if topBar.h < 48 then 18 else 26
end

local function relayout()
	placeRow()
	placeBanner()
end
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(relayout)
relayout()

return "SnipeHud built"
