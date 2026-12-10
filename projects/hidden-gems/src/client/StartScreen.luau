--!strict
-- The client-owned start page. It reads the player's field-note counters and writes
-- nothing: the server still owns every reward. The page is an opaque, authored poster: a
-- faceted gem, a warm sea and a loading gate. The live world loads behind it and never
-- shows through; PLAY appears only after the server says the world is ready.
--
-- Motion is restrained. A loading bar and a status line show readiness, then PLAY pops in.
-- GuiService.ReducedMotionEnabled removes the shimmer, burst, drift, pulse and positional
-- tweens; the content snaps in and the title rests at its final size.

local ContentProvider = game:GetService("ContentProvider")
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Data = require(Shared:WaitForChild("StartScreenData"))
local StartScreenLayout = require(Shared:WaitForChild("StartScreenLayout"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local GOLD = Color3.fromRGB(255, 212, 106)
local AMBER = Color3.fromRGB(255, 158, 58)
local CYAN = Color3.fromRGB(87, 226, 236)
local WHITE = Color3.fromRGB(240, 246, 248)
local MUTED = Color3.fromRGB(154, 177, 188)
local INK = Color3.fromRGB(5, 10, 16)
local PANEL = Color3.fromRGB(12, 24, 34)
-- The start page is opaque: the world loads behind it and never shows through. The loader
-- always shows for at least this long, and a world that never reports ready cannot hold the
-- player past the timeout.
local MINIMUM_SPLASH = 2.4
local READY_TIMEOUT = 40
-- The live camera waits on the harbor behind the opaque page. PLAY restores Custom, which
-- re-binds it to the character.
local HERO_CAMERA = CFrame.lookAt(Vector3.new(0, 11, 208), Vector3.new(0, 3, 430))

export type Options = {
	playerGui: PlayerGui,
	player: Player,
	audio: Instance,
	onPlay: () -> (),
}

local StartScreen = {}

local function make(className: string, props: { [string]: any }, parent: Instance): any
	local instance = Instance.new(className) :: any
	for key, value in props do
		instance[key] = value
	end
	instance.Parent = parent
	return instance
end

local function corner(parent: Instance, radius: number): UICorner
	return make("UICorner", { CornerRadius = UDim.new(0, radius) }, parent)
end

local function gradient(parent: Instance, colors: ColorSequence, rotation: number?): UIGradient
	-- A UIGradient multiplies the parent's BackgroundColor3; a dark base darkens the
	-- whole gradient. Keep the base white unless a caller resets it (the shards do).
	(parent :: GuiObject).BackgroundColor3 = WHITE
	return make("UIGradient", {
		Color = colors,
		Rotation = rotation or 0,
	}, parent)
end

local function shard(parent: Instance, position: UDim2, size: number, color: Color3, alpha: number): Frame
	local piece = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = position,
		Size = UDim2.fromOffset(size, size),
		Rotation = 45,
		BackgroundColor3 = color,
		BackgroundTransparency = alpha,
		BorderSizePixel = 0,
		ZIndex = 2,
	}, parent)
	corner(piece, 2)
	local stroke = make("UIStroke", {
		Color = WHITE,
		Thickness = 1,
		Transparency = 0.55,
	}, piece)
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	gradient(piece, ColorSequence.new({
		ColorSequenceKeypoint.new(0, color),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(255, 255, 255)),
	}), 35)
	piece.BackgroundColor3 = color
	return piece
end

local function motion_time(seconds: number): number
	return if GuiService.ReducedMotionEnabled then 0 else seconds
end

function StartScreen.create(options: Options): ScreenGui
	local previous = options.playerGui:FindFirstChild("HiddenGemsStart")
	if previous then
		previous:Destroy()
	end

	local screen = make("ScreenGui", {
		Name = "HiddenGemsStart",
		ResetOnSpawn = false,
		IgnoreGuiInset = true,
		DisplayOrder = 50,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
	}, options.playerGui) :: ScreenGui

	-- Background ---------------------------------------------------------------
	local background = make("Frame", {
		Name = "HeroBackdrop",
		Size = UDim2.fromScale(1, 1),
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0,
		BorderSizePixel = 0,
		ZIndex = 0,
	}, screen)
	gradient(background, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(30, 42, 120)),
		ColorSequenceKeypoint.new(0.25, Color3.fromRGB(36, 140, 190)),
		ColorSequenceKeypoint.new(0.5, Color3.fromRGB(70, 225, 225)),
		ColorSequenceKeypoint.new(0.7, Color3.fromRGB(255, 206, 112)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(255, 140, 80)),
	}), 90)

	local atmosphere = make("Frame", {
		Name = "Atmosphere",
		Size = UDim2.fromScale(1, 1),
		BackgroundTransparency = 1,
		ZIndex = 1,
	}, screen)

	local horizon = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.62),
		Size = UDim2.fromScale(1.2, 0.0025),
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.3,
		BorderSizePixel = 0,
		ZIndex = 1,
	}, atmosphere)
	gradient(horizon, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(10, 46, 64)),
		ColorSequenceKeypoint.new(0.5, Color3.fromRGB(220, 255, 250)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(10, 46, 64)),
	}), 0)

	local halo = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.36),
		Size = UDim2.fromScale(1.3, 0.8),
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.86,
		BorderSizePixel = 0,
		ZIndex = 1,
	}, atmosphere)
	gradient(halo, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(20, 40, 78)),
		ColorSequenceKeypoint.new(0.5, Color3.fromRGB(255, 196, 98)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(20, 40, 78)),
	}), 90)

	-- The poster is drawn from primitives: no texture, no world screenshot, no blur. A cyan
	-- sea sits under a warm horizon, and a faceted gem with a starburst is the focal shape.
	local sea = make("Frame", {
		Name = "Sea",
		AnchorPoint = Vector2.new(0, 1),
		Position = UDim2.fromScale(0, 1),
		Size = UDim2.new(1, 0, 0.38, 0),
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.05,
		BorderSizePixel = 0,
		ZIndex = 1,
	}, atmosphere)
	gradient(sea, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 210, 132)),
		ColorSequenceKeypoint.new(0.1, Color3.fromRGB(92, 240, 224)),
		ColorSequenceKeypoint.new(0.35, Color3.fromRGB(22, 114, 142)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(4, 16, 30)),
	}), 90)

	for index = 1, 8 do
		local ray = make("Frame", {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.36),
			Size = UDim2.fromOffset(3, 540),
			Rotation = index * 22.5,
			BackgroundColor3 = WHITE,
			BackgroundTransparency = 0.7,
			BorderSizePixel = 0,
			ZIndex = 1,
		}, atmosphere)
		local rayGradient = gradient(ray, ColorSequence.new(if index % 2 == 0 then CYAN else GOLD), 90)
		rayGradient.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1),
			NumberSequenceKeypoint.new(0.5, 0.2),
			NumberSequenceKeypoint.new(1, 1),
		})
	end

	local gemmark = make("Frame", {
		Name = "Gem",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.36),
		Size = UDim2.fromOffset(340, 340),
		Rotation = 45,
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.02,
		BorderSizePixel = 0,
		ZIndex = 2,
	}, atmosphere)
	corner(gemmark, 20)
	gradient(gemmark, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(44, 210, 220)),
		ColorSequenceKeypoint.new(0.45, Color3.fromRGB(22, 120, 166)),
		ColorSequenceKeypoint.new(0.7, GOLD),
		ColorSequenceKeypoint.new(1, AMBER),
	}), 35)
	local gemStroke = make("UIStroke", {
		Color = Color3.fromRGB(255, 250, 220),
		Thickness = 2,
		Transparency = 0.1,
	}, gemmark)
	gemStroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border

	local gemCore = make("Frame", {
		Name = "GemCore",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.36),
		Size = UDim2.fromOffset(120, 120),
		Rotation = 45,
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.08,
		BorderSizePixel = 0,
		ZIndex = 3,
	}, atmosphere)
	corner(gemCore, 10)
	gradient(gemCore, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 255, 255)),
		ColorSequenceKeypoint.new(0.5, CYAN),
		ColorSequenceKeypoint.new(1, GOLD),
	}), 35)

	for _, angle in ipairs({ 0, 30, 60, 90, 120, 150 }) do
		make("Frame", {
			Name = "GemFacet",
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.36),
			Size = UDim2.fromOffset(2, 300),
			Rotation = angle,
			BackgroundColor3 = WHITE,
			BackgroundTransparency = 0.55,
			BorderSizePixel = 0,
			ZIndex = 3,
		}, atmosphere)
	end

	local ambient: { Frame } = {}
	for index = 1, 7 do
		local x = 0.08 + (index * 0.137) % 0.84
		local y = 0.2 + (index * 0.113) % 0.55
		local size = 10 + (index * 7) % 16
		local colour = if index % 3 == 0 then GOLD elseif index % 2 == 0 then CYAN else WHITE
		local piece = shard(atmosphere, UDim2.fromScale(x, y), size, colour, 0.38)
		table.insert(ambient, piece)
	end

	-- Two soft shade bands sit over the top and bottom edges of the poster. They keep the
	-- masthead and the footer legible without hiding the gem, sea and horizon behind them.
	local topShade = make("Frame", {
		Name = "TopShade",
		Size = UDim2.new(1, 0, 0.18, 0),
		BackgroundColor3 = INK,
		BackgroundTransparency = 0,
		BorderSizePixel = 0,
		ZIndex = 2,
	}, screen)
	local topGradient = gradient(topShade, ColorSequence.new(INK), 90)
	topGradient.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0),
		NumberSequenceKeypoint.new(0.5, 0.35),
		NumberSequenceKeypoint.new(1, 1),
	})
	local bottomShade = make("Frame", {
		Name = "BottomShade",
		AnchorPoint = Vector2.new(0, 1),
		Position = UDim2.fromScale(0, 1),
		Size = UDim2.new(1, 0, 0.30, 0),
		BackgroundColor3 = INK,
		BackgroundTransparency = 0,
		BorderSizePixel = 0,
		ZIndex = 2,
	}, screen)
	local bottomGradient = gradient(bottomShade, ColorSequence.new(INK), 90)
	bottomGradient.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.3, 0.55),
		NumberSequenceKeypoint.new(0.75, 0.05),
		NumberSequenceKeypoint.new(1, 0),
	})

	-- A transparent full-screen button sinks clicks that would otherwise reach the world
	-- behind the title. It has no label and no action; PLAY remains the only visible action.
	local clickShield = make("TextButton", {
		Name = "ClickShield",
		Size = UDim2.fromScale(1, 1),
		BackgroundTransparency = 1,
		Text = "",
		AutoButtonColor = false,
		Active = true,
		ZIndex = 3,
	}, screen) :: TextButton
	clickShield.Modal = true

	-- Content ------------------------------------------------------------------
	local content = make("Frame", {
		Name = "HeroContent",
		Size = UDim2.fromScale(1, 1),
		BackgroundTransparency = 1,
		ZIndex = 4,
	}, screen)
	local contentScale = make("UIScale", {
		Scale = if GuiService.ReducedMotionEnabled then 1 else 0.92,
	}, content)

	local kicker = make("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.12),
		Size = UDim2.new(0.86, 0, 0, 18),
		BackgroundTransparency = 1,
		Text = Data.kicker,
		Font = Enum.Font.GothamBold,
		TextSize = 13,
		TextColor3 = CYAN,
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		ZIndex = 6,
	}, content)

	local titleGroup = make("Frame", {
		Name = "Title",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.26),
		Size = UDim2.fromOffset(0, 0),
		AutomaticSize = Enum.AutomaticSize.XY,
		BackgroundTransparency = 1,
		ZIndex = 6,
	}, content)
	make("UIListLayout", {
		FillDirection = Enum.FillDirection.Vertical,
		HorizontalAlignment = Enum.HorizontalAlignment.Center,
		VerticalAlignment = Enum.VerticalAlignment.Center,
		SortOrder = Enum.SortOrder.LayoutOrder,
		Padding = UDim.new(0, 0),
	}, titleGroup)
	local titleScale = make("UIScale", { Scale = 1 }, titleGroup)

	type Letter = {
		label: TextLabel,
		scale: UIScale,
	}
	local letters: { Letter } = {}

	local function title_row(text: string, textSize: number, colour: Color3)
		local row = make("Frame", {
			Size = UDim2.fromOffset(0, 0),
			AutomaticSize = Enum.AutomaticSize.XY,
			BackgroundTransparency = 1,
			ZIndex = 6,
		}, titleGroup)
		make("UIListLayout", {
			FillDirection = Enum.FillDirection.Horizontal,
			HorizontalAlignment = Enum.HorizontalAlignment.Center,
			VerticalAlignment = Enum.VerticalAlignment.Center,
			SortOrder = Enum.SortOrder.LayoutOrder,
			Padding = UDim.new(0, 2),
		}, row)
		for index = 1, #text do
			local letter = make("TextLabel", {
				Size = UDim2.fromOffset(0, textSize + 18),
				AutomaticSize = Enum.AutomaticSize.XY,
				BackgroundTransparency = 1,
				Text = string.sub(text, index, index),
				Font = Enum.Font.GothamBlack,
				TextSize = textSize,
				TextColor3 = colour,
				TextTransparency = 1,
				TextXAlignment = Enum.TextXAlignment.Center,
				TextYAlignment = Enum.TextYAlignment.Center,
				Rotation = if index % 2 == 0 then 9 else -9,
				ZIndex = 6,
			}, row) :: TextLabel
			local stroke = make("UIStroke", {
				Thickness = 2,
				Transparency = 0.4,
				Color = INK,
			}, letter)
			stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual
			local scale = make("UIScale", { Scale = 0.35 }, letter)
			table.insert(letters, {
				label = letter,
				scale = scale,
			})
		end
	end
	title_row(Data.titleTop, 88, WHITE)
	title_row(Data.titleBottom, 66, GOLD)

	local subtitle = make("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.4),
		Size = UDim2.new(0.84, 0, 0, 24),
		BackgroundTransparency = 1,
		Text = Data.subtitle,
		Font = Enum.Font.Gotham,
		TextSize = 22,
		TextColor3 = WHITE,
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		TextWrapped = true,
		ZIndex = 6,
	}, content)
	local subtitleStroke = make("UIStroke", {
		Color = INK,
		Thickness = 2,
		Transparency = 0.3,
	}, subtitle)
	subtitleStroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual

	-- The gem behind the subtitle is bright gold. A dark glass ribbon keeps the line white
	-- and readable without covering the title or the card.
	local subtitlePlate = make("Frame", {
		Name = "SubtitlePlate",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.4),
		Size = UDim2.new(0.84, 0, 0, 36),
		BackgroundColor3 = INK,
		BackgroundTransparency = 0.15,
		BorderSizePixel = 0,
		ZIndex = 5,
	}, content)
	corner(subtitlePlate, 17)
	local plateGradient = make("UIGradient", { Rotation = 0 }, subtitlePlate)
	plateGradient.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 1),
		NumberSequenceKeypoint.new(0.12, 0),
		NumberSequenceKeypoint.new(0.88, 0),
		NumberSequenceKeypoint.new(1, 1),
	})
	make("UIStroke", {
		Color = GOLD,
		Thickness = 1,
		Transparency = 0.6,
	}, subtitlePlate)

	-- Research card ------------------------------------------------------------
	local card = make("Frame", {
		Name = "ResearchCard",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.56),
		Size = UDim2.new(0.86, 0, 0, 150),
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.05,
		BorderSizePixel = 0,
		ZIndex = 7,
	}, content)
	local cardCorner = corner(card, 16)
	cardCorner.CornerRadius = UDim.new(0, 16)
	gradient(card, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(14, 30, 40)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(8, 18, 27)),
	}), 90)
	local cardStroke = make("UIStroke", {
		Color = GOLD,
		Thickness = 1.2,
		Transparency = 0.55,
	}, card)
	cardStroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border

	local accent = make("Frame", {
		Position = UDim2.fromOffset(0, 22),
		Size = UDim2.new(0, 3, 1, -44),
		BackgroundColor3 = CYAN,
		BorderSizePixel = 0,
		ZIndex = 8,
	}, card)
	corner(accent, 2)

	local researchTitle = make("TextLabel", {
		Position = UDim2.fromOffset(20, 12),
		Size = UDim2.new(1, -20, 0, 16),
		BackgroundTransparency = 1,
		Text = Data.researchTitle,
		Font = Enum.Font.GothamBold,
		TextSize = 14,
		TextColor3 = GOLD,
		TextXAlignment = Enum.TextXAlignment.Left,
		ZIndex = 8,
	}, card)

	local tag = make("TextLabel", {
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -16, 0, 12),
		Size = UDim2.fromOffset(78, 18),
		BackgroundColor3 = CYAN,
		BackgroundTransparency = 0.08,
		BorderSizePixel = 0,
		Text = Data.researchTag,
		Font = Enum.Font.GothamBold,
		TextSize = 10,
		TextColor3 = INK,
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		ZIndex = 9,
	}, card)
	corner(tag, 4)

	local stats = make("TextLabel", {
		Position = UDim2.fromOffset(20, 34),
		Size = UDim2.new(1, -40, 0, 16),
		BackgroundTransparency = 1,
		Text = Data.statLine,
		Font = Enum.Font.GothamMedium,
		TextSize = 13,
		TextColor3 = WHITE,
		TextXAlignment = Enum.TextXAlignment.Left,
		TextTruncate = Enum.TextTruncate.AtEnd,
		ZIndex = 8,
	}, card)

	local noteKicker = make("TextLabel", {
		Position = UDim2.fromOffset(20, 56),
		Size = UDim2.new(1, -40, 0, 14),
		BackgroundTransparency = 1,
		Text = Data.notes[1].kicker,
		Font = Enum.Font.GothamBold,
		TextSize = 10,
		TextColor3 = CYAN,
		TextXAlignment = Enum.TextXAlignment.Left,
		ZIndex = 8,
	}, card)

	local noteText = make("TextLabel", {
		Position = UDim2.fromOffset(20, 70),
		Size = UDim2.new(1, -40, 0, 46),
		BackgroundTransparency = 1,
		Text = Data.notes[1].text,
		Font = Enum.Font.Gotham,
		TextSize = 16,
		TextColor3 = Color3.fromRGB(220, 232, 235),
		TextXAlignment = Enum.TextXAlignment.Left,
		TextYAlignment = Enum.TextYAlignment.Top,
		TextWrapped = true,
		ZIndex = 8,
	}, card)

	local progressText = make("TextLabel", {
		AnchorPoint = Vector2.new(0, 1),
		Position = UDim2.new(0, 20, 1, -17),
		Size = UDim2.new(1, -40, 0, 12),
		BackgroundTransparency = 1,
		Text = "FIELD NOTES 0 / " .. tostring(Data.fieldNotes),
		Font = Enum.Font.GothamBold,
		TextSize = 10,
		TextColor3 = MUTED,
		TextXAlignment = Enum.TextXAlignment.Left,
		ZIndex = 8,
	}, card)

	local bar = make("Frame", {
		AnchorPoint = Vector2.new(0, 1),
		Position = UDim2.new(0, 20, 1, -8),
		Size = UDim2.new(1, -40, 0, 3),
		BackgroundColor3 = Color3.fromRGB(48, 74, 82),
		BackgroundTransparency = 0.25,
		BorderSizePixel = 0,
		ZIndex = 8,
	}, card)
	corner(bar, 2)
	local fill = make("Frame", {
		Size = UDim2.new(0, 0, 1, 0),
		BackgroundColor3 = WHITE,
		BorderSizePixel = 0,
		ZIndex = 9,
	}, bar)
	corner(fill, 2)
	gradient(fill, ColorSequence.new({
		ColorSequenceKeypoint.new(0, CYAN),
		ColorSequenceKeypoint.new(1, GOLD),
	}), 0)

	-- Play button --------------------------------------------------------------
	local buttonGlow = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.74),
		Size = UDim2.new(0.72, 0, 0, 72),
		BackgroundColor3 = GOLD,
		BackgroundTransparency = 0.82,
		BorderSizePixel = 0,
		ZIndex = 6,
	}, content)
	corner(buttonGlow, 20)

	local button = make("TextButton", {
		Name = "Play",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.74),
		Size = UDim2.new(0.72, 0, 0, 72),
		BackgroundColor3 = WHITE,
		BorderSizePixel = 0,
		AutoButtonColor = false,
		Text = Data.play,
		Font = Enum.Font.GothamBlack,
		TextSize = 28,
		TextColor3 = Color3.fromRGB(24, 15, 4),
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		Selectable = true,
		ZIndex = 8,
	}, content) :: TextButton
	corner(button, 18)
	gradient(button, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 232, 154)),
		ColorSequenceKeypoint.new(0.48, GOLD),
		ColorSequenceKeypoint.new(1, AMBER),
	}), 90)
	local buttonStroke = make("UIStroke", {
		Color = Color3.fromRGB(255, 246, 214),
		Thickness = 1.5,
		Transparency = 0.2,
	}, button)
	buttonStroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	local buttonScale = make("UIScale", { Scale = 1 }, button)

	-- Loading gate -------------------------------------------------------------
	-- PLAY is not visible until the world and the character are ready. The loader owns the
	-- same slot, so the page never jumps when the button appears.
	button.Visible = false
	button.Active = false
	button.Selectable = false
	button.BackgroundTransparency = 1
	button.TextTransparency = 1
	buttonStroke.Transparency = 1
	buttonScale.Scale = 0.86
	buttonGlow.Visible = false

	local loadingLines = {
		"WAKING THE HARBOR",
		"CUTTING THE VEINS",
		"LIGHTING THE LIGHTHOUSE",
	}

	local loader = make("Frame", {
		Name = "Loading",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.74),
		Size = UDim2.new(0.72, 0, 0, 72),
		BackgroundTransparency = 1,
		ZIndex = 7,
	}, content)
	local loadingTitle = make("TextLabel", {
		Name = "LoadingTitle",
		Position = UDim2.new(0, 0, 0, 6),
		Size = UDim2.new(1, 0, 0, 16),
		BackgroundTransparency = 1,
		Text = loadingLines[1],
		Font = Enum.Font.GothamBold,
		TextSize = 14,
		TextColor3 = GOLD,
		TextXAlignment = Enum.TextXAlignment.Center,
		ZIndex = 8,
	}, loader)
	local loadingTrack = make("Frame", {
		Name = "LoadingBar",
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 34),
		Size = UDim2.new(1, -64, 0, 10),
		BackgroundColor3 = Color3.fromRGB(30, 58, 72),
		BackgroundTransparency = 0.15,
		BorderSizePixel = 0,
		ClipsDescendants = true,
		ZIndex = 8,
	}, loader)
	corner(loadingTrack, 4)
	local loadingFill = make("Frame", {
		Name = "LoadingFill",
		Size = UDim2.fromScale(0.04, 1),
		BackgroundColor3 = WHITE,
		BorderSizePixel = 0,
		ZIndex = 9,
	}, loadingTrack)
	corner(loadingFill, 4)
	gradient(loadingFill, ColorSequence.new({
		ColorSequenceKeypoint.new(0, CYAN),
		ColorSequenceKeypoint.new(1, GOLD),
	}), 0)
	local loadingShimmer = make("Frame", {
		Name = "LoadingShimmer",
		Size = UDim2.new(0, 46, 1, 0),
		Position = UDim2.fromScale(-0.2, 0),
		BackgroundColor3 = WHITE,
		BackgroundTransparency = 0.45,
		BorderSizePixel = 0,
		ZIndex = 10,
	}, loadingTrack)
	corner(loadingShimmer, 4)
	local loadingStatus = make("TextLabel", {
		Name = "LoadingStatus",
		Position = UDim2.new(0, 0, 0, 47),
		Size = UDim2.new(1, 0, 0, 13),
		BackgroundTransparency = 1,
		Text = "Waking the harbor",
		Font = Enum.Font.Gotham,
		TextSize = 12,
		TextColor3 = MUTED,
		TextXAlignment = Enum.TextXAlignment.Center,
		ZIndex = 8,
	}, loader)

	local hint = make("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.86),
		Size = UDim2.new(0.84, 0, 0, 18),
		BackgroundTransparency = 1,
		Text = Data.playHint,
		Font = Enum.Font.Gotham,
		TextSize = 12,
		TextColor3 = MUTED,
		TextXAlignment = Enum.TextXAlignment.Center,
		ZIndex = 6,
	}, content)
	local hintStroke = make("UIStroke", {
		Color = INK,
		Thickness = 2,
		Transparency = 0.35,
	}, hint)
	hintStroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual
	hint.Text = "LOADING THE HARBOR"

	local footer = make("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.95),
		Size = UDim2.new(0.86, 0, 0, 14),
		BackgroundTransparency = 1,
		Text = "GLASSWATER ARCHIPELAGO   ·   FIELD DIVISION",
		Font = Enum.Font.GothamBold,
		TextSize = 10,
		TextColor3 = Color3.fromRGB(120, 146, 156),
		TextXAlignment = Enum.TextXAlignment.Center,
		ZIndex = 6,
	}, content)
	local footerStroke = make("UIStroke", {
		Color = INK,
		Thickness = 2,
		Transparency = 0.35,
	}, footer)
	footerStroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Contextual

	-- State and lifecycle ------------------------------------------------------
	local running = true
	local activated = false
	local playReady = false
	local notes = Data.notes
	local noteIndex = 1
	local allTweens: { Tween } = {}
	local connections: { RBXScriptConnection } = {}

	local function track(tween: Tween): Tween
		table.insert(allTweens, tween)
		tween:Play()
		return tween
	end

	local function connect(signal: RBXScriptSignal, callback: (...any) -> ()): ()
		table.insert(connections, signal:Connect(callback))
	end

	-- Hero camera --------------------------------------------------------------
	-- The player keeps the normal camera. While the title is up, the client camera parks on
	-- the harbor. PLAY always returns the camera to Custom, which re-binds it to the player;
	-- no saved CFrame or camera type can leak from an earlier menu or session. A respawn
	-- re-parks the new camera, and a cutscene keeps its own camera.
	local cameraParked = false

	local function park_camera(): ()
		if not running or activated then
			return
		end
		local camera = Workspace.CurrentCamera
		if not camera or not camera.Parent then
			return
		end
		if options.player:GetAttribute("CutsceneActive") == true then
			return
		end
		cameraParked = true
		if camera.CameraType ~= Enum.CameraType.Scriptable then
			camera.CameraType = Enum.CameraType.Scriptable
		end
		if camera.CFrame ~= HERO_CAMERA then
			camera.CFrame = HERO_CAMERA
		end
	end

	local function release_camera(): ()
		if not cameraParked then
			return
		end
		cameraParked = false
		if options.player:GetAttribute("CutsceneActive") == true then
			return
		end
		local camera = Workspace.CurrentCamera
		if camera and camera.CameraType == Enum.CameraType.Scriptable then
			-- Custom re-binds to the camera subject that was already in place. No saved
			-- CFrame or type is applied: it can belong to another camera or to an old
			-- session, and a stale Scriptable would keep the menu view after PLAY.
			camera.CameraType = Enum.CameraType.Custom
		end
	end

	-- The page is a loading gate, not a live backdrop. The world is ready when the whole
	-- DataModel has loaded, the server has finished building and the character exists. A slow
	-- or failed server cannot hold the player forever: the timeout below reveals PLAY.
	local function world_ready(): boolean
		return game:IsLoaded()
			and Workspace:GetAttribute("WorldReady") == true
			and options.player.Character ~= nil
	end

	local playSound = Sfx.make_local(SoundAssets, options.audio, "PadPurchase", function()
		return Instance.new("Sound")
	end)
	playSound.PlaybackSpeed = 1.08

	task.spawn(function()
		pcall(function()
			ContentProvider:PreloadAsync({ playSound })
		end)
	end)

	local function refresh_progress(): ()
		local found = options.player:GetAttribute("CodexFound")
		local total = options.player:GetAttribute("CodexAll")
		local done = if type(found) == "number" then math.max(0, math.floor(found)) else 0
		local all = if type(total) == "number" and total > 0 then math.floor(total) else Data.fieldNotes
		local ratio = math.clamp(done / all, 0, 1)
		fill.Size = UDim2.new(ratio, 0, 1, 0)
		progressText.Text = string.format("FIELD NOTES %d / %d", done, all)
	end

	local function layout(): ()
		local viewport = screen.AbsoluteSize
		if viewport.X <= 1 or viewport.Y <= 1 then
			return
		end
		local plan = StartScreenLayout.compute({ x = viewport.X, y = viewport.Y })
		titleScale.Scale = plan.title_scale
		titleGroup.Position = UDim2.fromScale(0.5, plan.title_y / viewport.Y)
		kicker.Position = UDim2.fromScale(0.5, plan.kicker_y / viewport.Y)
		subtitle.Position = UDim2.fromScale(0.5, plan.subtitle_y / viewport.Y)
		subtitlePlate.Position = subtitle.Position
		subtitlePlate.Size = UDim2.fromOffset(math.clamp(viewport.X * 0.6, 320, 980), 36)
		subtitle.TextSize = plan.subtitle_text
		card.Position = UDim2.fromScale(0.5, plan.card_y / viewport.Y)
		card.Size = UDim2.fromOffset(plan.card_w, plan.card_h)
		button.Position = UDim2.fromScale(0.5, plan.button_y / viewport.Y)
		button.Size = UDim2.fromOffset(plan.button_w, plan.button_h)
		buttonGlow.Position = button.Position
		buttonGlow.Size = UDim2.fromOffset(plan.button_w + 12, plan.button_h + 12)
		loader.Position = button.Position
		loader.Size = UDim2.fromOffset(plan.button_w, math.max(plan.button_h, 64))
		hint.Position = UDim2.fromScale(0.5, plan.hint_y / viewport.Y)
		footer.Position = UDim2.fromScale(0.5, plan.footer_y / viewport.Y)
	end

	local function settle_letters(): ()
		for _, letter in letters do
			letter.label.TextTransparency = 0
			letter.label.Rotation = 0
			letter.scale.Scale = 1
		end
	end

	local function pop_letters(): ()
		if GuiService.ReducedMotionEnabled then
			settle_letters()
			return
		end
		for index, letter in letters do
			letter.label.TextTransparency = 0
			local info = TweenInfo.new(0.46, Enum.EasingStyle.Back, Enum.EasingDirection.Out, 0, false, 0.12 + index * 0.035)
			track(TweenService:Create(letter.scale, info, { Scale = 1 }))
			track(TweenService:Create(letter.label, info, { Rotation = 0 }))
		end
	end

	local function burst(): ()
		if GuiService.ReducedMotionEnabled then
			return
		end
		local targets = {
			{ -0.29, -0.07 }, { -0.21, -0.13 }, { -0.1, -0.16 }, { 0.0, -0.18 },
			{ 0.1, -0.16 }, { 0.21, -0.13 }, { 0.29, -0.07 }, { 0.25, 0.02 },
			{ -0.25, 0.02 }, { 0.14, 0.05 }, { -0.14, 0.05 },
		}
		for index, target in targets do
			local colour = if index % 3 == 0 then CYAN else GOLD
			local piece = shard(content, UDim2.fromScale(0.5, 0.26), 9 + index % 5 * 4, colour, 0.18)
			piece.ZIndex = 5
			local destination = UDim2.fromScale(0.5 + target[1], 0.26 + target[2])
			track(TweenService:Create(piece, TweenInfo.new(0.85, Enum.EasingStyle.Quart, Enum.EasingDirection.Out), {
				Position = destination,
				Rotation = 45 + (if index % 2 == 0 then 150 else -150),
				BackgroundTransparency = 1,
			}))
			task.delay(1, function()
				if piece.Parent then
					piece:Destroy()
				end
			end)
		end
	end

	local function start_ambient(): ()
		if GuiService.ReducedMotionEnabled then
			for _, piece in ambient do
				piece.BackgroundTransparency = 0.48
			end
			return
		end
		for index, piece in ambient do
			local base = piece.Position
			local offset = UDim2.new(base.X.Scale, base.X.Offset, base.Y.Scale + (if index % 2 == 0 then 0.025 else -0.025), base.Y.Offset)
			track(TweenService:Create(piece, TweenInfo.new(3.2 + index * 0.3, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true), {
				Position = offset,
				Rotation = 45 + (if index % 2 == 0 then 18 else -18),
			}))
		end
	end

	local function pulse_button(): ()
		if GuiService.ReducedMotionEnabled then
			buttonGlow.BackgroundTransparency = 0.75
			return
		end
		buttonGlow.BackgroundTransparency = 0.8
		track(TweenService:Create(buttonGlow, TweenInfo.new(1.8, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true), {
			BackgroundTransparency = 0.46,
		}))
	end

	local function set_loading(value: number, label: string?): ()
		if label then
			loadingTitle.Text = label
		end
		local clamped = math.clamp(value, 0, 1)
		if GuiService.ReducedMotionEnabled then
			loadingFill.Size = UDim2.fromScale(clamped, 1)
		else
			track(TweenService:Create(loadingFill, TweenInfo.new(0.2, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Size = UDim2.fromScale(clamped, 1),
			}))
		end
	end

	local function reveal_play(): ()
		if playReady or not running then
			return
		end
		playReady = true
		loadingShimmer.Visible = false
		loadingStatus.Text = "The world is ready"
		hint.Text = Data.playHint
		button.Visible = true
		buttonGlow.Visible = true
		buttonGlow.BackgroundTransparency = 1
		local revealTime = motion_time(0.42)
		if GuiService.ReducedMotionEnabled then
			loader.Visible = false
			button.BackgroundTransparency = 0
			button.TextTransparency = 0
			buttonStroke.Transparency = 0.2
			buttonScale.Scale = 1
			buttonGlow.BackgroundTransparency = 0.75
			pulse_button()
		else
			loader.Visible = false
			track(TweenService:Create(button, TweenInfo.new(revealTime, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
				BackgroundTransparency = 0,
				TextTransparency = 0,
			}))
			track(TweenService:Create(buttonStroke, TweenInfo.new(revealTime, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Transparency = 0.2,
			}))
			track(TweenService:Create(buttonScale, TweenInfo.new(revealTime, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
				Scale = 1,
			}))
			track(TweenService:Create(buttonGlow, TweenInfo.new(revealTime, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				BackgroundTransparency = 0.75,
			}))
			task.delay(revealTime, pulse_button)
		end
		button.Active = true
		button.Selectable = true
		button.AutoButtonColor = false
		if UserInputService.GamepadEnabled then
			task.defer(function()
				if button.Parent and not activated then
					GuiService.SelectedObject = button
				end
			end)
		end
	end

	local function start_loading(): ()
		local started = os.clock()
		local progress = 0.06
		local line = 1
		local minimum = if GuiService.ReducedMotionEnabled then 1.4 else MINIMUM_SPLASH
		loadingStatus.Text = "The world loads behind this page"
		set_loading(progress, loadingLines[1])
		if GuiService.ReducedMotionEnabled then
			loadingShimmer.Visible = false
		else
			loadingShimmer.Visible = true
			track(TweenService:Create(loadingShimmer, TweenInfo.new(1.15, Enum.EasingStyle.Linear, Enum.EasingDirection.Out, -1), {
				Position = UDim2.fromScale(1.1, 0),
			}))
		end
		task.spawn(function()
			while running and not playReady do
				local elapsed = os.clock() - started
				if elapsed > line * 0.8 then
					line += 1
					loadingTitle.Text = loadingLines[(line - 1) % #loadingLines + 1]
				end
				progress = math.min(0.9, progress + 0.05)
				set_loading(progress)
				if elapsed >= minimum and world_ready() then
					break
				end
				if elapsed >= READY_TIMEOUT then
					warn("[HiddenGems] start page world readiness timed out; revealing PLAY")
					break
				end
				task.wait(0.2)
			end
			if not running or playReady then
				return
			end
			set_loading(1, "HARBOR READY")
			task.wait(if GuiService.ReducedMotionEnabled then 0.08 else 0.35)
			reveal_play()
		end)
	end

	local function apply_motion_preference(): ()
		if not GuiService.ReducedMotionEnabled then
			return
		end
		for _, tween in allTweens do
			tween:Cancel()
		end
		table.clear(allTweens)
		loadingShimmer.Visible = false
		for _, piece in ambient do
			piece.BackgroundTransparency = 0.48
		end
		buttonGlow.BackgroundTransparency = 0.75
		buttonScale.Scale = 1
		settle_letters()
	end

	local function set_hover(hovering: boolean, pressed: boolean?): ()
		if activated or not playReady then
			return
		end
		local targetScale = if GuiService.ReducedMotionEnabled then 1 elseif pressed then 0.96 elseif hovering then 1.035 else 1
		local scaleTime = motion_time(0.1)
		track(TweenService:Create(buttonScale, TweenInfo.new(scaleTime, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Scale = targetScale,
		}))
		track(TweenService:Create(buttonStroke, TweenInfo.new(scaleTime, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Transparency = if pressed then 0.02 elseif hovering then 0.06 else 0.2,
		}))
		buttonGlow.BackgroundTransparency = if pressed then 0.42 elseif hovering then 0.5 else 0.75
	end

	local function activate(): ()
		if activated or not running or not playReady then
			return
		end
		set_hover(false, true)
		playSound:Play()
		activated = true
		button.Active = false
		button.Selectable = false
		button.AutoButtonColor = false

		local cover = make("Frame", {
			Name = "Handoff",
			Size = UDim2.fromScale(1, 1),
			BackgroundColor3 = Color3.fromRGB(4, 8, 14),
			BackgroundTransparency = 1,
			BorderSizePixel = 0,
			ZIndex = 200,
		}, screen)
		local fadeTime = motion_time(0.22)
		track(TweenService:Create(cover, TweenInfo.new(fadeTime, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			BackgroundTransparency = 0,
		}))

		task.delay(if fadeTime == 0 then 0.02 else fadeTime + 0.03, function()
			if not running then
				return
			end
			-- Restore the camera at full cover, before the screen is destroyed and the
			-- Disconnecting handlers below run. PLAY always returns to the character.
			release_camera()
			for _, connection in connections do
				connection:Disconnect()
			end
			table.clear(connections)
			screen:Destroy()
			running = false
			local ok, err = pcall(options.onPlay)
			if not ok then
				warn("[HiddenGems] start screen handoff failed: " .. tostring(err))
			end
		end)
	end

	connect(button.Activated, activate)
	connect(button.MouseEnter, function()
		set_hover(true, false)
	end)
	connect(button.MouseLeave, function()
		set_hover(false, false)
	end)
	connect(button.MouseButton1Down, function()
		set_hover(true, true)
	end)
	connect(button.MouseButton1Up, function()
		set_hover(true, false)
	end)
	connect(UserInputService.InputBegan, function(input, gameProcessed)
		if gameProcessed or activated then
			return
		end
		if input.KeyCode == Enum.KeyCode.Return or input.KeyCode == Enum.KeyCode.Space then
			activate()
		end
	end)
	connect(options.player:GetAttributeChangedSignal("CodexFound"), refresh_progress)
	connect(options.player:GetAttributeChangedSignal("CodexAll"), refresh_progress)
	connect(screen:GetPropertyChangedSignal("AbsoluteSize"), layout)
	connect(screen.Destroying, function()
		running = false
		release_camera()
		for _, connection in connections do
			connection:Disconnect()
		end
		table.clear(connections)
	end)

	pcall(function()
		connect(GuiService:GetPropertyChangedSignal("ReducedMotionEnabled"), apply_motion_preference)
	end)

	refresh_progress()
	layout()
	-- The default camera module can claim the camera after create, so the park is
	-- re-asserted each frame until the screen is destroyed. It is one CFrame write.
	park_camera()
	connect(options.player.CharacterAdded, park_camera)
	connect(RunService.RenderStepped, park_camera)
	start_ambient()
	start_loading()

	if GuiService.ReducedMotionEnabled then
		settle_letters()
	else
		track(TweenService:Create(contentScale, TweenInfo.new(0.5, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {
			Scale = 1,
		}))
		pop_letters()
		task.delay(0.42, burst)
	end

	-- Rotate the research prompt. Reduced motion swaps the copy without a fade or slide.
	task.spawn(function()
		while running do
			task.wait(5)
			if not running or activated then
				break
			end
			noteIndex = noteIndex % #notes + 1
			local nextNote = notes[noteIndex]
			if GuiService.ReducedMotionEnabled then
				noteKicker.Text = nextNote.kicker
				noteText.Text = nextNote.text
			else
				local fade = TweenService:Create(noteText, TweenInfo.new(0.18, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
					TextTransparency = 1,
				})
				fade.Completed:Connect(function()
					if not running or activated then
						return
					end
					noteKicker.Text = nextNote.kicker
					noteText.Text = nextNote.text
					TweenService:Create(noteText, TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
						TextTransparency = 0,
					}):Play()
				end)
				fade:Play()
			end
		end
	end)

	return screen
end

return StartScreen
