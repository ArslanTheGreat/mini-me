--!strict
-- The client-owned title screen. It reads the player's field-note counters and writes
-- nothing: the server still owns every reward. The Hero view is a dark-glass frontier with
-- a warm gold call to action; the screen exists to get a player into the first loop in one
-- tap, not to hold them behind an intro.
--
-- Motion is decorative. GuiService.ReducedMotionEnabled removes the burst, the floating
-- shards, the button pulse and every positional tween; the content snaps in and the title
-- rests at its final size.

local ContentProvider = game:GetService("ContentProvider")
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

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
		IgnoreGuiInset = false,
		DisplayOrder = 50,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
	}, options.playerGui) :: ScreenGui

	-- Background ---------------------------------------------------------------
	local background = make("Frame", {
		Name = "HeroBackdrop",
		Size = UDim2.fromScale(1, 1),
		BackgroundColor3 = Color3.fromRGB(4, 8, 14),
		BackgroundTransparency = 1,
		BorderSizePixel = 0,
		ZIndex = 0,
	}, screen)
	gradient(background, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(3, 8, 14)),
		ColorSequenceKeypoint.new(0.5, Color3.fromRGB(8, 22, 31)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(4, 10, 16)),
	}), 90)

	local atmosphere = make("CanvasGroup", {
		Name = "Atmosphere",
		Size = UDim2.fromScale(1, 1),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
		ZIndex = 1,
	}, screen)

	local horizon = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.42),
		Size = UDim2.fromScale(1.1, 0.002),
		BackgroundColor3 = CYAN,
		BackgroundTransparency = 0.72,
		BorderSizePixel = 0,
		ZIndex = 1,
	}, atmosphere)
	gradient(horizon, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(4, 8, 14)),
		ColorSequenceKeypoint.new(0.5, CYAN),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(4, 8, 14)),
	}), 0)

	local halo = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.34),
		Size = UDim2.fromScale(1.2, 0.68),
		BackgroundColor3 = Color3.fromRGB(23, 105, 119),
		BackgroundTransparency = 0.82,
		BorderSizePixel = 0,
		ZIndex = 1,
	}, atmosphere)
	gradient(halo, ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.fromRGB(8, 20, 28)),
		ColorSequenceKeypoint.new(0.5, Color3.fromRGB(22, 106, 116)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(8, 20, 28)),
	}), 90)

	-- A giant, low-contrast gem silhouette gives the dark field a focal shape without a
	-- texture upload. It sits behind the title and never reads as a button.
	local gemmark = make("Frame", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.33),
		Size = UDim2.fromOffset(310, 310),
		Rotation = 45,
		BackgroundColor3 = GOLD,
		BackgroundTransparency = 0.955,
		BorderSizePixel = 0,
		ZIndex = 1,
	}, atmosphere)
	corner(gemmark, 12)
	gradient(gemmark, ColorSequence.new({
		ColorSequenceKeypoint.new(0, CYAN),
		ColorSequenceKeypoint.new(0.55, GOLD),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(255, 255, 255)),
	}), 35)

	local ambient: { Frame } = {}
	for index = 1, 7 do
		local x = 0.08 + (index * 0.137) % 0.84
		local y = 0.2 + (index * 0.113) % 0.55
		local size = 10 + (index * 7) % 16
		local colour = if index % 3 == 0 then GOLD elseif index % 2 == 0 then CYAN else WHITE
		local piece = shard(atmosphere, UDim2.fromScale(x, y), size, colour, 0.38)
		table.insert(ambient, piece)
	end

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
	local content = make("CanvasGroup", {
		Name = "HeroContent",
		Size = UDim2.fromScale(1, 1),
		BackgroundTransparency = 1,
		GroupTransparency = 1,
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
		TextSize = 12,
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
		TextSize = 16,
		TextColor3 = MUTED,
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		TextWrapped = true,
		ZIndex = 6,
	}, content)

	-- Research card ------------------------------------------------------------
	local card = make("Frame", {
		Name = "ResearchCard",
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.56),
		Size = UDim2.new(0.86, 0, 0, 150),
		BackgroundColor3 = PANEL,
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
		TextSize = 11,
		TextColor3 = GOLD,
		TextXAlignment = Enum.TextXAlignment.Left,
		ZIndex = 8,
	}, card)

	local tag = make("TextLabel", {
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -16, 0, 12),
		Size = UDim2.fromOffset(74, 16),
		BackgroundColor3 = CYAN,
		BackgroundTransparency = 0.08,
		BorderSizePixel = 0,
		Text = Data.researchTag,
		Font = Enum.Font.GothamBold,
		TextSize = 9,
		TextColor3 = INK,
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		ZIndex = 9,
	}, card)
	corner(tag, 4)

	local stats = make("TextLabel", {
		Position = UDim2.fromOffset(20, 32),
		Size = UDim2.new(1, -40, 0, 14),
		BackgroundTransparency = 1,
		Text = Data.statLine,
		Font = Enum.Font.GothamMedium,
		TextSize = 10,
		TextColor3 = WHITE,
		TextXAlignment = Enum.TextXAlignment.Left,
		TextTruncate = Enum.TextTruncate.AtEnd,
		ZIndex = 8,
	}, card)

	local noteKicker = make("TextLabel", {
		Position = UDim2.fromOffset(20, 52),
		Size = UDim2.new(1, -40, 0, 12),
		BackgroundTransparency = 1,
		Text = Data.notes[1].kicker,
		Font = Enum.Font.GothamBold,
		TextSize = 9,
		TextColor3 = CYAN,
		TextXAlignment = Enum.TextXAlignment.Left,
		ZIndex = 8,
	}, card)

	local noteText = make("TextLabel", {
		Position = UDim2.fromOffset(20, 65),
		Size = UDim2.new(1, -40, 0, 42),
		BackgroundTransparency = 1,
		Text = Data.notes[1].text,
		Font = Enum.Font.Gotham,
		TextSize = 13,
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
		TextSize = 9,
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
		BackgroundColor3 = CYAN,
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
		BackgroundColor3 = GOLD,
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

	local playIcon = make("TextLabel", {
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -22, 0.5, 0),
		Size = UDim2.fromOffset(16, 20),
		BackgroundTransparency = 1,
		Text = "▶",
		Font = Enum.Font.GothamBlack,
		TextSize = 16,
		TextColor3 = Color3.fromRGB(24, 15, 4),
		TextXAlignment = Enum.TextXAlignment.Center,
		TextYAlignment = Enum.TextYAlignment.Center,
		ZIndex = 9,
	}, button)

	local hint = make("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.86),
		Size = UDim2.new(0.84, 0, 0, 18),
		BackgroundTransparency = 1,
		Text = Data.playHint,
		Font = Enum.Font.Gotham,
		TextSize = 11,
		TextColor3 = MUTED,
		TextXAlignment = Enum.TextXAlignment.Center,
		ZIndex = 6,
	}, content)

	local footer = make("TextLabel", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.95),
		Size = UDim2.new(0.86, 0, 0, 14),
		BackgroundTransparency = 1,
		Text = "GLASSWATER ARCHIPELAGO   ·   FIELD DIVISION",
		Font = Enum.Font.GothamBold,
		TextSize = 9,
		TextColor3 = Color3.fromRGB(87, 113, 123),
		TextXAlignment = Enum.TextXAlignment.Center,
		ZIndex = 6,
	}, content)

	-- State and lifecycle ------------------------------------------------------
	local running = true
	local activated = false
	local notes = Data.notes
	local noteIndex = 1
	local allTweens: { Tween } = {}
	local connections: { RBXScriptConnection } = {}

	local function track(tween: Tween): Tween
		table.insert(allTweens, tween)
		return tween
	end

	local function connect(signal: RBXScriptSignal, callback: (...any) -> ()): ()
		table.insert(connections, signal:Connect(callback))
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
		subtitle.TextSize = plan.subtitle_text
		card.Position = UDim2.fromScale(0.5, plan.card_y / viewport.Y)
		card.Size = UDim2.fromOffset(plan.card_w, plan.card_h)
		button.Position = UDim2.fromScale(0.5, plan.button_y / viewport.Y)
		button.Size = UDim2.fromOffset(plan.button_w, plan.button_h)
		buttonGlow.Position = button.Position
		buttonGlow.Size = UDim2.fromOffset(plan.button_w + 12, plan.button_h + 12)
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

	local function apply_motion_preference(): ()
		if not GuiService.ReducedMotionEnabled then
			return
		end
		for _, tween in allTweens do
			tween:Cancel()
		end
		table.clear(allTweens)
		background.BackgroundTransparency = 0
		atmosphere.GroupTransparency = 0
		content.GroupTransparency = 0
		for _, piece in ambient do
			piece.BackgroundTransparency = 0.48
		end
		buttonGlow.BackgroundTransparency = 0.75
		buttonScale.Scale = 1
		settle_letters()
	end

	local function set_hover(hovering: boolean, pressed: boolean?): ()
		if activated then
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
		if activated or not running then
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
	end)

	pcall(function()
		connect(GuiService:GetPropertyChangedSignal("ReducedMotionEnabled"), apply_motion_preference)
	end)

	refresh_progress()
	layout()
	start_ambient()
	pulse_button()

	if GuiService.ReducedMotionEnabled then
		background.BackgroundTransparency = 0
		atmosphere.GroupTransparency = 0
		content.GroupTransparency = 0
		settle_letters()
	else
		track(TweenService:Create(background, TweenInfo.new(0.35, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			BackgroundTransparency = 0,
		}))
		track(TweenService:Create(atmosphere, TweenInfo.new(0.5, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			GroupTransparency = 0,
		}))
		track(TweenService:Create(content, TweenInfo.new(0.42, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			GroupTransparency = 0,
		}))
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

	if UserInputService.GamepadEnabled then
		task.defer(function()
			if button.Parent and not activated then
				GuiService.SelectedObject = button
			end
		end)
	end

	return screen
end

return StartScreen
