--!strict
-- The Hidden Gems card deck: a code-built 3D inspection card, a 4x3 collection grid,
-- and a three-slot party. All mutations go through the server's HiddenGemsAction gateway;
-- this module never trusts its own copy of the deck for a reward.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Cards = require(Shared:WaitForChild("Cards"))
local Configs = require(Shared:WaitForChild("Configs"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local actionRemote = ReplicatedStorage:WaitForChild("HiddenGemsAction") :: RemoteEvent

local GOLD = Color3.fromRGB(255, 214, 110)
local CYAN = Color3.fromRGB(80, 226, 245)
local MUTED = Color3.fromRGB(150, 175, 190)
local WHITE = Color3.fromRGB(238, 244, 248)
local PANEL = Color3.fromRGB(10, 14, 24)
local CARD = Color3.fromRGB(18, 26, 40)

type CardRow = {
	id: string,
	level: number,
	fusion: number,
}

local CardDeck = {}

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsDeck"
gui.ResetOnSpawn = false
gui.DisplayOrder = 32
gui.Parent = playerGui

local openButton = Instance.new("TextButton")
openButton.Name = "DeckButton"
openButton.AnchorPoint = Vector2.new(1, 1)
openButton.Position = UDim2.new(1, -24, 1, -24)
openButton.Size = UDim2.fromOffset(174, 44)
openButton.BackgroundColor3 = PANEL
openButton.BackgroundTransparency = 0.05
openButton.BorderSizePixel = 0
openButton.Font = Enum.Font.GothamBold
openButton.Text = "CARDS  0/12"
openButton.TextColor3 = GOLD
openButton.TextSize = 13
openButton.Parent = gui

local openCorner = Instance.new("UICorner")
openCorner.CornerRadius = UDim.new(0, 11)
openCorner.Parent = openButton
local openStroke = Instance.new("UIStroke")
openStroke.Color = Color3.fromRGB(255, 178, 92)
openStroke.Transparency = 0.35
openStroke.Thickness = 1.4
openStroke.Parent = openButton

local modal = Instance.new("Frame")
modal.Name = "DeckModal"
modal.AnchorPoint = Vector2.new(0.5, 0.5)
modal.Position = UDim2.fromScale(0.5, 0.5)
modal.Size = UDim2.fromOffset(920, 590)
modal.BackgroundColor3 = PANEL
modal.BackgroundTransparency = 0.03
modal.BorderSizePixel = 0
modal.Visible = false
modal.ZIndex = 60
modal.Parent = gui

local modalCorner = Instance.new("UICorner")
modalCorner.CornerRadius = UDim.new(0, 17)
modalCorner.Parent = modal
local modalScale = Instance.new("UIScale")
modalScale.Parent = modal
local function fit_modal()
	local camera = workspace.CurrentCamera
	if camera then
		-- Compute one scale for both axes and let it go below the old 0.55 floor: a
		-- 390-pixel phone viewport needs ~0.39 to keep the 920-wide modal on screen.
		local sx = (camera.ViewportSize.X - 32) / 920
		local sy = (camera.ViewportSize.Y - 32) / 590
		modalScale.Scale = math.clamp(math.min(1, sx, sy), Configs.cardModalMinScale, 1)
	end
end
fit_modal()
if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(fit_modal)
end
local modalStroke = Instance.new("UIStroke")
modalStroke.Color = CYAN
modalStroke.Transparency = 0.35
modalStroke.Thickness = 1.5
modalStroke.Parent = modal

local header = Instance.new("TextLabel")
header.BackgroundTransparency = 1
header.Position = UDim2.fromOffset(22, 14)
header.Size = UDim2.fromOffset(500, 28)
header.Font = Enum.Font.GothamBlack
header.Text = "HIDDEN GEMS · CARD DECK"
header.TextColor3 = GOLD
header.TextSize = 20
header.TextXAlignment = Enum.TextXAlignment.Left
header.ZIndex = 61
header.Parent = modal

local close = Instance.new("TextButton")
close.AnchorPoint = Vector2.new(1, 0)
close.Position = UDim2.new(1, -16, 0, 12)
close.Size = UDim2.fromOffset(38, 30)
close.BackgroundColor3 = Color3.fromRGB(32, 42, 58)
close.BorderSizePixel = 0
close.Font = Enum.Font.GothamBold
close.Text = "X"
close.TextColor3 = WHITE
close.TextSize = 15
close.ZIndex = 62
close.Parent = modal
local closeCorner = Instance.new("UICorner")
closeCorner.CornerRadius = UDim.new(0, 7)
closeCorner.Parent = close

local collectionLabel = Instance.new("TextLabel")
collectionLabel.BackgroundTransparency = 1
collectionLabel.Position = UDim2.fromOffset(22, 42)
collectionLabel.Size = UDim2.fromOffset(520, 18)
collectionLabel.Font = Enum.Font.GothamMedium
collectionLabel.Text = "12 living gems · inspect, level, fuse and build a three-card party"
collectionLabel.TextColor3 = MUTED
collectionLabel.TextSize = 11
collectionLabel.TextXAlignment = Enum.TextXAlignment.Left
collectionLabel.ZIndex = 61
collectionLabel.Parent = modal

local viewport = Instance.new("ViewportFrame")
viewport.Name = "CardViewport"
viewport.Position = UDim2.fromOffset(22, 70)
viewport.Size = UDim2.fromOffset(306, 392)
viewport.BackgroundColor3 = Color3.fromRGB(8, 12, 20)
viewport.BorderSizePixel = 0
viewport.Ambient = Color3.fromRGB(180, 205, 220)
viewport.LightColor = Color3.fromRGB(255, 228, 190)
viewport.ZIndex = 61
viewport.Parent = modal
local viewportCorner = Instance.new("UICorner")
viewportCorner.CornerRadius = UDim.new(0, 13)
viewportCorner.Parent = viewport
local viewportStroke = Instance.new("UIStroke")
viewportStroke.Color = CYAN
viewportStroke.Transparency = 0.65
viewportStroke.Thickness = 1
viewportStroke.Parent = viewport

local viewportShine = Instance.new("Frame")
viewportShine.Name = "Holofoil"
viewportShine.Size = UDim2.fromScale(1, 1)
viewportShine.BackgroundTransparency = 0.93
viewportShine.BorderSizePixel = 0
viewportShine.ZIndex = 62
viewportShine.Parent = viewport
local shineGradient = Instance.new("UIGradient")
shineGradient.Color = ColorSequence.new({
	ColorSequenceKeypoint.new(0, Color3.fromRGB(90, 240, 255)),
	ColorSequenceKeypoint.new(0.5, Color3.fromRGB(255, 210, 140)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(180, 120, 255)),
})
shineGradient.Rotation = 35
shineGradient.Transparency = NumberSequence.new(0.2)
shineGradient.Parent = viewportShine

local detailName = Instance.new("TextLabel")
detailName.BackgroundTransparency = 1
detailName.Position = UDim2.fromOffset(350, 68)
detailName.Size = UDim2.fromOffset(220, 26)
detailName.Font = Enum.Font.GothamBold
detailName.Text = "Mica"
detailName.TextColor3 = WHITE
detailName.TextSize = 22
detailName.TextXAlignment = Enum.TextXAlignment.Left
detailName.ZIndex = 62
detailName.Parent = modal

local detailMeta = Instance.new("TextLabel")
detailMeta.BackgroundTransparency = 1
detailMeta.Position = UDim2.fromOffset(350, 94)
detailMeta.Size = UDim2.fromOffset(240, 18)
detailMeta.Font = Enum.Font.GothamMedium
detailMeta.Text = "COMMON · VERDANT · LV 1"
detailMeta.TextColor3 = CYAN
detailMeta.TextSize = 11
detailMeta.TextXAlignment = Enum.TextXAlignment.Left
detailMeta.ZIndex = 62
detailMeta.Parent = modal

local detailBlurb = Instance.new("TextLabel")
detailBlurb.BackgroundTransparency = 1
detailBlurb.Position = UDim2.fromOffset(350, 118)
detailBlurb.Size = UDim2.fromOffset(226, 44)
detailBlurb.Font = Enum.Font.Gotham
detailBlurb.Text = ""
detailBlurb.TextColor3 = Color3.fromRGB(200, 216, 228)
detailBlurb.TextSize = 12
detailBlurb.TextWrapped = true
detailBlurb.TextYAlignment = Enum.TextYAlignment.Top
detailBlurb.TextXAlignment = Enum.TextXAlignment.Left
detailBlurb.ZIndex = 62
detailBlurb.Parent = modal

local statsLabel = Instance.new("TextLabel")
statsLabel.BackgroundTransparency = 1
statsLabel.Position = UDim2.fromOffset(350, 168)
statsLabel.Size = UDim2.fromOffset(236, 64)
statsLabel.Font = Enum.Font.GothamMedium
statsLabel.Text = ""
statsLabel.TextColor3 = Color3.fromRGB(210, 224, 235)
statsLabel.TextSize = 11
statsLabel.TextWrapped = true
statsLabel.TextYAlignment = Enum.TextYAlignment.Top
statsLabel.TextXAlignment = Enum.TextXAlignment.Left
statsLabel.ZIndex = 62
statsLabel.Parent = modal

local abilityLabel = Instance.new("TextLabel")
abilityLabel.BackgroundTransparency = 1
abilityLabel.Position = UDim2.fromOffset(350, 238)
abilityLabel.Size = UDim2.fromOffset(236, 72)
abilityLabel.Font = Enum.Font.Gotham
abilityLabel.Text = ""
abilityLabel.TextColor3 = MUTED
abilityLabel.TextSize = 11
abilityLabel.TextWrapped = true
abilityLabel.TextYAlignment = Enum.TextYAlignment.Top
abilityLabel.TextXAlignment = Enum.TextXAlignment.Left
abilityLabel.ZIndex = 62
abilityLabel.Parent = modal

local actionRow = Instance.new("Frame")
actionRow.Position = UDim2.fromOffset(350, 320)
actionRow.Size = UDim2.fromOffset(236, 34)
actionRow.BackgroundTransparency = 1
actionRow.ZIndex = 62
actionRow.Parent = modal

local addButton = Instance.new("TextButton")
addButton.Size = UDim2.fromOffset(110, 34)
addButton.BackgroundColor3 = Color3.fromRGB(28, 58, 58)
addButton.BorderSizePixel = 0
addButton.Font = Enum.Font.GothamBold
addButton.Text = "ADD TO PARTY"
addButton.TextColor3 = CYAN
addButton.TextSize = 10
addButton.ZIndex = 63
addButton.Parent = actionRow
local addCorner = Instance.new("UICorner")
addCorner.CornerRadius = UDim.new(0, 7)
addCorner.Parent = addButton

local levelButton = Instance.new("TextButton")
levelButton.Position = UDim2.fromOffset(118, 0)
levelButton.Size = UDim2.fromOffset(118, 34)
levelButton.BackgroundColor3 = Color3.fromRGB(54, 42, 24)
levelButton.BorderSizePixel = 0
levelButton.Font = Enum.Font.GothamBold
levelButton.Text = "LEVEL UP"
levelButton.TextColor3 = GOLD
levelButton.TextSize = 10
levelButton.ZIndex = 63
levelButton.Parent = actionRow
local levelCorner = Instance.new("UICorner")
levelCorner.CornerRadius = UDim.new(0, 7)
levelCorner.Parent = levelButton

local fuseButton = Instance.new("TextButton")
fuseButton.Position = UDim2.fromOffset(0, 42)
fuseButton.Size = UDim2.fromOffset(110, 32)
fuseButton.BackgroundColor3 = Color3.fromRGB(44, 30, 48)
fuseButton.BorderSizePixel = 0
fuseButton.Font = Enum.Font.GothamBold
fuseButton.Text = "FUSE ★"
fuseButton.TextColor3 = Color3.fromRGB(230, 170, 255)
fuseButton.TextSize = 10
fuseButton.ZIndex = 63
fuseButton.Parent = actionRow
local fuseCorner = Instance.new("UICorner")
fuseCorner.CornerRadius = UDim.new(0, 7)
fuseCorner.Parent = fuseButton

local activeButton = Instance.new("TextButton")
activeButton.Position = UDim2.fromOffset(118, 42)
activeButton.Size = UDim2.fromOffset(118, 32)
activeButton.BackgroundColor3 = Color3.fromRGB(30, 48, 66)
activeButton.BorderSizePixel = 0
activeButton.Font = Enum.Font.GothamBold
activeButton.Text = "ACTIVE"
activeButton.TextColor3 = CYAN
activeButton.TextSize = 10
activeButton.ZIndex = 63
activeButton.Parent = actionRow
local activeCorner = Instance.new("UICorner")
activeCorner.CornerRadius = UDim.new(0, 7)
activeCorner.Parent = activeButton

local deckTitle = Instance.new("TextLabel")
deckTitle.BackgroundTransparency = 1
deckTitle.Position = UDim2.fromOffset(350, 408)
deckTitle.Size = UDim2.fromOffset(240, 18)
deckTitle.Font = Enum.Font.GothamBold
deckTitle.Text = "PARTY · 0/3"
deckTitle.TextColor3 = GOLD
deckTitle.TextSize = 12
deckTitle.TextXAlignment = Enum.TextXAlignment.Left
deckTitle.ZIndex = 62
deckTitle.Parent = modal

local deckSlots = Instance.new("Frame")
deckSlots.Position = UDim2.fromOffset(350, 430)
deckSlots.Size = UDim2.fromOffset(540, 58)
deckSlots.BackgroundTransparency = 1
deckSlots.ZIndex = 62
deckSlots.Parent = modal

local grid = Instance.new("Frame")
grid.Name = "CardGrid"
grid.Position = UDim2.fromOffset(22, 494)
grid.Size = UDim2.fromOffset(872, 88)
grid.BackgroundTransparency = 1
grid.ZIndex = 61
grid.Parent = modal
local gridLayout = Instance.new("UIGridLayout")
gridLayout.CellSize = UDim2.fromOffset(66, 82)
gridLayout.CellPadding = UDim2.fromOffset(6, 6)
gridLayout.SortOrder = Enum.SortOrder.LayoutOrder
gridLayout.Parent = grid

local cardsById: { [string]: CardRow } = {}
local deck: { string } = {}
local selectedId = "mica"
local avatarModel: Model? = nil
local avatarAngle = 0.2

local function rgb(template: Cards.Template): Color3
	return Color3.fromRGB(template.color[1], template.color[2], template.color[3])
end

local function parse_data(text: string): { [string]: CardRow }
	local rows: { [string]: CardRow } = {}
	for id, level, fusion in string.gmatch(text, "([^|;]+)|(%d+)|(%d+)") do
		rows[id] = { id = id, level = tonumber(level) or 1, fusion = tonumber(fusion) or 0 }
	end
	return rows
end

local function refresh_data()
	cardsById = parse_data(tostring(player:GetAttribute("CardData") or ""))
	deck = {}
	for id in string.gmatch(tostring(player:GetAttribute("DeckData") or ""), "[^,]+") do
		if Cards.by_id(id) then
			table.insert(deck, id)
		end
	end
	if not cardsById[selectedId] then
		for id in cardsById do
			selectedId = id
			break
		end
	end
end

local function add_part(parent: Instance, name: string, size: Vector3, position: Vector3, color: Color3, material: Enum.Material)
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = position
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function build_avatar(template: Cards.Template)
	if avatarModel then
		avatarModel:Destroy()
	end
	local model = Instance.new("Model")
	model.Name = "CardAvatar_" .. template.id
	model.Parent = viewport
	local color = rgb(template)
	local secondary = color:Lerp(Color3.fromRGB(18, 22, 34), 0.38)
	add_part(model, "Torso", Vector3.new(3.2, 4.2, 1.7), Vector3.new(0, 0.2, 0), secondary, Enum.Material.SmoothPlastic)
	add_part(model, "Collar", Vector3.new(2.1, 0.5, 1.9), Vector3.new(0, 2.2, 0), color, Enum.Material.Neon)
	add_part(model, "Head", Vector3.new(2.1, 2.1, 2.1), Vector3.new(0, 3.25, 0), Color3.fromRGB(234, 202, 178), Enum.Material.SmoothPlastic)
	local hair = add_part(model, "Hair", Vector3.new(2.45, 1.0, 2.35), Vector3.new(0, 4.1, 0), color:Lerp(Color3.fromRGB(22, 26, 38), 0.28), Enum.Material.SmoothPlastic)
	hair.CFrame = hair.CFrame * CFrame.Angles(0, 0, math.rad(-5))
	add_part(model, "Crest", Vector3.new(0.7, 0.7, 0.35), Vector3.new(0, 2.35, 0.95), color, Enum.Material.Neon)
	local aura = add_part(model, "Aura", Vector3.new(4.8, 5.8, 4.8), Vector3.new(0, 1.1, -0.8), color, Enum.Material.Neon)
	aura.Transparency = 0.93
	local glow = Instance.new("PointLight")
	glow.Color = color
	glow.Range = 12
	glow.Brightness = 1.2
	glow.Parent = model.Torso
	local camera = Instance.new("Camera")
	camera.FieldOfView = 32
	camera.CFrame = CFrame.lookAt(Vector3.new(0, 2.1, 12), Vector3.new(0, 1.8, 0))
	viewport.CurrentCamera = camera
	viewport:SetAttribute("SelectedCard", template.id)
	avatarModel = model
end

local function in_deck(id: string): boolean
	for _, cardId in deck do
		if cardId == id then
			return true
		end
	end
	return false
end

local function update_details()
	local template = Cards.require(selectedId)
	local row = cardsById[selectedId]
	local color = rgb(template)
	local level = if row then row.level else 1
	local fusion = if row then row.fusion else 0
	detailName.Text = if row then template.name else "Un discovered"
	detailName.TextColor3 = if row then color else MUTED
	detailMeta.Text = string.format("%s · %s · LV %d · %s", string.upper(Cards.display_rarity(template.rarity, fusion)), string.upper(template.element), level, Cards.fusion_label(fusion))
	detailMeta.TextColor3 = color
	detailBlurb.Text = if row then template.blurb else "Find this living gem in the world to add it to your deck."
	local stats = Cards.stats(template, level, fusion)
	statsLabel.Text = string.format(
		"Mining %.2fx  ·  Drop %.2fx\nLuck %.2fx  ·  Speed %.2fx",
		stats.miningPower,
		stats.dropMultiplier,
		stats.luckBonus,
		stats.staminaSpeedBonus
	)
	local abilityLines: { string } = { string.format("PASSIVE · %s: %s", template.passive.name, template.passive.description) }
	if template.active then
		local profile = Cards.active_profile(template.active)
		table.insert(abilityLines, string.format("ACTIVE · %s: %s%s", template.active.name, template.active.description, if profile then string.format(" (%.0fs)", profile.duration) else ""))
	end
	abilityLabel.Text = table.concat(abilityLines, "\n")
	abilityLabel.TextColor3 = if template.active then color else MUTED
	addButton.Text = if in_deck(selectedId) then "REMOVE" else "ADD TO PARTY"
	addButton.TextColor3 = if in_deck(selectedId) then Color3.fromRGB(255, 148, 112) else CYAN
	levelButton.Text = if row then string.format("LEVEL %d", Cards.upgrade_cost(level)) else "LOCKED"
	levelButton.TextColor3 = if row and player:GetAttribute("Gems") and (player:GetAttribute("Gems") :: number) >= Cards.upgrade_cost(level) then GOLD else MUTED
	addButton.Active = row ~= nil
	levelButton.Active = row ~= nil
	fuseButton.Active = row ~= nil
	local leader = deck[1] == selectedId
	local profile = Cards.active_profile(template.active)
	activeButton.Visible = profile ~= nil
	activeButton.Active = row ~= nil and leader and player:GetAttribute("ActiveReady") == true
	activeButton.Text = if leader then "ACTIVE READY" elseif in_deck(selectedId) then "LEADER ONLY" else "PARTY ACTIVE"
	activeButton.TextColor3 = if activeButton.Active then CYAN else MUTED
	deckTitle.Text = string.format("PARTY · %d/%d", #deck, Cards.max_deck())
	build_avatar(template)
end

local function refresh_grid()
	for _, child in grid:GetChildren() do
		if child:IsA("TextButton") then
			child:Destroy()
		end
	end
	for index, template in Cards.catalog() do
		local row = cardsById[template.id]
		local button = Instance.new("TextButton")
		button.Name = "Card_" .. template.id
		button.LayoutOrder = index
		button.BackgroundColor3 = CARD
		button.BackgroundTransparency = if row then 0.05 else 0.3
		button.BorderSizePixel = 0
		button.Text = ""
		button.AutoButtonColor = false
		button.ZIndex = 62
		button.Parent = grid
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(0, 7)
		corner.Parent = button
		local stroke = Instance.new("UIStroke")
		stroke.Color = if in_deck(template.id) then GOLD elseif row then rgb(template) else MUTED
		stroke.Transparency = if template.id == selectedId then 0 else 0.55
		stroke.Thickness = if template.id == selectedId then 2.4 else 1
		stroke.Parent = button
		local gradient = Instance.new("UIGradient")
		gradient.Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, if row then rgb(template):Lerp(Color3.new(1, 1, 1), 0.25) else Color3.fromRGB(30, 36, 46)),
			ColorSequenceKeypoint.new(1, Color3.fromRGB(10, 14, 22)),
		})
		gradient.Rotation = 90
		gradient.Parent = button
		local portrait = Instance.new("Frame")
		portrait.Position = UDim2.fromOffset(5, 5)
		portrait.Size = UDim2.fromOffset(56, 52)
		portrait.BackgroundColor3 = if row then rgb(template):Lerp(Color3.fromRGB(10, 14, 22), 0.45) else Color3.fromRGB(22, 28, 38)
		portrait.BorderSizePixel = 0
		portrait.ZIndex = 63
		portrait.Parent = button
		local portraitCorner = Instance.new("UICorner")
		portraitCorner.CornerRadius = UDim.new(0, 5)
		portraitCorner.Parent = portrait
		if not row then
			local lock = Instance.new("TextLabel")
			lock.BackgroundTransparency = 1
			lock.Size = UDim2.fromScale(1, 1)
			lock.Font = Enum.Font.GothamBold
			lock.Text = "?"
			lock.TextColor3 = MUTED
			lock.TextSize = 22
			lock.ZIndex = 64
			lock.Parent = portrait
		end
		local nameLabel = Instance.new("TextLabel")
		nameLabel.BackgroundTransparency = 1
		nameLabel.Position = UDim2.fromOffset(2, 58)
		nameLabel.Size = UDim2.fromOffset(62, 12)
		nameLabel.Font = Enum.Font.GothamBold
		nameLabel.Text = if row then template.name else "LOCKED"
		nameLabel.TextColor3 = if row then rgb(template) else MUTED
		nameLabel.TextSize = 10
		nameLabel.TextScaled = true
		nameLabel.ZIndex = 63
		nameLabel.Parent = button
		local levelLabel = Instance.new("TextLabel")
		levelLabel.BackgroundTransparency = 1
		levelLabel.Position = UDim2.fromOffset(2, 72)
		levelLabel.Size = UDim2.fromOffset(62, 11)
		levelLabel.Font = Enum.Font.GothamMedium
		levelLabel.Text = if row then string.format("LV %d · %s", row.level, Cards.fusion_label(row.fusion)) else "UNDISCOVERED"
		levelLabel.TextColor3 = if in_deck(template.id) then GOLD else MUTED
		levelLabel.TextSize = 8
		levelLabel.TextScaled = true
		levelLabel.ZIndex = 63
		levelLabel.Parent = button
		button.Activated:Connect(function()
			selectedId = template.id
			refresh_data()
			update_details()
			refresh_grid()
		end)
	end
end

local function refresh_deck_slots()
	for _, child in deckSlots:GetChildren() do
		child:Destroy()
	end
	for index = 1, Cards.max_deck() do
		local slot = Instance.new("TextButton")
		slot.Position = UDim2.fromOffset((index - 1) * 174, 0)
		slot.Size = UDim2.fromOffset(164, 58)
		slot.BackgroundColor3 = Color3.fromRGB(18, 28, 38)
		slot.BackgroundTransparency = 0.1
		slot.BorderSizePixel = 0
		slot.Text = ""
		slot.ZIndex = 63
		slot.Parent = deckSlots
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(0, 8)
		corner.Parent = slot
		local id = deck[index]
		local template = if id then Cards.by_id(id) else nil
		local label = Instance.new("TextLabel")
		label.BackgroundTransparency = 1
		label.Position = UDim2.fromOffset(8, 6)
		label.Size = UDim2.fromOffset(148, 18)
		label.Font = Enum.Font.GothamBold
		label.Text = if template then string.format("%d · %s", index, template.name) else string.format("%d · EMPTY", index)
		label.TextColor3 = if template then rgb(template) else MUTED
		label.TextSize = 11
		label.TextXAlignment = Enum.TextXAlignment.Left
		label.ZIndex = 64
		label.Parent = slot
		local role = Instance.new("TextLabel")
		role.BackgroundTransparency = 1
		role.Position = UDim2.fromOffset(8, 26)
		role.Size = UDim2.fromOffset(148, 24)
		role.Font = Enum.Font.Gotham
		role.Text = if index == 1 then "LEADER · 100% STATS" else "SUPPORT · 50% STATS"
		role.TextColor3 = MUTED
		role.TextSize = 8
		role.TextXAlignment = Enum.TextXAlignment.Left
		role.ZIndex = 64
		role.Parent = slot
		slot.Activated:Connect(function()
			if template then
				selectedId = template.id
				update_details()
			end
		end)
	end
end

local function refresh()
	refresh_data()
	refresh_grid()
	refresh_deck_slots()
	update_details()
	openButton.Text = string.format("CARDS  %d/%d", player:GetAttribute("CardCount") or 0, #Cards.catalog())
end

local function set_modal(visible: boolean)
	modal.Visible = visible
	openButton.Visible = not visible
	if visible then
		refresh()
	end
end

local function toggle_deck()
	local selected = in_deck(selectedId)
	local nextDeck: { string } = {}
	if selected then
		for _, id in deck do
			if id ~= selectedId then
				table.insert(nextDeck, id)
			end
		end
	else
		for _, id in deck do
			table.insert(nextDeck, id)
		end
		if #nextDeck < Cards.max_deck() then
			table.insert(nextDeck, selectedId)
		end
	end
	actionRemote:FireServer("SetDeck", nextDeck)
end

openButton.Activated:Connect(function()
	set_modal(true)
end)
close.Activated:Connect(function()
	set_modal(false)
end)
addButton.Activated:Connect(function()
	if cardsById[selectedId] then
		toggle_deck()
	end
end)
levelButton.Activated:Connect(function()
	if cardsById[selectedId] then
		actionRemote:FireServer("UpgradeCard", selectedId)
	end
end)
fuseButton.Activated:Connect(function()
	if cardsById[selectedId] then
		actionRemote:FireServer("FuseCard", selectedId)
	end
end)
activeButton.Activated:Connect(function()
	if cardsById[selectedId] and activeButton.Active then
		actionRemote:FireServer("UseActive", selectedId)
	end
end)

for _, name in { "CardData", "DeckData", "CardCount", "Gems", "ActiveReady", "ActiveName", "ActiveUntil" } do
	player:GetAttributeChangedSignal(name):Connect(function()
		if modal.Visible then
			refresh()
		else
			openButton.Text = string.format("CARDS  %d/%d", player:GetAttribute("CardCount") or 0, #Cards.catalog())
		end
	end)
end

RunService.RenderStepped:Connect(function(delta: number)
	if not modal.Visible or not avatarModel then
		return
	end
	local mouse = UserInputService:GetMouseLocation()
	local viewportCenter = viewport.AbsolutePosition + viewport.AbsoluteSize / 2
	local target = math.clamp((mouse.X - viewportCenter.X) / math.max(1, viewport.AbsoluteSize.X), -1, 1) * 0.55
	avatarAngle += (target - avatarAngle) * math.clamp(delta * 5, 0, 1)
	local camera = viewport.CurrentCamera
	if camera then
		camera.CFrame = CFrame.lookAt(
			Vector3.new(math.sin(avatarAngle) * 12, 2.6, math.cos(avatarAngle) * 12),
			Vector3.new(0, 1.8, 0)
		)
	end
	shineGradient.Rotation = 25 + avatarAngle * 50
end)

function CardDeck.start()
	refresh()
end

return CardDeck
