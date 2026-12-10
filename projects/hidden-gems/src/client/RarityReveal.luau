--!strict
-- The escalation beat for a rare vein. The server already owns the roll and the gem is
-- already in the save; this module only performs the reveal.
--
-- Beats: signal -> climbing one-in-X odds and luck/power/depth readout -> burst ->
-- name and rarity badge -> continue. First-time finds keep the portrait discovery card
-- from Main.client and skip this sequence, so the two reveals never stack.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Mining = require(Shared:WaitForChild("Mining"))
local Showcase = require(Shared:WaitForChild("Showcase"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local ActionCamera = require(script.Parent:WaitForChild("ActionCamera"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local RarityReveal = {}

local started = false
local connection: RBXScriptConnection? = nil
local activeToken = 0
local ui: ScreenGui? = nil
local audioFolder: Folder? = nil
local sounds: { Sound } = {}
local activeClose: (() -> ())? = nil
local lastBadgeAt = 0

local WHITE = Color3.fromRGB(242, 248, 252)
local INK = Color3.fromRGB(8, 10, 18)
local MUTED = Color3.fromRGB(176, 194, 210)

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

local function weights_for_player(): { [string]: number }
	local index = player:GetAttribute("DepthTier")
	local deep = Showcase.deep_tier(if typeof(index) == "number" then index else nil)
	local raw = Mining.weights(deep)
	local copy: { [string]: number } = {}
	for key, value in raw do
		copy[key] = value
	end
	return copy
end

local function play_sound(parent: Instance, speed: number, volume: number): ()
	local cue = SoundAssets.cue("Discovery")
	local sound = Instance.new("Sound")
	sound.Name = "RevealPulse"
	sound.SoundId = cue.id
	sound.Volume = math.clamp(volume, 0, 1)
	sound.PlaybackSpeed = math.clamp(speed, 0.5, 2.5)
	sound.Parent = parent
	sound:Play()
	table.insert(sounds, sound)
	task.delay(4, function()
		if sound.Parent then
			sound:Destroy()
		end
		for index = #sounds, 1, -1 do
			if sounds[index] == sound then
				table.remove(sounds, index)
			end
		end
	end)
end

local function world_burst(position: Vector3, color: Color3): ()
	local anchor = Instance.new("Part")
	anchor.Name = "ShowcaseBurst"
	anchor.Size = Vector3.new(0.1, 0.1, 0.1)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.CastShadow = false
	anchor.Position = position
	anchor.Parent = workspace
	local sparks = Instance.new("ParticleEmitter")
	sparks.Name = "ShowcaseSparks"
	sparks.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparks.Rate = 0
	sparks.Lifetime = NumberRange.new(0.45, 0.85)
	sparks.Speed = NumberRange.new(9, 18)
	sparks.SpreadAngle = Vector2.new(80, 80)
	sparks.Size = NumberSequence.new(0.28)
	sparks.LightEmission = 1
	sparks.Color = ColorSequence.new(color)
	sparks.Parent = anchor
	sparks:Emit(34)
	local light = Instance.new("PointLight")
	light.Color = color
	light.Brightness = 2.4
	light.Range = 18
	light.Parent = anchor
	TweenService:Create(light, TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Brightness = 0 }):Play()
	task.delay(1, function()
		anchor:Destroy()
	end)
end

-- Builds the overlay. All sizes scale from the viewport so a phone and a desktop
-- monitor read the same composition.
local function build(gem: any, tier: Showcase.Tier): (ScreenGui, { [string]: any })
	local viewport = workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize or Vector2.new(1280, 720)
	local scale = math.clamp(math.min(viewport.X / 460, viewport.Y / 920), 0.7, 1.25)
	local color = rgb(tier.color)

	local screen = Instance.new("ScreenGui")
	screen.Name = "HiddenGemsReveal"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = true
	-- Above every gameplay panel, so the scrim really owns the frame and the world
	-- callouts behind it stop fighting the title.
	screen.DisplayOrder = 120
	screen.Parent = playerGui

	local scrim = Instance.new("Frame")
	scrim.Name = "Scrim"
	scrim.Size = UDim2.fromScale(1, 1)
	scrim.BackgroundColor3 = INK
	scrim.BackgroundTransparency = 1
	scrim.BorderSizePixel = 0
	scrim.ZIndex = 1
	scrim.Parent = screen

	local flash = Instance.new("Frame")
	flash.Name = "Flash"
	flash.Size = UDim2.fromScale(1, 1)
	flash.BackgroundColor3 = WHITE
	flash.BackgroundTransparency = 1
	flash.BorderSizePixel = 0
	flash.ZIndex = 30
	flash.Parent = screen

	local rays = Instance.new("Frame")
	rays.Name = "Rays"
	rays.AnchorPoint = Vector2.new(0.5, 0.5)
	rays.Position = UDim2.fromScale(0.5, 0.4)
	rays.Size = UDim2.fromOffset(2, 2)
	rays.BackgroundTransparency = 1
	rays.ZIndex = 2
	rays.Parent = screen

	for index = 1, 10 do
		local ray = Instance.new("Frame")
		ray.Name = "Ray" .. index
		ray.AnchorPoint = Vector2.new(0.5, 1)
		ray.Position = UDim2.fromScale(0.5, 0.5)
		ray.Size = UDim2.fromOffset(math.max(2, math.floor(7 * scale)), math.floor(680 * scale))
		ray.BackgroundColor3 = color
		ray.BackgroundTransparency = 1
		ray.BorderSizePixel = 0
		ray.Rotation = (index - 1) * 36
		ray.ZIndex = 2
		ray.Parent = rays
		local gradient = Instance.new("UIGradient")
		gradient.Color = ColorSequence.new(color)
		gradient.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.55),
			NumberSequenceKeypoint.new(0.55, 0.92),
			NumberSequenceKeypoint.new(1, 1),
		})
		gradient.Rotation = 90
		gradient.Parent = ray
	end

	local beam = Instance.new("Frame")
	beam.Name = "Beam"
	beam.AnchorPoint = Vector2.new(0.5, 0)
	beam.Position = UDim2.new(0.5, 0, -0.08, 0)
	beam.Size = UDim2.new(0, math.floor(96 * scale), 1, 0)
	beam.BackgroundColor3 = color
	beam.BackgroundTransparency = 0.86
	beam.BorderSizePixel = 0
	beam.ZIndex = 2
	beam.Parent = screen
	local beamGradient = Instance.new("UIGradient")
	beamGradient.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0),
		NumberSequenceKeypoint.new(0.35, 0.55),
		NumberSequenceKeypoint.new(1, 1),
	})
	beamGradient.Rotation = 90
	beamGradient.Parent = beam

	local stack = Instance.new("Frame")
	stack.Name = "Stack"
	stack.AnchorPoint = Vector2.new(0.5, 0.5)
	stack.Position = UDim2.fromScale(0.5, 0.45)
	stack.Size = UDim2.fromOffset(math.floor(420 * scale), math.floor(520 * scale))
	stack.BackgroundTransparency = 1
	stack.ZIndex = 10
	stack.Parent = screen

	local kicker = Instance.new("TextLabel")
	kicker.Name = "Kicker"
	kicker.AnchorPoint = Vector2.new(0.5, 0)
	kicker.Position = UDim2.new(0.5, 0, 0, 0)
	kicker.Size = UDim2.new(1, 0, 0, 16)
	kicker.BackgroundTransparency = 1
	kicker.Font = Enum.Font.GothamBold
	kicker.Text = "RARE VEIN SIGNAL"
	kicker.TextColor3 = color
	kicker.TextSize = math.floor(12 * scale)
	kicker.TextTransparency = 1
	kicker.ZIndex = 12
	kicker.Parent = stack

	local callout = Instance.new("TextLabel")
	callout.Name = "Callout"
	callout.AnchorPoint = Vector2.new(0.5, 0)
	callout.Position = UDim2.new(0.5, 0, 0, 22)
	callout.Size = UDim2.new(1, 0, 0, 18)
	callout.BackgroundTransparency = 1
	callout.Font = Enum.Font.GothamBlack
	callout.Text = tier.callouts[1]
	callout.TextColor3 = MUTED
	callout.TextSize = math.floor(13 * scale)
	callout.TextTransparency = 1
	callout.ZIndex = 12
	callout.Parent = stack

	-- Three dice, read before the burst. The faces spin during the climb, then land on
	-- a deterministic set, so a replay of the same find looks the same.
	local diceRow = Instance.new("Frame")
	diceRow.Name = "Dice"
	diceRow.AnchorPoint = Vector2.new(0.5, 0)
	diceRow.Position = UDim2.new(0.5, 0, 0, math.floor(-30 * scale))
	diceRow.Size = UDim2.fromOffset(math.floor(126 * scale), math.floor(34 * scale))
	diceRow.BackgroundTransparency = 1
	diceRow.ZIndex = 12
	diceRow.Parent = stack
	local diceFaces: { TextLabel } = {}
	for index = 1, 3 do
		local die = Instance.new("Frame")
		die.Name = "Die" .. index
		die.Position = UDim2.fromOffset(math.floor((index - 1) * 42 * scale), 0)
		die.Size = UDim2.fromOffset(math.floor(34 * scale), math.floor(34 * scale))
		die.BackgroundColor3 = INK
		die.BackgroundTransparency = 0.15
		die.BorderSizePixel = 0
		die.ZIndex = 12
		die.Parent = diceRow
		local dieCorner = Instance.new("UICorner")
		dieCorner.CornerRadius = UDim.new(0, 8)
		dieCorner.Parent = die
		local dieStroke = Instance.new("UIStroke")
		dieStroke.Color = color
		dieStroke.Transparency = 0.2
		dieStroke.Thickness = 2
		dieStroke.Parent = die
		local face = Instance.new("TextLabel")
		face.Size = UDim2.fromScale(1, 1)
		face.BackgroundTransparency = 1
		face.Font = Enum.Font.GothamBlack
		face.Text = tostring(index)
		face.TextColor3 = color
		face.TextSize = math.floor(16 * scale)
		face.ZIndex = 13
		face.Parent = die
		table.insert(diceFaces, face)
	end

	-- The escalating ladder. It names the whole rarity run up front, then lights one rung
	-- at a time as the climb rises, so a GODLY find is visible as the top of a ladder
	-- instead of one isolated word.
	local ladder = Instance.new("Frame")
	ladder.Name = "Ladder"
	ladder.AnchorPoint = Vector2.new(0.5, 0)
	ladder.Position = UDim2.new(0.5, 0, 0, math.floor(-62 * scale))
	ladder.Size = UDim2.fromOffset(math.floor(340 * scale), math.floor(18 * scale))
	ladder.BackgroundTransparency = 1
	ladder.ZIndex = 12
	ladder.Parent = stack
	local ladderChips: { TextLabel } = {}
	local ladderNames = { "NORMAL", "LUCKY", "INSANE", "GODLY", "MIRACLE" }
	for index = 1, 5 do
		local chipLabel = Instance.new("TextLabel")
		chipLabel.Name = "Rung" .. index
		chipLabel.Position = UDim2.fromOffset(math.floor((index - 1) * 68 * scale), 0)
		chipLabel.Size = UDim2.fromOffset(math.floor(62 * scale), math.floor(18 * scale))
		chipLabel.BackgroundColor3 = INK
		chipLabel.BackgroundTransparency = 0.55
		chipLabel.BorderSizePixel = 0
		chipLabel.Font = Enum.Font.GothamBlack
		chipLabel.Text = ladderNames[index]
		chipLabel.TextColor3 = MUTED
		chipLabel.TextSize = math.floor(9 * scale)
		chipLabel.TextTransparency = 1
		chipLabel.ZIndex = 12
		chipLabel.Parent = ladder
		local chipCorner = Instance.new("UICorner")
		chipCorner.CornerRadius = UDim.new(0, 5)
		chipCorner.Parent = chipLabel
		local chipStroke = Instance.new("UIStroke")
		chipStroke.Color = color
		chipStroke.Transparency = 0.8
		chipStroke.Thickness = 1
		chipStroke.Parent = chipLabel
		table.insert(ladderChips, chipLabel)
	end

	local orb = Instance.new("Frame")
	orb.Name = "Orb"
	orb.AnchorPoint = Vector2.new(0.5, 0)
	orb.Position = UDim2.new(0.5, 0, 0, math.floor(48 * scale))
	orb.Size = UDim2.fromOffset(math.floor(132 * scale), math.floor(132 * scale))
	orb.BackgroundColor3 = INK
	orb.BackgroundTransparency = 0.25
	orb.BorderSizePixel = 0
	orb.ZIndex = 13
	orb.Parent = stack
	local orbCorner = Instance.new("UICorner")
	orbCorner.CornerRadius = UDim.new(1, 0)
	orbCorner.Parent = orb
	local orbStroke = Instance.new("UIStroke")
	orbStroke.Color = color
	orbStroke.Thickness = 3
	orbStroke.Transparency = 0.1
	orbStroke.Parent = orb
	local glyph = Instance.new("TextLabel")
	glyph.Name = "Glyph"
	glyph.Size = UDim2.fromScale(1, 1)
	glyph.BackgroundTransparency = 1
	glyph.Font = Enum.Font.GothamBlack
	glyph.Text = "◆"
	glyph.TextColor3 = color
	glyph.TextSize = math.floor(58 * scale)
	glyph.TextTransparency = 0.15
	glyph.ZIndex = 14
	glyph.Parent = orb
	local orbScale = Instance.new("UIScale")
	orbScale.Parent = orb

	local tierLabel = Instance.new("TextLabel")
	tierLabel.Name = "Tier"
	tierLabel.AnchorPoint = Vector2.new(0.5, 0)
	tierLabel.Position = UDim2.new(0.5, 0, 0, math.floor(192 * scale))
	tierLabel.Size = UDim2.new(1, 0, 0, math.floor(60 * scale))
	tierLabel.BackgroundTransparency = 1
	tierLabel.Font = Enum.Font.GothamBlack
	tierLabel.Text = tier.label
	tierLabel.TextColor3 = WHITE
	tierLabel.TextSize = math.floor(46 * scale)
	tierLabel.TextStrokeColor3 = INK
	tierLabel.TextStrokeTransparency = 0.2
	tierLabel.TextTransparency = 1
	tierLabel.ZIndex = 13
	tierLabel.Parent = stack

	local oddsLabel = Instance.new("TextLabel")
	oddsLabel.Name = "Odds"
	oddsLabel.AnchorPoint = Vector2.new(0.5, 0)
	oddsLabel.Position = UDim2.new(0.5, 0, 0, math.floor(252 * scale))
	oddsLabel.Size = UDim2.new(1, 0, 0, math.floor(28 * scale))
	oddsLabel.BackgroundTransparency = 1
	oddsLabel.Font = Enum.Font.GothamBold
	oddsLabel.Text = "1 IN 1"
	oddsLabel.TextColor3 = color
	oddsLabel.TextSize = math.floor(20 * scale)
	oddsLabel.TextTransparency = 1
	oddsLabel.ZIndex = 13
	oddsLabel.Parent = stack

	local statsLabel = Instance.new("TextLabel")
	statsLabel.Name = "Stats"
	statsLabel.AnchorPoint = Vector2.new(0.5, 0)
	statsLabel.Position = UDim2.new(0.5, 0, 0, math.floor(280 * scale))
	statsLabel.Size = UDim2.new(1, 0, 0, 18)
	statsLabel.BackgroundTransparency = 1
	statsLabel.Font = Enum.Font.GothamMedium
	statsLabel.Text = ""
	statsLabel.TextColor3 = MUTED
	statsLabel.TextSize = math.floor(11 * scale)
	statsLabel.TextTransparency = 1
	statsLabel.ZIndex = 13
	statsLabel.Parent = stack

	local nameLabel = Instance.new("TextLabel")
	nameLabel.Name = "GemName"
	nameLabel.AnchorPoint = Vector2.new(0.5, 0)
	nameLabel.Position = UDim2.new(0.5, 0, 0, math.floor(310 * scale))
	nameLabel.Size = UDim2.new(1, 0, 0, math.floor(40 * scale))
	nameLabel.BackgroundTransparency = 1
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.Text = ""
	nameLabel.TextColor3 = WHITE
	nameLabel.TextSize = math.floor(32 * scale)
	nameLabel.TextTransparency = 1
	nameLabel.ZIndex = 13
	nameLabel.Parent = stack

	local badge = Instance.new("TextLabel")
	badge.Name = "Badge"
	badge.AnchorPoint = Vector2.new(0.5, 0)
	badge.Position = UDim2.new(0.5, 0, 0, math.floor(352 * scale))
	badge.Size = UDim2.fromOffset(math.floor(150 * scale), math.floor(24 * scale))
	badge.BackgroundColor3 = color
	badge.BackgroundTransparency = 1
	badge.BorderSizePixel = 0
	badge.Font = Enum.Font.GothamBlack
	badge.Text = string.upper(tostring(gem.rarity))
	badge.TextColor3 = INK
	badge.TextSize = math.floor(11 * scale)
	badge.TextTransparency = 1
	badge.ZIndex = 13
	badge.Parent = stack
	local badgeCorner = Instance.new("UICorner")
	badgeCorner.CornerRadius = UDim.new(1, 0)
	badgeCorner.Parent = badge

	local claim = Instance.new("TextButton")
	claim.Name = "Continue"
	claim.AnchorPoint = Vector2.new(0.5, 0)
	claim.Position = UDim2.new(0.5, 0, 0, math.floor(396 * scale))
	claim.Size = UDim2.fromOffset(math.floor(220 * scale), math.floor(46 * scale))
	claim.BackgroundColor3 = INK
	claim.BackgroundTransparency = 0.15
	claim.BorderSizePixel = 0
	claim.AutoButtonColor = false
	claim.Font = Enum.Font.GothamBold
	claim.Text = "CLAIM  ›"
	claim.TextColor3 = WHITE
	claim.TextSize = math.floor(15 * scale)
	claim.Visible = false
	claim.ZIndex = 15
	claim.Parent = stack
	local claimCorner = Instance.new("UICorner")
	claimCorner.CornerRadius = UDim.new(0, 12)
	claimCorner.Parent = claim
	local claimStroke = Instance.new("UIStroke")
	claimStroke.Color = color
	claimStroke.Thickness = 2
	claimStroke.Transparency = 0.1
	claimStroke.Parent = claim

	local hint = Instance.new("TextLabel")
	hint.Name = "Hint"
	hint.AnchorPoint = Vector2.new(0.5, 0)
	hint.Position = UDim2.new(0.5, 0, 0, math.floor(448 * scale))
	hint.Size = UDim2.new(1, 0, 0, 16)
	hint.BackgroundTransparency = 1
	hint.Font = Enum.Font.Gotham
	hint.Text = "SPACE OR CLICK TO CONTINUE"
	hint.TextColor3 = MUTED
	hint.TextSize = math.floor(10 * scale)
	hint.TextTransparency = 1
	hint.ZIndex = 13
	hint.Parent = stack

	local handles = {
		scrim = scrim,
		flash = flash,
		rays = rays,
		beam = beam,
		stack = stack,
		kicker = kicker,
		callout = callout,
		orb = orb,
		dice = diceFaces,
		ladder = ladderChips,
		orbStroke = orbStroke,
		glyph = glyph,
		orbScale = orbScale,
		tierLabel = tierLabel,
		oddsLabel = oddsLabel,
		statsLabel = statsLabel,
		nameLabel = nameLabel,
		badge = badge,
		claim = claim,
		hint = hint,
		scale = scale,
	}
	return screen, handles
end

-- A short badge for a good but common find. It never takes the camera or blocks input,
-- so a deep-vein grind stays fluid while the tier still reads.
local function flash_badge(gem: any, tier: Showcase.Tier, targetOdds: number): ()
	local color = rgb(tier.color)
	local screen = Instance.new("ScreenGui")
	screen.Name = "HiddenGemsRevealBadge"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = true
	-- Above the Field Guide (44), pickaxe flash (45) and scope (50), so a deep-table
	-- badge is never hidden by a panel.
	screen.DisplayOrder = 121
	screen.Parent = playerGui

	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0.5, 0)
	frame.Position = UDim2.new(0.5, 0, 0, 88)
	frame.Size = UDim2.fromOffset(320, 62)
	frame.BackgroundColor3 = Color3.fromRGB(10, 14, 24)
	frame.BackgroundTransparency = 0.12
	frame.BorderSizePixel = 0
	frame.Parent = screen
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 12)
	corner.Parent = frame
	local stroke = Instance.new("UIStroke")
	stroke.Color = color
	stroke.Transparency = 0.15
	stroke.Thickness = 2
	stroke.Parent = frame

	local kicker = Instance.new("TextLabel")
	kicker.Position = UDim2.fromOffset(14, 8)
	kicker.Size = UDim2.new(1, -28, 0, 14)
	kicker.BackgroundTransparency = 1
	kicker.Font = Enum.Font.GothamBold
	kicker.Text = string.upper(tier.label) .. "  ·  " .. Showcase.format_odds(targetOdds)
	kicker.TextColor3 = color
	kicker.TextSize = 10
	kicker.TextXAlignment = Enum.TextXAlignment.Left
	kicker.Parent = frame

	local title = Instance.new("TextLabel")
	title.Position = UDim2.fromOffset(14, 24)
	title.Size = UDim2.new(1, -28, 0, 30)
	title.BackgroundTransparency = 1
	title.Font = Enum.Font.GothamBold
	title.Text = tostring(gem.name)
	title.TextColor3 = WHITE
	title.TextSize = 22
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.Parent = frame

	frame.Position = UDim2.new(0.5, 0, 0, 80)
	TweenService:Create(frame, TweenInfo.new(0.22, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
		Position = UDim2.new(0.5, 0, 0, 96),
	}):Play()
	play_sound(audioFolder or SoundService, 1.3, 0.25)
	task.delay(1.5, function()
		if frame.Parent then
			TweenService:Create(frame, TweenInfo.new(0.25), { BackgroundTransparency = 1 }):Play()
			for _, label in { kicker, title } do
				TweenService:Create(label, TweenInfo.new(0.2), { TextTransparency = 1 }):Play()
			end
			task.delay(0.3, function()
				screen:Destroy()
			end)
		end
	end)
end

-- The world half of the reveal: a beam on the seam that broke, a rim highlight on the
-- player and a ground ring. Every instance lands in `fx`, and `close()` destroys them, so
-- a skipped reveal cannot leave a light or a Highlight in the place.
local function world_spotlight(position: Vector3, color: Color3, fx: { Instance }): ()
	local beam = Instance.new("Part")
	beam.Name = "RevealBeam"
	beam.Shape = Enum.PartType.Cylinder
	beam.Size = Vector3.new(46, 1.1, 1.1)
	beam.CFrame = CFrame.new(position + Vector3.new(0, 26, 0)) * CFrame.Angles(0, 0, math.rad(90))
	beam.Color = color
	beam.Material = Enum.Material.Neon
	beam.Transparency = 0.78
	beam.Anchored = true
	beam.CanCollide = false
	beam.CanQuery = false
	beam.CanTouch = false
	beam.CastShadow = false
	beam.Parent = workspace
	table.insert(fx, beam)

	local halo = Instance.new("Part")
	halo.Name = "RevealHalo"
	halo.Shape = Enum.PartType.Cylinder
	halo.Size = Vector3.new(46, 4.4, 4.4)
	halo.CFrame = beam.CFrame
	halo.Color = color
	halo.Material = Enum.Material.Neon
	halo.Transparency = 0.95
	halo.Anchored = true
	halo.CanCollide = false
	halo.CanQuery = false
	halo.CanTouch = false
	halo.CastShadow = false
	halo.Parent = workspace
	table.insert(fx, halo)

	local anchor = Instance.new("Part")
	anchor.Name = "RevealLight"
	anchor.Size = Vector3.new(0.2, 0.2, 0.2)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.CastShadow = false
	anchor.CFrame = CFrame.new(position + Vector3.new(0, 1.4, 0))
	anchor.Parent = workspace
	table.insert(fx, anchor)
	local light = Instance.new("PointLight")
	light.Color = color
	light.Brightness = 3.2
	light.Range = 26
	light.Parent = anchor

	for index = 1, 14 do
		local angle = (index - 1) / 14 * math.pi * 2
		local segment = Instance.new("Part")
		segment.Name = "RevealRing"
		segment.Size = Vector3.new(0.22, 0.06, 0.9)
		segment.CFrame = CFrame.new(position + Vector3.new(math.cos(angle) * 3.4, 0.12, math.sin(angle) * 3.4)) * CFrame.Angles(0, -angle, 0)
		segment.Color = color
		segment.Material = Enum.Material.Neon
		segment.Transparency = 0.1
		segment.Anchored = true
		segment.CanCollide = false
		segment.CanQuery = false
		segment.CanTouch = false
		segment.CastShadow = false
		segment.Parent = workspace
		table.insert(fx, segment)
	end

	local character = player.Character
	if character then
		local highlight = Instance.new("Highlight")
		highlight.Name = "RevealRim"
		highlight.Adornee = character
		highlight.FillTransparency = 1
		highlight.OutlineColor = color
		highlight.OutlineTransparency = 0.05
		highlight.DepthMode = Enum.HighlightDepthMode.Occluded
		highlight.Parent = character
		table.insert(fx, highlight)
	end
end

local function play(gem: any, tier: Showcase.Tier, target_odds: number): ()
	-- A second rare find while one beat is open must not orphan the old screen: its
	-- full-screen frame would keep swallowing clicks after the new one ends.
	if activeClose then
		activeClose()
	end
	activeToken += 1
	local token = activeToken

	-- A first find already gets the full portrait card from Main.client. The cinematic
	-- celebrates the repeat pulls, so the two never draw over each other.
	local screen, handles = build(gem, tier)
	ui = screen
	local color = rgb(tier.color)
	-- World instances for this beat only; close() destroys them with the screen.
	local fx: { Instance } = {}
	local tiers = Showcase.tiers()
	local reached = 1
	for index, entry in tiers do
		if entry.id == tier.id then
			reached = index
		end
	end
	local power = number_attribute("Power", 1)
	local luck = number_attribute("LuckBonus", 1)
	local depth = number_attribute("DepthLevel", 0)
	local targetOdds = math.max(1, target_odds)

	local folder = Instance.new("Folder")
	folder.Name = "HiddenGemsRevealAudio"
	folder.Parent = SoundService
	audioFolder = folder
	sounds = {}

	player:SetAttribute("RevealActive", true)

	local kicker = handles.kicker :: TextLabel
	local callout = handles.callout :: TextLabel
	local tierLabel = handles.tierLabel :: TextLabel
	local oddsLabel = handles.oddsLabel :: TextLabel
	local statsLabel = handles.statsLabel :: TextLabel
	local nameLabel = handles.nameLabel :: TextLabel
	local badge = handles.badge :: TextLabel
	local claim = handles.claim :: TextButton
	local hint = handles.hint :: TextLabel
	local flash = handles.flash :: Frame
				local scrim = handles.scrim :: Frame
	local beam = handles.beam :: Frame
	local rays = handles.rays :: Frame
	local orb = handles.orb :: Frame
	local diceFaces = handles.dice :: { TextLabel }
	local ladderChips = handles.ladder :: { TextLabel }
	local glyph = handles.glyph :: TextLabel
	local orbScale = handles.orbScale :: UIScale
	local scale = handles.scale :: number

	local elapsed = 0
	local beat = os.clock()
	local revealed = false
	local closed = false
	local inputConnection: RBXScriptConnection? = nil
	local heartbeatConnection: RBXScriptConnection? = nil

	local function alive(): boolean
		return token == activeToken and not closed
	end

	local function close(): ()
		if not alive() then
			return
		end
		closed = true
		player:SetAttribute("RevealActive", false)
		if inputConnection then
			inputConnection:Disconnect()
			inputConnection = nil
		end
		if heartbeatConnection then
			heartbeatConnection:Disconnect()
			heartbeatConnection = nil
		end
		for _, sound in sounds do
			if sound.Parent then
				sound:Destroy()
			end
		end
		sounds = {}
		if folder.Parent then
			folder:Destroy()
		end
		audioFolder = nil
		for _, instance in fx do
			if instance.Parent then
				instance:Destroy()
			end
		end
		table.clear(fx)
		local dying = screen
		local scrimOut = TweenService:Create(scrim, TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			BackgroundTransparency = 1,
		})
		scrimOut:Play()
		for _, child in handles do
			if typeof(child) == "Instance" and (child:IsA("TextLabel") or child:IsA("TextButton")) then
				TweenService:Create(child, TweenInfo.new(0.18), { TextTransparency = 1 }):Play()
			end
		end
		task.delay(0.26, function()
			if dying.Parent then
				dying:Destroy()
			end
		end)
		if ui == dying then
			ui = nil
		end
		activeClose = nil
	end

	local function reveal(): ()
		if not alive() or revealed then
			return
		end
		revealed = true
		beam.BackgroundTransparency = 0.45
		TweenService:Create(beam, TweenInfo.new(0.4), { BackgroundTransparency = 0.7 }):Play()
		TweenService:Create(flash, TweenInfo.new(0.28, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			BackgroundTransparency = 0,
		}):Play()
		task.delay(0.12, function()
			if alive() then
				flash.BackgroundTransparency = 0.2
				TweenService:Create(flash, TweenInfo.new(0.5), { BackgroundTransparency = 1 }):Play()
			end
		end)
		tierLabel.TextColor3 = color
		tierLabel.TextStrokeTransparency = 0.55
		TweenService:Create(tierLabel, TweenInfo.new(0.3, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
			TextSize = math.floor(56 * scale),
		}):Play()
		nameLabel.Text = tostring(gem.name)
		badge.BackgroundTransparency = 0
		hint.TextTransparency = 0
		for _, label in { nameLabel, badge, hint } do
			TweenService:Create(label, TweenInfo.new(0.32, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				TextTransparency = 0,
			}):Play()
		end
		claim.Visible = true
		TweenService:Create(claim, TweenInfo.new(0.25, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
			Size = UDim2.fromOffset(math.floor(230 * scale), math.floor(48 * scale)),
		}):Play()
		-- The silhouette resolves at the burst; it is no longer a mystery shape.
		glyph.Text = "◆"
		for index, face in diceFaces do
			face.Text = tostring(((token + index) % 6) + 1)
			face.TextColor3 = WHITE
		end
		-- A small skip pill, not a full-screen button: a full-screen TextButton swallows
		-- the touch input a phone player needs to keep moving, and the brief says the
		-- beat must never block movement.
		local skip = Instance.new("TextButton")
		skip.Name = "Skip"
		skip.AnchorPoint = Vector2.new(1, 0)
		skip.Position = UDim2.new(1, -18, 0, 18)
		skip.Size = UDim2.fromOffset(92, 32)
		skip.BackgroundColor3 = INK
		skip.BackgroundTransparency = 0.25
		skip.BorderSizePixel = 0
		skip.AutoButtonColor = false
		skip.Font = Enum.Font.GothamBold
		skip.Text = "SKIP  ›"
		skip.TextColor3 = MUTED
		skip.TextSize = 12
		skip.ZIndex = 31
		skip.Parent = screen
		local skipCorner = Instance.new("UICorner")
		skipCorner.CornerRadius = UDim.new(1, 0)
		skipCorner.Parent = skip
		skip.Activated:Connect(function()
			close()
		end)

		-- UI sparks: a cheap, reliable burst that does not need a texture.
		for index = 1, 18 do
			local spark = Instance.new("Frame")
			spark.Name = "Spark" .. index
			spark.AnchorPoint = Vector2.new(0.5, 0.5)
			spark.Position = UDim2.new(0.5, 0, 0, math.floor(352 * scale))
			spark.Size = UDim2.fromOffset(math.floor(5 * scale), math.floor(5 * scale))
			spark.BackgroundColor3 = if index % 3 == 0 then WHITE else color
			spark.BorderSizePixel = 0
			spark.ZIndex = 20
			spark.Parent = handles.stack
			local corner = Instance.new("UICorner")
			corner.CornerRadius = UDim.new(1, 0)
			corner.Parent = spark
			local angle = (index / 18) * math.pi * 2
			local reach = (70 + (index % 5) * 34) * scale
			TweenService:Create(spark, TweenInfo.new(0.55 + (index % 4) * 0.08, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Position = UDim2.new(0.5, math.cos(angle) * reach, 0, math.floor(352 * scale) + math.sin(angle) * reach),
				BackgroundTransparency = 1,
				Rotation = (index % 2 == 0 and 180 or -180),
			}):Play()
			task.delay(0.8, function()
				if spark.Parent then
					spark:Destroy()
				end
			end)
		end

		local camera = workspace.CurrentCamera
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		-- The beam belongs on the seam that broke, not on the player. The server packs
		-- that spot into LastFindSpot; the player's feet are only the fallback.
		local spot = player:GetAttribute("LastFindSpot")
		local spotPosition: Vector3? = nil
		if typeof(spot) == "string" then
			local sx, sy, sz = string.match(spot, "^([%-%d%.]+)|([%-%d%.]+)|([%-%d%.]+)$")
			if sx and sy and sz then
				spotPosition = Vector3.new(tonumber(sx) or 0, tonumber(sy) or 0, tonumber(sz) or 0)
			end
		end
		if not spotPosition and root and root:IsA("BasePart") then
			spotPosition = root.Position + Vector3.new(0, 2.2, 0)
		end
		if spotPosition then
			world_burst(spotPosition, color)
			world_spotlight(spotPosition, color, fx)
		end
		if root and root:IsA("BasePart") then
			ActionCamera.focus_on(root.Position, 1.15)
		end
		if camera then
			ActionCamera.kick(7, 0.3)
		end
		ActionCamera.shake(tier.shake * 0.16, 0.34, 30)
		play_sound(folder, 1.55, 0.5)
	end

	-- Anticipation. The odds climb with the eased curve; the stats climb with it.
	-- The world is dimmed hard behind the stack. At 0.42 the station signs and the far
	-- horizon read through the numbers; at 0.78 the arcade beat owns the frame.
	TweenService:Create(scrim, TweenInfo.new(0.3, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		BackgroundTransparency = 0.78,
	}):Play()
	for _, label in { kicker, callout, tierLabel, oddsLabel, statsLabel } do
		TweenService:Create(label, TweenInfo.new(0.28), { TextTransparency = 0 }):Play()
	end
	for _, chip in ladderChips do
		TweenService:Create(chip, TweenInfo.new(0.28), { TextTransparency = 0 }):Play()
	end
	TweenService:Create(tierLabel, TweenInfo.new(0.45, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
		TextSize = math.floor(50 * scale),
	}):Play()
	for _, child in rays:GetChildren() do
		if child:IsA("Frame") then
			child.BackgroundTransparency = 0.72
			TweenService:Create(child, TweenInfo.new(0.5), { BackgroundTransparency = 0.9 }):Play()
		end
	end
	play_sound(folder, 0.85, 0.35)
	beat = os.clock()

	heartbeatConnection = RunService.Heartbeat:Connect(function()
		if not alive() then
			return
		end
		elapsed = os.clock() - beat
		local climb = Showcase.climb(math.clamp((elapsed - 0.15) / 1.25, 0, 1))
		oddsLabel.Text = Showcase.format_odds(math.max(1, 1 + (targetOdds - 1) * climb))
		statsLabel.Text = string.format(
			"POWER x%.2f   ·   LUCK x%.2f   ·   DEPTH %d",
			1 + (power - 1) * climb,
			1 + (luck - 1) * climb,
			math.floor(depth * climb)
		)
		local phase = if climb >= 1 then 3 elseif climb > 0.55 then 2 else 1
		callout.Text = tier.callouts[math.clamp(phase, 1, #tier.callouts)]
		callout.TextColor3 = color:Lerp(WHITE, climb * 0.6)
		-- The rungs light in order, so the odds climb and the ladder climb together.
		local lit = math.max(1, math.ceil(climb * reached))
		for index, chip in ladderChips do
			local on = index <= lit
			chip.TextColor3 = if on then rgb(tiers[index].color) else MUTED
			chip.BackgroundTransparency = if on then 0.05 else 0.55
			if on and index == lit then
				chip.TextSize = math.floor(10 * scale)
			else
				chip.TextSize = math.floor(9 * scale)
			end
		end
		orbScale.Scale = 1 + math.sin(elapsed * 7) * 0.02 * (1 - climb)
		if elapsed < 1.15 then
			local spin = math.floor(elapsed * 14)
			for index, face in diceFaces do
				face.Text = tostring(((spin + index * 3) % 6) + 1)
			end
		end
	end)

	task.delay(1.35, function()
		if alive() then
			reveal()
			play_sound(folder, 1.2, 0.4)
			task.delay(0.18, function()
				if alive() then
					callout.Text = string.upper(tostring(gem.rarity)) .. " GEM"
					callout.TextColor3 = color
				end
			end)
		end
	end)

	inputConnection = UserInputService.InputBegan:Connect(function(input, processed)
		if processed or closed then
			return
		end
		if not revealed then
			return
		end
		if input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.Return or input.KeyCode == Enum.KeyCode.Escape then
			close()
		end
	end)

	claim.Activated:Connect(function()
		close()
	end)
	activeClose = close
	glyph.Text = "?"

	task.delay(4.6, function()
		close()
	end)
end

local function handle_event(raw: string): ()
	local _, gemId, firstFlag = string.match(raw, "^(%d+)|([^|]*)|([01])|")
	if not gemId or gemId == "" then
		return
	end
	-- Owner decision, pass 4: the ladder plays on the first find of a gem as well. Main
	-- holds the portrait card back until this beat has settled, so the order is ladder,
	-- burst, then the card over the settled reveal.
	local _ = firstFlag
	local gem = Mining.by_id(gemId)
	if not gem then
		return
	end
	local tier = Showcase.tier_for_rarity(gem.rarity)
	if not tier.sequence then
		return
	end
	local luck = number_attribute("LuckBonus", 1)
	local odds = Showcase.one_in(tostring(gem.rarity), weights_for_player(), luck)
	-- A full-screen beat is for a genuinely rare find. The deep tables are generous, so
	-- a common Epic would otherwise interrupt every third vein; those get the short badge.
	local stage = Showcase.reveal_stage(gem.rarity, odds)
	if stage == "full" then
		play(gem, tier, odds)
	elseif stage == "badge" then
		-- A five second floor keeps a generous deep table from stacking badges.
		if os.clock() - lastBadgeAt >= 5 then
			lastBadgeAt = os.clock()
			flash_badge(gem, tier, odds)
		end
	end
end

function RarityReveal.start(): ()
	if started then
		return
	end
	started = true
	connection = player:GetAttributeChangedSignal("LastFindEvent"):Connect(function()
		local raw = player:GetAttribute("LastFindEvent")
		if typeof(raw) == "string" then
			handle_event(raw)
		end
	end)
end

function RarityReveal.stop(): ()
	started = false
	activeToken += 1
	if connection then
		connection:Disconnect()
		connection = nil
	end
	if ui then
		ui:Destroy()
		ui = nil
	end
	player:SetAttribute("RevealActive", false)
end

return RarityReveal
