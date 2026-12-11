--!nonstrict
-- ReplicatedStorage/Shared/CardArt
-- Pass 59: every gem girl is a drawn card. Nothing here needs an image: the portrait, the crest,
-- the frame, the rank and the bond bar are built from frames and strokes.
-- The art is a shoulders-up portrait, normal clothes, no pose, nothing suggestive.

local CardArt = {}

local C = {
	ink = Color3.fromRGB(28, 24, 28),
	plate = Color3.fromRGB(34, 30, 34),
	brass = Color3.fromRGB(186, 146, 84),
	plaster = Color3.fromRGB(214, 201, 176),
	stone = Color3.fromRGB(132, 130, 124),
	timberDark = Color3.fromRGB(96, 70, 48),
	moss = Color3.fromRGB(96, 124, 78),
	shadow = Color3.fromRGB(22, 18, 22),
	white = Color3.fromRGB(246, 240, 230),
}

CardArt.GIRLS = {
	{
		id = "miner",
		name = "Mica Vale",
		family = "Verdant",
		role = "MINER",
		rank = "A",
		level = 1,
		familyColour = Color3.fromRGB(62, 96, 58),
		accent = Color3.fromRGB(150, 206, 120),
		skin = Color3.fromRGB(150, 116, 92),
		hair = Color3.fromRGB(56, 42, 34),
		cloth = Color3.fromRGB(96, 124, 78),
		crest = "leaf",
		line = "Works the seams.",
	},
	{
		id = "fighter",
		name = "Pippa Posy",
		family = "Radiant",
		role = "FIGHTER",
		rank = "A",
		level = 1,
		familyColour = Color3.fromRGB(150, 122, 66),
		accent = Color3.fromRGB(255, 236, 170),
		skin = Color3.fromRGB(204, 168, 136),
		hair = Color3.fromRGB(196, 132, 58),
		cloth = Color3.fromRGB(214, 201, 176),
		crest = "sun",
		line = "Guards the Deep Well.",
	},
	{
		id = "tavi",
		name = "Tavi Flint",
		family = "Ember",
		role = "CUTTER",
		rank = "B",
		level = 1,
		familyColour = Color3.fromRGB(112, 46, 34),
		accent = Color3.fromRGB(255, 150, 84),
		skin = Color3.fromRGB(112, 82, 64),
		hair = Color3.fromRGB(34, 28, 30),
		cloth = Color3.fromRGB(124, 84, 58),
		crest = "flame",
		line = "Cuts the good seam.",
	},
}

CardArt.byId = {}
for _, girl in ipairs(CardArt.GIRLS) do
	CardArt.byId[girl.id] = girl
end

local function frame(parent, name, pos, size, colour)
	local f = Instance.new("Frame")
	f.Name = name
	f.AnchorPoint = Vector2.new(0.5, 0.5)
	f.Position = UDim2.fromScale(pos[1], pos[2])
	f.Size = UDim2.fromScale(size[1], size[2])
	f.BackgroundColor3 = colour
	f.BorderSizePixel = 0
	f.Parent = parent
	return f
end

local function rounded(f, r)
	local u = Instance.new("UICorner")
	u.CornerRadius = UDim.new(0, r)
	u.Parent = f
	return f
end

local function circle(f)
	local u = Instance.new("UICorner")
	u.CornerRadius = UDim.new(1, 0)
	u.Parent = f
	return f
end

local function label(parent, name, text, pos, size, colour, textSize, bold, align)
	local t = Instance.new("TextLabel")
	t.Name = name
	t.BackgroundTransparency = 1
	t.AnchorPoint = Vector2.new(0.5, 0.5)
	t.Position = UDim2.fromScale(pos[1], pos[2])
	t.Size = UDim2.fromScale(size[1], size[2])
	t.Font = bold and Enum.Font.GothamBold or Enum.Font.Gotham
	t.TextSize = textSize
	t.TextColor3 = colour
	t.TextXAlignment = align or Enum.TextXAlignment.Center
	t.Text = text
	t.RichText = false
	t.Parent = parent
	return t
end

-- the family crest: a diamond on a disc, with one simple mark inside
local function crest(parent, girl, pos, size)
	local disc = circle(frame(parent, "Crest disc", pos, { size, size * 1.5 }, girl.familyColour))
	disc.BackgroundColor3 = girl.familyColour
	local ring = Instance.new("UIStroke")
	ring.Color = C.brass
	ring.Thickness = 1.4
	ring.Parent = disc

	local mark = rounded(frame(disc, "Crest mark", { 0.5, 0.5 }, { 0.46, 0.46 }, girl.accent), 2)
	mark.Rotation = 45
	if girl.crest == "sun" then
		mark.Rotation = 0
		circle(mark)
		for i = 0, 3 do
			local ray = frame(disc, "Crest ray", { 0.5, 0.5 }, { 0.06, 0.62 }, girl.accent)
			ray.Rotation = i * 45
			ray.BackgroundTransparency = 0.15
		end
	elseif girl.crest == "leaf" then
		mark.Rotation = 30
		rounded(mark, 3)
		local vein = frame(disc, "Crest vein", { 0.5, 0.5 }, { 0.05, 0.5 }, girl.familyColour)
		vein.Rotation = 30
	else
		mark.Rotation = 45
		local inner = rounded(frame(mark, "Crest inner", { 0.5, 0.55 }, { 0.5, 0.5 }, girl.familyColour), 1)
		inner.BackgroundColor3 = girl.familyColour
	end
	return disc
end

-- a shoulders-up portrait in the painter's palette: hair, head, collar, tunic, face
local function portrait(card, girl)
	local arch = rounded(frame(card, "Portrait arch", { 0.5, 0.40 }, { 0.74, 0.46 },
		Color3.new(girl.familyColour.R * 0.55 + 0.10, girl.familyColour.G * 0.55 + 0.10, girl.familyColour.B * 0.55 + 0.10)), 6)
	arch.BackgroundTransparency = 0.05

	-- shoulders and tunic, high collar, nothing lower
	local tunic = rounded(frame(card, "Tunic", { 0.5, 0.635 }, { 0.66, 0.20 }, girl.cloth), 8)
	local collar = rounded(frame(card, "Collar", { 0.5, 0.558 }, { 0.30, 0.055 }, girl.accent), 3)
	collar.BackgroundTransparency = 0.05
	local seam = frame(card, "Tunic seam", { 0.5, 0.66 }, { 0.02, 0.14 }, C.timberDark)
	seam.BackgroundTransparency = 0.35

	-- hair behind the head, then the head, then the fringe
	circle(frame(card, "Hair back", { 0.5, 0.435 }, { 0.40, 0.40 }, girl.hair))
	frame(card, "Side lock", { 0.325, 0.455 }, { 0.065, 0.20 }, girl.hair)
	frame(card, "Side lock", { 0.675, 0.455 }, { 0.065, 0.20 }, girl.hair)
	local neck = frame(card, "Neck", { 0.5, 0.520 }, { 0.11, 0.075 }, girl.skin)
	circle(frame(card, "Head", { 0.5, 0.430 }, { 0.325, 0.325 }, girl.skin))
	-- rounded fringe, a simple cut, no spikes
	local fringe = frame(card, "Fringe", { 0.5, 0.315 }, { 0.335, 0.115 }, girl.hair)
	rounded(fringe, 8)
	frame(card, "Fringe side", { 0.355, 0.365 }, { 0.075, 0.10 }, girl.hair)
	frame(card, "Fringe side", { 0.645, 0.365 }, { 0.075, 0.10 }, girl.hair)

	-- eyes, brows, mouth: calm and level
	local eyeL = rounded(frame(card, "Eye", { 0.437, 0.432 }, { 0.045, 0.058 }, C.shadow), 3)
	rounded(frame(card, "Eye", { 0.563, 0.432 }, { 0.045, 0.058 }, C.shadow), 3)
	frame(card, "Brow", { 0.437, 0.395 }, { 0.070, 0.012 }, girl.hair)
	frame(card, "Brow", { 0.563, 0.395 }, { 0.070, 0.012 }, girl.hair)
	local mouth = rounded(frame(card, "Mouth", { 0.5, 0.487 }, { 0.062, 0.012 }, Color3.fromRGB(120, 74, 70)), 2)
	mouth.BackgroundTransparency = 0.05
	_ = eyeL
	_ = neck
end

-- draw one card. opts: met (bool), bond (0..1), compact (bool)
function CardArt.draw(parent, girl, opts)
	opts = opts or {}
	local met = opts.met ~= false
	local bond = math.clamp(opts.bond or 0, 0, 1)

	local card = Instance.new("Frame")
	card.Name = "Card_" .. girl.id
	card.Size = UDim2.fromScale(1, 1)
	card.BackgroundColor3 = C.shadow
	card.BorderSizePixel = 0
	card.ClipsDescendants = true
	card.Parent = parent

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 8)
	corner.Parent = card

	local wash = Instance.new("UIGradient")
	wash.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, Color3.new(girl.familyColour.R + 0.06, girl.familyColour.G + 0.06, girl.familyColour.B + 0.06)),
		ColorSequenceKeypoint.new(0.55, girl.familyColour),
		ColorSequenceKeypoint.new(1, C.shadow),
	})
	wash.Rotation = 90
	wash.Parent = card

	local stroke = Instance.new("UIStroke")
	stroke.Color = C.brass
	stroke.Thickness = math.max(1.4, card.AbsoluteSize.X * 0.008)
	stroke.Transparency = met and 0.1 or 0.55
	stroke.Parent = card

	portrait(card, girl)

	-- crest above the portrait
	crest(card, girl, { 0.5, 0.115 }, 0.13)

	-- rank badge, top right; level, top left
	local badge = rounded(frame(card, "Rank", { 0.845, 0.095 }, { 0.17, 0.085 }, C.plate), 4)
	local badgeStroke = Instance.new("UIStroke")
	badgeStroke.Color = girl.accent
	badgeStroke.Thickness = 1.2
	badgeStroke.Parent = badge
	label(badge, "Rank letter", girl.rank, { 0.5, 0.5 }, { 1, 1 }, girl.accent, 14, true)

	label(card, "Level", "LV " .. tostring(girl.level), { 0.155, 0.095 }, { 0.26, 0.07 }, C.plaster, 11, true)

	-- bond bar over the name plate
	local track = rounded(frame(card, "Bond track", { 0.5, 0.792 }, { 0.74, 0.022 }, C.plate), 2)
	track.BackgroundTransparency = 0.15
	local fill = rounded(frame(track, "Bond fill", { math.max(0.02, bond) / 2, 0.5 }, { math.max(0.02, bond), 1 }, girl.accent), 2)
	fill.AnchorPoint = Vector2.new(0, 0.5)
	fill.Position = UDim2.fromScale(0, 0.5)

	-- name plate
	local plate = frame(card, "Name plate", { 0.5, 0.885 }, { 1, 0.145 }, C.plate)
	plate.BackgroundTransparency = 0.12
	label(plate, "Name", girl.name, { 0.5, 0.32 }, { 0.94, 0.52 }, C.white, 15, true)
	label(plate, "Role", girl.family .. " " .. girl.role, { 0.5, 0.74 }, { 0.94, 0.4 }, girl.accent, 10, false)

	if not met then
		local veil = frame(card, "Not met veil", { 0.5, 0.5 }, { 1, 1 }, C.ink)
		veil.BackgroundTransparency = 0.42
		veil.ZIndex = 20
		label(veil, "Not met", "NOT MET", { 0.5, 0.5 }, { 0.9, 0.16 }, C.plaster, 13, true).ZIndex = 21
		label(veil, "Not met hint", "meet her out in the world", { 0.5, 0.60 }, { 0.9, 0.10 }, C.stone, 9, false).ZIndex = 21
	end

	return card
end

return CardArt
