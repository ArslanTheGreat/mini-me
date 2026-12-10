--!strict
-- The arcade stats rail. One bold block in the lower-left, beside the depth map: the
-- multiplier and luck a player watches while mining, the gem total with its live rate,
-- the collection counter and the current depth run. Every number is a local copy of a
-- server attribute; this module writes nothing back.
--
-- The rail never covers the centre of the screen and it hides while a reveal or a
-- cutscene runs, because those own the frame.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local Showcase = require(Shared:WaitForChild("Showcase"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local ArcadeHUD = {}

type Tile = {
	frame: Frame,
	value: TextLabel,
	label: TextLabel,
	sub: TextLabel?,
	stroke: UIStroke,
	scale: UIScale,
	tween: NumberValue,
}

local started = false
local screen: ScreenGui? = nil
local root: Frame? = nil
local depthLabel: TextLabel? = nil
local depthFill: Frame? = nil
local depthTrack: Frame? = nil
local partyRow: Frame? = nil
local powerTile: Tile? = nil
local luckTile: Tile? = nil
local gemsTile: Tile? = nil
local collectionTile: Tile? = nil
local connections: { RBXScriptConnection } = {}
local hudEnabled = false

-- Gem rate is measured from the attribute itself, so it costs one number per change and
-- no server work. The window is smoothed so one big vein does not spike the readout.
local lastGems = -1
local lastGemsAt = 0
local gemRate = 0

local INK = Color3.fromRGB(8, 11, 20)
local MUTED = Color3.fromRGB(150, 172, 190)
local WHITE = Color3.fromRGB(242, 247, 252)
local GOLD = Color3.fromRGB(255, 206, 92)

local function connect(signal: RBXScriptSignal, handler: (...any) -> ()): ()
	table.insert(connections, signal:Connect(handler))
end

local function rgb(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

local function number_attribute(name: string, fallback: number): number
	local value = player:GetAttribute(name)
	if typeof(value) == "number" then
		return value
	end
	return fallback
end

local function text_attribute(name: string, fallback: string): string
	local value = player:GetAttribute(name)
	if typeof(value) == "string" and value ~= "" then
		return value
	end
	return fallback
end

local function make_tile(parent: Frame, name: string, x: number, width: number, accent: Color3): Tile
	local frame = Instance.new("Frame")
	frame.Name = name
	frame.Position = UDim2.fromOffset(x, 0)
	frame.Size = UDim2.fromOffset(width, 50)
	frame.BackgroundColor3 = INK
	frame.BackgroundTransparency = 0.1
	frame.BorderSizePixel = 0
	frame.Parent = parent
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = frame
	local stroke = Instance.new("UIStroke")
	stroke.Color = accent
	stroke.Transparency = 0.55
	stroke.Thickness = 2
	stroke.Parent = frame
	local scale = Instance.new("UIScale")
	scale.Parent = frame

	local label = Instance.new("TextLabel")
	label.Name = "TileName"
	label.Position = UDim2.fromOffset(9, 2)
	label.Size = UDim2.new(1, -14, 0, 11)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBold
	label.Text = name
	label.TextColor3 = accent
	label.TextSize = 10
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.Parent = frame

	local value = Instance.new("TextLabel")
	value.Name = "TileValue"
	value.Position = UDim2.fromOffset(8, 13)
	value.Size = UDim2.new(1, -14, 0, 24)
	value.BackgroundTransparency = 1
	value.Font = Enum.Font.GothamBlack
	value.Text = "—"
	value.TextColor3 = WHITE
	value.TextSize = 20
	value.TextXAlignment = Enum.TextXAlignment.Left
	value.Parent = frame

	local sub = Instance.new("TextLabel")
	sub.Name = "TileSub"
	sub.AnchorPoint = Vector2.new(0, 1)
	sub.Position = UDim2.new(0, 9, 1, -3)
	sub.Size = UDim2.fromOffset(width - 16, 11)
	sub.BackgroundTransparency = 1
	sub.Font = Enum.Font.GothamMedium
	sub.Text = ""
	sub.TextColor3 = MUTED
	sub.TextSize = 9
	sub.TextXAlignment = Enum.TextXAlignment.Left
	sub.Parent = frame

	local tween = Instance.new("NumberValue")
	tween.Value = 0
	tween.Parent = frame
	return {
		frame = frame,
		value = value,
		label = label,
		sub = sub,
		stroke = stroke,
		scale = scale,
		tween = tween,
	}
end

local function pop(tile: Tile): ()
	tile.scale.Scale = 1.12
	TweenService:Create(tile.scale, TweenInfo.new(0.26, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
end

local function animate(tile: Tile, target: number, format: (number) -> string): ()
	if math.abs(tile.tween.Value - target) < 0.005 then
		if tile.value.Text ~= format(target) then
			tile.value.Text = format(target)
		end
		return
	end
	-- Snap a long jump so a huge vein lands instead of scrolling for half a second.
	local distance = math.abs(tile.tween.Value - target)
	tile.tween.Value = if distance > 100000 then target else tile.tween.Value
	TweenService:Create(tile.tween, TweenInfo.new(0.42, Enum.EasingStyle.Quint, Enum.EasingDirection.Out), {
		Value = target,
	}):Play()
	pop(tile)
end

local function format_short(value: number): string
	local rounded = math.floor(math.abs(value) + 0.5)
	if rounded >= 1e9 then
		return string.format("%.2fB", value / 1e9)
	elseif rounded >= 1e6 then
		return string.format("%.2fM", value / 1e6)
	elseif rounded >= 1e4 then
		return string.format("%.1fK", value / 1e3)
	end
	return Showcase.group_int(value)
end

local function set_power(power: number): ()
	local tile = powerTile
	if not tile then
		return
	end
	local chain = number_attribute("MineChain", 0)
	local hot = chain >= 3
	tile.stroke.Color = if hot then GOLD else rgb({ 122, 220, 190 })
	tile.stroke.Transparency = if hot then 0.15 else 0.5
	animate(tile, power, function(value: number): string
		return string.format("x%.2f", value)
	end)
	if tile.sub then
		tile.sub.Text = if hot then string.format("RESONANCE x%d", math.floor(chain)) else "MINING POWER"
		tile.sub.TextColor3 = if hot then GOLD else MUTED
	end
end

local function set_luck(luck: number): ()
	local tile = luckTile
	if not tile then
		return
	end
	local tier = Showcase.luck_tier(luck)
	local accent = rgb(tier.color)
	tile.stroke.Color = accent
	tile.stroke.Transparency = 0.2
	tile.label.TextColor3 = accent
	tile.label.Text = string.upper(if tier.label == "FOUND" then "NORMAL" else tier.label)
	animate(tile, luck, function(value: number): string
		return string.format("x%.2f", value)
	end)
	if tile.sub then
		tile.sub.Text = string.format("1 IN %d", math.max(1, math.floor(Showcase.one_in("Rare", Mining.weights(), luck))))
	end
end

local function set_gems(gems: number): ()
	local tile = gemsTile
	if not tile then
		return
	end
	local now = os.clock()
	if lastGems >= 0 and now - lastGemsAt > 0.4 and gems > lastGems then
		local instant = (gems - lastGems) / math.max(0.2, now - lastGemsAt) * 60
		gemRate = if gemRate <= 0 then instant else gemRate * 0.55 + instant * 0.45
	end
	if gems ~= lastGems then
		lastGems = gems
		lastGemsAt = now
	end
	animate(tile, gems, format_short)
	if tile.sub then
		tile.sub.Text = if gemRate >= 1 then string.format("+%s/m", format_short(gemRate)) else "GEMS"
		tile.sub.TextColor3 = if gemRate >= 1 then Color3.fromRGB(140, 240, 200) else MUTED
	end
end

local function set_collection(found: number, total: number): ()
	local tile = collectionTile
	if not tile then
		return
	end
	tile.value.Text = string.format("%d/%d", math.floor(found), math.floor(total))
	if tile.sub then
		tile.sub.Text = "MUSES"
	end
end

local function set_depth(depth: number): ()
	local label = depthLabel
	if not label then
		return
	end
	local zoneName = text_attribute("DepthName", text_attribute("TerritoryName", "VERDANT REACH"))
	-- The bar fills over the first 500 m of descent, which covers the Cinder tiers a
	-- player reaches in a normal session. Below that it stays full and the number leads.
	local target = math.clamp(depth / 500, 0, 1)
	label.Text = string.format("DEPTH %dm   ·   %s", math.floor(depth), string.upper(zoneName))
	if depthFill and depthTrack then
		TweenService:Create(depthFill, TweenInfo.new(0.4, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = UDim2.fromScale(target, 1),
		}):Play()
	end
end

local function clear_party(): ()
	local row = partyRow
	if not row then
		return
	end
	for _, child in row:GetChildren() do
		if child:IsA("Frame") then
			child:Destroy()
		end
	end
end

-- The party quick-bar mirrors the deck the server already published. It is read-only:
-- the full party editor and its summon buttons live in the deck panel.
local function set_party(): ()
	local row = partyRow
	if not row then
		return
	end
	clear_party()
	local deck = player:GetAttribute("DeckData")
	local slot = 0
	if typeof(deck) == "string" then
		for id in string.gmatch(deck, "[^,]+") do
			local gem = Mining.by_id(id)
			if gem and slot < 3 then
				local tier = Showcase.tier_for_rarity(gem.rarity)
				local pip = Instance.new("Frame")
				pip.Name = "Party" .. (slot + 1)
				pip.Position = UDim2.fromOffset(slot * 24, 0)
				pip.Size = UDim2.fromOffset(20, 20)
				pip.BackgroundColor3 = rgb(gem.color)
				pip.BackgroundTransparency = 0.15
				pip.BorderSizePixel = 0
				pip.Parent = row
				local corner = Instance.new("UICorner")
				corner.CornerRadius = UDim.new(1, 0)
				corner.Parent = pip
				local stroke = Instance.new("UIStroke")
				stroke.Color = rgb(tier.color)
				stroke.Thickness = 2
				stroke.Transparency = 0.15
				stroke.Parent = pip
				local initial = Instance.new("TextLabel")
				initial.Size = UDim2.fromScale(1, 1)
				initial.BackgroundTransparency = 1
				initial.Font = Enum.Font.GothamBlack
				initial.Text = string.sub(string.upper(gem.name), 1, 1)
				initial.TextColor3 = INK
				initial.TextSize = 11
				initial.Parent = pip
				slot += 1
			end
		end
	end
	for index = slot + 1, 3 do
		local empty = Instance.new("Frame")
		empty.Name = "PartyEmpty" .. index
		empty.Position = UDim2.fromOffset((index - 1) * 24, 0)
		empty.Size = UDim2.fromOffset(20, 20)
		empty.BackgroundColor3 = INK
		empty.BackgroundTransparency = 0.2
		empty.BorderSizePixel = 0
		empty.Parent = row
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(1, 0)
		corner.Parent = empty
		local stroke = Instance.new("UIStroke")
		stroke.Color = MUTED
		stroke.Transparency = 0.7
		stroke.Parent = empty
	end
end

local function refresh_visible(): ()
	if not root then
		return
	end
	local reveal = player:GetAttribute("RevealActive") == true
	local cutscene = player:GetAttribute("CutsceneActive") == true
	root.Visible = hudEnabled and not reveal and not cutscene
end

function ArcadeHUD.start(): ()
	if started then
		return
	end
	started = true

	local hud = playerGui:WaitForChild("HiddenGemsHUD", 10)
	screen = Instance.new("ScreenGui")
	screen.Name = "HiddenGemsArcade"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = false
	screen.DisplayOrder = 12
	screen.Parent = playerGui

	root = Instance.new("Frame")
	root.Name = "Rail"
	-- Bottom-left, above the depth map and the chat line, so the centre stays clear.
	root.AnchorPoint = Vector2.new(0, 1)
	root.Position = UDim2.new(0, 150, 1, -62)
	root.Size = UDim2.fromOffset(452, 94)
	root.BackgroundTransparency = 1
	root.Visible = false
	root.Parent = screen

	local uiScale = Instance.new("UIScale")
	uiScale.Name = "ResponsiveScale"
	uiScale.Parent = root
	local function fit_scale(): ()
		local camera = workspace.CurrentCamera
		local viewport = if camera then camera.ViewportSize else Vector2.new(1280, 720)
		local fit = math.min(viewport.X / 1700, viewport.Y / 900)
		uiScale.Scale = math.clamp(fit, 0.66, 1.05)
	end
	fit_scale()
	local camera = workspace.CurrentCamera
	if camera then
		connect(camera:GetPropertyChangedSignal("ViewportSize"), fit_scale)
	end

	powerTile = make_tile(root, "MULTIPLIER", 0, 130, Color3.fromRGB(122, 220, 190))
	luckTile = make_tile(root, "NORMAL", 134, 96, Color3.fromRGB(70, 232, 255))
	gemsTile = make_tile(root, "GEMS", 234, 132, GOLD)
	collectionTile = make_tile(root, "COLLECTION", 370, 82, Color3.fromRGB(255, 92, 214))

	depthLabel = Instance.new("TextLabel")
	depthLabel.Name = "Depth"
	depthLabel.Position = UDim2.fromOffset(2, 54)
	depthLabel.Size = UDim2.fromOffset(296, 12)
	depthLabel.BackgroundTransparency = 1
	depthLabel.Font = Enum.Font.GothamBold
	depthLabel.Text = "DEPTH 0m"
	depthLabel.TextColor3 = MUTED
	depthLabel.TextSize = 10
	depthLabel.TextXAlignment = Enum.TextXAlignment.Left
	depthLabel.Parent = root

	depthTrack = Instance.new("Frame")
	depthTrack.Name = "DepthTrack"
	depthTrack.Position = UDim2.fromOffset(2, 68)
	depthTrack.Size = UDim2.fromOffset(296, 7)
	depthTrack.BackgroundColor3 = INK
	depthTrack.BackgroundTransparency = 0.15
	depthTrack.BorderSizePixel = 0
	depthTrack.Parent = root
	local trackCorner = Instance.new("UICorner")
	trackCorner.CornerRadius = UDim.new(1, 0)
	trackCorner.Parent = depthTrack

	depthFill = Instance.new("Frame")
	depthFill.Name = "DepthFill"
	depthFill.Size = UDim2.fromScale(0, 1)
	depthFill.BackgroundColor3 = Color3.fromRGB(122, 220, 190)
	depthFill.BorderSizePixel = 0
	depthFill.Parent = depthTrack
	local fillCorner = Instance.new("UICorner")
	fillCorner.CornerRadius = UDim.new(1, 0)
	fillCorner.Parent = depthFill

	partyRow = Instance.new("Frame")
	partyRow.Name = "Party"
	partyRow.AnchorPoint = Vector2.new(0, 0)
	partyRow.Position = UDim2.new(0, 310, 0, 52)
	partyRow.Size = UDim2.fromOffset(76, 22)
	partyRow.BackgroundTransparency = 1
	partyRow.Parent = root

	local function bind(tile: Tile, format: (number) -> string)
		tile.tween.Changed:Connect(function()
			tile.value.Text = format(tile.tween.Value)
		end)
	end
	if powerTile then
		bind(powerTile, function(value: number): string
			return string.format("x%.2f", value)
		end)
	end
	if luckTile then
		bind(luckTile, function(value: number): string
			return string.format("x%.2f", value)
		end)
	end
	if gemsTile then
		bind(gemsTile, format_short)
	end

	connect(player:GetAttributeChangedSignal("Power"), function()
		set_power(number_attribute("Power", 1))
	end)
	connect(player:GetAttributeChangedSignal("MineChain"), function()
		set_power(number_attribute("Power", 1))
	end)
	connect(player:GetAttributeChangedSignal("LuckBonus"), function()
		set_luck(number_attribute("LuckBonus", 1))
	end)
	connect(player:GetAttributeChangedSignal("Gems"), function()
		set_gems(number_attribute("Gems", 0))
	end)
	connect(player:GetAttributeChangedSignal("DepthLevel"), function()
		set_depth(number_attribute("DepthLevel", 0))
	end)
	connect(player:GetAttributeChangedSignal("DepthName"), function()
		set_depth(number_attribute("DepthLevel", 0))
	end)
	connect(player:GetAttributeChangedSignal("TerritoryName"), function()
		set_depth(number_attribute("DepthLevel", 0))
	end)
	connect(player:GetAttributeChangedSignal("CollectionAll"), function()
		set_collection(number_attribute("CollectionAll", 0), number_attribute("CollectionAllTotal", 12))
	end)
	connect(player:GetAttributeChangedSignal("CollectionAllTotal"), function()
		set_collection(number_attribute("CollectionAll", 0), number_attribute("CollectionAllTotal", 12))
	end)
	connect(player:GetAttributeChangedSignal("DeckData"), set_party)
	connect(player:GetAttributeChangedSignal("CardData"), set_party)
	connect(player:GetAttributeChangedSignal("RevealActive"), refresh_visible)
	connect(player:GetAttributeChangedSignal("CutsceneActive"), refresh_visible)

	if hud and hud:IsA("ScreenGui") then
		hudEnabled = hud.Enabled
		connect(hud:GetPropertyChangedSignal("Enabled"), function()
			hudEnabled = hud.Enabled
			refresh_visible()
		end)
	end

	-- Populate before the rail appears, so the first numbers never ease up from zero.
	set_power(number_attribute("Power", 1))
	set_luck(number_attribute("LuckBonus", 1))
	set_gems(number_attribute("Gems", 0))
	set_depth(number_attribute("DepthLevel", 0))
	set_collection(number_attribute("CollectionAll", 0), number_attribute("CollectionAllTotal", 12))
	set_party()
	if powerTile then
		powerTile.tween.Value = number_attribute("Power", 1)
	end
	if luckTile then
		luckTile.tween.Value = number_attribute("LuckBonus", 1)
	end
	if gemsTile then
		gemsTile.tween.Value = number_attribute("Gems", 0)
	end
	refresh_visible()

	-- A gentle idle pulse on the gem total keeps the rail alive between finds without
	-- touching the layout or the other numbers.
	connect(RunService.Heartbeat, function()
		local tile = gemsTile
		if not tile or not root or not root.Visible then
			return
		end
		if gemRate > 0 and os.clock() - lastGemsAt > 6 then
			gemRate = 0
			set_gems(number_attribute("Gems", 0))
		end
	end)
end

function ArcadeHUD.stop(): ()
	started = false
	for _, connection in connections do
		connection:Disconnect()
	end
	connections = {}
	if screen then
		screen:Destroy()
		screen = nil
	end
	root = nil
	powerTile = nil
	luckTile = nil
	gemsTile = nil
	collectionTile = nil
	depthLabel = nil
	depthFill = nil
	depthTrack = nil
	partyRow = nil
end

return ArcadeHUD
