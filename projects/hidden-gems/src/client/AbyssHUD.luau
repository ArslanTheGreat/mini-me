--!strict
-- v58 HUD layer. It is additive: the existing HUD still owns gems, cards, muses and the
-- atlas. This module owns the survival spine, party quickbar, tool wheel and minimap.
-- It never writes a reward. Equipping a Tool is a local Humanoid action; every use is
-- still checked by the server.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local TweenService = game:GetService("TweenService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Cards = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Cards"))
local Atlas = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Atlas"))
local Mining = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Mining"))
local Muses = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Muses"))
local MuseSpotlight = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MuseSpotlight"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local actionRemote = ReplicatedStorage:WaitForChild("HiddenGemsAction", 8) :: RemoteEvent?

local AbyssHUD = {}
local gui: ScreenGui? = nil
local survivalPanel: Frame? = nil
local oxygenFill: Frame? = nil
local oxygenLabel: TextLabel? = nil
local depthLabel: TextLabel? = nil
local zoneLabel: TextLabel? = nil
local scansLabel: TextLabel? = nil
local warningLabel: TextLabel? = nil
local sightingLabel: TextLabel? = nil
local spotlightLabel: TextLabel? = nil
local partyRow: Frame? = nil
local partyPanel: Frame? = nil
local wheel: Frame? = nil
local wheelOpen = false
local minimap: Frame? = nil
local mapDots: { Frame } = {}
local mapSerials: { BasePart } = {}
local lastMap = 0

local WHITE = Color3.fromRGB(238, 246, 250)
local MUTED = Color3.fromRGB(146, 166, 178)
local PANEL = Color3.fromRGB(12, 20, 30)
local CYAN = Color3.fromRGB(116, 238, 224)
local GOLD = Color3.fromRGB(255, 204, 122)

local function corner(parent: Instance, radius: number): ()
	local item = Instance.new("UICorner")
	item.CornerRadius = UDim.new(0, radius)
	item.Parent = parent
end

local function stroke(parent: Instance, color: Color3, thickness: number): UIStroke
	local item = Instance.new("UIStroke")
	item.Color = color
	item.Thickness = thickness
	item.Transparency = 0.15
	item.Parent = parent
	return item
end

local function attribute_number(name: string, fallback: number): number
	local value = player:GetAttribute(name)
	return if type(value) == "number" then value else fallback
end

local function attribute_string(name: string, fallback: string): string
	local value = player:GetAttribute(name)
	return if type(value) == "string" then value else fallback
end

local function make_label(parent: Instance, text: string, size: UDim2, position: UDim2, color: Color3, textSize: number): TextLabel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = size
	label.Position = position
	label.Font = Enum.Font.GothamBold
	label.Text = text
	label.TextColor3 = color
	label.TextSize = textSize
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.TextStrokeTransparency = 0.65
	label.Parent = parent
	return label
end

local function make_panel(parent: Instance, name: string, size: UDim2, position: UDim2, anchor: Vector2): Frame
	local frame = Instance.new("Frame")
	frame.Name = name
	frame.Size = size
	frame.Position = position
	frame.AnchorPoint = anchor
	frame.BackgroundColor3 = PANEL
	frame.BackgroundTransparency = 0.18
	frame.BorderSizePixel = 0
	frame.Parent = parent
	corner(frame, 12)
	stroke(frame, CYAN, 1)
	return frame
end

local function build_survival(parent: Instance): ()
	local panel = make_panel(parent, "SurvivalPanel", UDim2.fromOffset(312, 78), UDim2.new(0, 18, 0, 18), Vector2.new(0, 0))
	survivalPanel = panel
	local title = make_label(panel, "ABYSSAL FORGE · LIFE SUPPORT", UDim2.new(1, -24, 0, 16), UDim2.fromOffset(12, 7), CYAN, 10)
	title.Font = Enum.Font.GothamBold
	local barBack = Instance.new("Frame")
	barBack.Size = UDim2.new(1, -24, 0, 10)
	barBack.Position = UDim2.fromOffset(12, 28)
	barBack.BackgroundColor3 = Color3.fromRGB(20, 32, 42)
	barBack.BorderSizePixel = 0
	barBack.Parent = panel
	corner(barBack, 4)
	oxygenFill = Instance.new("Frame")
	oxygenFill.Size = UDim2.fromScale(1, 1)
	oxygenFill.BackgroundColor3 = CYAN
	oxygenFill.BorderSizePixel = 0
	oxygenFill.Parent = barBack
	corner(oxygenFill, 4)
	oxygenLabel = make_label(panel, "O2 75s", UDim2.new(0.45, 0, 0, 14), UDim2.fromOffset(12, 43), WHITE, 10)
	depthLabel = make_label(panel, "0 m · 0 m rating", UDim2.new(0.55, 0, 0, 14), UDim2.fromOffset(145, 43), MUTED, 10)
	depthLabel.TextXAlignment = Enum.TextXAlignment.Right
	zoneLabel = make_label(panel, "SURFACE", UDim2.new(1, -24, 0, 12), UDim2.fromOffset(12, 60), MUTED, 9)
	scansLabel = make_label(panel, "SCANS 0", UDim2.new(0.5, -12, 0, 12), UDim2.fromOffset(160, 60), GOLD, 9)
	scansLabel.TextXAlignment = Enum.TextXAlignment.Right
	warningLabel = make_label(parent, "", UDim2.new(0.6, 0, 0, 24), UDim2.new(0.5, 0, 0, 216), Color3.fromRGB(255, 166, 100), 12)
	warningLabel.TextXAlignment = Enum.TextXAlignment.Center
	warningLabel.AnchorPoint = Vector2.new(0.5, 0)
	warningLabel.TextTransparency = 1
	sightingLabel = make_label(parent, "", UDim2.new(0.8, 0, 0, 22), UDim2.new(0.5, 0, 0, 244), GOLD, 11)
	sightingLabel.TextXAlignment = Enum.TextXAlignment.Center
	sightingLabel.AnchorPoint = Vector2.new(0.5, 0)
	sightingLabel.TextTransparency = 1
	spotlightLabel = make_label(parent, "", UDim2.new(0.8, 0, 0, 20), UDim2.new(0.5, 0, 0, 270), GOLD, 10)
	spotlightLabel.TextXAlignment = Enum.TextXAlignment.Center
	spotlightLabel.AnchorPoint = Vector2.new(0.5, 0)
	spotlightLabel.TextTransparency = 1
end

local function card_color(id: string): Color3
	local template = Cards.by_id(id)
	return if template then Color3.fromRGB(template.color[1], template.color[2], template.color[3]) else MUTED
end

local function refresh_party(): ()
	local row = partyRow
	if not row then
		return
	end
	for _, child in row:GetChildren() do
		child:Destroy()
	end
	local deck = attribute_string("DeckData", "")
	local cardData = attribute_string("CardData", "")
	local levels: { [string]: number } = {}
	for id, level in string.gmatch(cardData, "([^|;]+)|(%d+)|%d+") do
		levels[id] = tonumber(level) or 1
	end
	local leaderName = ""
	local index = 0
	for id in string.gmatch(deck, "[^,]+") do
		index += 1
		if index > 3 then
			break
		end
		local template = Cards.by_id(id)
		if index == 1 and template then
			leaderName = template.name
		end
		local frame = Instance.new("Frame")
		frame.Name = "PartySlot_" .. index
		frame.Size = UDim2.fromOffset(78, 54)
		frame.Position = UDim2.fromOffset((index - 1) * 84, 0)
		frame.BackgroundColor3 = Color3.fromRGB(18, 28, 40)
		frame.BorderSizePixel = 0
		frame.Parent = row
		corner(frame, 8)
		stroke(frame, card_color(id), 1.5)
		local portrait = Instance.new("Frame")
		portrait.Size = UDim2.fromOffset(28, 28)
		portrait.Position = UDim2.fromOffset(6, 6)
		portrait.BackgroundColor3 = card_color(id)
		portrait.BorderSizePixel = 0
		portrait.Parent = frame
		corner(portrait, 14)
		local name = make_label(frame, if template then template.name else "???", UDim2.new(1, -38, 0, 22), UDim2.fromOffset(38, 6), WHITE, 9)
		name.TextWrapped = true
		local level = make_label(frame, string.format("LV %d", levels[id] or 1), UDim2.new(1, -38, 0, 12), UDim2.fromOffset(38, 28), MUTED, 8)
		level.TextXAlignment = Enum.TextXAlignment.Left
		frame:SetAttribute("CardId", id)
	end
	if index == 0 then
		local empty = make_label(row, "No party · open the deck to equip up to 3", UDim2.fromOffset(330, 30), UDim2.fromOffset(0, 12), MUTED, 10)
		empty.Name = "Empty"
	end
	local summon = Instance.new("TextButton")
	summon.Name = "SummonCompanion"
	summon.Size = UDim2.fromOffset(132, 26)
	summon.Position = UDim2.fromOffset(0, 64)
	summon.BackgroundColor3 = Color3.fromRGB(32, 58, 64)
	summon.Text = "SUMMON LEADER"
	summon.TextColor3 = CYAN
	summon.TextSize = 9
	summon.Font = Enum.Font.GothamBold
	summon.BorderSizePixel = 0
	summon.Parent = row
	corner(summon, 6)
	summon.Activated:Connect(function()
		if actionRemote then
			actionRemote:FireServer("SummonCompanion")
		end
	end)
	local active = player:GetAttribute("CompanionActive") == true
	local name = attribute_string("CompanionName", "")
	if active and name ~= "" then
		summon.Text = "RECALL " .. string.upper(name)
		summon.TextColor3 = GOLD
	elseif leaderName ~= "" then
		summon.Text = "SUMMON " .. string.upper(leaderName)
	end
	local muse = Instance.new("TextButton")
	muse.Name = "SummonMuse"
	muse.Size = UDim2.fromOffset(132, 26)
	muse.Position = UDim2.fromOffset(140, 64)
	muse.BackgroundColor3 = Color3.fromRGB(46, 36, 64)
	muse.Text = "SUMMON MUSE"
	muse.TextColor3 = Color3.fromRGB(196, 160, 255)
	muse.TextSize = 9
	muse.Font = Enum.Font.GothamBold
	muse.BorderSizePixel = 0
	muse.Parent = row
	corner(muse, 6)
	muse.Activated:Connect(function()
		if actionRemote then
			actionRemote:FireServer("SummonMuse")
		end
	end)
	local muse_active = player:GetAttribute("MuseActive") == true
	local muse_name = attribute_string("MuseName", "")
	if muse_active and muse_name ~= "" then
		muse.Text = "RECALL " .. string.upper(muse_name)
		muse.TextColor3 = GOLD
	end
end

local function build_party(parent: Instance): ()
	-- The atlas owns the top-right corner. The party panel sits directly below it on
	-- wide screens, and in the clear top-right corner when the atlas moves left.
	-- The AbyssForgeHUD ignores the topbar inset, so 280 px lands at 222 px on screen,
	-- 14 px below the atlas bottom at 208 px.
	local panel = make_panel(parent, "PartyPanel", UDim2.fromOffset(330, 108), UDim2.new(1, -18, 0, 280), Vector2.new(1, 0))
	partyPanel = panel
	make_label(panel, "SUMMON PARTY · LIVE MINERS", UDim2.new(1, -24, 0, 14), UDim2.fromOffset(12, 6), GOLD, 10)
	partyRow = Instance.new("Frame")
	partyRow.Name = "PartyRow"
	partyRow.BackgroundTransparency = 1
	partyRow.Size = UDim2.new(1, -20, 0, 88)
	partyRow.Position = UDim2.fromOffset(10, 23)
	partyRow.Parent = panel
	refresh_party()
	player:GetAttributeChangedSignal("MuseActive"):Connect(refresh_party)
	player:GetAttributeChangedSignal("MuseName"):Connect(refresh_party)
end

-- The atlas moves left below 700 px, so the party panel follows it: below the atlas
-- on a wide desktop, and in the free top-right corner on a narrow viewport.
local function fit_party(): ()
	local panel = partyPanel
	if not panel then
		return
	end
	local camera = workspace.CurrentCamera
	local width = if camera then camera.ViewportSize.X else 1280
	panel.AnchorPoint = Vector2.new(1, 0)
	if width >= 700 then
		panel.Position = UDim2.new(1, -18, 0, 280)
	else
		panel.Position = UDim2.new(1, -18, 0, 76)
	end
end

local function equip_tool(toolName: string): ()
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local backpack = player:FindFirstChildOfClass("Backpack")
	local tool = (backpack and backpack:FindFirstChild(toolName)) or (character and character:FindFirstChild(toolName))
	if tool and tool:IsA("Tool") then
		humanoid:EquipTool(tool)
	end
end

local function close_wheel(): ()
	wheelOpen = false
	if wheel then
		wheel.Visible = false
	end
end

local function toggle_wheel(): ()
	wheelOpen = not wheelOpen
	if wheel then
		wheel.Visible = wheelOpen
	end
end

local function build_wheel(parent: Instance): ()
	wheel = Instance.new("Frame")
	wheel.Name = "ToolWheel"
	wheel.Size = UDim2.fromOffset(330, 330)
	wheel.Position = UDim2.new(0.5, 0, 0.5, 0)
	wheel.AnchorPoint = Vector2.new(0.5, 0.5)
	wheel.BackgroundColor3 = Color3.fromRGB(10, 18, 28)
	wheel.BackgroundTransparency = 0.05
	wheel.BorderSizePixel = 0
	wheel.Visible = false
	wheel.Parent = parent
	corner(wheel, 165)
	stroke(wheel, CYAN, 1.5)
	local title = make_label(wheel, "TOOL WHEEL · R OR TAP", UDim2.new(1, -24, 0, 18), UDim2.new(0, 12, 0.5, -9), CYAN, 10)
	title.TextXAlignment = Enum.TextXAlignment.Center
	local tools = { "Pickaxe", "Seismic Drill", "Resonance Scanner", "Blasting Charge", "Spelunker's Grapple", "Candela Lantern", "Flare Launcher" }
	for index, name in tools do
		local angle = -math.pi / 2 + (index - 1) / #tools * math.pi * 2
		local button = Instance.new("TextButton")
		button.Name = "Tool_" .. index
		button.Size = UDim2.fromOffset(104, 32)
		button.AnchorPoint = Vector2.new(0.5, 0.5)
		button.Position = UDim2.new(0.5, 0, 0.5, 0) + UDim2.fromOffset(math.cos(angle) * 112, math.sin(angle) * 112)
		button.BackgroundColor3 = Color3.fromRGB(22, 36, 48)
		button.Text = string.format("%d  %s", index, name)
		button.TextColor3 = WHITE
		button.TextSize = 8
		button.Font = Enum.Font.Gotham
		button.BorderSizePixel = 0
		button.Parent = wheel
		corner(button, 16)
		button.Activated:Connect(function()
			equip_tool(name)
			close_wheel()
		end)
	end
end

local function build_tool_button(parent: Instance): ()
	local button = Instance.new("TextButton")
	button.Name = "OpenToolWheel"
	button.Size = UDim2.fromOffset(132, 30)
	button.Position = UDim2.new(0.5, 0, 1, -58)
	button.AnchorPoint = Vector2.new(0.5, 1)
	button.BackgroundColor3 = Color3.fromRGB(20, 42, 54)
	button.Text = "TOOLS  R"
	button.TextColor3 = CYAN
	button.TextSize = 10
	button.Font = Enum.Font.GothamBold
	button.BorderSizePixel = 0
	button.Parent = parent
	corner(button, 8)
	button.Activated:Connect(toggle_wheel)
	local vehicle = Instance.new("TextButton")
	vehicle.Name = "QuickVehicle"
	vehicle.Size = UDim2.fromOffset(132, 30)
	vehicle.Position = UDim2.new(0.5, 0, 1, -92)
	vehicle.AnchorPoint = Vector2.new(0.5, 1)
	vehicle.BackgroundColor3 = Color3.fromRGB(42, 38, 24)
	vehicle.Text = "VEHICLE"
	vehicle.TextColor3 = GOLD
	vehicle.TextSize = 10
	vehicle.Font = Enum.Font.GothamBold
	vehicle.BorderSizePixel = 0
	vehicle.Parent = parent
	corner(vehicle, 8)
	vehicle.Activated:Connect(function()
		if actionRemote then
			actionRemote:FireServer("QuickVehicle")
		end
	end)
end

local function build_minimap(parent: Instance): ()
	local panel = make_panel(parent, "AbyssMap", UDim2.fromOffset(150, 150), UDim2.new(0, 18, 1, -18), Vector2.new(0, 1))
	make_label(panel, "DEPTH MAP", UDim2.new(1, -20, 0, 14), UDim2.fromOffset(10, 7), CYAN, 9)
	local map = Instance.new("Frame")
	map.Name = "Map"
	map.Size = UDim2.fromOffset(130, 112)
	map.Position = UDim2.fromOffset(10, 26)
	map.BackgroundColor3 = Color3.fromRGB(8, 20, 26)
	map.BackgroundTransparency = 0.08
	map.BorderSizePixel = 0
	map.ClipsDescendants = true
	map.Parent = panel
	corner(map, 60)
	stroke(map, Color3.fromRGB(46, 86, 96), 1)
	minimap = map
	for index = 1, 16 do
		local dot = Instance.new("Frame")
		dot.Name = "Blip_" .. index
		dot.Size = UDim2.fromOffset(4, 4)
		dot.AnchorPoint = Vector2.new(0.5, 0.5)
		dot.BackgroundColor3 = CYAN
		dot.BorderSizePixel = 0
		dot.Visible = false
		dot.Parent = map
		corner(dot, 2)
		table.insert(mapDots, dot)
	end
	local center = Instance.new("Frame")
	center.Size = UDim2.fromOffset(6, 6)
	center.AnchorPoint = Vector2.new(0.5, 0.5)
	center.Position = UDim2.fromScale(0.5, 0.5)
	center.BackgroundColor3 = WHITE
	center.BorderSizePixel = 0
	center.Parent = map
	corner(center, 3)
end

local function update_survival(): ()
	local oxygen = attribute_number("Oxygen", 0)
	local maxOxygen = math.max(1, attribute_number("OxygenMax", 75))
	local pressure = attribute_number("Pressure", 0)
	local rating = attribute_number("PressureRating", 120)
	local zone = attribute_string("AbyssZoneName", "Surface")
	local heat = attribute_number("Heat", 0)
	if oxygenFill then
		oxygenFill.Size = UDim2.fromScale(math.clamp(oxygen / maxOxygen, 0, 1), 1)
		oxygenFill.BackgroundColor3 = if oxygen < maxOxygen * 0.25 then Color3.fromRGB(255, 104, 84) elseif oxygen < maxOxygen * 0.5 then GOLD else CYAN
	end
	if oxygenLabel then
		oxygenLabel.Text = string.format("O2 %ds / %ds", math.floor(oxygen), math.floor(maxOxygen))
	end
	if depthLabel then
		depthLabel.Text = string.format("%d m · %d m rating", math.floor(pressure), math.floor(rating))
		depthLabel.TextColor3 = if pressure > rating then Color3.fromRGB(255, 104, 84) else MUTED
	end
	if zoneLabel then
		-- Only the caldera has heat. The reef and trench read heat 0, which looked like a
		-- broken instrument, so the heat line appears only when there is heat to report.
		zoneLabel.Text = if heat > 0
			then string.format("%s · HEAT %d%%", string.upper(zone), heat)
			else string.upper(zone)
	end
	if scansLabel then
		scansLabel.Text = string.format("SCANS %d", math.floor(attribute_number("Scans", 0)))
	end
	-- Life support is an underwater instrument. At the surface the panel hid the world
	-- and made the hub read as a dive site, so it only shows when the player is down.
	if survivalPanel then
		survivalPanel.Visible = pressure > 0.5 or string.lower(zone) ~= "surface"
	end
	if warningLabel then
		local warning = if pressure > rating then "PRESSURE BEYOND SUIT RATING — ASCEND" elseif oxygen <= 0 then "OXYGEN EMPTY — SURFACE OR FIND AIR" elseif heat >= 70 then "HEAT CRITICAL — LEAVE THE CALDERA" else ""
		warningLabel.Text = warning
		warningLabel.TextTransparency = if warning == "" then 1 else 0
	end
end

-- The sighting banner is the world-event hook: name, biome and a live countdown.
-- The server owns the attributes; the HUD only reads them.
local function update_sighting(): ()
	local label = sightingLabel
	if not label then
		return
	end
	local name = attribute_string("MythicalSighting", "")
	local biome = attribute_string("MythicalBiome", "")
	local endsAt = attribute_number("MythicalEnds", 0)
	local left = math.max(0, endsAt - os.time())
	if name == "" or left <= 0 then
		label.TextTransparency = 1
		return
	end
	label.Text = string.format(
		"MYTHICAL SIGHTING · %s · %s · %d:%02d",
		string.upper(name),
		string.upper(biome),
		math.floor(left / 60),
		left % 60
	)
	label.TextTransparency = 0
end

-- Daily Muse spotlight: the same UTC day gives the same girl on every client, so the
-- HUD and the gallery agree without a server round trip.
local function spotlight_ids(): { string }
	local ids: { string } = {}
	for _, territory in Atlas.list() do
		for _, gem in Mining.gems(territory.id) do
			table.insert(ids, gem.id)
		end
	end
	return ids
end

local spotlightIds: { string }? = nil
local lastSpotlightDay = -1

local function update_spotlight(): ()
	local label = spotlightLabel
	if not label then
		return
	end
	local day = MuseSpotlight.day_number(os.time())
	if day == lastSpotlightDay then
		return
	end
	lastSpotlightDay = day
	if not spotlightIds then
		spotlightIds = spotlight_ids()
	end
	local id = MuseSpotlight.for_day(day, spotlightIds)
	local muse = Muses.by_id(id)
	label.Text = string.format("SPOTLIGHT · %s · +2 BOND", string.upper(if muse then muse.name else id))
	label.TextTransparency = 0
end

local function update_minimap(now: number): ()
	local map = minimap
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not map or not root or not root:IsA("BasePart") then
		return
	end
	if now - lastMap < 0.45 then
		return
	end
	lastMap = now
	local world = workspace:FindFirstChild("HiddenGemsWorld")
	if not world then
		return
	end
	local candidates: { BasePart } = {}
	for _, item in world:GetDescendants() do
		if item:IsA("BasePart") and item.Name == "Core" and item:GetAttribute("Mineable") == true then
			table.insert(candidates, item)
		end
	end
	local center = root.Position
	for index, dot in mapDots do
		local part = candidates[index]
		if part then
			local delta = part.Position - center
			local scale = 0.22
			local x = math.clamp(delta.X * scale, -60, 60)
			local z = math.clamp(delta.Z * scale, -52, 52)
			if math.abs(delta.X) < 280 and math.abs(delta.Z) < 240 then
				dot.Position = UDim2.fromScale(0.5 + x / 130, 0.5 + z / 112)
				dot.Visible = true
			else
				dot.Visible = false
			end
		else
			dot.Visible = false
		end
	end
end

local function build(): ()
	if gui then
		return
	end
	local screen = Instance.new("ScreenGui")
	screen.Name = "AbyssForgeHUD"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = true
	screen.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	screen.Parent = playerGui
	gui = screen
	build_survival(screen)
	build_party(screen)
	build_wheel(screen)
	build_tool_button(screen)
	build_minimap(screen)
	local scale = Instance.new("UIScale")
	scale.Name = "ViewportScale"
	scale.Parent = screen
	local function fit(): ()
		local camera = workspace.CurrentCamera
		if not camera then
			return
		end
		local viewport = camera.ViewportSize
		scale.Scale = math.clamp(math.min(viewport.X / 360, viewport.Y / 640), 0.72, 1)
		fit_party()
	end
	fit()
	if workspace.CurrentCamera then
		workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(fit)
	end
	for _, name in { "Oxygen", "OxygenMax", "Pressure", "PressureRating", "AbyssZoneName", "Heat", "Scans" } do
		player:GetAttributeChangedSignal(name):Connect(update_survival)
	end
	for _, name in { "DeckData", "CardData", "CompanionActive", "CompanionName" } do
		player:GetAttributeChangedSignal(name):Connect(refresh_party)
	end
	UserInputService.InputBegan:Connect(function(input: InputObject, processed: boolean)
		if processed then
			return
		end
		if input.KeyCode == Enum.KeyCode.R then
			toggle_wheel()
		elseif input.KeyCode == Enum.KeyCode.One then
			equip_tool("Pickaxe")
		elseif input.KeyCode == Enum.KeyCode.Two then
			equip_tool("Seismic Drill")
		elseif input.KeyCode == Enum.KeyCode.Three then
			equip_tool("Resonance Scanner")
		elseif input.KeyCode == Enum.KeyCode.Four then
			equip_tool("Blasting Charge")
		elseif input.KeyCode == Enum.KeyCode.Five then
			equip_tool("Spelunker's Grapple")
		elseif input.KeyCode == Enum.KeyCode.Six then
			equip_tool("Candela Lantern")
		elseif input.KeyCode == Enum.KeyCode.Seven then
			equip_tool("Flare Launcher")
		end
	end)
	update_survival()
end

function AbyssHUD.start(): ()
	build()
	RunService.RenderStepped:Connect(function()
		local now = os.clock()
		update_minimap(now)
		update_sighting()
		update_spotlight()
	end)
end

return AbyssHUD
