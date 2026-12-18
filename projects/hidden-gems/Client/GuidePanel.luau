--!nonstrict
-- StarterPlayerScripts/BetaClient/GuidePanel
-- Pass 184: the guidebook screen and its HUD button.
-- One page a floor, read from Shared/GemkinGuidebook, which reads Shared/GemkinPools: no girl, ore kind or weight is
-- written here. Floor 0 and floor 1 are free; the floor 2 page is bought once for Shards, and the server holds that.
-- The panel is built like the bag: the same 12 px corner, the same dark stone card, the same 100 x 26 close
-- button, the same 16 px title and 12 px note, and the same width rule (340 px, or the screen less 12 px each side).
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local snipe = gui:WaitForChild("SnipeHud", 30)
if not snipe then
	return "GuidePanel: no SnipeHud"
end

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Guidebook = require(Shared:WaitForChild("GemkinGuidebook"))
local Config = require(Shared:WaitForChild("Config"))
local HudLayout = require(Shared:WaitForChild("HudLayout"))
local CloseButton = require(Shared:WaitForChild("CloseButton"))

local TOUCH = 44
local TAB_H = 44
local ROW_H = 44
local HEAD_H = 20
local PAD = 14

local ink = Color3.fromRGB(246, 240, 230)
local soft = Color3.fromRGB(206, 198, 186)
local mint = Color3.fromRGB(150, 214, 190)
local gold = Color3.fromRGB(186, 146, 84)
local stone = Color3.fromRGB(18, 20, 26)
local tile = Color3.fromRGB(26, 22, 26)
-- PASS 185: the words are a girl's share of her row, not a rarity: frequent, occasional, scarce, exceptional
local WORD_INK = { frequent = soft, occasional = ink, scarce = mint, exceptional = gold }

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
	t.TextYAlignment = Enum.TextYAlignment.Center
	t.TextTruncate = Enum.TextTruncate.AtEnd
	t.Parent = parent
	return t
end
-- ---------------------------------------------------------------- the HUD button
-- It sits in the band the layout keeps clear: 12 px from the left edge, above the talk box band, below the guide
-- card, and clear of the bottom row. The same band and the same formula the Gemkin button uses.
local button = Instance.new("TextButton")
button.Name = "GUIDE"
button.BackgroundColor3 = Color3.fromRGB(16, 19, 24)
button.AutoButtonColor = false
button.Text = "GUIDE"
button.Font = Enum.Font.BuilderSansBold
button.TextSize = 12
button.TextScaled = false
button.TextColor3 = mint
button.Size = UDim2.fromOffset(128, TOUCH)
button.Parent = snipe
corner(button, 12)
local ring = Instance.new("UIStroke")
ring.Color = gold
ring.Thickness = 1.2
ring.Parent = button

local function placeButton()
	local size = snipe.AbsoluteSize
	local vp = HudLayout.viewport(size.X, size.Y)
	local bar = HudLayout.bottomBar(vp)
	local gp = HudLayout.guidePanel(vp)
	local y = bar.row.y - HudLayout.TALK_GAP - HudLayout.TALK_H - HudLayout.TALK_GAP - TOUCH
	if HudLayout.crosses(HudLayout.rect(HudLayout.MARGIN, y, 128, TOUCH), gp) then
		y = gp.y - HudLayout.TALK_GAP - TOUCH
	end
	button.Position = UDim2.fromOffset(HudLayout.MARGIN, math.max(HudLayout.MARGIN, y))
end

-- ---------------------------------------------------------------- the panel
local panel = Instance.new("Frame")
panel.Name = "HG_Guidebook"
panel.AnchorPoint = Vector2.new(0.5, 0.5)
panel.Position = UDim2.fromScale(0.5, 0.5)
panel.BackgroundColor3 = stone
panel.BorderSizePixel = 0
panel.Visible = false
panel.Parent = snipe
corner(panel, 12)
local panelRing = Instance.new("UIStroke")
panelRing.Color = gold
panelRing.Parent = panel

local title = label(panel, "Title", "GUIDEBOOK", 16, ink, Enum.Font.BuilderSansBold)
title.Position = UDim2.fromOffset(PAD, 6)
title.Size = UDim2.new(1, -(PAD + 116), 0, 24)

local note = label(panel, "Note", "Reading the guidebook...", 12, soft)
note.Position = UDim2.fromOffset(PAD, 30)
note.Size = UDim2.new(1, -2 * PAD, 0, 16)

local tabs = Instance.new("Frame")
tabs.Name = "Pages"
tabs.BackgroundTransparency = 1
tabs.Position = UDim2.fromOffset(PAD, 50)
tabs.Size = UDim2.new(1, -2 * PAD, 0, TAB_H)
tabs.Parent = panel

local list = Instance.new("ScrollingFrame")
list.Name = "List"
list.BackgroundTransparency = 1
list.BorderSizePixel = 0
list.Position = UDim2.fromOffset(PAD, 50 + TAB_H + 6)
list.Size = UDim2.new(1, -2 * PAD, 1, -(50 + TAB_H + 6 + PAD))
list.ScrollBarThickness = 6
list.ScrollBarImageColor3 = gold
list.CanvasSize = UDim2.new()
list.AutomaticCanvasSize = Enum.AutomaticSize.Y
list.ScrollingDirection = Enum.ScrollingDirection.Y
list.Parent = panel
local stack = Instance.new("UIListLayout")
stack.SortOrder = Enum.SortOrder.LayoutOrder
stack.Padding = UDim.new(0, 6)
stack.Parent = list

local close = CloseButton.make(panel)
local state, page = nil, nil
local tabButtons = {}
local busy = false
local draw, openPanel, closePanel, buyFloor

-- one tab a page, in the order GemkinGuidebook gives the floors
for _, floor in ipairs(Guidebook.floorOrder) do
	local tab = Instance.new("TextButton")
	tab.Name = "Page" .. floor
	tab.BackgroundColor3 = tile
	tab.AutoButtonColor = false
	tab.Font = Enum.Font.BuilderSansBold
	tab.TextSize = 12
	tab.TextScaled = false
	tab.TextColor3 = ink
	tab.Text = string.format("FLOOR %d", floor)
	tab.Parent = tabs
	corner(tab, 10)
	tab.Activated:Connect(function()
		page = floor
		draw()
	end)
	table.insert(tabButtons, { floor = floor, button = tab })
end
page = Guidebook.floorOrder[1] or 0

-- the panel fits a phone: the bag's width rule, and at most 72 per cent of the screen height
local function finiteNumber(value, fallback)
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return fallback
end

local function fit()
	local viewport = workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize or Vector2.new(360, 640)
	local w = math.max(finiteNumber(viewport.X, 360), finiteNumber(snipe.AbsoluteSize.X, 0))
	local h = math.max(finiteNumber(viewport.Y, 640), finiteNumber(snipe.AbsoluteSize.Y, 0))
	panel.Size = UDim2.fromOffset(HudLayout.bagWidth(w), math.clamp(math.floor(h * 0.72), 250, 380))
	local n = math.max(1, #tabButtons)
	for index, entry in ipairs(tabButtons) do
		entry.button.Size = UDim2.new(1 / n, -5, 1, 0)
		entry.button.Position = UDim2.new((index - 1) / n, (index - 1) * 2, 0, 0)
	end
end

local function ask(action, floor)
	local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes") or ReplicatedStorage:WaitForChild("ShopRemotes", 6)
	local fn = remotes and (remotes:FindFirstChild("Guide") or remotes:WaitForChild("Guide", 6))
	if not fn then
		return nil, "The guidebook is not up yet"
	end
	local ok, answer = pcall(function()
		return fn:InvokeServer(action, floor)
	end)
	if not ok or type(answer) ~= "table" or type(answer.state) ~= "table" then
		return nil, "Try again in a moment"
	end
	return answer
end

local function pageState(floor)
	local pages = state and state.pages
	if type(pages) ~= "table" then
		return nil
	end
	for _, entry in ipairs(pages) do
		if type(entry) == "table" and entry.id == floor then
			return entry
		end
	end
	return nil
end

local function clear()
	for _, child in ipairs(list:GetChildren()) do
		if child ~= stack then
			child:Destroy()
		end
	end
end
local function wordColour(word)
	return WORD_INK[string.lower(tostring(word or ""))] or soft
end

-- The page. Rows are built here, once for each open or page change, never every frame.
draw = function()
	clear()
	list.CanvasPosition = Vector2.zero
	local data = Guidebook.floors[page]
	if not data then
		note.Text = "The guidebook has no page for that floor"
		return
	end
	local live = pageState(page)
	local unlocked = if live then live.unlocked == true else data.free == true
	for _, entry in ipairs(tabButtons) do
		local entryLive = pageState(entry.floor)
		local open = if entryLive then entryLive.unlocked == true else Guidebook.isFree(entry.floor)
		local on = entry.floor == page
		entry.button.BackgroundColor3 = if on then gold else tile
		entry.button.TextColor3 = if on then Color3.fromRGB(24, 20, 16) else ink
		entry.button.Text = string.format("FLOOR %d%s", entry.floor, if open then "" else "  LOCKED")
	end
	local shards = state and state.shards or 0
	if type(shards) ~= "number" or shards ~= shards or shards == math.huge or shards == -math.huge then
		shards = 0
	end
	if not unlocked then
		note.Text = string.format("Locked. %d Shards opens floor %d for good.", data.price, page)
		local head = label(list, "Locked", data.name, 16, ink, Enum.Font.BuilderSansBold)
		head.LayoutOrder = 1
		head.Size = UDim2.new(1, -6, 0, 24)
		local price = label(list, "Price", string.format("%d Shards", data.price), 14, gold, Enum.Font.BuilderSansBold)
		price.LayoutOrder = 2
		price.Size = UDim2.new(1, -6, 0, 20)
		local short = (data.price or 0) - shards
		if short > 0 then
			local wait = Instance.new("TextLabel")
			wait.Name = "Short"
			wait.LayoutOrder = 3
			wait.BackgroundColor3 = Color3.fromRGB(44, 48, 56)
			wait.BorderSizePixel = 0
			wait.Font = Enum.Font.BuilderSansBold
			wait.TextSize = 13
			wait.TextScaled = false
			wait.TextColor3 = soft
			wait.Text = string.format("NOT ENOUGH  -  %d MORE", short)
			wait.Size = UDim2.new(1, -6, 0, TOUCH)
			wait.Parent = list
			corner(wait, 10)
		else
			local buy = Instance.new("TextButton")
			buy.Name = "Buy"
			buy.LayoutOrder = 3
			buy.BackgroundColor3 = gold
			buy.AutoButtonColor = false
			buy.Font = Enum.Font.BuilderSansBold
			buy.TextSize = 13
			buy.TextScaled = false
			buy.TextColor3 = Color3.fromRGB(24, 20, 16)
			buy.Text = string.format("UNLOCK FOR %d SHARDS", data.price)
			buy.Size = UDim2.new(1, -6, 0, TOUCH)
			buy.Parent = list
			corner(buy, 10)
			buy.Activated:Connect(function()
				buyFloor(page)
			end)
		end
		return
	end
	if data.free then
		note.Text = string.format("%d Shards  -  free page, tap a girl you hold for her card", shards)
	else
		note.Text = string.format("%d Shards  -  this page is yours, tap a girl you hold for her card", shards)
	end
	local order = 0
	for _, row in ipairs(data.rows) do
		order += 1
		local grade = Config.gradeNames[row.tier] or tostring(row.tier)
		local head = label(list, "Kind", string.format("%s  -  grade %s", tostring(row.kind), tostring(grade)), 12, gold, Enum.Font.BuilderSansBold)
		head.LayoutOrder = order
		head.Size = UDim2.new(1, -6, 0, HEAD_H)
		for _, girl in ipairs(row.girls) do
			order += 1
			local chips = state and state.chips
			local chipData = nil
			if type(chips) ~= "table" then
				chips = nil
			else
				chipData = chips[girl.id]
			end
			local chipOk = false
			local chipR, chipG, chipB = 0, 0, 0
			if type(chipData) == "table" then
				chipR, chipG, chipB = tonumber(chipData[1]), tonumber(chipData[2]), tonumber(chipData[3])
				chipOk = chipR ~= nil and chipG ~= nil and chipB ~= nil
					and chipR == chipR and chipG == chipG and chipB == chipB
					and chipR ~= math.huge and chipR ~= -math.huge
					and chipG ~= math.huge and chipG ~= -math.huge
					and chipB ~= math.huge and chipB ~= -math.huge
			end
			local owned = state and state.owned
			local held = type(owned) == "table" and owned[girl.id] == true
			local cell = Instance.new("TextButton")
			cell.Name = girl.id
			cell.LayoutOrder = order
			cell.BackgroundColor3 = tile
			cell.AutoButtonColor = false
			cell.Text = ""
			cell.Size = UDim2.new(1, -6, 0, ROW_H)
			cell.Parent = list
			corner(cell, 10)
			local chip = Instance.new("Frame")
			chip.Name = "Chip"
			chip.BorderSizePixel = 0
			chip.Size = UDim2.fromOffset(12, 12)
			chip.Position = UDim2.fromOffset(10, (ROW_H - 12) / 2)
			chip.BackgroundColor3 = if chipOk then Color3.fromRGB(chipR, chipG, chipB) else soft
			chip.Parent = cell
			corner(chip, 6)
			local name = label(cell, "Name", tostring(girl.name), 14, ink, Enum.Font.BuilderSansBold)
			name.Position = UDim2.fromOffset(30, 0)
			name.Size = UDim2.new(1, -116, 1, 0)
			local word = label(cell, "Word", tostring(girl.word), 12, wordColour(girl.word))
			word.Position = UDim2.new(1, -82, 0, 0)
			word.Size = UDim2.fromOffset(74, ROW_H)
			word.TextXAlignment = Enum.TextXAlignment.Right
			if held and _G.HG_openGemkin then
				cell.Activated:Connect(function()
					closePanel()
					_G.HG_openGemkin(girl.id)
				end)
			end
		end
	end
end
buyFloor = function(floor)
	if busy then
		return
	end
	busy = true
	note.Text = "Asking the server..."
	local answer, why = ask("buy", floor)
	busy = false
	if not answer then
		note.Text = why
		return
	end
	state = answer.state
	page = floor
	draw()
	note.Text = tostring(answer.line or "Unlocked")
end

closePanel = function()
	panel.Visible = false
	_G.HG_guideOpen = false
	if gui:GetAttribute("EdgeMenu") == "GUIDE" then
		gui:SetAttribute("EdgeMenu", nil)
	end
end

local function validFloor(value): number?
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) then
		return nil
	end
	if Guidebook.floors[n] == nil then
		return nil
	end
	return n
end

openPanel = function(floor)
	if _G.HG_closePanels then
		_G.HG_closePanels()
	end
	if _G.HG_bagOpen and _G.HG_openBag then
		_G.HG_openBag()
	end
	gui:SetAttribute("EdgeMenu", "GUIDE")
	local wanted = validFloor(floor)
	if wanted then
		page = wanted
	end
	fit()
	panel.Visible = true
	_G.HG_guideOpen = true
	note.Text = "Reading the guidebook..."
	local answer, why = ask(nil, nil)
	if answer then
		state = answer.state
	else
		note.Text = why
	end
	draw()
end

local function syncEdge()
	local edge = gui:GetAttribute("EdgeMenu")
	local hide = type(edge) == "string" and edge ~= "" and edge ~= "GUIDE"
	button.Visible = not hide
	if hide then
		panel.Visible = false
		_G.HG_guideOpen = false
	end
end
gui:GetAttributeChangedSignal("EdgeMenu"):Connect(syncEdge)
task.defer(syncEdge)
close.Activated:Connect(closePanel)
button.Activated:Connect(function()
	if panel.Visible then
		closePanel()
	else
		openPanel()
	end
end)

-- a test, or another panel, opens or closes the guidebook through a player attribute: the same path a tap takes
player:GetAttributeChangedSignal("HG_OpenGuide"):Connect(function()
	local open = player:GetAttribute("HG_OpenGuide")
	if type(open) == "number" then
		local wanted = validFloor(open)
		if wanted then
			openPanel(wanted)
		end
	elseif open == true then
		openPanel()
	elseif open == false then
		closePanel()
	end
end)

_G.HG_openGuide = openPanel
_G.HG_closeGuide = closePanel

fit()
placeButton()
snipe:GetPropertyChangedSignal("AbsoluteSize"):Connect(placeButton)
local boundCamera = nil
local guideViewportConn = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if camera == boundCamera then
		return
	end
	if guideViewportConn then
		guideViewportConn:Disconnect()
		guideViewportConn = nil
	end
	boundCamera = camera
	if camera then
		guideViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
			fit()
			placeButton()
		end)
	end
	fit()
	placeButton()
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()
task.defer(function()
	task.wait(1)
	fit()
	placeButton()
end)
print("[Guide] button ready in the clear band, panel hidden")
return "GuidePanel ready"
