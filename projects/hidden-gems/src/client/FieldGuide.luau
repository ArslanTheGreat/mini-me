--!strict
-- v55 Field Guide and wayfarer conversation UI.
--
-- Everything here is presentation. The server owns the discovery set, quest state and
-- reward; this module reads replicated attributes and renders them. The guide is built
-- from UI primitives so it needs no imported image, font or layout asset.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Discoveries = require(Shared:WaitForChild("Discoveries"))
local Mythicals = require(Shared:WaitForChild("Mythicals"))
local Wayfarers = require(Shared:WaitForChild("Wayfarers"))

local GOLD = Color3.fromRGB(255, 214, 110)
local CYAN = Color3.fromRGB(80, 225, 245)
local WHITE = Color3.fromRGB(238, 244, 248)
local MUTED = Color3.fromRGB(150, 175, 190)
local PANEL = Color3.fromRGB(9, 14, 24)
local DEEP = Color3.fromRGB(5, 8, 14)

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsFieldGuide"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = false
gui.DisplayOrder = 44
gui.Parent = playerGui

local function viewport(): Vector2
	local camera = workspace.CurrentCamera
	return if camera then camera.ViewportSize else Vector2.new(1280, 720)
end

local function corner(parent: Instance, radius: number): UICorner
	local item = Instance.new("UICorner")
	item.CornerRadius = UDim.new(0, radius)
	item.Parent = parent
	return item
end

local function stroke(parent: Instance, color: Color3, thickness: number, transparency: number): UIStroke
	local item = Instance.new("UIStroke")
	item.Color = color
	item.Thickness = thickness
	item.Transparency = transparency
	item.Parent = parent
	return item
end

local function label(
	parent: Instance,
	text: string,
	position: UDim2,
	size: UDim2,
	color: Color3,
	textSize: number,
	font: Enum.Font
): TextLabel
	local item = Instance.new("TextLabel")
	item.BackgroundTransparency = 1
	item.Position = position
	item.Size = size
	item.Font = font
	item.Text = text
	item.TextColor3 = color
	item.TextSize = textSize
	item.TextXAlignment = Enum.TextXAlignment.Left
	item.TextYAlignment = Enum.TextYAlignment.Top
	item.Parent = parent
	return item
end

local function accent_of(entry: Discoveries.Entry): Color3
	return Color3.fromRGB(entry.color[1], entry.color[2], entry.color[3])
end

local function codex_set(): { [string]: boolean }
	local set: { [string]: boolean } = {}
	local raw = player:GetAttribute("CodexIds")
	if typeof(raw) ~= "string" then
		return set
	end
	for id in string.gmatch(raw, "[^,]+") do
		set[id] = true
	end
	return set
end

local function quest_row(npcId: string): (string, number, number)
	local raw = player:GetAttribute("QuestData")
	if typeof(raw) ~= "string" then
		return "none", 0, 0
	end
	for row in string.gmatch(raw, "[^;]+") do
		local id, status, done, goal = string.match(row, "^([^|]+)|([^|]+)|(%d+)|(%d+)$")
		if id == npcId and status then
			return status, tonumber(done) or 0, tonumber(goal) or 0
		end
	end
	return "none", 0, 0
end

local function number_attr(name: string, fallback: number): number
	local raw = player:GetAttribute(name)
	return if typeof(raw) == "number" then raw else fallback
end

-- ------------------------------------------------------------------ entry button
local openButton = Instance.new("TextButton")
openButton.Name = "FieldGuideButton"
openButton.AnchorPoint = Vector2.new(1, 1)
openButton.Position = UDim2.new(1, -24, 1, -80)
openButton.Size = UDim2.fromOffset(206, 44)
openButton.BackgroundColor3 = PANEL
openButton.BackgroundTransparency = 0.05
openButton.BorderSizePixel = 0
openButton.AutoButtonColor = true
openButton.Font = Enum.Font.GothamBold
openButton.Text = "FIELD GUIDE  0/28"
openButton.TextColor3 = GOLD
openButton.TextSize = 12
openButton.Parent = gui
corner(openButton, 12)
stroke(openButton, GOLD, 1.5, 0.4)
local openGradient = Instance.new("UIGradient")
openGradient.Color = ColorSequence.new({
	ColorSequenceKeypoint.new(0, Color3.fromRGB(34, 38, 42)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(9, 14, 24)),
})
openGradient.Rotation = 90
openGradient.Parent = openButton

local keyHint = label(
	openButton,
	"G",
	UDim2.new(1, -24, 0, 12),
	UDim2.fromOffset(18, 20),
	GOLD,
	12,
	Enum.Font.GothamBold
)
keyHint.TextXAlignment = Enum.TextXAlignment.Center

-- ------------------------------------------------------------------ backdrop
local set_open: (boolean) -> ()

local backdrop = Instance.new("TextButton")
backdrop.Name = "GuideBackdrop"
backdrop.Size = UDim2.fromScale(1, 1)
backdrop.BackgroundColor3 = DEEP
backdrop.BackgroundTransparency = 1
backdrop.BorderSizePixel = 0
backdrop.Text = ""
backdrop.AutoButtonColor = false
backdrop.Visible = false
backdrop.ZIndex = 70
backdrop.Parent = gui
backdrop.Activated:Connect(function()
	-- A click outside the guide closes it. The modal itself sits above this button.
	set_open(false)
end)

-- ------------------------------------------------------------------ guide modal
local modal = Instance.new("Frame")
modal.Name = "GuideModal"
modal.AnchorPoint = Vector2.new(0.5, 0.5)
modal.Position = UDim2.fromScale(0.5, 0.5)
modal.Size = UDim2.fromOffset(800, 540)
modal.BackgroundColor3 = PANEL
modal.BackgroundTransparency = 0.035
modal.BorderSizePixel = 0
modal.Visible = false
modal.Active = true
modal.ZIndex = 72
modal.Parent = gui
corner(modal, 18)
stroke(modal, GOLD, 1.5, 0.3)
local modalGradient = Instance.new("UIGradient")
modalGradient.Color = ColorSequence.new({
	ColorSequenceKeypoint.new(0, Color3.fromRGB(22, 27, 38)),
	ColorSequenceKeypoint.new(0.55, Color3.fromRGB(12, 18, 30)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(8, 12, 20)),
})
modalGradient.Rotation = 115
modalGradient.Parent = modal

local modalScale = Instance.new("UIScale")
modalScale.Parent = modal

local function fit_modal()
	local size = viewport()
	local scale = math.clamp(math.min((size.X - 30) / 800, (size.Y - 30) / 540), 0.42, 1)
	modalScale.Scale = scale
	openButton.Position = UDim2.new(1, -24, 1, if size.X < 660 then -122 else -80)
	openButton.Size = UDim2.fromOffset(if size.X < 660 then 176 else 206, 44)
end
fit_modal()

local closeButton = Instance.new("TextButton")
closeButton.Name = "Close"
closeButton.AnchorPoint = Vector2.new(1, 0)
closeButton.Position = UDim2.new(1, -16, 0, 12)
closeButton.Size = UDim2.fromOffset(34, 34)
closeButton.BackgroundColor3 = Color3.fromRGB(28, 36, 48)
closeButton.BorderSizePixel = 0
closeButton.Font = Enum.Font.GothamBold
closeButton.Text = "X"
closeButton.TextColor3 = MUTED
closeButton.TextSize = 15
closeButton.ZIndex = 74
closeButton.Parent = modal
corner(closeButton, 8)
closeButton.Activated:Connect(function()
	set_open(false)
end)

local title = label(modal, "FIELD GUIDE", UDim2.fromOffset(24, 16), UDim2.fromOffset(320, 34), WHITE, 27, Enum.Font.GothamBold)
title.ZIndex = 73
local subtitle = label(
	modal,
	"The frontier remembers what you notice.",
	UDim2.fromOffset(26, 52),
	UDim2.fromOffset(440, 18),
	MUTED,
	11,
	Enum.Font.Gotham
)
subtitle.ZIndex = 73
local progress = label(modal, "0 / 28", UDim2.fromOffset(630, 18), UDim2.fromOffset(120, 24), GOLD, 20, Enum.Font.GothamBold)
progress.TextXAlignment = Enum.TextXAlignment.Right
progress.ZIndex = 73
local progressCaption = label(modal, "FIELD NOTES READ", UDim2.fromOffset(562, 45), UDim2.fromOffset(188, 14), MUTED, 9, Enum.Font.Gotham)
progressCaption.TextXAlignment = Enum.TextXAlignment.Right
progressCaption.ZIndex = 73
local divider = Instance.new("Frame")
divider.Position = UDim2.fromOffset(24, 80)
divider.Size = UDim2.new(1, -48, 0, 1)
divider.BackgroundColor3 = Color3.fromRGB(82, 98, 112)
divider.BackgroundTransparency = 0.55
divider.BorderSizePixel = 0
divider.ZIndex = 73
divider.Parent = modal

local left = Instance.new("Frame")
left.Name = "Entries"
left.Position = UDim2.fromOffset(24, 94)
left.Size = UDim2.new(0.58, -30, 1, -116)
left.BackgroundTransparency = 1
left.ZIndex = 73
left.Parent = modal

local right = Instance.new("Frame")
right.Name = "Quests"
right.Position = UDim2.new(0.58, 10, 0, 94)
right.Size = UDim2.new(0.42, -34, 1, -116)
right.BackgroundTransparency = 1
right.ZIndex = 73
right.Parent = modal

local function clear(parent: Instance)
	for _, child in parent:GetChildren() do
		child:Destroy()
	end
end

local function kind_label(kind: Discoveries.Kind): string
	if kind == "landmark" then
		return "LANDMARK"
	elseif kind == "lore" then
		return "LORE"
	elseif kind == "secret" then
		return "SECRET"
	elseif kind == "npc" then
		return "WAYFARER"
	end
	return "MYTHICAL"
end

local function build_entry(parent: Instance, entry: Discoveries.Entry, found: boolean)
	local color = accent_of(entry)
	local row = Instance.new("Frame")
	row.Name = "Entry_" .. entry.id
	row.Size = UDim2.new(1, -12, 0, 72)
	row.BackgroundColor3 = if found then Color3.fromRGB(20, 30, 42) else Color3.fromRGB(14, 20, 30)
	row.BackgroundTransparency = 0.04
	row.BorderSizePixel = 0
	row.ZIndex = 74
	row.Parent = parent
	corner(row, 8)

	local stripe = Instance.new("Frame")
	stripe.Position = UDim2.fromOffset(0, 10)
	stripe.Size = UDim2.fromOffset(3, 52)
	stripe.BackgroundColor3 = if found then color else MUTED
	stripe.BorderSizePixel = 0
	stripe.ZIndex = 75
	stripe.Parent = row
	corner(stripe, 2)

	local diamond = Instance.new("Frame")
	diamond.AnchorPoint = Vector2.new(0.5, 0.5)
	diamond.Position = UDim2.fromOffset(22, 28)
	diamond.Size = UDim2.fromOffset(12, 12)
	diamond.Rotation = 45
	diamond.BackgroundColor3 = if found then color else Color3.fromRGB(56, 70, 84)
	diamond.BorderSizePixel = 0
	diamond.ZIndex = 75
	diamond.Parent = row
	corner(diamond, 2)

	local titleLabel = label(
		row,
		if found then string.upper(entry.name) else "LOCKED FIELD NOTE",
		UDim2.fromOffset(38, 7),
		UDim2.new(1, -110, 0, 18),
		if found then WHITE else MUTED,
		11,
		Enum.Font.GothamBold
	)
	titleLabel.ZIndex = 75

	local meta = label(
		row,
		string.upper(kind_label(entry.kind)) .. "  ·  " .. string.upper(entry.biome),
		UDim2.fromOffset(38, 25),
		UDim2.new(1, -110, 0, 14),
		if found then color else MUTED,
		8,
		Enum.Font.Gotham
	)
	meta.ZIndex = 75

	local body = label(
		row,
		if found then entry.lore else entry.hint,
		UDim2.fromOffset(38, 40),
		UDim2.new(1, -42, 0, 27),
		if found then Color3.fromRGB(206, 218, 226) else Color3.fromRGB(130, 150, 164),
		9,
		Enum.Font.Gotham
	)
	body.TextWrapped = true
	body.ZIndex = 75

	local state = label(
		row,
		if found then "READ" else "UNREAD",
		UDim2.new(1, -74, 0, 8),
		UDim2.fromOffset(60, 14),
		if found then color else MUTED,
		8,
		Enum.Font.GothamBold
	)
	state.TextXAlignment = Enum.TextXAlignment.Right
	state.ZIndex = 75
end

local function section(parent: Instance, text: string, order: number)
	local heading = label(
		parent,
		text,
		UDim2.fromOffset(2, 0),
		UDim2.new(1, -4, 0, 18),
		GOLD,
		9,
		Enum.Font.GothamBold
	)
	heading.LayoutOrder = order
	heading.ZIndex = 74
end

local function build_entries()
	clear(left)
	local scroll = Instance.new("ScrollingFrame")
	scroll.Name = "GuideScroll"
	scroll.Size = UDim2.fromScale(1, 1)
	scroll.BackgroundTransparency = 1
	scroll.BorderSizePixel = 0
	scroll.ScrollBarThickness = 4
	scroll.ScrollBarImageColor3 = GOLD
	scroll.ScrollBarImageTransparency = 0.45
	scroll.CanvasSize = UDim2.new(0, 0, 0, 0)
	scroll.AutomaticCanvasSize = Enum.AutomaticSize.Y
	scroll.ZIndex = 73
	scroll.Parent = left

	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 6)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = scroll

	local found = codex_set()
	local order: { Discoveries.Kind } = { "landmark", "lore", "secret", "npc", "mythical" }
	local orderIndex = 0
	for _, kind in order do
		local entries: { Discoveries.Entry } = {}
		for _, entry in Discoveries.list() do
			if entry.kind == kind then
				table.insert(entries, entry)
			end
		end
		if #entries > 0 then
			orderIndex += 1
			section(scroll, string.upper(kind_label(kind)) .. "S  ·  " .. tostring(#entries), orderIndex)
			for _, entry in entries do
				orderIndex += 1
				local row = Instance.new("Frame")
				row.Name = "Holder_" .. entry.id
				row.BackgroundTransparency = 1
				row.Size = UDim2.new(1, 0, 0, 72)
				row.LayoutOrder = orderIndex
				row.Parent = scroll
				build_entry(row, entry, found[entry.id] == true)
				row.Size = UDim2.new(1, 0, 0, 72)
			end
		end
	end
end

local function quest_card(parent: Instance, npc: Wayfarers.NPC, layoutOrder: number)
	local status, done, goal = quest_row(npc.id)
	local color = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	local card = Instance.new("Frame")
	card.Name = "Quest_" .. npc.id
	card.Size = UDim2.new(1, -8, 0, 92)
	card.BackgroundColor3 = Color3.fromRGB(16, 24, 34)
	card.BackgroundTransparency = 0.04
	card.BorderSizePixel = 0
	card.LayoutOrder = layoutOrder
	card.ZIndex = 74
	card.Parent = parent
	corner(card, 9)
	stroke(card, color, 1, 0.62)

	local name = label(card, npc.name, UDim2.fromOffset(12, 8), UDim2.new(0.55, -12, 0, 16), color, 11, Enum.Font.GothamBold)
	name.ZIndex = 75
	local role = label(card, npc.role, UDim2.fromOffset(12, 26), UDim2.new(1, -24, 0, 14), MUTED, 8, Enum.Font.Gotham)
	role.ZIndex = 75
	role.TextTruncate = Enum.TextTruncate.AtEnd
	local titleText = label(card, npc.quest.title, UDim2.fromOffset(12, 44), UDim2.new(1, -24, 0, 16), WHITE, 10, Enum.Font.GothamBold)
	titleText.ZIndex = 75
	local objective = label(card, npc.quest.objective, UDim2.fromOffset(12, 61), UDim2.new(1, -24, 0, 16), MUTED, 8, Enum.Font.Gotham)
	objective.ZIndex = 75
	objective.TextTruncate = Enum.TextTruncate.AtEnd

	local badgeText = if status == "done" then "COMPLETE" elseif status == "active" then string.format("%d / %d", done, goal) else "AVAILABLE"
	local badge = label(card, badgeText, UDim2.new(1, -88, 0, 9), UDim2.fromOffset(76, 14), if status == "done" then GOLD else color, 8, Enum.Font.GothamBold)
	badge.TextXAlignment = Enum.TextXAlignment.Right
	badge.ZIndex = 75

	local barBack = Instance.new("Frame")
	barBack.Position = UDim2.fromOffset(12, 81)
	barBack.Size = UDim2.new(1, -24, 0, 4)
	barBack.BackgroundColor3 = Color3.fromRGB(42, 54, 66)
	barBack.BorderSizePixel = 0
	barBack.ZIndex = 75
	barBack.Parent = card
	corner(barBack, 2)
	local bar = Instance.new("Frame")
	bar.Size = UDim2.fromScale(if status == "done" then 1 elseif goal > 0 then math.clamp(done / goal, 0, 1) else 0, 1)
	bar.BackgroundColor3 = if status == "done" then GOLD else color
	bar.BorderSizePixel = 0
	bar.ZIndex = 76
	bar.Parent = barBack
	corner(bar, 2)
end

local function mythical_card(parent: Instance, mythical: Mythicals.Mythical, found: boolean, layoutOrder: number)
	local entry = Discoveries.by_id(mythical.discoveryId)
	local color = if entry then accent_of(entry) else Color3.fromRGB(mythical.accent[1], mythical.accent[2], mythical.accent[3])
	local row = Instance.new("Frame")
	row.Name = "Mythical_" .. mythical.id
	row.Size = UDim2.new(1, -8, 0, 48)
	row.BackgroundColor3 = Color3.fromRGB(14, 21, 31)
	row.BackgroundTransparency = 0.06
	row.BorderSizePixel = 0
	row.LayoutOrder = layoutOrder
	row.ZIndex = 74
	row.Parent = parent
	corner(row, 8)

	local gem = Instance.new("Frame")
	gem.AnchorPoint = Vector2.new(0.5, 0.5)
	gem.Position = UDim2.fromOffset(18, 24)
	gem.Size = UDim2.fromOffset(14, 14)
	gem.Rotation = 45
	gem.BackgroundColor3 = if found then color else Color3.fromRGB(54, 66, 78)
	gem.BorderSizePixel = 0
	gem.ZIndex = 75
	gem.Parent = row
	corner(gem, 2)
	local name = label(row, mythical.name, UDim2.fromOffset(34, 7), UDim2.new(1, -46, 0, 15), if found then WHITE else MUTED, 10, Enum.Font.GothamBold)
	name.ZIndex = 75
	local hint = label(
		row,
		if found and entry then entry.lore else (entry and entry.hint or "Unseen"),
		UDim2.fromOffset(34, 23),
		UDim2.new(1, -42, 0, 20),
		if found then color else MUTED,
		8,
		Enum.Font.Gotham
	)
	hint.TextWrapped = true
	hint.TextTruncate = Enum.TextTruncate.AtEnd
	hint.ZIndex = 75
end

local function build_side()
	clear(right)
	local scroll = Instance.new("ScrollingFrame")
	scroll.Name = "QuestScroll"
	scroll.Size = UDim2.fromScale(1, 1)
	scroll.BackgroundTransparency = 1
	scroll.BorderSizePixel = 0
	scroll.ScrollBarThickness = 3
	scroll.ScrollBarImageColor3 = GOLD
	scroll.AutomaticCanvasSize = Enum.AutomaticSize.Y
	scroll.CanvasSize = UDim2.new(0, 0, 0, 0)
	scroll.ZIndex = 73
	scroll.Parent = right

	local layout = Instance.new("UIListLayout")
	layout.Padding = UDim.new(0, 6)
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Parent = scroll

	local heading = label(scroll, "WAYFARER QUESTS", UDim2.fromOffset(2, 0), UDim2.new(1, -8, 0, 18), GOLD, 9, Enum.Font.GothamBold)
	heading.LayoutOrder = 0
	heading.ZIndex = 74
	local questOrder = 1
	for _, npc in Wayfarers.list() do
		quest_card(scroll, npc, questOrder)
		questOrder += 1
	end

	local mythHeading = label(scroll, "MYTHICAL SIGHTINGS", UDim2.fromOffset(2, 0), UDim2.new(1, -8, 0, 18), CYAN, 9, Enum.Font.GothamBold)
	mythHeading.LayoutOrder = 20
	mythHeading.ZIndex = 74
	local found = codex_set()
	for index, mythical in Mythicals.list() do
		mythical_card(scroll, mythical, found[mythical.discoveryId] == true, 21 + index)
	end

	local echoHeading = label(scroll, "ECHOES HEARD", UDim2.fromOffset(2, 0), UDim2.new(1, -8, 0, 18), CYAN, 9, Enum.Font.GothamBold)
	echoHeading.LayoutOrder = 40
	echoHeading.ZIndex = 74
	local echo = label(
		scroll,
		string.format("%d whispers  ·  they return every four minutes", number_attr("EchoCount", 0)),
		UDim2.fromOffset(2, 0),
		UDim2.new(1, -8, 0, 34),
		WHITE,
		9,
		Enum.Font.Gotham
	)
	echo.LayoutOrder = 41
	echo.TextWrapped = true
	echo.ZIndex = 74
end

local function refresh_guide()
	local found = number_attr("CodexFound", 0)
	local all = number_attr("CodexAll", Discoveries.count())
	openButton.Text = string.format("FIELD GUIDE  %d/%d", found, all)
	progress.Text = string.format("%d / %d", found, all)
	progressCaption.Text = if found >= all then "THE AUTHORED GUIDE IS COMPLETE" else "FIELD NOTES READ"
	if modal.Visible then
		build_entries()
		build_side()
	end
end

set_open = function(open: boolean)
	modal.Visible = open
	backdrop.Visible = open
	gui:SetAttribute("GuideOpen", open)
	if open then
		refresh_guide()
		backdrop.BackgroundTransparency = 0.42
		modal.Size = UDim2.fromOffset(760, 512)
		TweenService:Create(modal, TweenInfo.new(0.18, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = UDim2.fromOffset(800, 540),
		}):Play()
	else
		backdrop.BackgroundTransparency = 1
	end
end

openButton.Activated:Connect(function()
	set_open(not modal.Visible)
end)
closeButton.Activated:Connect(function()
	set_open(false)
end)
UserInputService.InputBegan:Connect(function(input, processed)
	if processed then
		return
	end
	if input.KeyCode == Enum.KeyCode.G then
		set_open(not modal.Visible)
	elseif input.KeyCode == Enum.KeyCode.Escape and modal.Visible then
		set_open(false)
	end
end)

-- ------------------------------------------------------------------ quest tracker
local tracker = Instance.new("Frame")
tracker.Name = "FieldQuestTracker"
tracker.AnchorPoint = Vector2.new(0.5, 0)
tracker.Position = UDim2.new(0.5, 0, 1, -122)
tracker.Size = UDim2.fromOffset(360, 38)
tracker.BackgroundColor3 = PANEL
tracker.BackgroundTransparency = 0.1
tracker.BorderSizePixel = 0
tracker.Visible = false
tracker.ZIndex = 18
tracker.Parent = gui
corner(tracker, 10)
local trackerStroke = stroke(tracker, GOLD, 1, 0.35)
local trackerLabel = label(tracker, "", UDim2.fromOffset(14, 9), UDim2.new(1, -28, 0, 20), WHITE, 11, Enum.Font.GothamMedium)
trackerLabel.TextXAlignment = Enum.TextXAlignment.Center
trackerLabel.TextTruncate = Enum.TextTruncate.AtEnd

local function refresh_tracker()
	for _, npc in Wayfarers.list() do
		local status, done, goal = quest_row(npc.id)
		if status == "active" then
			local color = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
			tracker.Visible = true
			trackerStroke.Color = color
			trackerLabel.TextColor3 = color
			trackerLabel.Text = string.format("FIELD NOTE  ·  %s: %s  (%d/%d)", npc.name, npc.quest.title, done, goal)
			return
		end
	end
	tracker.Visible = false
end

-- Keep the quest rail in a bottom band, clear of the centred gem-discovery card and
-- the Cards/Field Guide buttons at the bottom-right. The width leaves room for touch
-- controls on narrow screens instead of spanning the whole viewport.
local function fit_tracker()
	local size = viewport()
	local width = math.max(80, math.min(520, size.X - 400))
	tracker.Size = UDim2.fromOffset(width, 38)
	trackerLabel.TextSize = if width < 240 then 9 else 11
end
fit_tracker()

-- The server publishes five guide attributes in one update. Coalesce their change
-- signals into one rebuild so a discovery never redraws the whole catalogue five times.
local refreshQueued = false
local function queue_refresh()
	if refreshQueued then
		return
	end
	refreshQueued = true
	task.defer(function()
		refreshQueued = false
		refresh_guide()
		refresh_tracker()
	end)
end

-- ------------------------------------------------------------------ discovery reveal
local revealQueue: { string } = {}
local revealActive = false
-- Conversation panels own the centre of the screen. Toasts and echo callouts are
-- suppressed while one is open instead of drawing over the dialogue choices.
local dialogueActive = false
local revealSerial = 0
local activeReveal: Frame? = nil

local function show_next_reveal()
	if revealActive or #revealQueue == 0 then
		return
	end
	local id = table.remove(revealQueue, 1)
	if not id then
		return
	end
	local entry = Discoveries.by_id(id)
	if not entry then
		return
	end
	revealActive = true
	revealSerial += 1
	local serial = revealSerial
	if activeReveal and activeReveal.Parent then
		activeReveal:Destroy()
	end
	local color = accent_of(entry)
	local width = math.clamp(viewport().X - 48, 300, 370)
	local reveal = Instance.new("Frame")
	reveal.Name = "FieldNoteReveal"
	reveal.AnchorPoint = Vector2.new(1, 0.5)
	reveal.Position = UDim2.new(1, 40, 0.53, 0)
	reveal.Size = UDim2.fromOffset(width, 154)
	reveal.BackgroundColor3 = PANEL
	reveal.BackgroundTransparency = 0.04
	reveal.BorderSizePixel = 0
	reveal.ZIndex = 25
	reveal.Parent = gui
	activeReveal = reveal
	corner(reveal, 14)
	stroke(reveal, color, 2, 0.1)

	local wash = Instance.new("UIGradient")
	wash.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, color),
		ColorSequenceKeypoint.new(0.08, Color3.fromRGB(18, 26, 38)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(8, 12, 20)),
	})
	wash.Rotation = 20
	wash.Parent = reveal

	local icon = Instance.new("Frame")
	icon.AnchorPoint = Vector2.new(0.5, 0.5)
	icon.Position = UDim2.fromOffset(40, 51)
	icon.Size = UDim2.fromOffset(38, 38)
	icon.Rotation = 45
	icon.BackgroundColor3 = color
	icon.BorderSizePixel = 0
	icon.ZIndex = 26
	icon.Parent = reveal
	corner(icon, 5)
	local iconInner = Instance.new("Frame")
	iconInner.AnchorPoint = Vector2.new(0.5, 0.5)
	iconInner.Position = UDim2.fromScale(0.5, 0.5)
	iconInner.Size = UDim2.fromOffset(16, 16)
	iconInner.BackgroundColor3 = Color3.fromRGB(14, 22, 32)
	iconInner.BorderSizePixel = 0
	iconInner.ZIndex = 27
	iconInner.Parent = icon
	corner(iconInner, 3)

	local kicker = label(reveal, "FIELD NOTE ADDED  ·  " .. string.upper(entry.biome), UDim2.fromOffset(72, 14), UDim2.new(1, -86, 0, 14), color, 8, Enum.Font.GothamBold)
	kicker.ZIndex = 26
	local titleLabel = label(reveal, string.upper(entry.name), UDim2.fromOffset(72, 31), UDim2.new(1, -86, 0, 34), WHITE, 17, Enum.Font.GothamBold)
	titleLabel.ZIndex = 26
	titleLabel.TextWrapped = true
	local lore = label(reveal, entry.lore, UDim2.fromOffset(72, 68), UDim2.new(1, -86, 0, 42), Color3.fromRGB(210, 222, 230), 9, Enum.Font.Gotham)
	lore.TextWrapped = true
	lore.ZIndex = 26
	local reward = label(reveal, string.format("+%d GEMS", entry.reward), UDim2.fromOffset(72, 118), UDim2.new(1, -86, 0, 18), color, 11, Enum.Font.GothamBold)
	reward.ZIndex = 26

	TweenService:Create(reveal, TweenInfo.new(0.28, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Position = UDim2.new(1, -24, 0.53, 0),
	}):Play()

	task.delay(4.2, function()
		if serial ~= revealSerial then
			return
		end
		local fade = TweenService:Create(reveal, TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
			BackgroundTransparency = 1,
			Position = UDim2.new(1, 20, 0.53, 0),
		})
		fade:Play()
		for _, item in reveal:GetDescendants() do
			if item:IsA("TextLabel") then
				TweenService:Create(item, TweenInfo.new(0.25), { TextTransparency = 1 }):Play()
			elseif item:IsA("Frame") then
				TweenService:Create(item, TweenInfo.new(0.25), { BackgroundTransparency = 1 }):Play()
			end
		end
		fade.Completed:Connect(function()
			if activeReveal == reveal then
				activeReveal = nil
			end
			reveal:Destroy()
			revealActive = false
			show_next_reveal()
		end)
	end)
end

-- A wayfarer meeting is itself a discovery, so the server fires a discovery event just
-- before the dialogue event. The reveal card would sit under the centred conversation on
-- tablet-width screens. When a conversation opens, retire any reveal rather than stacking
-- two panels in the same reading area.
local function dismiss_reveals()
	revealQueue = {}
	revealSerial += 1
	revealActive = false
	if activeReveal and activeReveal.Parent then
		activeReveal:Destroy()
	end
	activeReveal = nil
end

local function on_discovery_event()
	local raw = player:GetAttribute("DiscoveryEvent")
	if typeof(raw) ~= "string" then
		return
	end
	local serial, id = string.match(raw, "^(%d+)|([^|]+)")
	if not serial or not id then
		return
	end
	-- Meeting a wayfarer opens a full dialogue panel. The meeting still counts as a
	-- field note and pays its gems, but a second reveal card would sit under the
	-- conversation on tablet widths, so the dialogue itself is the reveal.
	local entry = Discoveries.by_id(id)
	if not entry or entry.kind == "npc" then
		return
	end
	if gui:GetAttribute("LastRevealSerial") == serial then
		return
	end
	gui:SetAttribute("LastRevealSerial", serial)
	table.insert(revealQueue, id)
	queue_refresh()
	show_next_reveal()
end

-- ------------------------------------------------------------------ echo callout
local echoSerial = 0
local activeEcho: Frame? = nil
local function on_echo_event()
	local raw = player:GetAttribute("EchoEvent")
	if typeof(raw) ~= "string" then
		return
	end
	local count, reward = string.match(raw, "^(%d+)|(%d+)|(%d+)$")
	if not count or not reward then
		return
	end
	if gui:GetAttribute("LastEchoSerial") == count then
		return
	end
	gui:SetAttribute("LastEchoSerial", count)
	if dialogueActive then
		return
	end
	if activeEcho and activeEcho.Parent then
		activeEcho:Destroy()
	end
	local frame = Instance.new("Frame")
	frame.Name = "EchoCallout"
	frame.AnchorPoint = Vector2.new(0.5, 0)
	frame.Position = UDim2.new(0.5, 0, 0, 222)
	frame.Size = UDim2.fromOffset(math.clamp(viewport().X - 400, 240, 330), 34)
	frame.BackgroundColor3 = Color3.fromRGB(10, 28, 36)
	frame.BackgroundTransparency = 0.06
	frame.BorderSizePixel = 0
	frame.ZIndex = 24
	frame.Parent = gui
	activeEcho = frame
	corner(frame, 9)
	stroke(frame, CYAN, 1, 0.3)
	local text = label(
		frame,
		string.format("ECHO WISP  ·  +%s gems  ·  %s whispers", reward, count),
		UDim2.fromOffset(10, 9),
		UDim2.new(1, -20, 0, 18),
		CYAN,
		10,
		Enum.Font.GothamBold
	)
	text.TextXAlignment = Enum.TextXAlignment.Center
	echoSerial += 1
	local serialLocal = echoSerial
	task.delay(2.2, function()
		if serialLocal ~= echoSerial or not frame.Parent then
			return
		end
		TweenService:Create(frame, TweenInfo.new(0.3), { BackgroundTransparency = 1 }):Play()
		TweenService:Create(text, TweenInfo.new(0.25), { TextTransparency = 1 }):Play()
		task.delay(0.32, function()
			frame:Destroy()
			if activeEcho == frame then
				activeEcho = nil
			end
		end)
	end)
end

-- ------------------------------------------------------------------ dialogue
local remote = ReplicatedStorage:WaitForChild("HiddenGemsAction", 8)
local dialogue: Frame? = nil
local dialogueNode: string? = nil
local dialogueNpc: string? = nil

local function close_dialogue()
	if dialogue and dialogue.Parent then
		dialogue:Destroy()
	end
	dialogue = nil
	dialogueNode = nil
	dialogueNpc = nil
	dialogueActive = false
end

local function portrait(parent: Instance, npc: Wayfarers.NPC)
	local color = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	local coat = Color3.fromRGB(npc.coat[1], npc.coat[2], npc.coat[3])
	local frame = Instance.new("Frame")
	frame.Name = "Portrait"
	frame.Position = UDim2.fromOffset(16, 16)
	frame.Size = UDim2.fromOffset(112, 252)
	frame.BackgroundColor3 = Color3.fromRGB(12, 18, 28)
	frame.BorderSizePixel = 0
	frame.ZIndex = 83
	frame.Parent = parent
	corner(frame, 10)
	stroke(frame, color, 1, 0.55)

	local glow = Instance.new("Frame")
	glow.Position = UDim2.fromOffset(-10, 0)
	glow.Size = UDim2.fromOffset(132, 252)
	glow.BackgroundColor3 = color
	glow.BackgroundTransparency = 0.92
	glow.BorderSizePixel = 0
	glow.ZIndex = 82
	glow.Parent = frame
	corner(glow, 10)

	local hood = Instance.new("Frame")
	hood.AnchorPoint = Vector2.new(0.5, 0)
	hood.Position = UDim2.new(0.5, 0, 0, 24)
	hood.Size = UDim2.fromOffset(76, 104)
	hood.BackgroundColor3 = coat
	hood.BorderSizePixel = 0
	hood.ZIndex = 83
	hood.Parent = frame
	corner(hood, 38)

	local face = Instance.new("Frame")
	face.AnchorPoint = Vector2.new(0.5, 0)
	face.Position = UDim2.new(0.5, 0, 0, 52)
	face.Size = UDim2.fromOffset(50, 58)
	face.BackgroundColor3 = Color3.fromRGB(230, 198, 170)
	face.BorderSizePixel = 0
	face.ZIndex = 84
	face.Parent = frame
	corner(face, 20)

	for _, x in { -11, 11 } do
		local eye = Instance.new("Frame")
		eye.AnchorPoint = Vector2.new(0.5, 0.5)
		eye.Position = UDim2.new(0.5, x, 0, 27)
		eye.Size = UDim2.fromOffset(6, 6)
		eye.BackgroundColor3 = color
		eye.BorderSizePixel = 0
		eye.ZIndex = 85
		eye.Parent = face
		corner(eye, 3)
	end
	local brim = Instance.new("Frame")
	brim.Position = UDim2.fromOffset(12, 84)
	brim.Size = UDim2.fromOffset(88, 6)
	brim.BackgroundColor3 = color
	brim.BorderSizePixel = 0
	brim.ZIndex = 85
	brim.Parent = frame
	corner(brim, 3)

	local robe = Instance.new("Frame")
	robe.AnchorPoint = Vector2.new(0.5, 0)
	robe.Position = UDim2.new(0.5, 0, 0, 136)
	robe.Size = UDim2.fromOffset(94, 116)
	robe.BackgroundColor3 = coat
	robe.BorderSizePixel = 0
	robe.ZIndex = 83
	robe.Parent = frame
	corner(robe, 20)
	local rune = Instance.new("Frame")
	rune.AnchorPoint = Vector2.new(0.5, 0.5)
	rune.Position = UDim2.new(0.5, 0, 0, 186)
	rune.Size = UDim2.fromOffset(22, 22)
	rune.Rotation = 45
	rune.BackgroundColor3 = color
	rune.BorderSizePixel = 0
	rune.ZIndex = 85
	rune.Parent = frame
	corner(rune, 3)

	local tag = label(frame, "WAYFARER", UDim2.fromOffset(8, 226), UDim2.new(1, -16, 0, 16), color, 8, Enum.Font.GothamBold)
	tag.TextXAlignment = Enum.TextXAlignment.Center
	tag.ZIndex = 85
end

local function render_dialogue(npcId: string, nodeId: string)
	local npc = Wayfarers.by_id(npcId)
	local node = npc and Wayfarers.node(npc, nodeId)
	if not npc or not node then
		close_dialogue()
		return
	end
	close_dialogue()
	dismiss_reveals()
	local status, done, goal = quest_row(npcId)
	local bodyText = string.gsub(node.text, "{progress}", tostring(done))
	bodyText = string.gsub(bodyText, "{goal}", tostring(goal))
	dialogueNpc = npcId
	dialogueNode = nodeId
	local color = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	local designWidth = 580
	local frame = Instance.new("Frame")
	frame.Name = "WayfarerDialogue"
	frame.AnchorPoint = Vector2.new(0.5, 0.5)
	frame.Position = UDim2.fromScale(0.5, 0.5)
	frame.Size = UDim2.fromOffset(designWidth, 392)
	frame.BackgroundColor3 = Color3.fromRGB(8, 13, 21)
	frame.BackgroundTransparency = 0.025
	frame.BorderSizePixel = 0
	frame.ZIndex = 80
	frame.Parent = gui
	-- The conversation is a fixed 580 x 392 design. Scale it down on short or narrow
	-- screens so the close button and the final choice never leave the viewport.
	local dialogScale = Instance.new("UIScale")
	dialogScale.Scale = math.clamp(
		math.min((viewport().X - 32) / designWidth, (viewport().Y - 24) / 392),
		0.55,
		1
	)
	dialogScale.Parent = frame
	dialogue = frame
	corner(frame, 16)
	stroke(frame, color, 1.5, 0.2)
	local gradient = Instance.new("UIGradient")
	gradient.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(24, 31, 40)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(7, 11, 18)),
	})
	gradient.Rotation = 120
	gradient.Parent = frame

	dialogueActive = true
	portrait(frame, npc)
	local name = label(frame, npc.name, UDim2.fromOffset(146, 16), UDim2.new(1, -166, 0, 26), color, 20, Enum.Font.GothamBold)
	name.ZIndex = 84
	local role = label(frame, npc.role, UDim2.fromOffset(148, 44), UDim2.new(1, -168, 0, 16), MUTED, 9, Enum.Font.Gotham)
	role.ZIndex = 84
	local close = Instance.new("TextButton")
	close.Name = "DialogueClose"
	close.AnchorPoint = Vector2.new(1, 0)
	close.Position = UDim2.new(1, -14, 0, 12)
	close.Size = UDim2.fromOffset(30, 30)
	close.BackgroundColor3 = Color3.fromRGB(28, 36, 48)
	close.BorderSizePixel = 0
	close.Font = Enum.Font.GothamBold
	close.Text = "X"
	close.TextColor3 = MUTED
	close.TextSize = 13
	close.ZIndex = 85
	close.Parent = frame
	corner(close, 7)
	close.Activated:Connect(function()
		close_dialogue()
	end)

	local body = label(frame, bodyText, UDim2.fromOffset(148, 72), UDim2.new(1, -174, 0, 108), WHITE, 12, Enum.Font.Gotham)
	body.TextWrapped = true
	body.TextYAlignment = Enum.TextYAlignment.Top
	body.ZIndex = 84

	local questLine = label(
		frame,
		if status == "done" then string.format("QUEST COMPLETE  ·  %s", npc.quest.title)
		elseif status == "active" then string.format("%s  ·  %d / %d", npc.quest.title, done, goal)
		else string.format("NEW FIELD QUEST  ·  %s", npc.quest.title),
		UDim2.fromOffset(148, 184),
		UDim2.new(1, -174, 0, 16),
		color,
		9,
		Enum.Font.GothamBold
	)
	questLine.ZIndex = 84

	local choices = node.choices
	local buttonY = 208
	for index, choice in choices do
		local button = Instance.new("TextButton")
		button.Name = "Choice_" .. index
		button.Position = UDim2.fromOffset(148, buttonY + (index - 1) * 42)
		button.Size = UDim2.new(1, -174, 0, 34)
		button.BackgroundColor3 = if index == 1 then color else Color3.fromRGB(25, 35, 46)
		button.BackgroundTransparency = if index == 1 then 0.12 else 0.04
		button.BorderSizePixel = 0
		button.AutoButtonColor = true
		button.Font = Enum.Font.GothamBold
		button.Text = tostring(index) .. ".  " .. choice.label
		button.TextColor3 = if index == 1 then Color3.fromRGB(10, 16, 24) else WHITE
		button.TextSize = 10
		button.TextXAlignment = Enum.TextXAlignment.Left
		button.ZIndex = 85
		button.Parent = frame
		corner(button, 7)
		if index == 1 then
			stroke(button, color, 1.5, 0.2)
		end
		button.Activated:Connect(function()
			local myNpc = dialogueNpc
			local myNode = dialogueNode
			if not myNpc or not myNode then
				return
			end
			if choice.action == "close" then
				close_dialogue()
				return
			end
			if remote and remote:IsA("RemoteEvent") then
				remote:FireServer("DialogueChoice", { npc = myNpc, node = myNode, choice = index })
			end
			for _, item in frame:GetChildren() do
				if item:IsA("TextButton") and item.Name ~= "DialogueClose" then
					item.Active = false
					item.TextTransparency = 0.5
				end
			end
		end)
	end

	local hint = label(
		frame,
		"A wayfarer remembers the road you took.",
		UDim2.fromOffset(148, 364),
		UDim2.new(1, -174, 0, 14),
		MUTED,
		8,
		Enum.Font.Gotham
	)
	hint.ZIndex = 84
end

local function on_dialogue_event()
	local raw = player:GetAttribute("DialogueEvent")
	if typeof(raw) ~= "string" then
		return
	end
	local serial, npcId, nodeId = string.match(raw, "^(%d+)|([^|]+)|([^|]+)$")
	if not serial or not npcId or not nodeId then
		return
	end
	if gui:GetAttribute("LastDialogueSerial") == serial then
		return
	end
	gui:SetAttribute("LastDialogueSerial", serial)
	render_dialogue(npcId, nodeId)
end

-- ------------------------------------------------------------------ quest banner
local questBannerSerial = 0
local activeQuestBanner: Frame? = nil
local function on_quest_event()
	local raw = player:GetAttribute("QuestEvent")
	if typeof(raw) ~= "string" then
		return
	end
	local npcId, state, reward = string.match(raw, "^([^|]+)|([^|]+)|(%d+)$")
	local npc = if npcId then Wayfarers.by_id(npcId) else nil
	if not npc then
		return
	end
	if dialogueActive then
		return
	end
	questBannerSerial += 1
	local serial = questBannerSerial
	if activeQuestBanner and activeQuestBanner.Parent then
		activeQuestBanner:Destroy()
	end
	local color = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	local banner = Instance.new("Frame")
	banner.Name = "QuestEvent"
	banner.AnchorPoint = Vector2.new(0.5, 1)
	banner.Position = UDim2.new(0.5, 0, 1, -132)
	banner.Size = UDim2.fromOffset(math.clamp(viewport().X - 400, 240, 460), 44)
	banner.BackgroundColor3 = PANEL
	banner.BackgroundTransparency = 0.05
	banner.BorderSizePixel = 0
	banner.ZIndex = 35
	banner.Parent = gui
	activeQuestBanner = banner
	corner(banner, 10)
	stroke(banner, color, 1.5, 0.2)
	local text = label(
		banner,
		if state == "complete" then string.format("QUEST COMPLETE  ·  %s  +%s GEMS", npc.quest.title, reward or "0")
		else string.format("QUEST ACCEPTED  ·  %s", npc.quest.title),
		UDim2.fromOffset(12, 13),
		UDim2.new(1, -24, 0, 18),
		color,
		10,
		Enum.Font.GothamBold
	)
	text.TextXAlignment = Enum.TextXAlignment.Center
	task.delay(2.6, function()
		if serial ~= questBannerSerial then
			return
		end
		TweenService:Create(banner, TweenInfo.new(0.3), { BackgroundTransparency = 1 }):Play()
		TweenService:Create(text, TweenInfo.new(0.25), { TextTransparency = 1 }):Play()
		task.delay(0.32, function()
			banner:Destroy()
			if activeQuestBanner == banner then
				activeQuestBanner = nil
			end
		end)
	end)
end

-- ------------------------------------------------------------------ wiring
for _, name in {
	"CodexIds",
	"CodexFound",
	"CodexAll",
	"QuestData",
	"EchoCount",
} do
	player:GetAttributeChangedSignal(name):Connect(queue_refresh)
end
player:GetAttributeChangedSignal("DiscoveryEvent"):Connect(on_discovery_event)
player:GetAttributeChangedSignal("EchoEvent"):Connect(on_echo_event)
player:GetAttributeChangedSignal("DialogueEvent"):Connect(on_dialogue_event)
player:GetAttributeChangedSignal("QuestEvent"):Connect(on_quest_event)

if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
		fit_modal()
		fit_tracker()
	end)
end

refresh_guide()
refresh_tracker()
on_discovery_event()
on_dialogue_event()
on_echo_event()
on_quest_event()

return {
	start = function() end,
	open = function()
		set_open(true)
	end,
	close = function()
		set_open(false)
	end,
}
