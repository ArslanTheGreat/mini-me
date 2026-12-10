--!strict
-- Client entry point. Presentation only: the server decides every reward.
-- Builds the HUD in code so the place needs no imported UI assets.

local ContentProvider = game:GetService("ContentProvider")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Atlas = require(Shared:WaitForChild("Atlas"))
local Mining = require(Shared:WaitForChild("Mining"))
local Showcase = require(Shared:WaitForChild("Showcase"))
local MuseLayout = require(Shared:WaitForChild("MuseLayout"))
local Muses = require(Shared:WaitForChild("Muses"))
local MuseSpotlight = require(Shared:WaitForChild("MuseSpotlight"))
local CardDeck = require(script.Parent:WaitForChild("CardDeck"))
local CharacterIK = require(script.Parent:WaitForChild("CharacterIK"))
local CutsceneController = require(script.Parent:WaitForChild("CutsceneController"))
local DepthAtmosphere = require(script.Parent:WaitForChild("DepthAtmosphere"))
local AbyssAtmosphere = require(script.Parent:WaitForChild("AbyssAtmosphere"))
local FieldGuide = require(script.Parent:WaitForChild("FieldGuide"))
local HitFeedback = require(script.Parent:WaitForChild("HitFeedback"))
local MiningRhythm = require(script.Parent:WaitForChild("MiningRhythm"))
local AbyssHUD = require(script.Parent:WaitForChild("AbyssHUD"))
local MuseNameplates = require(script.Parent:WaitForChild("MuseNameplates"))
local MythicalReveal = require(script.Parent:WaitForChild("MythicalReveal"))
local PartyTrail = require(script.Parent:WaitForChild("PartyTrail"))
local ActionCamera = require(script.Parent:WaitForChild("ActionCamera"))
local ArcadeHUD = require(script.Parent:WaitForChild("ArcadeHUD"))
local HeatHud = require(script.Parent:WaitForChild("HeatHud"))
local BiomeDirector = require(script.Parent:WaitForChild("BiomeDirector"))
local MotionJuice = require(script.Parent:WaitForChild("MotionJuice"))
local ProspectScope = require(script.Parent:WaitForChild("ProspectScope"))
local RarityReveal = require(script.Parent:WaitForChild("RarityReveal"))
local SignGlow = require(script.Parent:WaitForChild("SignGlow"))
local PickaxeAnimator = require(script.Parent:WaitForChild("PickaxeAnimator"))
local StartScreen = require(script.Parent:WaitForChild("StartScreen"))
local ToolAnimator = require(script.Parent:WaitForChild("ToolAnimator"))
local VehicleControls = require(script.Parent:WaitForChild("VehicleControls"))
local ZoneSoundscape = require(script.Parent:WaitForChild("ZoneSoundscape"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local actionRemote = ReplicatedStorage:WaitForChild("HiddenGemsAction", 8) :: RemoteEvent?

local GOLD = Color3.fromRGB(255, 214, 110)
local CYAN = Color3.fromRGB(70, 220, 255)
local MUTED = Color3.fromRGB(150, 175, 190)
local WHITE = Color3.fromRGB(238, 244, 248)
local PANEL = Color3.fromRGB(12, 16, 28)

-- Client-local UI audio stays out of the 3D mixer; the server owns the world sounds.
local audio = Instance.new("Folder")
audio.Name = "HiddenGemsClientAudio"
audio.Parent = SoundService
local discoverySound = Sfx.make_local(SoundAssets, audio, "Discovery", function()
	return Instance.new("Sound")
end)
task.spawn(function()
	-- Warm the first-discovery cue so the reveal is not silent while the asset downloads.
	pcall(function()
		ContentProvider:PreloadAsync({ discoverySound })
	end)
end)

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsHUD"
gui.ResetOnSpawn = false
-- Respect the Roblox topbar and device safe area instead of drawing underneath it.
gui.IgnoreGuiInset = false
gui.DisplayOrder = 10
gui.Enabled = false
gui.Parent = playerGui

local function make_label(
	parent: Instance,
	text: string,
	position: UDim2,
	size: UDim2,
	color: Color3,
	textSize: number,
	font: Enum.Font
): TextLabel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = position
	label.Size = size
	label.Font = font
	label.Text = text
	label.TextColor3 = color
	label.TextSize = textSize
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.TextYAlignment = Enum.TextYAlignment.Top
	label.Parent = parent
	return label
end

local panel = Instance.new("Frame")
panel.Name = "Stats"
panel.Position = UDim2.fromOffset(24, 24)
panel.Size = UDim2.fromOffset(300, 268)
panel.BackgroundColor3 = PANEL
panel.BackgroundTransparency = 0.08
panel.BorderSizePixel = 0
panel.Parent = gui

local corner = Instance.new("UICorner")
corner.CornerRadius = UDim.new(0, 14)
corner.Parent = panel

local stroke = Instance.new("UIStroke")
stroke.Color = CYAN
stroke.Transparency = 0.55
stroke.Thickness = 1.5
stroke.Parent = panel

local accent = Instance.new("Frame")
accent.Position = UDim2.fromOffset(0, 14)
accent.Size = UDim2.fromOffset(4, 240)
accent.BackgroundColor3 = CYAN
accent.BorderSizePixel = 0
accent.Parent = panel

local accentCorner = Instance.new("UICorner")
accentCorner.CornerRadius = UDim.new(0, 2)
accentCorner.Parent = accent

make_label(panel, "HIDDEN GEMS", UDim2.fromOffset(22, 12), UDim2.fromOffset(250, 24), GOLD, 20, Enum.Font.GothamBold)
local gemsValue = make_label(panel, "0", UDim2.fromOffset(22, 38), UDim2.fromOffset(120, 44), WHITE, 34, Enum.Font.GothamBold)
make_label(panel, "GEMS", UDim2.fromOffset(24, 82), UDim2.fromOffset(110, 16), MUTED, 11, Enum.Font.Gotham)

local powerValue = make_label(panel, "1.00x", UDim2.fromOffset(158, 44), UDim2.fromOffset(120, 30), CYAN, 22, Enum.Font.GothamBold)
make_label(panel, "POWER", UDim2.fromOffset(160, 72), UDim2.fromOffset(110, 16), MUTED, 11, Enum.Font.Gotham)

local pickaxeLabel = make_label(panel, "PICKAXE Lv 1", UDim2.fromOffset(22, 106), UDim2.fromOffset(150, 18), WHITE, 13, Enum.Font.GothamMedium)
local collectionLabel = make_label(panel, "COLLECTION 0/4", UDim2.fromOffset(178, 106), UDim2.fromOffset(106, 18), MUTED, 12, Enum.Font.GothamMedium)
local equippedLabel = make_label(panel, "Equipped: none", UDim2.fromOffset(22, 128), UDim2.fromOffset(260, 18), GOLD, 12, Enum.Font.Gotham)
local museLabel = make_label(panel, "MUSE · none", UDim2.fromOffset(22, 148), UDim2.fromOffset(260, 14), MUTED, 10, Enum.Font.GothamBold)

-- Original vector portrait cards. Every card is built from UI primitives, so the
-- HUD and the discovery reveal need no imported image asset and no upload step.
type PortraitCard = {
	frame: Frame,
	portrait: Frame,
	locked: Frame,
	nameLabel: TextLabel,
	rarityLabel: TextLabel,
	stroke: UIStroke,
	button: TextButton,
	bondPips: { Frame },
}

local function make_portrait(parent: Instance, gem: any, size: Vector2): Frame
	local frame = Instance.new("Frame")
	frame.Name = "Portrait_" .. tostring(gem.id)
	frame.Size = UDim2.fromOffset(size.X, size.Y)
	frame.BackgroundColor3 = Color3.fromRGB(15, 22, 34)
	frame.BorderSizePixel = 0
	frame.ClipsDescendants = true
	frame.Parent = parent

	local frameCorner = Instance.new("UICorner")
	frameCorner.CornerRadius = UDim.new(0, 7)
	frameCorner.Parent = frame

	local wash = Instance.new("UIGradient")
	wash.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(29, 42, 66)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(8, 12, 22)),
	})
	wash.Rotation = 90
	wash.Parent = frame

	local gemColor = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
	local hairColor = gemColor:Lerp(Color3.fromRGB(20, 24, 32), 0.22)
	local skinColor = Color3.fromRGB(236, 202, 178)
	local variant = gem.style or gem.id

	-- Small reusable accessory block for the expedition portrait families below.
	local function piece(
		name: string,
		ax: number,
		ay: number,
		w: number,
		h: number,
		color: Color3,
		z: number?,
		rotation: number?,
		transparency: number?
	): Frame
		local item = Instance.new("Frame")
		item.Name = name
		item.AnchorPoint = Vector2.new(0.5, 0.5)
		item.Position = UDim2.fromScale(ax, ay)
		item.Size = UDim2.fromScale(w, h)
		item.Rotation = rotation or 0
		item.BackgroundColor3 = color
		item.BackgroundTransparency = transparency or 0
		item.BorderSizePixel = 0
		item.ZIndex = z or 2
		item.Parent = frame
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(0, 4)
		corner.Parent = item
		return item
	end

	-- Hair silhouette is per character: a bob, a hood, three ember spikes and a halo.
	-- The cards share the same UI grammar but not the same headshot.
	local hair = Instance.new("Frame")
	hair.Name = "HairSilhouette"
	hair.AnchorPoint = Vector2.new(0.5, 0.5)
	hair.Position = UDim2.fromScale(0.5, 0.34)
	hair.Size = UDim2.fromScale(0.5, 0.48)
	hair.Rotation = 0
	hair.BackgroundColor3 = hairColor
	hair.BorderSizePixel = 0
	hair.Parent = frame

	local hairCorner = Instance.new("UICorner")
	hairCorner.CornerRadius = UDim.new(0, 8)
	hairCorner.Parent = hair

	if variant == "sable" then
		hair.Size = UDim2.fromScale(0.62, 0.6)
		hair.Position = UDim2.fromScale(0.5, 0.35)
		hair.BackgroundColor3 = hairColor:Lerp(Color3.fromRGB(8, 8, 18), 0.45)
		hairCorner.CornerRadius = UDim.new(0, 16)
	elseif variant == "cinder" then
		hair.Size = UDim2.fromScale(0.44, 0.54)
		hair.Rotation = 45
		hairCorner.CornerRadius = UDim.new(0, 4)
	elseif variant == "halcyon" then
		hair.Size = UDim2.fromScale(0.42, 0.48)
		hair.Position = UDim2.fromScale(0.5, 0.33)
		hair.BackgroundColor3 = Color3.fromRGB(255, 228, 154)
		hairCorner.CornerRadius = UDim.new(0, 12)
	else
		-- Mica: a short, round miner's bob.
		hair.Size = UDim2.fromScale(0.52, 0.46)
		hairCorner.CornerRadius = UDim.new(0.5, 0)
	end

	-- Shoulders and torso.
	local body = Instance.new("Frame")
	body.Name = "Body"
	body.AnchorPoint = Vector2.new(0.5, 0)
	body.Position = UDim2.fromScale(0.5, 0.58)
	body.Size = if variant == "halcyon"
		then UDim2.fromScale(0.72, 0.38)
		elseif variant == "sable" then UDim2.fromScale(0.68, 0.36)
		else UDim2.fromScale(0.62, 0.36)
	body.BackgroundColor3 = gemColor:Lerp(Color3.fromRGB(22, 28, 42), 0.35)
	body.BorderSizePixel = 0
	body.Parent = frame

	local bodyCorner = Instance.new("UICorner")
	bodyCorner.CornerRadius = UDim.new(0, 12)
	bodyCorner.Parent = body

	local collar = Instance.new("Frame")
	collar.Name = "Collar"
	collar.AnchorPoint = Vector2.new(0.5, 0)
	collar.Position = UDim2.fromScale(0.5, 0.58)
	collar.Size = if variant == "halcyon"
		then UDim2.fromScale(0.34, 0.12)
		elseif variant == "sable" then UDim2.fromScale(0.2, 0.14)
		else UDim2.fromScale(0.26, 0.12)
	collar.BackgroundColor3 = if variant == "sable" then gemColor:Lerp(Color3.new(0, 0, 0), 0.35) else gemColor
	collar.BorderSizePixel = 0
	collar.Parent = frame

	local collarCorner = Instance.new("UICorner")
	collarCorner.CornerRadius = UDim.new(0, 5)
	collarCorner.Parent = collar

	-- Head.
	local head = Instance.new("Frame")
	head.Name = "Head"
	head.AnchorPoint = Vector2.new(0.5, 0.5)
	head.Position = UDim2.fromScale(0.5, 0.35)
	head.Size = UDim2.fromScale(0.38, 0.38)
	head.BackgroundColor3 = skinColor
	head.BorderSizePixel = 0
	head.ZIndex = 3
	head.Parent = frame

	local headCorner = Instance.new("UICorner")
	headCorner.CornerRadius = UDim.new(0.5, 0)
	headCorner.Parent = head

	-- Distinct accessories: Mica's headlamp, Sable's hood locks, Cinder's ember spikes
	-- and Halcyon's halo. They sit around the same base bust rather than being recolours.
	if variant == "mica" then
		local band = Instance.new("Frame")
		band.Name = "MinerHeadband"
		band.AnchorPoint = Vector2.new(0.5, 0.5)
		band.Position = UDim2.fromScale(0.5, 0.275)
		band.Size = UDim2.fromScale(0.38, 0.055)
		band.BackgroundColor3 = gemColor
		band.BorderSizePixel = 0
		band.ZIndex = 6
		band.Parent = frame
		local bandLight = Instance.new("Frame")
		bandLight.AnchorPoint = Vector2.new(0.5, 0.5)
		bandLight.Position = UDim2.fromScale(0.5, 0.5)
		bandLight.Size = UDim2.fromScale(0.2, 0.7)
		bandLight.BackgroundColor3 = Color3.fromRGB(235, 255, 248)
		bandLight.BorderSizePixel = 0
		bandLight.Parent = band
	elseif variant == "sable" then
		local hoodRim = Instance.new("Frame")
		hoodRim.Name = "HoodRim"
		hoodRim.AnchorPoint = Vector2.new(0.5, 0.5)
		hoodRim.Position = UDim2.fromScale(0.5, 0.36)
		hoodRim.Size = UDim2.fromScale(0.62, 0.6)
		hoodRim.BackgroundTransparency = 1
		hoodRim.ZIndex = 2
		hoodRim.Parent = frame
		local hoodStroke = Instance.new("UIStroke")
		hoodStroke.Color = gemColor
		hoodStroke.Transparency = 0.25
		hoodStroke.Thickness = 2
		hoodStroke.Parent = hoodRim
		local hoodCorner = Instance.new("UICorner")
		hoodCorner.CornerRadius = UDim.new(0, 18)
		hoodCorner.Parent = hoodRim
		for _, x in ipairs({ 0.17, 0.83 }) do
			local lock = Instance.new("Frame")
			lock.Name = "HoodLock"
			lock.AnchorPoint = Vector2.new(0.5, 0)
			lock.Position = UDim2.fromScale(x, 0.26)
			lock.Size = UDim2.fromScale(0.1, 0.4)
			lock.Rotation = if x < 0.5 then 8 else -8
			lock.BackgroundColor3 = hairColor:Lerp(Color3.fromRGB(8, 8, 18), 0.45)
			lock.BorderSizePixel = 0
			lock.ZIndex = 2
			lock.Parent = frame
			local lockCorner = Instance.new("UICorner")
			lockCorner.CornerRadius = UDim.new(0, 5)
			lockCorner.Parent = lock
		end
	elseif variant == "cinder" then
		for index, angle in ipairs({ -32, 0, 28 }) do
			local spike = Instance.new("Frame")
			spike.Name = "EmberSpike"
			spike.AnchorPoint = Vector2.new(0.5, 1)
			spike.Position = UDim2.fromScale(0.34 + index * 0.16, 0.2)
			spike.Size = UDim2.fromScale(0.13, 0.34)
			spike.Rotation = angle
			spike.BackgroundColor3 = gemColor:Lerp(Color3.fromRGB(255, 234, 160), 0.28)
			spike.BorderSizePixel = 0
			spike.ZIndex = 2
			spike.Parent = frame
			local spikeCorner = Instance.new("UICorner")
			spikeCorner.CornerRadius = UDim.new(0, 3)
			spikeCorner.Parent = spike
		end
		local ember = Instance.new("Frame")
		ember.Name = "EmberScar"
		ember.AnchorPoint = Vector2.new(0.5, 0.5)
		ember.Position = UDim2.fromScale(0.62, 0.41)
		ember.Size = UDim2.fromScale(0.055, 0.08)
		ember.Rotation = 30
		ember.BackgroundColor3 = Color3.fromRGB(255, 190, 110)
		ember.BorderSizePixel = 0
		ember.ZIndex = 6
		ember.Parent = frame
	elseif variant == "halcyon" then
		local halo = Instance.new("Frame")
		halo.Name = "Halo"
		halo.AnchorPoint = Vector2.new(0.5, 0.5)
		halo.Position = UDim2.fromScale(0.5, 0.15)
		halo.Size = UDim2.fromScale(0.48, 0.13)
		halo.BackgroundTransparency = 1
		halo.ZIndex = 6
		halo.Parent = frame
		local haloStroke = Instance.new("UIStroke")
		haloStroke.Color = gemColor
		haloStroke.Thickness = 2
		haloStroke.Transparency = 0.05
		haloStroke.Parent = halo
		local haloCorner = Instance.new("UICorner")
		haloCorner.CornerRadius = UDim.new(0.5, 0)
		haloCorner.Parent = halo
		for _, x in ipairs({ 0.2, 0.8 }) do
			local panel = Instance.new("Frame")
			panel.Name = "LongHair"
			panel.AnchorPoint = Vector2.new(0.5, 0)
			panel.Position = UDim2.fromScale(x, 0.28)
			panel.Size = UDim2.fromScale(0.09, 0.42)
			panel.BackgroundColor3 = gemColor:Lerp(Color3.fromRGB(255, 255, 255), 0.18)
			panel.BorderSizePixel = 0
			panel.ZIndex = 2
			panel.Parent = frame
			local panelCorner = Instance.new("UICorner")
			panelCorner.CornerRadius = UDim.new(0, 4)
			panelCorner.Parent = panel
		end
	elseif variant == "lantern" then
		-- Hollow Lanterns common: a calcite circlet with a lit centre stone.
		hair.Size = UDim2.fromScale(0.54, 0.46)
		hairCorner.CornerRadius = UDim.new(0.5, 0)
		local circlet = piece("CalciteCirclet", 0.5, 0.245, 0.46, 0.06, gemColor, 6)
		circlet.BackgroundColor3 = gemColor:Lerp(Color3.fromRGB(255, 255, 255), 0.2)
		piece("CircletLamp", 0.5, 0.245, 0.1, 0.1, Color3.fromRGB(238, 255, 250), 7)
		piece("LanternLockL", 0.24, 0.45, 0.08, 0.34, hairColor, 2, 6)
		piece("LanternLockR", 0.76, 0.45, 0.08, 0.34, hairColor, 2, -6)
	elseif variant == "veil" then
		-- Hollow Lanterns rare: a long fluorite veil with a glowing rim.
		hair.Size = UDim2.fromScale(0.6, 0.56)
		hair.BackgroundColor3 = hairColor:Lerp(Color3.fromRGB(255, 255, 255), 0.08)
		piece("VeilPanelL", 0.17, 0.5, 0.13, 0.64, hairColor, 1, -4, 0.28)
		piece("VeilPanelR", 0.83, 0.5, 0.13, 0.64, hairColor, 1, 4, 0.28)
		local rim = piece("VeilRim", 0.5, 0.34, 0.62, 0.62, Color3.new(1, 1, 1), 2, 0, 1)
		local rimStroke = Instance.new("UIStroke")
		rimStroke.Color = gemColor
		rimStroke.Transparency = 0.2
		rimStroke.Thickness = 2
		rimStroke.Parent = rim
		local rimCorner = Instance.new("UICorner")
		rimCorner.CornerRadius = UDim.new(0, 20)
		rimCorner.Parent = rim
	elseif variant == "bloom" then
		-- Hollow Lanterns epic: amethyst blooms growing through the hair.
		hair.Size = UDim2.fromScale(0.5, 0.44)
		for index, x in ipairs({ 0.35, 0.5, 0.65 }) do
			local bloom = piece(
				"AmethystBloom",
				x,
				0.13 + (index % 2) * 0.03,
				0.13,
				0.13,
				gemColor:Lerp(Color3.fromRGB(255, 240, 255), 0.12 * index),
				6,
				45
			)
			local bloomCorner = Instance.new("UICorner")
			bloomCorner.CornerRadius = UDim.new(0, 2)
			bloomCorner.Parent = bloom
		end
		piece("BloomBand", 0.5, 0.25, 0.42, 0.05, hairColor:Lerp(gemColor, 0.4), 5)
	elseif variant == "wreath" then
		-- Hollow Lanterns legendary: a silver wreath above the water.
		hair.Size = UDim2.fromScale(0.52, 0.46)
		hair.BackgroundColor3 = gemColor:Lerp(Color3.fromRGB(255, 255, 255), 0.25)
		local wreath = piece("SilverWreath", 0.5, 0.13, 0.5, 0.14, Color3.new(1, 1, 1), 6, 0, 1)
		local wreathStroke = Instance.new("UIStroke")
		wreathStroke.Color = Color3.fromRGB(232, 244, 250)
		wreathStroke.Thickness = 2
		wreathStroke.Transparency = 0.05
		wreathStroke.Parent = wreath
		local wreathCorner = Instance.new("UICorner")
		wreathCorner.CornerRadius = UDim.new(0.5, 0)
		wreathCorner.Parent = wreath
		piece("WreathGem", 0.5, 0.075, 0.08, 0.08, gemColor, 7, 45)
		piece("WreathLockL", 0.22, 0.48, 0.09, 0.4, Color3.fromRGB(238, 246, 250), 2, 5, 0.15)
		piece("WreathLockR", 0.78, 0.48, 0.09, 0.4, Color3.fromRGB(238, 246, 250), 2, -5, 0.15)
	elseif variant == "helm" then
		-- Lost Meridian common: a garnet-set ruin helm.
		hair.Size = UDim2.fromScale(0.62, 0.58)
		hair.BackgroundColor3 = gemColor:Lerp(Color3.fromRGB(44, 46, 56), 0.62)
		hairCorner.CornerRadius = UDim.new(0, 10)
		piece("HelmBrow", 0.5, 0.27, 0.5, 0.06, gemColor, 6)
		piece("HelmCrest", 0.5, 0.1, 0.07, 0.2, gemColor:Lerp(Color3.fromRGB(255, 226, 210), 0.2), 5, 0)
		piece("HelmGuardL", 0.2, 0.42, 0.09, 0.22, gemColor:Lerp(Color3.fromRGB(30, 32, 40), 0.7), 4)
		piece("HelmGuardR", 0.8, 0.42, 0.09, 0.22, gemColor:Lerp(Color3.fromRGB(30, 32, 40), 0.7), 4)
	elseif variant == "topknot" then
		-- Lost Meridian rare: a jade chisel and a high topknot.
		hair.Size = UDim2.fromScale(0.5, 0.44)
		piece("TopknotBack", 0.5, 0.52, 0.16, 0.5, hairColor, 1)
		piece("TopknotKnot", 0.5, 0.075, 0.16, 0.13, hairColor, 6)
		piece("TopknotBand", 0.5, 0.16, 0.3, 0.05, gemColor, 6)
		piece("JadeMark", 0.64, 0.4, 0.06, 0.1, gemColor, 6, 30)
	elseif variant == "sun" then
		-- Lost Meridian epic: a gold sun disc behind the head.
		hair.Size = UDim2.fromScale(0.46, 0.42)
		local disc = piece("SunDisc", 0.5, 0.28, 0.58, 0.58, Color3.new(1, 1, 1), 1, 0, 1)
		local discStroke = Instance.new("UIStroke")
		discStroke.Color = gemColor
		discStroke.Transparency = 0.2
		discStroke.Thickness = 3
		discStroke.Parent = disc
		local discCorner = Instance.new("UICorner")
		discCorner.CornerRadius = UDim.new(0.5, 0)
		discCorner.Parent = disc
		for index = 1, 4 do
			piece("SunRay", 0.5, 0.28, 0.045, 0.72, gemColor, 1, (index - 1) * 45, 0.45)
		end
		piece("SunGem", 0.5, 0.13, 0.1, 0.1, gemColor:Lerp(Color3.fromRGB(255, 255, 255), 0.3), 7, 45)
	elseif variant == "prism" then
		-- Lost Meridian legendary: a faceted relic prism.
		hair.Size = UDim2.fromScale(0.48, 0.44)
		local prism = piece("RelicPrism", 0.5, 0.11, 0.26, 0.26, Color3.new(1, 1, 1), 6, 45, 1)
		local prismStroke = Instance.new("UIStroke")
		prismStroke.Color = gemColor
		prismStroke.Thickness = 2
		prismStroke.Transparency = 0.1
		prismStroke.Parent = prism
		piece("PrismCore", 0.5, 0.11, 0.1, 0.1, gemColor:Lerp(Color3.fromRGB(255, 255, 255), 0.35), 7, 45)
		piece("PrismFacetL", 0.29, 0.3, 0.09, 0.09, gemColor, 3, 45, 0.4)
		piece("PrismFacetR", 0.71, 0.3, 0.09, 0.09, gemColor, 3, 45, 0.4)
	end

	-- Hair fringe across the forehead, kept to two simple geometric strokes.
	local fringe = Instance.new("Frame")
	fringe.Name = "Fringe"
	fringe.AnchorPoint = Vector2.new(0.5, 0)
	fringe.Position = UDim2.fromScale(0.5, 0.17)
	fringe.Size = if variant == "sable"
		then UDim2.fromScale(0.4, 0.17)
		elseif variant == "halcyon" then UDim2.fromScale(0.3, 0.1)
		else UDim2.fromScale(0.34, 0.13)
	fringe.BackgroundColor3 = if variant == "halcyon" then hairColor:Lerp(Color3.fromRGB(255, 255, 255), 0.3) else hairColor
	fringe.BorderSizePixel = 0
	fringe.ZIndex = 4
	fringe.Parent = frame

	local fringeCorner = Instance.new("UICorner")
	fringeCorner.CornerRadius = UDim.new(0, 4)
	fringeCorner.Parent = fringe

	for _, x in ipairs({ 0.42, 0.58 }) do
		local eye = Instance.new("Frame")
		eye.Name = "Eye"
		eye.AnchorPoint = Vector2.new(0.5, 0.5)
		eye.Position = UDim2.fromScale(x, 0.38)
		eye.Size = UDim2.fromScale(0.045, 0.045)
		local eyeColor = if variant == "cinder"
			then Color3.fromRGB(255, 176, 102)
			elseif variant == "halcyon" then Color3.fromRGB(255, 214, 110)
			elseif variant == "sable" and x == 0.42 then gemColor
			else Color3.fromRGB(25, 31, 42)
		eye.BackgroundColor3 = eyeColor
		eye.BorderSizePixel = 0
		eye.ZIndex = 5
		eye.Parent = frame

		local eyeCorner = Instance.new("UICorner")
		eyeCorner.CornerRadius = UDim.new(0.5, 0)
		eyeCorner.Parent = eye
	end

	-- Gem crest on the chest.
	local crest = Instance.new("Frame")
	crest.Name = "GemCrest"
	crest.AnchorPoint = Vector2.new(0.5, 0.5)
	crest.Position = UDim2.fromScale(0.5, 0.78)
	crest.Size = if variant == "sable"
		then UDim2.fromScale(0.1, 0.2)
		elseif variant == "halcyon" then UDim2.fromScale(0.15, 0.15)
		else UDim2.fromScale(0.16, 0.16)
	crest.Rotation = if variant == "sable" then 0 elseif variant == "halcyon" then 0 else 45
	crest.BackgroundColor3 = gemColor
	crest.BorderSizePixel = 0
	crest.ZIndex = 5
	crest.Parent = frame

	local crestCorner = Instance.new("UICorner")
	crestCorner.CornerRadius = UDim.new(0, 2)
	crestCorner.Parent = crest

	local crestShine = Instance.new("Frame")
	crestShine.Name = "Shine"
	crestShine.AnchorPoint = Vector2.new(0.5, 0.5)
	crestShine.Position = UDim2.fromScale(0.5, 0.5)
	crestShine.Size = UDim2.fromScale(0.35, 0.35)
	crestShine.BackgroundColor3 = Color3.new(1, 1, 1)
	crestShine.BackgroundTransparency = 0.35
	crestShine.BorderSizePixel = 0
	crestShine.Parent = crest

	local portraitStroke = Instance.new("UIStroke")
	portraitStroke.Color = gemColor
	portraitStroke.Transparency = 0.55
	portraitStroke.Thickness = 1
	portraitStroke.Parent = frame

	return frame
end

local function make_card(parent: Instance, gem: any, index: number): PortraitCard
	local frame = Instance.new("Frame")
	frame.Name = "Card_" .. gem.id
	frame.Position = UDim2.fromOffset(22 + (index - 1) * 68, 166)
	frame.Size = UDim2.fromOffset(64, 86)
	frame.BackgroundColor3 = Color3.fromRGB(19, 27, 42)
	frame.BorderSizePixel = 0
	frame.Parent = parent

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 7)
	corner.Parent = frame

	local stroke = Instance.new("UIStroke")
	stroke.Color = MUTED
	stroke.Transparency = 0.55
	stroke.Thickness = 1
	stroke.Parent = frame

	local portrait = make_portrait(frame, gem, Vector2.new(56, 50))
	portrait.Position = UDim2.fromOffset(4, 4)

	local locked = Instance.new("Frame")
	locked.Name = "Locked"
	locked.Position = UDim2.fromOffset(4, 4)
	locked.Size = UDim2.fromOffset(56, 50)
	locked.BackgroundColor3 = Color3.fromRGB(9, 13, 22)
	locked.BackgroundTransparency = 0.15
	locked.BorderSizePixel = 0
	locked.ZIndex = 6
	locked.Parent = frame

	local lockedCorner = Instance.new("UICorner")
	lockedCorner.CornerRadius = UDim.new(0, 5)
	lockedCorner.Parent = locked

	local question = Instance.new("TextLabel")
	question.BackgroundTransparency = 1
	question.Size = UDim2.fromScale(1, 1)
	question.Font = Enum.Font.GothamBold
	question.Text = "?"
	question.TextColor3 = MUTED
	question.TextSize = 24
	question.Parent = locked

	local nameLabel = Instance.new("TextLabel")
	nameLabel.BackgroundTransparency = 1
	nameLabel.Position = UDim2.fromOffset(2, 55)
	nameLabel.Size = UDim2.fromOffset(60, 15)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = "???"
	nameLabel.TextColor3 = MUTED
	nameLabel.TextScaled = true
	nameLabel.Parent = frame

	local rarityLabel = Instance.new("TextLabel")
	rarityLabel.BackgroundTransparency = 1
	rarityLabel.Position = UDim2.fromOffset(2, 69)
	rarityLabel.Size = UDim2.fromOffset(60, 10)
	rarityLabel.Font = Enum.Font.GothamMedium
	rarityLabel.Text = "LOCKED"
	rarityLabel.TextColor3 = MUTED
	rarityLabel.TextSize = 8
	rarityLabel.TextXAlignment = Enum.TextXAlignment.Center
	rarityLabel.Parent = frame

	-- Five small bond pips sit under the rarity line. They are deliberately tiny: the
	-- portrait remains the hero, while a finished bond still reads at a glance.
	local bondPips: { Frame } = {}
	for pipIndex = 1, 5 do
		local pip = Instance.new("Frame")
		pip.Name = "BondPip" .. pipIndex
		pip.Position = UDim2.fromOffset(18 + (pipIndex - 1) * 6, 80)
		pip.Size = UDim2.fromOffset(4, 4)
		pip.BackgroundColor3 = MUTED
		pip.BackgroundTransparency = 0.55
		pip.BorderSizePixel = 0
		pip.ZIndex = 7
		pip.Parent = frame
		local pipCorner = Instance.new("UICorner")
		pipCorner.CornerRadius = UDim.new(0.5, 0)
		pipCorner.Parent = pip
		table.insert(bondPips, pip)
	end

	-- The whole portrait is the touch target. The server re-checks discovery, so a
	-- stale or tampered HUD cannot make an undiscovered Muse selectable.
	local button = Instance.new("TextButton")
	button.Name = "SelectMuse"
	button.Size = UDim2.fromScale(1, 1)
	button.BackgroundTransparency = 1
	button.BorderSizePixel = 0
	button.Text = ""
	button.ZIndex = 20
	button.Parent = frame
	button.Activated:Connect(function()
		if button:GetAttribute("Found") ~= true then
			return
		end
		local remote = actionRemote
		if remote and remote:IsA("RemoteEvent") then
			remote:FireServer("SetMuse", gem.id)
		end
	end)

	return {
		frame = frame,
		portrait = portrait,
		locked = locked,
		nameLabel = nameLabel,
		rarityLabel = rarityLabel,
		stroke = stroke,
		button = button,
		bondPips = bondPips,
	}
end

-- ------------------------------------------------------------------ Muse gallery
-- The four HUD portraits are the quick-select row. The gallery is the album: all twelve
-- living gems, their authored Muse titles and their five-rank bond track. It reuses the
-- same vector portraits rather than introducing a second art style.
local museButton = Instance.new("TextButton")
museButton.Name = "MuseGalleryButton"
museButton.Position = UDim2.fromOffset(24, 304)
museButton.Size = UDim2.fromOffset(300, 44)
museButton.BackgroundColor3 = Color3.fromRGB(26, 22, 16)
museButton.BackgroundTransparency = 0.06
museButton.BorderSizePixel = 0
museButton.Font = Enum.Font.GothamBold
museButton.Text = "MUSES · 0/12"
museButton.TextColor3 = GOLD
museButton.TextSize = 11
museButton.ZIndex = 12
museButton.Parent = gui
local museButtonCorner = Instance.new("UICorner")
museButtonCorner.CornerRadius = UDim.new(0, 10)
museButtonCorner.Parent = museButton
local museButtonStroke = Instance.new("UIStroke")
museButtonStroke.Color = GOLD
museButtonStroke.Transparency = 0.55
museButtonStroke.Thickness = 1
museButtonStroke.Parent = museButton

local museModal = Instance.new("Frame")
museModal.Name = "MuseGallery"
museModal.AnchorPoint = Vector2.new(0.5, 0.5)
museModal.Position = UDim2.fromScale(0.5, 0.5)
museModal.Size = UDim2.fromOffset(940, 590)
museModal.BackgroundColor3 = Color3.fromRGB(10, 14, 24)
museModal.BackgroundTransparency = 0.02
museModal.BorderSizePixel = 0
museModal.Visible = false
museModal.ZIndex = 80
museModal.Parent = gui
local museModalCorner = Instance.new("UICorner")
museModalCorner.CornerRadius = UDim.new(0, 17)
museModalCorner.Parent = museModal
local museModalStroke = Instance.new("UIStroke")
museModalStroke.Color = GOLD
museModalStroke.Transparency = 0.4
museModalStroke.Thickness = 1.5
museModalStroke.Parent = museModal
local museScale = Instance.new("UIScale")
museScale.Parent = museModal

local museHeader = make_label(
	museModal,
	"THE GEM MUSES",
	UDim2.fromOffset(22, 14),
	UDim2.fromOffset(460, 28),
	GOLD,
	20,
	Enum.Font.GothamBlack
)
museHeader.ZIndex = 81
local museSubtitle = make_label(
	museModal,
	"Twelve characters, twelve stories. Bond by shattering veins with your chosen Muse.",
	UDim2.fromOffset(22, 42),
	UDim2.fromOffset(700, 18),
	MUTED,
	11,
	Enum.Font.Gotham
)
museSubtitle.TextTruncate = Enum.TextTruncate.AtEnd
museSubtitle.ZIndex = 81

local museClose = Instance.new("TextButton")
museClose.AnchorPoint = Vector2.new(1, 0)
museClose.Position = UDim2.new(1, -16, 0, 12)
museClose.Size = UDim2.fromOffset(44, 44)
museClose.BackgroundColor3 = Color3.fromRGB(32, 42, 58)
museClose.BorderSizePixel = 0
museClose.Font = Enum.Font.GothamBold
museClose.Text = "X"
museClose.TextColor3 = WHITE
museClose.TextSize = 15
museClose.ZIndex = 82
museClose.Parent = museModal
local museCloseCorner = Instance.new("UICorner")
museCloseCorner.CornerRadius = UDim.new(0, 7)
museCloseCorner.Parent = museClose

local museGrid = Instance.new("ScrollingFrame")
museGrid.Name = "MuseGrid"
museGrid.Position = UDim2.fromOffset(30, 78)
museGrid.Size = UDim2.fromOffset(880, 456)
museGrid.BackgroundTransparency = 1
museGrid.BorderSizePixel = 0
museGrid.ScrollBarThickness = 4
museGrid.ScrollBarImageColor3 = MUTED
museGrid.ScrollingDirection = Enum.ScrollingDirection.Y
museGrid.CanvasSize = UDim2.fromOffset(0, 0)
museGrid.AutomaticCanvasSize = Enum.AutomaticSize.None
museGrid.ZIndex = 81
museGrid.Parent = museModal
local museGridLayout = Instance.new("UIGridLayout")
museGridLayout.CellSize = UDim2.fromOffset(208, 148)
museGridLayout.CellPadding = UDim2.fromOffset(8, 6)
museGridLayout.SortOrder = Enum.SortOrder.LayoutOrder
museGridLayout.Parent = museGrid

local museFoot = make_label(
	museModal,
	"Tap a discovered Muse to make her your companion. Bond ranks are cosmetic; no stat is hidden behind affection.",
	UDim2.fromOffset(30, 550),
	UDim2.fromOffset(880, 18),
	MUTED,
	10,
	Enum.Font.Gotham
)
museFoot.TextWrapped = true
museFoot.ZIndex = 82

local function fit_muse(): ()
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	local layout = MuseLayout.for_viewport(camera.ViewportSize.X, camera.ViewportSize.Y)
	museModal.Size = UDim2.fromOffset(layout.modalWidth, layout.modalHeight)
	museScale.Scale = layout.scale
	museHeader.Position = if layout.compact then UDim2.fromOffset(16, 12) else UDim2.fromOffset(22, 14)
	museHeader.Size = UDim2.fromOffset(layout.headerWidth, 28)
	museSubtitle.Position = if layout.compact then UDim2.fromOffset(16, 42) else UDim2.fromOffset(22, 42)
	museSubtitle.Size = UDim2.fromOffset(layout.subtitleWidth, 18)
	museClose.Position = if layout.compact then UDim2.new(1, -10, 0, 10) else UDim2.new(1, -16, 0, 12)
	museClose.Size = UDim2.fromOffset(layout.closeSize, layout.closeSize)
	museClose.TextSize = layout.closeTextSize
	museGrid.Position = UDim2.fromOffset(layout.gridX, layout.gridY)
	museGrid.Size = UDim2.fromOffset(layout.gridWidth, layout.gridHeight)
	museGridLayout.CellSize = UDim2.fromOffset(layout.cellWidth, layout.cellHeight)
	museGrid.CanvasSize = UDim2.fromOffset(0, layout.canvasHeight)
	if layout.compact then
		museFoot.Position = UDim2.new(0, layout.footX, 1, -layout.footY)
	else
		museFoot.Position = UDim2.fromOffset(layout.footX, layout.footY)
	end
	museFoot.Size = UDim2.fromOffset(layout.footWidth, layout.footHeight)
end
fit_muse()

local function gallery_string(name: string, fallback: string): string
	local value = player:GetAttribute(name)
	if typeof(value) == "string" then
		return value
	end
	return fallback
end

local function muse_bonds(): { [string]: number }
	return Muses.decode(gallery_string("MuseData", ""))
end

local function update_muse_header(): ()
	local id = gallery_string("MuseId", "")
	local muse = if id ~= "" then Muses.by_id(id) else nil
	if not muse then
		museSubtitle.Text = "Twelve characters, twelve stories. Bond by shattering veins with your chosen Muse."
		return
	end
	local points = muse_bonds()[id] or 0
	museSubtitle.Text = string.format(
		"%s · %s — %s",
		string.upper(muse.name),
		muse.title,
		Muses.line(id, Muses.rank(points))
	)
end

local function select_muse(id: string): ()
	local remote = actionRemote
	if remote and remote:IsA("RemoteEvent") then
		remote:FireServer("SetMuse", id)
	end
end

local function build_gallery(): ()
	for _, child in museGrid:GetChildren() do
		if child:IsA("Frame") then
			child:Destroy()
		end
	end
	update_muse_header()
	-- The album is global: a Muse discovered in the cavern must not look locked while the
	-- player is standing in the quarry. The HUD strip keeps using territory-scoped ids.
	local collection = gallery_string("AllCollectionIds", "")
	local found: { [string]: boolean } = {}
	for id in string.gmatch(collection, "[^,]+") do
		found[id] = true
	end
	local bonds = muse_bonds()
	local selected = gallery_string("MuseId", "")
	local cardWidth = museGridLayout.CellSize.X.Offset
	local innerWidth = cardWidth - 28

	local order: { any } = {}
	for _, territory in Atlas.list() do
		for _, gem in Mining.gems(territory.id) do
			table.insert(order, gem)
		end
	end
	local spotlightIds: { string } = {}
	for _, gem in order do
		table.insert(spotlightIds, gem.id)
	end
	local spotlight = MuseSpotlight.for_day(MuseSpotlight.day_number(os.time()), spotlightIds)
	for index, gem in order do
		local isFound = found[gem.id] == true
		local isMuse = selected == gem.id
		local points = math.clamp(bonds[gem.id] or 0, 0, Muses.max_points())
		local rank = Muses.rank(points)
		local _, _, nextThreshold = Muses.progress(points)
		local progressText = if nextThreshold then string.format("%d/%d", points, nextThreshold) else "MAX"
		local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
		local muse = Muses.by_id(gem.id)
		local card = Instance.new("Frame")
		card.Name = "Muse_" .. gem.id
		card.Size = UDim2.fromOffset(cardWidth, 148)
		card.BackgroundColor3 = Color3.fromRGB(18, 26, 40)
		card.BorderSizePixel = 0
		card.LayoutOrder = index
		card.ZIndex = 82
		card.Parent = museGrid
		local cardCorner = Instance.new("UICorner")
		cardCorner.CornerRadius = UDim.new(0, 10)
		cardCorner.Parent = card
		local cardStroke = Instance.new("UIStroke")
		cardStroke.Color = if isMuse then GOLD elseif isFound then color else MUTED
		cardStroke.Transparency = if isMuse then 0 else 0.58
		cardStroke.Thickness = if isMuse then 2.2 else 1
		cardStroke.Parent = card

		local portrait = make_portrait(card, gem, Vector2.new(innerWidth, 92))
		portrait.Position = UDim2.fromOffset(14, 8)
		portrait.ZIndex = 83
		-- Keep the portrait visible for an undiscovered Muse, but dim it under the veil.
		-- That is the hidden-gem tease: a silhouette to recognise, not a blank slot.
		portrait.Visible = true

		if not isFound then
			local veil = Instance.new("Frame")
			veil.Position = UDim2.fromOffset(14, 8)
			veil.Size = UDim2.fromOffset(innerWidth, 92)
			veil.BackgroundColor3 = Color3.fromRGB(9, 13, 22)
			veil.BackgroundTransparency = 0.52
			veil.BorderSizePixel = 0
			veil.ZIndex = 84
			veil.Parent = card
			local veilCorner = Instance.new("UICorner")
			veilCorner.CornerRadius = UDim.new(0, 7)
			veilCorner.Parent = veil
			local unknown = make_label(veil, "?", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), MUTED, 30, Enum.Font.GothamBold)
			unknown.TextXAlignment = Enum.TextXAlignment.Center
			unknown.TextYAlignment = Enum.TextYAlignment.Center
			unknown.ZIndex = 85
		end

		local nameLabel = make_label(
			card,
			if isFound then gem.name else "Unknown Muse",
			UDim2.fromOffset(14, 104),
			UDim2.fromOffset(innerWidth, 14),
			if isMuse then GOLD elseif isFound then color else MUTED,
			12,
			Enum.Font.GothamBold
		)
		nameLabel.ZIndex = 83
		local titleLabel = make_label(
			card,
			if isFound and muse then muse.title else "Find her in the frontier",
			UDim2.fromOffset(14, 119),
			UDim2.fromOffset(innerWidth, 13),
			MUTED,
			9,
			Enum.Font.Gotham
		)
		titleLabel.TextTruncate = Enum.TextTruncate.AtEnd
		titleLabel.ZIndex = 83
		local bondLabel = make_label(
			card,
			if isFound then string.rep("★", rank) .. string.rep("☆", 5 - rank) .. " · " .. progressText else "LOCKED",
			UDim2.fromOffset(14, 134),
			UDim2.fromOffset(innerWidth, 10),
			if isMuse then GOLD else MUTED,
			9,
			Enum.Font.GothamBold
		)
		bondLabel.ZIndex = 83

		if isMuse and gem.id ~= spotlight then
			local tag = make_label(card, "MUSE", UDim2.fromOffset(cardWidth - 58, 12), UDim2.fromOffset(44, 12), GOLD, 9, Enum.Font.GothamBlack)
			tag.TextXAlignment = Enum.TextXAlignment.Right
			tag.ZIndex = 86
		end
		if gem.id == spotlight then
			local tag = make_label(card, "SPOTLIGHT", UDim2.fromOffset(cardWidth - 78, 12), UDim2.fromOffset(64, 12), GOLD, 9, Enum.Font.GothamBlack)
			tag.TextXAlignment = Enum.TextXAlignment.Right
			tag.ZIndex = 86
		end

		local button = Instance.new("TextButton")
		button.Name = "SelectMuse"
		button.Size = UDim2.fromScale(1, 1)
		button.BackgroundTransparency = 1
		button.Text = ""
		button.ZIndex = 90
		button.Active = isFound
		button.Parent = card
		if isFound then
			button.Activated:Connect(function()
				select_muse(gem.id)
			end)
		end
	end
end

local function update_muse_button(): ()
	local bonds = muse_bonds()
	local complete = Muses.completed(bonds)
	museButton.Text = string.format(
		"MUSES · %d/12 · %d RANKS",
		Muses.bonded(bonds),
		Muses.total_rank(bonds)
	)
	museFoot.Text = string.format(
		"%d/12 bonds complete · tap a discovered Muse · ranks are cosmetic",
		complete
	)
end

local function set_muse_modal(visible: boolean): ()
	if visible then
		fit_muse()
		museModal.Visible = true
		build_gallery()
		update_muse_button()
	else
		museModal.Visible = false
	end
end

if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
		fit_muse()
		if museModal.Visible then
			build_gallery()
		end
	end)
end

museButton.Activated:Connect(function()
	set_muse_modal(true)
end)
museClose.Activated:Connect(function()
	set_muse_modal(false)
end)

local collectionCards: { PortraitCard } = {}
local collectionTerritory = ""

-- The HUD shows the four gems of the territory the player is standing in. Rebuild the
-- strip on travel so Hollow Lanterns never shows the quarry roster.
local function build_collection(territoryId: string)
	for _, card in collectionCards do
		card.frame:Destroy()
	end
	table.clear(collectionCards)
	for index, gem in Mining.gems(territoryId) do
		collectionCards[index] = make_card(panel, gem, index)
	end
	collectionTerritory = territoryId
end

-- A compact expedition atlas at the top-right: each launch territory, its materials and
-- whether the gate is open. The server packs the progress into one AtlasData attribute.
type AtlasRow = {
	frame: Frame,
	nameLabel: TextLabel,
	statusLabel: TextLabel,
	materialsLabel: TextLabel,
	dot: Frame,
	stroke: UIStroke,
}

local atlasPanel = Instance.new("Frame")
atlasPanel.Name = "Atlas"
atlasPanel.AnchorPoint = Vector2.new(1, 0)
atlasPanel.Position = UDim2.new(1, -24, 0, 24)
atlasPanel.Size = UDim2.fromOffset(268, 184)
atlasPanel.BackgroundColor3 = PANEL
atlasPanel.BackgroundTransparency = 0.08
atlasPanel.BorderSizePixel = 0
atlasPanel.Parent = gui

local atlasCorner = Instance.new("UICorner")
atlasCorner.CornerRadius = UDim.new(0, 14)
atlasCorner.Parent = atlasPanel

local atlasStroke = Instance.new("UIStroke")
atlasStroke.Color = CYAN
atlasStroke.Transparency = 0.65
atlasStroke.Thickness = 1
atlasStroke.Parent = atlasPanel

make_label(atlasPanel, "EXPEDITION ATLAS", UDim2.fromOffset(16, 10), UDim2.fromOffset(160, 16), GOLD, 11, Enum.Font.GothamBold)
local atlasProgress = make_label(atlasPanel, "0/3", UDim2.fromOffset(196, 10), UDim2.fromOffset(56, 16), MUTED, 11, Enum.Font.GothamBold)
atlasProgress.TextXAlignment = Enum.TextXAlignment.Right

local atlasGems = make_label(atlasPanel, "GEMS 0/12", UDim2.fromOffset(16, 154), UDim2.new(1, -32, 0, 18), GOLD, 10, Enum.Font.GothamBold)
atlasGems.TextXAlignment = Enum.TextXAlignment.Left

local atlasRows: { AtlasRow } = {}
for index, territory in Atlas.list() do
	local row = Instance.new("Frame")
	row.Name = "Atlas_" .. territory.id
	row.Position = UDim2.fromOffset(10, 32 + (index - 1) * 40)
	row.Size = UDim2.new(1, -20, 0, 36)
	row.BackgroundColor3 = Color3.fromRGB(22, 32, 48)
	row.BackgroundTransparency = 0.55
	row.BorderSizePixel = 0
	row.Parent = atlasPanel

	local rowCorner = Instance.new("UICorner")
	rowCorner.CornerRadius = UDim.new(0, 8)
	rowCorner.Parent = row

	local rowStroke = Instance.new("UIStroke")
	rowStroke.Color = MUTED
	rowStroke.Transparency = 0.75
	rowStroke.Thickness = 1
	rowStroke.Parent = row

	local dot = Instance.new("Frame")
	dot.Name = "Dot"
	dot.Position = UDim2.fromOffset(8, 15)
	dot.Size = UDim2.fromOffset(5, 5)
	dot.BackgroundColor3 = MUTED
	dot.BorderSizePixel = 0
	dot.Parent = row
	local dotCorner = Instance.new("UICorner")
	dotCorner.CornerRadius = UDim.new(0.5, 0)
	dotCorner.Parent = dot

	local nameLabel = Instance.new("TextLabel")
	nameLabel.BackgroundTransparency = 1
	nameLabel.Position = UDim2.fromOffset(20, 3)
	nameLabel.Size = UDim2.new(1, -96, 0, 15)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = territory.name
	nameLabel.TextColor3 = WHITE
	nameLabel.TextSize = 12
	nameLabel.TextXAlignment = Enum.TextXAlignment.Left
	nameLabel.Parent = row

	local statusLabel = Instance.new("TextLabel")
	statusLabel.BackgroundTransparency = 1
	statusLabel.AnchorPoint = Vector2.new(1, 0)
	statusLabel.Position = UDim2.new(1, -8, 0, 4)
	statusLabel.Size = UDim2.fromOffset(70, 13)
	statusLabel.Font = Enum.Font.GothamBold
	statusLabel.Text = "LV 3"
	statusLabel.TextColor3 = MUTED
	statusLabel.TextSize = 9
	statusLabel.TextXAlignment = Enum.TextXAlignment.Right
	statusLabel.Parent = row

	local materialsLabel = Instance.new("TextLabel")
	materialsLabel.BackgroundTransparency = 1
	materialsLabel.Position = UDim2.fromOffset(20, 18)
	materialsLabel.Size = UDim2.new(1, -30, 0, 13)
	materialsLabel.Font = Enum.Font.Gotham
	materialsLabel.Text = table.concat(territory.materials, " · ")
	materialsLabel.TextColor3 = MUTED
	materialsLabel.TextSize = 9
	materialsLabel.TextXAlignment = Enum.TextXAlignment.Left
	materialsLabel.Parent = row

	table.insert(atlasRows, {
		frame = row,
		nameLabel = nameLabel,
		statusLabel = statusLabel,
		materialsLabel = materialsLabel,
		dot = dot,
		stroke = rowStroke,
	})
end

local function viewport_width(): number
	local camera = workspace.CurrentCamera
	return if camera then camera.ViewportSize.X else 1280
end

local function viewport_height(): number
	local camera = workspace.CurrentCamera
	return if camera then camera.ViewportSize.Y else 720
end

local hint = Instance.new("Frame")
hint.Name = "Hint"
hint.AnchorPoint = Vector2.new(0.5, 1)
hint.Position = UDim2.new(0.5, 0, 1, -24)
hint.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 470), 40)
hint.BackgroundColor3 = PANEL
hint.BackgroundTransparency = 0.15
hint.BorderSizePixel = 0
hint.Parent = gui

local hintCorner = Instance.new("UICorner")
hintCorner.CornerRadius = UDim.new(0, 10)
hintCorner.Parent = hint

local hintLabel = make_label(
	hint,
	"Click to swing · Break a vein for the gem · Upgrade at the pad",
	UDim2.fromOffset(0, 10),
	UDim2.fromScale(1, 20),
	WHITE,
	13,
	Enum.Font.Gotham
)
hintLabel.TextXAlignment = Enum.TextXAlignment.Center

local HINTS: { [string]: string } = {
	quarry = "Click to swing · Break a vein for the gem · Expedition gate west of the plaza",
	hollow = "Follow the blue stream · Break a vein for the gem · Ruins gate east of the ring",
	meridian = "Cross the bridge · Break a vein for the gem · The sealed door waits beyond",
}

local function update_hint(territoryId: string)
	hintLabel.Text = HINTS[territoryId] or HINTS.quarry
end

local function fit_hint()
	hint.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 470), 40)
end

-- Below 700 px the atlas cannot sit beside the 300 px stats panel. On a tall phone it
-- stacks underneath; on a short landscape phone it still fits at the top right; on a tiny
-- landscape screen there is no honest room for it, so it hides instead of clipping off-screen.
local function fit_atlas()
	local width = viewport_width()
	local height = viewport_height()
	atlasPanel.Visible = true
	if width >= 700 then
		atlasPanel.AnchorPoint = Vector2.new(1, 0)
		atlasPanel.Position = UDim2.new(1, -24, 0, 24)
		atlasPanel.Size = UDim2.fromOffset(268, 184)
	elseif width >= 660 then
		atlasPanel.AnchorPoint = Vector2.new(1, 0)
		atlasPanel.Position = UDim2.new(1, -24, 0, 24)
		atlasPanel.Size = UDim2.fromOffset(300, 184)
	elseif height >= 570 then
		atlasPanel.AnchorPoint = Vector2.new(0, 0)
		atlasPanel.Position = UDim2.fromOffset(24, 304)
		atlasPanel.Size = UDim2.fromOffset(300, 184)
	else
		atlasPanel.Visible = false
	end
	-- The gallery button is a sibling of the panel, not part of the Atlas. On devices
	-- where the Atlas stacks below the stats panel, the button moves below the Atlas
	-- rather than sitting on top of it.
	local museY = if atlasPanel.Visible and atlasPanel.AnchorPoint.X == 0 then 494 else 304
	-- The stats panel itself is 268 px tall. On a 320 x 240 viewport there is no room
	-- below it, so the gallery entry moves up rather than disappearing off-screen.
	if height < 360 then
		museY = math.max(12, height - 56)
	end
	local museWidth = math.clamp(width - 48, 180, 300)
	museButton.Size = UDim2.fromOffset(museWidth, 44)
	museButton.TextSize = if museWidth < 260 then 10 else 11
	museButton.Position = UDim2.fromOffset(24, museY)
end
fit_hint()
fit_atlas()
if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
		fit_hint()
		fit_atlas()
	end)
end

local activeToast: Frame? = nil
local toastSerial = 0

local function show_toast(message: string)
	toastSerial += 1
	local serial = toastSerial
	if activeToast and activeToast.Parent then
		activeToast:Destroy()
	end

	local color = GOLD
	local toast = Instance.new("Frame")
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 74)
	toast.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 560), 52)
	toast.BackgroundColor3 = PANEL
	toast.BackgroundTransparency = 0.06
	toast.BorderSizePixel = 0
	toast.Parent = gui
	activeToast = toast

	local toastCorner = Instance.new("UICorner")
	toastCorner.CornerRadius = UDim.new(0, 12)
	toastCorner.Parent = toast

	local toastStroke = Instance.new("UIStroke")
	toastStroke.Color = color
	toastStroke.Transparency = 0.25
	toastStroke.Thickness = 1
	toastStroke.Parent = toast

	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Position = UDim2.fromOffset(16, 0)
	label.Size = UDim2.new(1, -32, 1, 0)
	label.Font = Enum.Font.GothamBold
	label.Text = message
	label.TextColor3 = color
	label.TextSize = 16
	label.TextWrapped = true
	label.TextXAlignment = Enum.TextXAlignment.Center
	label.Parent = toast

	TweenService:Create(
		toast,
		TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Position = UDim2.new(0.5, 0, 0, 96) }
	):Play()

	task.delay(2.6, function()
		if serial ~= toastSerial then
			return
		end
		local fade = TweenService:Create(
			toast,
			TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.In),
			{ BackgroundTransparency = 1, Position = UDim2.new(0.5, 0, 0, 74) }
		)
		fade:Play()
		label.TextTransparency = 1
		toastStroke.Transparency = 1
		fade.Completed:Connect(function()
			if activeToast == toast then
				activeToast = nil
			end
			toast:Destroy()
		end)
	end)
end

local activeDiscovery: Frame? = nil
local discoverySerial = 0

-- A full portrait reveal, not a text toast: the first time a gem girl is found,
-- her card opens with her colour, rarity, power and line.
local function show_discovery(gem: any)
	discoverySerial += 1
	local serial = discoverySerial
	toastSerial += 1
	if activeToast and activeToast.Parent then
		activeToast:Destroy()
		activeToast = nil
	end
	if activeDiscovery and activeDiscovery.Parent then
		activeDiscovery:Destroy()
	end

	local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
	local width = math.clamp(viewport_width() - 32, 320, 460)
	local reveal = Instance.new("Frame")
	reveal.Name = "GemDiscovery"
	reveal.AnchorPoint = Vector2.new(0.5, 0)
	reveal.Position = UDim2.new(0.5, 0, 0, 60)
	reveal.Size = UDim2.fromOffset(width, 154)
	reveal.BackgroundColor3 = PANEL
	reveal.BackgroundTransparency = 0.04
	reveal.BorderSizePixel = 0
	reveal.ZIndex = 20
	reveal.Parent = gui
	activeDiscovery = reveal

	local revealCorner = Instance.new("UICorner")
	revealCorner.CornerRadius = UDim.new(0, 14)
	revealCorner.Parent = reveal

	local revealStroke = Instance.new("UIStroke")
	revealStroke.Color = color
	revealStroke.Transparency = 0.15
	revealStroke.Thickness = 2
	revealStroke.Parent = reveal

	local portrait = make_portrait(reveal, gem, Vector2.new(92, 122))
	portrait.Position = UDim2.fromOffset(14, 16)
	portrait.ZIndex = 21

	local kicker = Instance.new("TextLabel")
	kicker.BackgroundTransparency = 1
	kicker.Position = UDim2.fromOffset(120, 14)
	kicker.Size = UDim2.new(1, -136, 0, 16)
	kicker.Font = Enum.Font.GothamBold
	kicker.Text = "NEW GEM DISCOVERED"
	kicker.TextColor3 = color
	kicker.TextSize = 11
	kicker.TextXAlignment = Enum.TextXAlignment.Left
	kicker.ZIndex = 21
	kicker.Parent = reveal

	local nameLabel = Instance.new("TextLabel")
	nameLabel.BackgroundTransparency = 1
	nameLabel.Position = UDim2.fromOffset(120, 30)
	nameLabel.Size = UDim2.new(1, -136, 0, 30)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = gem.name
	nameLabel.TextColor3 = WHITE
	nameLabel.TextSize = 26
	nameLabel.TextXAlignment = Enum.TextXAlignment.Left
	nameLabel.ZIndex = 21
	nameLabel.Parent = reveal

	local meta = Instance.new("TextLabel")
	meta.BackgroundTransparency = 1
	meta.Position = UDim2.fromOffset(120, 62)
	meta.Size = UDim2.new(1, -136, 0, 16)
	meta.Font = Enum.Font.GothamMedium
	meta.Text = string.format("%s  ·  %.2fx power", string.upper(gem.rarity), gem.power)
	meta.TextColor3 = color
	meta.TextSize = 11
	meta.TextXAlignment = Enum.TextXAlignment.Left
	meta.ZIndex = 21
	meta.Parent = reveal

	local blurb = Instance.new("TextLabel")
	blurb.BackgroundTransparency = 1
	blurb.Position = UDim2.fromOffset(120, 82)
	blurb.Size = UDim2.new(1, -136, 0, 34)
	blurb.Font = Enum.Font.Gotham
	blurb.Text = gem.blurb
	blurb.TextColor3 = Color3.fromRGB(205, 220, 232)
	blurb.TextSize = 12
	blurb.TextWrapped = true
	blurb.TextYAlignment = Enum.TextYAlignment.Top
	blurb.TextXAlignment = Enum.TextXAlignment.Left
	blurb.ZIndex = 21
	blurb.Parent = reveal

	local footer = Instance.new("TextLabel")
	footer.BackgroundTransparency = 1
	footer.Position = UDim2.fromOffset(120, 122)
	footer.Size = UDim2.new(1, -136, 0, 16)
	footer.Font = Enum.Font.GothamMedium
	footer.Text = "ADDED TO YOUR COLLECTION"
	footer.TextColor3 = MUTED
	footer.TextSize = 10
	footer.TextXAlignment = Enum.TextXAlignment.Left
	footer.ZIndex = 21
	footer.Parent = reveal

	TweenService:Create(
		reveal,
		TweenInfo.new(0.3, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
		{ Position = UDim2.new(0.5, 0, 0, 74) }
	):Play()

	task.delay(5.2, function()
		if serial ~= discoverySerial then
			return
		end
		reveal:Destroy()
		if activeDiscovery == reveal then
			activeDiscovery = nil
		end
	end)
end

local function number_attribute(name: string, fallback: number): number
	local value = player:GetAttribute(name)
	if typeof(value) == "number" then
		return value
	end
	return fallback
end

local function string_attribute(name: string, fallback: string): string
	local value = player:GetAttribute(name)
	if typeof(value) == "string" then
		return value
	end
	return fallback
end

local activeBond: Frame? = nil
local bondSerial = 0

-- A bond rank-up is a small character moment, not another full-screen discovery card.
-- It stays below the discovery band and retires itself; the gallery keeps the permanent
-- record. A first-discovery card owns the centre for a few seconds, so the bond waits.
local function show_muse_bond(id: string, rank: number): ()
	local muse = Muses.by_id(id)
	if not muse then
		return
	end
	bondSerial += 1
	local serial = bondSerial
	local function present()
		if serial ~= bondSerial then
			return
		end
		if activeBond and activeBond.Parent then
			activeBond:Destroy()
		end
		local color = Color3.fromRGB(muse.color[1], muse.color[2], muse.color[3])
		local banner = Instance.new("Frame")
		banner.Name = "MuseBond"
		banner.AnchorPoint = Vector2.new(0.5, 0)
		local bannerY = math.clamp(viewport_height() - 140, 12, 250)
		banner.Position = UDim2.new(0.5, 0, 0, bannerY)
		banner.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 180, 420), 104)
		banner.BackgroundColor3 = PANEL
		banner.BackgroundTransparency = 0.04
		banner.BorderSizePixel = 0
		banner.ZIndex = 30
		banner.Parent = gui
		activeBond = banner
		local bannerCorner = Instance.new("UICorner")
		bannerCorner.CornerRadius = UDim.new(0, 13)
		bannerCorner.Parent = banner
		local bannerStroke = Instance.new("UIStroke")
		bannerStroke.Color = color
		bannerStroke.Transparency = 0.15
		bannerStroke.Thickness = 2
		bannerStroke.Parent = banner
		local portrait = make_portrait(banner, muse, Vector2.new(76, 84))
		portrait.Position = UDim2.fromOffset(10, 10)
		portrait.ZIndex = 31
		local kicker = make_label(
			banner,
			"MUSE BOND · " .. string.upper(Muses.rank_name(rank)),
			UDim2.fromOffset(96, 10),
			UDim2.new(1, -106, 0, 14),
			color,
			9,
			Enum.Font.GothamBold
		)
		kicker.ZIndex = 31
		local name = make_label(banner, muse.name, UDim2.fromOffset(96, 22), UDim2.new(1, -106, 0, 22), WHITE, 17, Enum.Font.GothamBold)
		name.ZIndex = 31
		local line = make_label(
			banner,
			Muses.line(id, rank),
			UDim2.fromOffset(96, 48),
			UDim2.new(1, -106, 0, 34),
			Color3.fromRGB(205, 220, 232),
			10,
			Enum.Font.Gotham
		)
		line.TextWrapped = true
		line.TextYAlignment = Enum.TextYAlignment.Top
		line.ZIndex = 31
		local stars = make_label(
			banner,
			string.rep("★", rank) .. string.rep("·", 5 - rank),
			UDim2.new(1, -106, 0, 86),
			UDim2.fromOffset(150, 10),
			GOLD,
			10,
			Enum.Font.GothamBold
		)
		stars.ZIndex = 31
		TweenService:Create(
			banner,
			TweenInfo.new(0.24, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
			{ Position = UDim2.new(0.5, 0, 0, bannerY + 14) }
		):Play()
		task.delay(3.2, function()
			if activeBond == banner then
				activeBond = nil
			end
			TweenService:Create(banner, TweenInfo.new(0.35), { BackgroundTransparency = 1 }):Play()
			TweenService:Create(bannerStroke, TweenInfo.new(0.35), { Transparency = 1 }):Play()
			for _, item in banner:GetChildren() do
				if item:IsA("TextLabel") then
					TweenService:Create(item, TweenInfo.new(0.3), { TextTransparency = 1 }):Play()
				end
			end
			task.delay(0.4, function()
				banner:Destroy()
			end)
		end)
	end
	if activeDiscovery and activeDiscovery.Parent then
		task.delay(5.4, present)
	else
		present()
	end
end

type AtlasProgress = {
	found: number,
	total: number,
	visited: boolean,
}

local function parse_atlas(): { [string]: AtlasProgress }
	local parsed: { [string]: AtlasProgress } = {}
	for id, found, total, visited in string.gmatch(string_attribute("AtlasData", ""), "([^|;]+)|(%d+)|(%d+)|(%d)") do
		parsed[id] = {
			found = tonumber(found) or 0,
			total = tonumber(total) or 0,
			visited = visited == "1",
		}
	end
	return parsed
end

local function refresh_atlas()
	local parsed = parse_atlas()
	local current = string_attribute("Territory", "quarry")
	local pickaxe = number_attribute("Pickaxe", 1)
	local visited_count = 0
	local total_count = 0

	for index, territory in Atlas.list() do
		local row = atlasRows[index]
		local data = parsed[territory.id]
		local found = if data then data.found else 0
		local total = if data then data.total else #territory.materials
		local visited = data ~= nil and data.visited
		if visited then
			visited_count += 1
		end
		total_count += 1

		local is_current = territory.id == current
		local is_open = pickaxe >= territory.level
		local color = Color3.fromRGB(territory.accent[1], territory.accent[2], territory.accent[3])
		local status = if is_current
			then "HERE"
			elseif is_open then Atlas.progress(found, total)
			else string.format("LV %d", territory.level)

		row.nameLabel.Text = territory.name
		row.nameLabel.TextColor3 = if is_open then WHITE else MUTED
		row.materialsLabel.Text = table.concat(territory.materials, " · ")
		row.materialsLabel.TextColor3 = if visited then color else MUTED
		row.statusLabel.Text = status
		row.statusLabel.TextColor3 = if is_current then GOLD elseif is_open then color else MUTED
		row.dot.BackgroundColor3 = if is_open then color else MUTED
		row.dot.BackgroundTransparency = if is_open then 0 else 0.55
		row.frame.BackgroundColor3 = if is_current
			then Color3.fromRGB(28, 44, 62)
			elseif visited then Color3.fromRGB(22, 32, 48)
			else Color3.fromRGB(16, 22, 34)
		row.frame.BackgroundTransparency = if is_current then 0.1 elseif is_open then 0.5 else 0.7
		row.stroke.Color = if is_current then GOLD elseif is_open then color else MUTED
		row.stroke.Transparency = if is_current then 0 elseif is_open then 0.6 else 0.85
	end

	atlasProgress.Text = string.format("%d/%d", visited_count, total_count)
	atlasGems.Text = string.format(
		"GEMS %d/%d",
		number_attribute("CollectionAll", 0),
		number_attribute("CollectionAllTotal", 12)
	)
end

local function refresh()
	local territory = string_attribute("Territory", "quarry")
	if collectionTerritory ~= territory then
		build_collection(territory)
	end

	local equipped = string_attribute("Equipped", "None")
	local museId = string_attribute("MuseId", "")
	local museName = string_attribute("MuseName", "None")
	local museRank = number_attribute("MuseRank", 0)
	local bonds = muse_bonds()
	gemsValue.Text = tostring(number_attribute("Gems", 0))
	powerValue.Text = string.format("%.2fx", number_attribute("Power", 1))
	pickaxeLabel.Text = "PICKAXE Lv " .. tostring(number_attribute("Pickaxe", 1))
	collectionLabel.Text = string.format(
		"COLLECTION %d/%d",
		number_attribute("Collection", 0),
		number_attribute("CollectionTotal", 4)
	)
	equippedLabel.Text = "Equipped: " .. equipped
	museLabel.Text = if museId ~= "" then string.format("MUSE · %s  %s", string.upper(museName), string.rep("★", museRank) .. string.rep("·", 5 - museRank)) else "MUSE · choose a discovered gem card"
	museLabel.TextColor3 = if museId ~= "" then GOLD else MUTED

	local found: { [string]: boolean } = {}
	for id in string.gmatch(string_attribute("CollectionIds", ""), "[^,]+") do
		found[id] = true
	end
	for index, gem in Mining.gems(territory) do
		local card = collectionCards[index]
		if card then
			local isFound = found[gem.id] == true
			local isEquipped = equipped == gem.name
			local isMuse = museId == gem.id
			local rank = Muses.rank(bonds[gem.id] or 0)
			local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
			card.portrait.Visible = isFound
			card.locked.Visible = not isFound
			card.button:SetAttribute("Found", isFound)
			card.button.Active = isFound
			card.nameLabel.Text = if isFound then gem.name else "???"
			card.nameLabel.TextColor3 = if isMuse then GOLD elseif isEquipped then CYAN elseif isFound then color else MUTED
			card.rarityLabel.Text = if isFound then string.upper(gem.rarity) else "LOCKED"
			card.rarityLabel.TextColor3 = if isFound then color else MUTED
			card.stroke.Color = if isMuse then GOLD elseif isEquipped then CYAN elseif isFound then color else MUTED
			card.stroke.Transparency = if isMuse then 0 elseif isEquipped then 0.15 else 0.55
			card.stroke.Thickness = if isMuse then 2 else 1
			for pipIndex, pip in card.bondPips do
				pip.Visible = isFound
				pip.BackgroundColor3 = if pipIndex <= rank then (if isMuse then GOLD else color) else MUTED
				pip.BackgroundTransparency = if pipIndex <= rank then 0 else 0.7
			end
			card.frame.BackgroundColor3 = if isFound
				then Color3.fromRGB(24, 36, 54)
				else Color3.fromRGB(19, 27, 42)
		end
	end

	update_muse_button()
	if museModal.Visible then
		build_gallery()
	end
	refresh_atlas()
end

-- A full-width arrival card on travel; the territory and landmark give the new biome a
-- moment before the mining HUD takes over again.
local arrivalSerial = 0
local function show_arrival(territory: any)
	arrivalSerial += 1
	local serial = arrivalSerial
	local color = Color3.fromRGB(territory.accent[1], territory.accent[2], territory.accent[3])
	local banner = Instance.new("Frame")
	banner.Name = "TerritoryArrival"
	banner.AnchorPoint = Vector2.new(0.5, 0.5)
	banner.Position = UDim2.fromScale(0.5, 0.34)
	banner.Size = UDim2.fromOffset(math.clamp(viewport_width() - 48, 300, 480), 96)
	banner.BackgroundColor3 = PANEL
	banner.BackgroundTransparency = 1
	banner.BorderSizePixel = 0
	banner.ZIndex = 15
	banner.Parent = gui

	local bannerCorner = Instance.new("UICorner")
	bannerCorner.CornerRadius = UDim.new(0, 14)
	bannerCorner.Parent = banner

	local bannerStroke = Instance.new("UIStroke")
	bannerStroke.Color = color
	bannerStroke.Thickness = 2
	bannerStroke.Transparency = 1
	bannerStroke.Parent = banner

	local kicker = Instance.new("TextLabel")
	kicker.BackgroundTransparency = 1
	kicker.Position = UDim2.fromOffset(18, 10)
	kicker.Size = UDim2.new(1, -36, 0, 14)
	kicker.Font = Enum.Font.GothamBold
	kicker.Text = "EXPEDITION ARRIVAL"
	kicker.TextColor3 = color
	kicker.TextSize = 10
	kicker.TextXAlignment = Enum.TextXAlignment.Left
	kicker.ZIndex = 16
	kicker.Parent = banner

	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(18, 24)
	title.Size = UDim2.new(1, -36, 0, 30)
	title.Font = Enum.Font.GothamBold
	title.Text = string.upper(territory.name)
	title.TextColor3 = WHITE
	title.TextSize = 24
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.ZIndex = 16
	title.Parent = banner

	local subtitle = Instance.new("TextLabel")
	subtitle.BackgroundTransparency = 1
	subtitle.Position = UDim2.fromOffset(18, 54)
	subtitle.Size = UDim2.new(1, -36, 0, 30)
	subtitle.Font = Enum.Font.Gotham
	subtitle.Text = string.format("%s  ·  %s", territory.subtitle, territory.landmark)
	subtitle.TextColor3 = color
	subtitle.TextSize = 11
	subtitle.TextWrapped = true
	subtitle.TextXAlignment = Enum.TextXAlignment.Left
	subtitle.TextYAlignment = Enum.TextYAlignment.Top
	subtitle.ZIndex = 16
	subtitle.Parent = banner

	TweenService:Create(
		banner,
		TweenInfo.new(0.24, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ BackgroundTransparency = 0.04 }
	):Play()
	TweenService:Create(
		bannerStroke,
		TweenInfo.new(0.24, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Transparency = 0.15 }
	):Play()

	task.delay(3.4, function()
		if serial ~= arrivalSerial then
			return
		end
		local labels = { kicker, title, subtitle }
		TweenService:Create(banner, TweenInfo.new(0.4), { BackgroundTransparency = 1 }):Play()
		TweenService:Create(bannerStroke, TweenInfo.new(0.4), { Transparency = 1 }):Play()
		for _, label in labels do
			TweenService:Create(label, TweenInfo.new(0.3), { TextTransparency = 1 }):Play()
		end
		task.delay(0.45, function()
			banner:Destroy()
		end)
	end)
end

for _, name in {
	"Gems",
	"Power",
	"Pickaxe",
	"Collection",
	"CollectionTotal",
	"CollectionAll",
	"CollectionAllTotal",
	"CollectionIds",
	"Equipped",
	"AtlasData",
	"AllCollectionIds",
	"MuseData",
	"MuseId",
	"MuseName",
	"MuseRank",
} do
	player:GetAttributeChangedSignal(name):Connect(refresh)
end

player:GetAttributeChangedSignal("LastActionEvent"):Connect(function()
	local event = player:GetAttribute("LastActionEvent")
	if typeof(event) ~= "string" then
		return
	end
	local _, message = string.match(event, "^(%d+)|(.*)$")
	if message and message ~= "" then
		show_toast(message)
	end
end)

player:GetAttributeChangedSignal("LastFindEvent"):Connect(function()
	local event = player:GetAttribute("LastFindEvent")
	if typeof(event) ~= "string" then
		return
	end
	local _, gemId, firstFlag, message = string.match(event, "^(%d+)|([^|]*)|([01])|(.*)$")
	if not message then
		return
	end
	local gem = if gemId ~= "" then Mining.by_id(gemId) else nil
	if firstFlag == "1" and gem then
		discoverySound:Play()
		if Showcase.tier_for_rarity(gem.rarity).sequence then
			-- The ladder owns the screen first. The portrait card lands on the settled reveal,
			-- then it is dismissed like any other card, so the two beats never stack.
			task.spawn(function()
				local deadline = os.clock() + 10
				while player:GetAttribute("RevealActive") == true and os.clock() < deadline do
					task.wait(0.1)
				end
				task.wait(0.35)
				show_discovery(gem)
			end)
		else
			show_discovery(gem)
		end
	elseif gem and Showcase.tier_for_rarity(gem.rarity).sequence then
		-- RarityReveal owns the sequenced beat. A toast here would draw a second
		-- banner behind its dice and callouts.
		return
	else
		show_toast(message)
	end
end)

player:GetAttributeChangedSignal("MuseEvent"):Connect(function()
	local event = player:GetAttribute("MuseEvent")
	if typeof(event) ~= "string" then
		return
	end
	local _, id, rank = string.match(event, "^(%d+)|([^|]+)|(%d+)|(%d+)$")
	if id and rank then
		show_muse_bond(id, tonumber(rank) or 1)
	end
end)

local currentTerritory = string_attribute("Territory", "quarry")
build_collection(currentTerritory)
update_hint(currentTerritory)
refresh()
PickaxeAnimator.start(player)
ActionCamera.start()
ProspectScope.start(ActionCamera.zoom)
MotionJuice.start()
CardDeck.start()
CharacterIK.start()
CutsceneController.start()
DepthAtmosphere.start()
AbyssAtmosphere.start()
HitFeedback.start()
PartyTrail.start()
AbyssHUD.start()
	MuseNameplates.start()
	MythicalReveal.start()
	ToolAnimator.start()
VehicleControls.start()
ZoneSoundscape.start()
BiomeDirector.start()
SignGlow.start()
RarityReveal.start()
ArcadeHUD.start()
HeatHud.start()
FieldGuide.start()
MiningRhythm.start()

player:GetAttributeChangedSignal("Territory"):Connect(function()
	local id = string_attribute("Territory", "quarry")
	local territory = Atlas.by_id(id)
	if not territory then
		return
	end
	local changed = id ~= currentTerritory
	currentTerritory = id
	build_collection(id)
	update_hint(id)
	refresh()
	if changed then
		show_arrival(territory)
	end
end)

local start_ok, start_err = pcall(function()
	StartScreen.create({
		playerGui = playerGui,
		player = player,
		audio = audio,
		onPlay = function()
			gui.Enabled = true
			task.delay(0.5, function()
				if number_attribute("Collection", 0) == 0 then
					show_toast("Click a glowing vein until it shatters to find your first gem")
				end
			end)
		end,
	})
end)
if not start_ok then
	local broken_start = playerGui:FindFirstChild("HiddenGemsStart")
	if broken_start then
		broken_start:Destroy()
	end
	gui.Enabled = true
	warn("[HiddenGems] start screen unavailable; HUD shown directly: " .. tostring(start_err))
end
