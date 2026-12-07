--!strict
-- Client entry point. Presentation only: the server decides every reward.
-- Builds the HUD in code so the place needs no imported UI assets.

local ContentProvider = game:GetService("ContentProvider")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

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
end, Enum.RollOffMode.Inverse)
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
local equippedLabel = make_label(panel, "Equipped: none", UDim2.fromOffset(22, 128), UDim2.fromOffset(260, 18), GOLD, 13, Enum.Font.Gotham)
make_label(panel, "GEMS FOUND", UDim2.fromOffset(22, 148), UDim2.fromOffset(120, 14), MUTED, 10, Enum.Font.Gotham)

-- Original vector portrait cards. Every card is built from UI primitives, so the
-- HUD and the discovery reveal need no imported image asset and no upload step.
type PortraitCard = {
	frame: Frame,
	portrait: Frame,
	locked: Frame,
	nameLabel: TextLabel,
	rarityLabel: TextLabel,
	stroke: UIStroke,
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
	local variant = gem.id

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
	nameLabel.Position = UDim2.fromOffset(2, 57)
	nameLabel.Size = UDim2.fromOffset(60, 15)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = "???"
	nameLabel.TextColor3 = MUTED
	nameLabel.TextScaled = true
	nameLabel.Parent = frame

	local rarityLabel = Instance.new("TextLabel")
	rarityLabel.BackgroundTransparency = 1
	rarityLabel.Position = UDim2.fromOffset(2, 71)
	rarityLabel.Size = UDim2.fromOffset(60, 11)
	rarityLabel.Font = Enum.Font.GothamMedium
	rarityLabel.Text = "LOCKED"
	rarityLabel.TextColor3 = MUTED
	rarityLabel.TextSize = 8
	rarityLabel.TextXAlignment = Enum.TextXAlignment.Center
	rarityLabel.Parent = frame

	return {
		frame = frame,
		portrait = portrait,
		locked = locked,
		nameLabel = nameLabel,
		rarityLabel = rarityLabel,
		stroke = stroke,
	}
end

local collectionCards: { PortraitCard } = {}
for index, rarity in Mining.rarities() do
	collectionCards[index] = make_card(panel, Mining.gem(rarity), index)
end

local function viewport_width(): number
	local camera = workspace.CurrentCamera
	return if camera then camera.ViewportSize.X else 1280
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
	"Click with your pickaxe or hold E · Upgrade at the pad",
	UDim2.fromOffset(0, 10),
	UDim2.fromScale(1, 20),
	WHITE,
	13,
	Enum.Font.Gotham
)
hintLabel.TextXAlignment = Enum.TextXAlignment.Center

local function fit_hint()
	hint.Size = UDim2.fromOffset(math.clamp(viewport_width() - 32, 300, 470), 40)
end
fit_hint()
if workspace.CurrentCamera then
	workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(fit_hint)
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

local function refresh()
	local equipped = string_attribute("Equipped", "None")
	gemsValue.Text = tostring(number_attribute("Gems", 0))
	powerValue.Text = string.format("%.2fx", number_attribute("Power", 1))
	pickaxeLabel.Text = "PICKAXE Lv " .. tostring(number_attribute("Pickaxe", 1))
	collectionLabel.Text = string.format("COLLECTION %d/4", number_attribute("Collection", 0))
	equippedLabel.Text = "Equipped: " .. equipped

	local found: { [string]: boolean } = {}
	for id in string.gmatch(string_attribute("CollectionIds", ""), "[^,]+") do
		found[id] = true
	end
	for index, rarity in Mining.rarities() do
		local gem = Mining.gem(rarity)
		local card = collectionCards[index]
		local isFound = found[gem.id] == true
		local isEquipped = equipped == gem.name
		local color = Color3.fromRGB(gem.color[1], gem.color[2], gem.color[3])
		card.portrait.Visible = isFound
		card.locked.Visible = not isFound
		card.nameLabel.Text = if isFound then gem.name else "???"
		card.nameLabel.TextColor3 = if isEquipped then GOLD elseif isFound then color else MUTED
		card.rarityLabel.Text = if isFound then string.upper(gem.rarity) else "LOCKED"
		card.rarityLabel.TextColor3 = if isFound then color else MUTED
		card.stroke.Color = if isEquipped then GOLD elseif isFound then color else MUTED
		card.stroke.Transparency = if isEquipped then 0 else 0.55
		card.frame.BackgroundColor3 = if isFound
			then Color3.fromRGB(24, 36, 54)
			else Color3.fromRGB(19, 27, 42)
	end
end

for _, name in { "Gems", "Power", "Pickaxe", "Collection", "CollectionIds", "Equipped" } do
	player:GetAttributeChangedSignal(name):Connect(refresh)
end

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
		show_discovery(gem)
	else
		show_toast(message)
	end
end)

refresh()

task.delay(1, function()
	if number_attribute("Collection", 0) == 0 then
		show_toast("Hold E at a glowing vein to find your first gem")
	end
end)
