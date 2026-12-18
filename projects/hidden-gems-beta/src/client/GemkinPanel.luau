--!nonstrict
-- StarterPlayerScripts/BetaClient/GemkinPanel
-- Pass 168: the Gemkin screen. One button, 128 x 44 px, sits above the bottom row. It opens a panel that
-- lists every Gemkin the player holds: her name, the copies in the bag, her step, and what the next step
-- gives, in plain words. Every step is bought in copies.
-- The screen only asks. The server checks the copies, spends them and keeps the step; this file draws
-- what the server answers and never decides a reward.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local snipe = gui:WaitForChild("SnipeHud", 30)
if not snipe then
	return "GemkinPanel: no SnipeHud"
end

local Shared = ReplicatedStorage:WaitForChild("Shared")
local HudLayout = require(Shared:WaitForChild("HudLayout"))
local CloseButton = require(Shared:WaitForChild("CloseButton"))

local PANEL_W = 296
local PANEL_H = 380
local ROW_H = 124
local TOUCH = 44

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local ink = Color3.fromRGB(246, 240, 230)
local soft = Color3.fromRGB(206, 198, 186)
local mint = Color3.fromRGB(150, 214, 190)
local gold = Color3.fromRGB(186, 146, 84)

local function corner(part, radius)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius or 10)
	c.Parent = part
	return c
end

local function label(parent, name, text, size, colour, font)
	local t = Instance.new("TextLabel")
	t.Name = name
	t.BackgroundTransparency = 1
	t.Font = font or Enum.Font.BuilderSans
	t.TextSize = size
	t.TextColor3 = colour
	t.Text = text
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextYAlignment = Enum.TextYAlignment.Top
	t.TextTruncate = Enum.TextTruncate.AtEnd
	t.Parent = parent
	return t
end

local function percent(x)
	return math.floor(finiteNumber(x, 0) * 100 + 0.5)
end

local function gemkinRows(answer)
	local rows = {}
	if type(answer) ~= "table" or type(answer.gemkin) ~= "table" then
		return rows
	end
	for _, entry in ipairs(answer.gemkin) do
		if type(entry) == "table" then
			table.insert(rows, entry)
		end
	end
	return rows
end

-- ---------------------------------------------------------------- the button
local button = Instance.new("TextButton")
button.Name = "GEMKIN"
button.BackgroundColor3 = Color3.fromRGB(16, 19, 24)
button.BackgroundTransparency = 0
button.AutoButtonColor = false
button.Text = "GEMKIN"
button.Font = Enum.Font.BuilderSansBold
button.TextSize = 12
button.TextScaled = false
button.TextColor3 = mint
button.Size = UDim2.fromOffset(128, TOUCH)
button.Visible=false -- Gemkin is reached from FieldBag
button.Parent = snipe
corner(button, 12)
local ring = Instance.new("UIStroke")
ring.Color = gold
ring.Thickness = 1.2
ring.Parent = button

-- The button stands in the band the layout keeps clear: above the talk box (TALK_H plus TALK_GAP), below
-- the guide card and clear of the bottom row. On a 360 x 640 phone that band is about y 405, and no HUD
-- panel, talk box or row covers it.
local function placeButton()
	local size = snipe.AbsoluteSize
	local vp = HudLayout.viewport(size.X, size.Y)
	local bar = HudLayout.bottomBar(vp)
	local gp = HudLayout.guidePanel(vp)
	local y = bar.row.y - HudLayout.TALK_GAP - HudLayout.TALK_H - HudLayout.TALK_GAP - TOUCH
	-- a short landscape window drops the guide card into that band; the button then stands above the card
	if HudLayout.crosses(HudLayout.rect(HudLayout.MARGIN, y, 128, TOUCH), gp) then
		y = gp.y - HudLayout.TALK_GAP - TOUCH
	end
	button.Position = UDim2.fromOffset(HudLayout.MARGIN, math.max(HudLayout.MARGIN, y))
end

-- ---------------------------------------------------------------- the panel
local panel = Instance.new("Frame")
panel.Name = "HG_Gemkin"
panel.AnchorPoint = Vector2.new(0.5, 0.5)
panel.Position = UDim2.fromScale(0.5, 0.5)
panel.Size = UDim2.fromOffset(PANEL_W, PANEL_H)
panel.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
panel.BorderSizePixel = 0
panel.Visible = false
panel.Parent = snipe
corner(panel, 12)
local frameRing = Instance.new("UIStroke")
frameRing.Color = gold
frameRing.Parent = panel

local title = label(panel, "Title", "GEMKIN", 16, ink, Enum.Font.BuilderSansBold)
title.Position = UDim2.fromOffset(14, 8)
title.Size = UDim2.new(1, -140, 0, 22)

local note = label(panel, "Note", "Reading your Gemkin…", 12, soft)
note.Position = UDim2.fromOffset(14, 32)
note.Size = UDim2.new(1, -28, 0, 16)

local list = Instance.new("ScrollingFrame")
list.Name = "List"
list.BackgroundTransparency = 1
list.BorderSizePixel = 0
list.ClipsDescendants = true
list.Position = UDim2.fromOffset(14, 52)
list.Size = UDim2.new(1, -28, 1, -64)
list.ScrollBarThickness = 6
list.ScrollBarImageColor3 = gold
list.CanvasSize = UDim2.new()
list.AutomaticCanvasSize = Enum.AutomaticSize.Y
list.Parent = panel
local stack = Instance.new("UIListLayout")
stack.SortOrder = Enum.SortOrder.LayoutOrder
stack.Padding = UDim.new(0, 8)
stack.Parent = list

local close = CloseButton.make(panel)

local busy = false
local focus = nil

local function fitPanel()
	local camera = workspace.CurrentCamera
	local vw = finiteNumber(camera and camera.ViewportSize.X, 320)
	local vh = finiteNumber(camera and camera.ViewportSize.Y, 720)
	local width = math.min(PANEL_W, math.max(240, vw - 24))
	panel.Size = UDim2.fromOffset(width, math.min(PANEL_H, math.max(220, vh - 16)))
end

-- At boot the shop publishes its remotes a moment after the player arrives, so the screen waits for
-- the folder instead of telling the player it is missing.
local function ask(id)
	local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes") or ReplicatedStorage:WaitForChild("ShopRemotes", 6)
	local fn = remotes and (remotes:FindFirstChild("Gemkin") or remotes:WaitForChild("Gemkin", 6))
	if not fn then
		return nil, "The Gemkin list is not up yet"
	end
	local ok, answer = pcall(function()
		return fn:InvokeServer(id)
	end)
	if not ok or type(answer) ~= "table" then
		return nil, "Try again in a moment"
	end
	return answer
end

local function draw(answer)
	if type(answer) ~= "table" then return end
	for _, child in ipairs(list:GetChildren()) do
		if child ~= stack then
			child:Destroy()
		end
	end
	local rows = gemkinRows(answer)
	local focusIndex = nil
	if #rows == 0 then
		local empty = label(list, "Empty", "No Gemkin yet. Break a seam to find a copy.", 12, soft)
		empty.Size = UDim2.new(1, -6, 0, 34)
		empty.TextWrapped = true
		return
	end
	for index, entry in ipairs(rows) do
		local entryId = type(entry.id) == "string" and entry.id or ""
		if focus and entryId == focus then
			focusIndex = index
		end
		local copies = math.floor(finiteNumber(entry.copies or 0, 0))
		local level = math.floor(finiteNumber(entry.level or 0, 0))
		local maxLevel = math.floor(finiteNumber(entry.maxLevel or 0, 0))
		local cost = entry.cost ~= nil and math.floor(finiteNumber(entry.cost, 0)) or nil
		local canUpgrade = entry.canUpgrade == true and cost ~= nil
		local row = Instance.new("Frame")
		row.Name = tostring(entry.id or "")
		row.LayoutOrder = index
		row.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
		row.BorderSizePixel = 0
		row.Size = UDim2.new(1, -6, 0, ROW_H)
		row.Parent = list
		corner(row, 10)

		local name = label(row, "Name", tostring(entry.name or ""), 16, ink, Enum.Font.BuilderSansBold)
		name.Position = UDim2.fromOffset(10, 4)
		name.Size = UDim2.new(1, -20, 0, 20)

		local held = label(row, "Held", string.format("%d copies  ·  step %d of %d",
			copies, level, maxLevel), 12, soft)
		held.Position = UDim2.fromOffset(10, 24)
		held.Size = UDim2.new(1, -20, 0, 16)

		local gain = label(row, "Gain", "", 12, mint)
		gain.TextWrapped = true
		gain.Position = UDim2.fromOffset(10, 40)
		gain.Size = UDim2.new(1, -20, 0, 32)
		if cost then
			gain.Text = string.format("Next step: %d copies, for +%d%% mining share and a %d%% shorter seam wait",
				cost, percent(finiteNumber(entry.shareStep or 0, 0)), percent(finiteNumber(entry.refillStep or 0, 0)))
		else
			gain.Text = string.format("Top step: +%d%% mining share, seam wait %d%% shorter",
				percent(finiteNumber(entry.share or 0, 0)), percent(finiteNumber(entry.refill or 0, 0)))
		end

		local action = Instance.new("TextButton")
		action.Name = "Upgrade"
		action.BackgroundColor3 = if canUpgrade then gold else Color3.fromRGB(44, 48, 56)
		action.AutoButtonColor = false
		action.TextSize = 13
		action.TextScaled = false
		action.Font = Enum.Font.BuilderSansBold
		action.TextColor3 = if canUpgrade then Color3.fromRGB(24, 20, 16) else soft
		action.Text = if cost == nil then "TOP STEP"
			elseif canUpgrade then "UPGRADE"
			else string.format("NEED %d MORE", cost - copies)
		action.Position = UDim2.fromOffset(10, 76)
		action.Size = UDim2.new(1, -20, 0, TOUCH)
		action.Parent = row
		corner(action, 10)

		if canUpgrade then
			action.Activated:Connect(function()
				if busy then return end
				busy = true
				action.Text = "ASKING…"
				local answer2, why = ask(entryId)
				busy = false
				if not answer2 then
					note.Text = why
					action.Text = "UPGRADE"
					return
				end
				focus = entryId
				draw(answer2)
				note.Text = type(answer2.line) == "string" and answer2.line or ""
				print(string.format("[Gemkin] %s -> %s", entryId, tostring(answer2.line)))
			end)
		end
	end
	if focusIndex then
		local targetY = (focusIndex - 1) * (ROW_H + 8)
		task.defer(function()
			if list.Parent then
				list.CanvasPosition = Vector2.new(0, targetY)
			end
		end)
	end
end

local function closePanel()
	panel.Visible = false
	_G.HG_gemkinOpen = false
	if gui:GetAttribute("EdgeMenu") == "GEMKIN" then
		gui:SetAttribute("EdgeMenu", nil)
	end
end

local function openPanel(id)
	focus = type(id) == "string" and id or nil
	fitPanel()
	panel.Visible = true
	_G.HG_gemkinOpen = true
	gui:SetAttribute("EdgeMenu", "GEMKIN")
	note.Text = "Reading your Gemkin…"
	local answer, why = ask(nil)
	if not answer then
		note.Text = why
		return
	end
	draw(answer)
	note.Text = type(answer.line) == "string" and answer.line or string.format("%d Gemkin in your bag", #gemkinRows(answer))
end

close.Activated:Connect(closePanel)
button.Activated:Connect(function()
	if panel.Visible then
		closePanel()
	else
		openPanel()
	end
end)

_G.HG_openGemkin = openPanel
_G.HG_closeGemkin = closePanel

placeButton()
snipe:GetPropertyChangedSignal("AbsoluteSize"):Connect(placeButton)
task.defer(function()
	task.wait(1)
	placeButton()
end)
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
		viewportConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
			placeButton()
			if panel.Visible then
				fitPanel()
			end
		end)
	end
	placeButton()
	if panel.Visible then
		fitPanel()
	end
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()
print("[Gemkin] button ready above the bottom row, panel hidden")
return "GemkinPanel ready"
