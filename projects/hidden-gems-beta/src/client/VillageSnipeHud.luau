local H = require(game.ReplicatedStorage.Shared.HudLayout)
local Notices = require(script.Parent.HudNotices)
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
gui.IgnoreGuiInset = true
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
	holder.Size = UDim2.fromOffset(H.ButtonIcon,H.ButtonIcon)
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
	elseif kind == "RIDE" then
		box(holder, "Wheel B", UDim2.fromOffset(11, 11), UDim2.fromOffset(13, 13), tint, 100, black)
		box(holder, "Wheel A", UDim2.fromOffset(11, 11), UDim2.fromOffset(2, 13), tint, 100, black)
		box(holder, "Frame", UDim2.fromOffset(16, 3), UDim2.fromOffset(5, 12), tint, 1, black)
		box(holder, "Bar", UDim2.fromOffset(9, 3), UDim2.fromOffset(14, 4), tint, 1, black)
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
top.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
top.BackgroundTransparency = 0
top.Parent = gui
corner(top, 12)


local nextLabel = Instance.new("TextLabel")
nextLabel.Name = "Next"
nextLabel.BackgroundTransparency = 1
nextLabel.Position = UDim2.fromOffset(H.Edge,0)
nextLabel.Size = UDim2.new(1,-2*H.Edge,1,0)
nextLabel.Font = Enum.Font.BuilderSansBold
nextLabel.TextSize = H.Font
-- Pass 200: the strip is the top centre item, one line, and it cuts its own text rather than
-- running under the corner groups.
nextLabel.TextXAlignment = Enum.TextXAlignment.Center
nextLabel.TextWrapped = false
nextLabel.TextTruncate = Enum.TextTruncate.AtEnd
nextLabel.TextColor3 = Color3.fromRGB(255, 255, 255)
nextLabel.Text = "NEXT: TIMBER WORKINGS 0/0"
nextLabel.Parent = top

local pickChip = Instance.new("TextButton")
pickChip.Name = "PickaxeChip"
pickChip.BackgroundColor3 = Color3.fromRGB(60,44,20)
pickChip.TextColor3 = Color3.fromRGB(255,232,180)
pickChip.Font = Enum.Font.BuilderSansBold
pickChip.TextSize = H.Font
pickChip.Parent = gui
corner(pickChip,H.MIN_TOUCH/2)
pickChip.Activated:Connect(function()
	if _G.HG_openCards then _G.HG_openCards(true) end
end)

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

-- Only replace the visual for actual mining prompts. Roblox still decides
-- range, visibility, ownership, key bindings and when the hold completes.
local prompts=game:GetService("ProximityPromptService")
local input=game:GetService("UserInputService")
local mine=Instance.new("TextButton")
mine.Name="MinePrompt"
mine.Font=Enum.Font.BuilderSansBold
mine.TextSize=H.Font
mine.TextColor3=Color3.fromRGB(255,228,164)
mine.BackgroundColor3=Color3.fromRGB(56,42,22)
mine.Visible=false
mine.Parent=gui
corner(mine,H.Radius)

local selected,changed,press,held
local function finish()
	local prompt=held
	press,held=nil,nil
	if prompt and prompt.Parent then prompt:InputHoldEnd() end
end
local function refreshMine()
	local show=selected~=nil and selected.Parent~=nil and not playerGui:GetAttribute("EdgeMenu")
	if show then
		local object=selected.ObjectText:gsub("^Node ","")
		local tier,index=object:match("^(T%d+)%s*(%d+)$")
		local name=if tier then tier.."-"..index else object:match("^%S+") or ""
		local remaining=selected.ActionText:match("%d+")
		local action=if remaining then "Mine "..remaining else selected.ActionText
		local key=if input.TouchEnabled then "" else selected.KeyboardKeyCode.Name.." "
		local caption=key..action
		local maxWidth=H.MineWidth-H.Edge
		local function fits(t)
			return game.TextService:GetTextSize(t,H.Font,mine.Font,Vector2.new(math.huge,math.huge)).X<=maxWidth
		end
		if not fits(caption) then caption=action end
		if not fits(name) then name="Ore" end
		mine.Text=name.."\n"..caption
	else
		finish()
	end
	mine.Visible=show
	playerGui:SetAttribute("MineShown",show)
end
local function selectPrompt(prompt)
	finish()
	if changed then changed:Disconnect() changed=nil end
	selected=prompt
	if selected then changed=selected:GetPropertyChangedSignal("ActionText"):Connect(refreshMine) end
	refreshMine()
end
local function isOre(v)
	return v:IsA("ProximityPrompt") and v.Parent
		and (v.ObjectText:match("^Node ") or v.Parent.Name:match("^Node_") or v.Parent.Name:match("^Seam_"))
		and (v.ActionText:match("^Mine") or v.ActionText=="Spent")
end
local function styleOre(v)
	if isOre(v) then v.Style=Enum.ProximityPromptStyle.Custom end
end
prompts.PromptShown:Connect(function(prompt)
	if isOre(prompt) then
		styleOre(prompt)
		selectPrompt(prompt)
	end
end)
prompts.PromptHidden:Connect(function(prompt)
	if prompt==selected then selectPrompt(nil) end
end)
workspace.DescendantAdded:Connect(styleOre)
for _,v in workspace:GetDescendants() do styleOre(v) end
playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(refreshMine)
mine.InputBegan:Connect(function(event)
	if not selected or held or not mine.Visible or not selected.ClickablePrompt then return end
	if event.UserInputType==Enum.UserInputType.Touch or event.UserInputType==Enum.UserInputType.MouseButton1 then
		press,held=event,selected
		held:InputHoldBegin()
	end
end)
input.InputEnded:Connect(function(event)
	if event==press or (press and event.UserInputType==Enum.UserInputType.MouseButton1 and press.UserInputType==event.UserInputType) then finish() end
end)
input.WindowFocusReleased:Connect(finish)

local currentLayout
local function placeRow(p)
	currentLayout=p
	H.place(mine,p.mine)
	nextLabel.Size=UDim2.new(1,-2*H.Edge,1,0)
	H.pinCentre(top,p.top)
	H.pinRight(pickChip,p.pick,p.w)
	H.place(row,p.bar.row)
	for i,btn in buttons do
		local r=p.bar.buttons[i]
		btn.Size=UDim2.fromOffset(r.w,r.h)
		btn.Position=UDim2.fromOffset(r.x-p.bar.row.x,r.y-p.bar.row.y)
	end
end

for i, name in ipairs(BUTTONS) do
	local tint = ({
		BAG = Color3.fromRGB(210, 170, 110),
		GEMS = Color3.fromRGB(140, 235, 200),
		PARTY = Color3.fromRGB(150, 190, 240),
		RIDE = Color3.fromRGB(150, 214, 190),
		SHOP = Color3.fromRGB(240, 190, 120),
		SET = Color3.fromRGB(200, 200, 210),
	})[name] or Color3.fromRGB(200, 200, 210)
	local btn = Instance.new("TextButton")
	btn.Name = name
	btn.LayoutOrder = i
	btn.BackgroundColor3 = Color3.fromRGB(16, 19, 24)
	btn.BackgroundTransparency = 0
	btn.Text = ""
	btn.AutoButtonColor = false
	-- no ZIndex here: the icon frames are built at 1, and a higher button would draw over them
	btn.Parent = row
	corner(btn,H.KeyRadius)
	btn.AutoButtonColor = true

	btn:SetAttribute("Soon", false)

	local holder = Instance.new("Frame")
	holder.Name = "IconHolder"
	holder.Size = UDim2.fromOffset(H.ButtonIcon,H.ButtonIcon)
	holder.AnchorPoint = Vector2.new(0.5, 0)
	holder.Position = UDim2.new(0.5,0,0,H.IconTop)
	holder.BackgroundTransparency = 1
	holder.Parent = btn
	local drawn = icon(holder, name, tint)
	Instance.new("UIScale",drawn).Scale=H.FaceScale
	drawn.AnchorPoint=Vector2.new(.5,0)
	drawn.Position = UDim2.fromScale(.5,0)

	-- docs/CARD-UI-SPEC.md: the count or level is 14 px BuilderSansBold, one line ABOVE the label, never in
	-- the same line. It is hidden until a button carries one.
	local count = Instance.new("TextLabel")
	count.Name = "Count"
	count.BackgroundTransparency = 1
	count.AnchorPoint = Vector2.new(0.5, 0)
	count.Position = UDim2.new(.5,0,0,H.BadgeTop)
	count.Size = UDim2.new(1,-H.LabelPad,0,H.BadgeHeight)
	count.Font = Enum.Font.BuilderSansExtraBold
	count.TextSize = H.Font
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
	label.Position = UDim2.new(.5,0,1,-H.LabelBottom)
	label.Size = UDim2.new(1,-H.LabelPad,0,H.Line)
	label.Font = Enum.Font.BuilderSans
	label.TextSize = H.Font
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
	soon.Position = UDim2.new(.5,0,0,H.BadgeTop)
	soon.Size = UDim2.new(1,-H.LabelPad,0,H.BadgeHeight)
	soon.Font = Enum.Font.BuilderSansExtraBold
	soon.TextSize = H.Font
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

-- Roblox draws and places its own jump button on a phone. We must not touch it.
local function jumpLayout()
	local plan=H.plan(H.viewport(gui.AbsoluteSize.X,gui.AbsoluteSize.Y))
	local touch=playerGui:FindFirstChild("TouchGui")
-- Position just the idle thumbstick artwork. Roblox still handles drag input.
	for _,name in {"ThumbstickStart","ThumbstickEnd"} do
		local art=touch and touch:FindFirstChild(name,true)
		if art and art.Parent and art.Position.Y.Scale==1 then
			local r=plan.stick
			local origin=gui.AbsolutePosition-art.Parent.AbsolutePosition
			local side=if name=="ThumbstickStart" then r.w else r.w*H.StickRatio
			art.Size=UDim2.fromOffset(side,side)
			art.Position=UDim2.new(0,origin.X+r.x+r.w/2,1,origin.Y+r.y+r.h/2-art.Parent.AbsoluteSize.Y)
		end
	end
end
H.bind(gui,function(p) placeRow(p) task.defer(jumpLayout) end)
playerGui.DescendantAdded:Connect(function(v)
	if v.Name=="JumpButton" or v.Name=="ThumbstickEnd" then task.defer(jumpLayout) end
end)
jumpLayout()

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
local panelRects = {}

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
	tag.Size = UDim2.fromOffset(H.TagSize,H.TagSize)
	tag.BackgroundColor3 = Color3.fromRGB(255, 255, 255)
	tag.Visible = false
	tag.Parent = tagHolder
	corner(tag, 100)
	stroke(tag, H.Outline, Color3.fromRGB(20, 22, 28))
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
	pickChip.Text = "PICK " .. (ROMAN[math.clamp(pick, 1, 5)] or "I") .. "\nPARTY"

	local nearestDist = math.huge
	local shown = 0
	for _, m in ipairs(seamList) do
		local pos = m:GetPivot().Position
		local d = (pos - origin).Magnitude
		if d < nearestDist then nearestDist = d end
		if d <= TAG_RANGE and not m:GetAttribute("Spent") and shown < H.TagCount then
			local screen = camera:WorldToViewportPoint(pos + Vector3.new(0, 3, 0))
			local tag = tagFor(shown + 1)
			local tierId = m:GetAttribute("SeamTier") or "timber"
			local band = BANDS[tierId] or BANDS.timber
			local box=H.tag(currentLayout,shown)
			if screen.Z>0 and box.x+box.w<=currentLayout.top.x+currentLayout.top.w then
				tag.Size=UDim2.fromOffset(box.w,box.h)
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

	local hint = if nearestDist<=REACH then spot.Text elseif nearestDist<=TAG_RANGE then far.Text else nil
	if panelRects.lastHint~=hint then Notices.push(hint) panelRects.lastHint=hint end
end)
return "SnipeHud built"