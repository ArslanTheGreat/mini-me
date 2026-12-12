--!nonstrict
-- ReplicatedStorage/Shared/CardArt
-- Pass 61: the card is drawn from her roster row alone. Family wash, crest, portrait, name, role,
-- rarity gem, level and bond bar. Rarity reads at a glance from the frame weight and its ornament,
-- never from a new currency. One function draws all forty three, at any size.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))

local CardArt = {}

CardArt.byId = Roster.byId
CardArt.all = Roster.all

-- ---------------------------------------------------------------- the uploaded art, one id per girl
-- Every id is 0 today. 0 means "draw the fallback card" from her roster row, which is what CardArt.draw does.
-- The real uploaded image ids are filled in at the end of the build, and nothing else about this table changes.
CardArt.ART = {
	-- Prism
	sable = 0, orla = 0,
	-- Radiant
	ines = 0, brannoc = 0, ysolde = 0, corin = 0,
	-- Lustrous
	wrenna = 0, cass = 0, nell = 0, ode = 0, tamsin = 0, rook = 0, mira = 0,
	-- Polished
	pippa = 0, bess = 0, ivo = 0, lune = 0, sera = 0, odile = 0, fen = 0, greta = 0,
	pip = 0, anwe = 0, dora = 0, tove = 0,
	-- Rough
	mica = 0, tavi = 0, hild = 0, mara = 0, nan = 0, tobit = 0, elska = 0, wren = 0,
	kit = 0, sook = 0, bree = 0, coby = 0, lyn = 0, peg = 0, letty = 0, ria = 0,
	june = 0, ede = 0,
}

-- Pass 115: the 22 uploaded pictures arrive as their own table, so the art switch below stays one line. Each id is
-- used as "rbxassetid://" .. id. A girl with no id keeps the drawn plate.
local ok, IDS = pcall(function()
	return require(script.Parent:WaitForChild("CardArtIds"))
end)
if ok and type(IDS) == "table" then
	local filled = 0
	for id, asset in pairs(IDS) do
		if CardArt.ART[id] ~= nil then
			CardArt.ART[id] = tonumber(asset) or 0
			if CardArt.ART[id] ~= 0 then
				filled += 1
			end
		end
	end
	print(string.format("[CardArt] %d of 43 cards have a painted picture", filled))
else
	print("[CardArt] no CardArtIds table, every card is drawn from her roster row")
end

-- 0 for every girl means every card is drawn, not photographed. This is the one switch the art changes.
function CardArt.artId(g)
	return (g and CardArt.ART[g.id]) or 0
end

function CardArt.usesArt(g)
	return CardArt.artId(g) ~= 0
end

-- Pass 114: the 22 girls whose painted card is finished. `tools/card_upload.py` fills CardArt.ART for these ids
-- when the pictures are uploaded. A girl outside this list keeps the drawn plate with no picture, so no card is
-- ever empty or broken. The other 21 stay on the old art and are not touched in this pass.
CardArt.PENDING = {
	"mica", "corin", "rook", "tove", "ines", "ivo", "ysolde", "nell", "ode", "tamsin", "sera",
	"odile", "pip", "anwe", "cass", "mira", "dora", "nan", "tobit", "elska", "kit", "bree",
}

-- true when this girl has a picture to show
function CardArt.hasPicture(g)
	return g ~= nil and CardArt.artId(g) ~= 0
end

-- true when her painted card is finished but the image is not uploaded yet: the plate draws alone, never empty
function CardArt.awaitsPicture(g)
	if g == nil or CardArt.artId(g) ~= 0 then
		return false
	end
	-- a straight walk of 22 ids: it keeps the top of this file to the same number of locals it had, because one
	-- more local there pushed the main chunk over Luau's limit and turned `frame` into a global read.
	for _, id in ipairs(CardArt.PENDING) do
		if id == g.id then
			return true
		end
	end
	return false
end

-- the picture band: the whole card above the plate, inside the same frame, so the plate still sits on top of it
CardArt.PICTURE = { x = 0, y = 0, w = 1, h = 0.60 }

local INK = Color3.fromRGB(22, 18, 20)
local BRASS = Color3.fromRGB(186, 146, 84)
local PAPER = Color3.fromRGB(246, 240, 230)

local RARITY = {
	Rough = { stroke = 1.0, ink = Color3.fromRGB(92, 84, 72), word = "ROUGH", ornament = 0 },
	Polished = { stroke = 1.6, ink = Color3.fromRGB(150, 130, 96), word = "POLISHED", ornament = 1 },
	Lustrous = { stroke = 2.4, ink = Color3.fromRGB(196, 176, 120), word = "LUSTROUS", ornament = 2 },
	Radiant = { stroke = 3.2, ink = Color3.fromRGB(226, 196, 122), word = "RADIANT", ornament = 3 },
	Prism = { stroke = 4.2, ink = Color3.fromRGB(232, 226, 214), word = "PRISM", ornament = 4 },
}

CardArt.rarityInk = {}
for k, v in pairs(RARITY) do
	CardArt.rarityInk[k] = v.ink
end

local function frame(parent, name, pos, size, colour)
	local f = Instance.new("Frame")
	f.Name = name
	f.BackgroundColor3 = colour or INK
	f.BorderSizePixel = 0
	f.Position = pos
	f.Size = size
	f.Parent = parent
	return f
end

local PAPER_RULE = Color3.fromRGB(246, 240, 230)

-- Pass 107: the plate and the page wear her own colours. The trim stays her family colour; the rule and the
-- pill are tinted from her cloth, so two girls of one family never look the same.
local function tint(base, other, t)
	return Color3.new(
		base.R + (other.R - base.R) * t,
		base.G + (other.G - base.G) * t,
		base.B + (other.B - base.B) * t
	)
end

local function clothOf(g)
	return g.clothColour or g.cloth or g.familyColour
end

local function trimOf(g)
	return g.trimColour or g.familyColour
end

-- ---------------------------------------------------------------- crest
local function crest(parent, kind, colour, y)
	local box = frame(parent, "Crest", UDim2.fromScale(0.5, 0), UDim2.fromScale(0.17, 0.09), colour)
	box.AnchorPoint = Vector2.new(0.5, 0.5)
	box.Position = UDim2.new(0.5, 0, y or 0.12, 0)
	box.BackgroundTransparency = 0
	box.ZIndex = 4
	local parts = {}
	if kind == "flame" then
		parts = { { 0.5, 0.62, 0.3, 0.36 }, { 0.5, 0.38, 0.18, 0.22 } }
	elseif kind == "wave" then
		parts = { { 0.32, 0.5, 0.34, 0.14 }, { 0.64, 0.5, 0.34, 0.14 } }
	elseif kind == "leaf" then
		parts = { { 0.5, 0.5, 0.46, 0.26 } }
	elseif kind == "feather" then
		parts = { { 0.5, 0.5, 0.12, 0.52 }, { 0.36, 0.5, 0.3, 0.1 } }
	elseif kind == "moon" then
		parts = { { 0.5, 0.5, 0.42, 0.42 } }
	else
		parts = { { 0.5, 0.5, 0.34, 0.34 } }
	end
	for _, p in ipairs(parts) do
		local q = frame(box, "Crest part", UDim2.fromScale(p[1], p[2]), UDim2.fromScale(p[3], p[4]), INK)
		q.AnchorPoint = Vector2.new(0.5, 0.5)
		q.BackgroundTransparency = 0.85
		q.ZIndex = 5
	end
	if kind == "moon" then
		box.BackgroundTransparency = 0
		local cutout = frame(box, "Crest part", UDim2.fromScale(0.66, 0.42), UDim2.fromScale(0.34, 0.34), INK)
		cutout.AnchorPoint = Vector2.new(0.5, 0.5)
		cutout.ZIndex = 5
	end
	return box
end

-- ---------------------------------------------------------------- portrait
local function portrait(parent, g)
	local head = frame(parent, "Portrait", UDim2.fromScale(0.09, 0.26), UDim2.fromScale(0.82, 0.42), clothOf(g))
	head.BackgroundTransparency = 0
	head.ClipsDescendants = true
	local shade = Instance.new("UIGradient")
	shade.Color = ColorSequence.new(Color3.fromRGB(24, 20, 26), clothOf(g))
	shade.Rotation = 90
	shade.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(1, 0.02) })
	shade.Parent = head

	-- shoulders and neck
	frame(head, "Shoulders", UDim2.fromScale(0.14, 0.76), UDim2.fromScale(0.72, 0.3), clothOf(g))
	frame(head, "Collar", UDim2.fromScale(0.26, 0.71), UDim2.fromScale(0.48, 0.08), trimOf(g))

	-- hair behind
	local style = g.style or "bob"
	local back = frame(head, "Hair back", UDim2.fromScale(0.18, 0.1), UDim2.fromScale(0.64, 0.64), g.hairColour or g.hair)
	back.BackgroundTransparency = 0
	if style == "long" or style == "braid" then
		back.Size = UDim2.fromScale(0.56, 0.74)
		back.Position = UDim2.fromScale(0.22, 0.12)
		if style == "braid" then
			frame(head, "Braid", UDim2.fromScale(0.72, 0.5), UDim2.fromScale(0.1, 0.42), g.hairColour or g.hair)
		end
	end
	-- face
	local face = frame(head, "Face", UDim2.fromScale(0.26, 0.24), UDim2.fromScale(0.48, 0.48), g.skinColour or g.skin)
	local faceCorner = Instance.new("UICorner")
	faceCorner.CornerRadius = UDim.new(0.5, 0)
	faceCorner.Parent = face
	-- fringe
	local fringe = frame(head, "Hair fringe", UDim2.fromScale(0.2, 0.16), UDim2.fromScale(0.6, 0.16), g.hairColour or g.hair)
	fringe.Rotation = -3
	if style == "short" then
		fringe.Size = UDim2.fromScale(0.46, 0.12)
	elseif style == "tied" then
		frame(head, "Hair tie", UDim2.fromScale(0.74, 0.26), UDim2.fromScale(0.1, 0.1), trimOf(g))
	elseif style == "braid" then
		-- braid already drawn behind
	elseif style == "bob" then
		frame(head, "Hair side", UDim2.fromScale(0.2, 0.28), UDim2.fromScale(0.1, 0.34), g.hairColour or g.hair)
		frame(head, "Hair side", UDim2.fromScale(0.7, 0.28), UDim2.fromScale(0.1, 0.34), g.hairColour or g.hair)
	end
	-- eyes and brows
	local eyeY = 0.47
	for _, x in ipairs({ 0.38, 0.62 }) do
		local eye = frame(head, "Eye", UDim2.fromScale(x, eyeY), UDim2.fromScale(0.045, 0.055), g.eyeColour or Color3.fromRGB(34, 28, 30))
		eye.AnchorPoint = Vector2.new(0.5, 0.5)
		local brow = frame(head, "Brow", UDim2.fromScale(x, eyeY - 0.06), UDim2.fromScale(0.055, 0.014), g.hairColour or g.hair)
		brow.AnchorPoint = Vector2.new(0.5, 0.5)
	end
	local mouth = frame(head, "Mouth", UDim2.fromScale(0.5, 0.58), UDim2.fromScale(0.09, 0.02), Color3.fromRGB(120, 74, 70))
	mouth.AnchorPoint = Vector2.new(0.5, 0.5)
	return head
end

-- ---------------------------------------------------------------- the plate
-- Five things, in this order: her name big in a serif on one line, family and trade small under it, a thin rule,
-- a dark pill holding the ability name, one plain line of what it does. Her card number sits in a cream oval at
-- the top right, inside the frame. Every number below is a fraction of the card, so one plate reads at any size.
local PLATE = {
	top = 0.60,
	name = { x = 0.06, y = 0.04, w = 0.70, h = 0.26 },
	role = { x = 0.06, y = 0.31, w = 0.70, h = 0.12 },
	rule = { x = 0.06, y = 0.455, w = 0.88 },
	pill = { x = 0.06, y = 0.50, w = 0.58, h = 0.17 },
	line = { x = 0.06, y = 0.70, w = 0.88, h = 0.14 },
	bond = { x = 0.06, y = 0.87, w = 0.88 },
	number = { x = 0.855, y = 0.205, w = 0.115, h = 0.058 },
}

-- "Steady Hand: the first cut of the day is clean." splits into the name and the plain line.
local function abilityParts(g)
	local full = tostring(g.ability or "")
	local head, rest = string.match(full, "^([^:]+):%s*(.+)$")
	if head and rest then
		return head, rest
	end
	return full, ""
end
CardArt.abilityParts = abilityParts

local function text(parent, name, box, font, colour, value)
	local t = Instance.new("TextLabel")
	t.Name = name
	t.BackgroundTransparency = 1
	t.Position = UDim2.new(box.x, 0, box.y, 0)
	t.Size = UDim2.new(box.w, 0, box.h, 0)
	t.Font = font
	t.TextScaled = true
	t.TextWrapped = false
	t.TextColor3 = colour
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextYAlignment = Enum.TextYAlignment.Center
	t.Text = value
	t.ZIndex = 5
	t.Parent = parent
	return t
end

local SERIF = Enum.Font.Merriweather

local function plate(root, g, bond)
	local p = frame(root, "Plate", UDim2.fromScale(0, PLATE.top), UDim2.fromScale(1, 1 - PLATE.top), INK)
	p.BackgroundTransparency = 0.05
	p.ZIndex = 3

	-- her name, big, serif, one line
	local nameLabel = text(p, "Name", PLATE.name, SERIF, PAPER, g.name)
	nameLabel.TextXAlignment = Enum.TextXAlignment.Left

	-- family and trade, small, quiet: "Verdant · Cutter"
	local trade = tostring(g.role or "")
	trade = trade:sub(1, 1):upper() .. trade:sub(2)
	text(p, "Role", PLATE.role, SERIF, trimOf(g), string.format("%s · %s", g.family or "", trade))

	-- a thin rule
	local rule = frame(p, "Rule", UDim2.new(PLATE.rule.x, 0, PLATE.rule.y, 0), UDim2.new(PLATE.rule.w, 0, 0, 1), tint(PAPER_RULE, clothOf(g), 0.35))
	rule.BackgroundTransparency = 0.62
	rule.ZIndex = 4

	-- the ability, in a dark pill
	local abilityName, abilityText = abilityParts(g)
	local pill = frame(p, "Ability pill", UDim2.new(PLATE.pill.x, 0, PLATE.pill.y, 0),
		UDim2.new(PLATE.pill.w, 0, PLATE.pill.h, 0), tint(Color3.fromRGB(40, 34, 36), clothOf(g), 0.30))
	pill.ZIndex = 4
	local pillCorner = Instance.new("UICorner")
	pillCorner.CornerRadius = UDim.new(0.5, 0)
	pillCorner.Parent = pill
	local pillText = text(pill, "Ability name", { x = 0.07, y = 0.06, w = 0.86, h = 0.88 }, Enum.Font.GothamBold, PAPER, abilityName)
	pillText.ZIndex = 5

	-- one plain line of what it does
	local abilityLine = text(p, "Ability line", PLATE.line, Enum.Font.Gotham, Color3.fromRGB(206, 198, 186), abilityText)
	abilityLine.TextXAlignment = Enum.TextXAlignment.Left

	-- the bond she has earned, kept from the older plate, quiet at the bottom
	local barBack = frame(p, "Bond", UDim2.new(PLATE.bond.x, 0, PLATE.bond.y, 0), UDim2.new(PLATE.bond.w, 0, 0, 2),
		Color3.fromRGB(62, 54, 52))
	barBack.ZIndex = 4
	local fill = frame(barBack, "Fill", UDim2.fromScale(0, 0), UDim2.fromScale(bond, 1), trimOf(g))
	fill.ZIndex = 5
	local heart = text(p, "Heart", { x = 0.06, y = 0.92, w = 0.5, h = 0.07 }, Enum.Font.Gotham,
		Color3.fromRGB(150, 138, 126), string.format("bond %d", math.floor(bond * 100)))
	heart.ZIndex = 5

	-- her card number, in a small cream oval at the top right, inside the frame
	local oval = frame(root, "Card number", UDim2.fromScale(PLATE.number.x - PLATE.number.w / 2, PLATE.number.y - PLATE.number.h / 2),
		UDim2.fromScale(PLATE.number.w, PLATE.number.h), PAPER)
	oval.ZIndex = 6
	local ovalCorner = Instance.new("UICorner")
	ovalCorner.CornerRadius = UDim.new(0.5, 0)
	ovalCorner.Parent = oval
	local num = text(oval, "Number", { x = 0, y = 0, w = 1, h = 1 }, Enum.Font.GothamBold, INK,
		string.format("%02d", g.order or 0))
	num.TextXAlignment = Enum.TextXAlignment.Center
	num.ZIndex = 6
	return p
end

-- ---------------------------------------------------------------- the card
function CardArt.draw(parent, g, opts)
	opts = opts or {}
	if not g then
		return nil
	end
	for _, c in ipairs(parent:GetChildren()) do
		if c:IsA("Frame") or c:IsA("TextLabel") then
			c:Destroy()
		end
	end
	local tier = RARITY[g.rarity] or RARITY.Rough
	local met = opts.met ~= false
	local bond = math.clamp(tonumber(opts.bond) or 0, 0, 1)

	local root = frame(parent, "Card", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), INK)
	root.BackgroundTransparency = 0.02
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.045, 0)
	corner.Parent = root
	local stroke = Instance.new("UIStroke")
	stroke.Color = tier.ink
	stroke.Thickness = tier.stroke
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	stroke.Parent = root

	-- white inner hairline for the top tiers, so the frame has weight
	if tier.ornament >= 3 then
		local inner = Instance.new("UIStroke")
		inner.Color = Color3.fromRGB(246, 240, 230)
		inner.Thickness = 1
		inner.Transparency = 0.45
		inner.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		inner.Parent = root
		frame(parent, "Inset", UDim2.fromScale(0.035, 0.03), UDim2.fromScale(0.93, 0.94), tier.ink).BackgroundTransparency = 1
	end

	-- corner ornament for the top two tiers
	if tier.ornament >= 3 then
		for _, pos in ipairs({ { 0.06, 0.045 }, { 0.94, 0.045 }, { 0.06, 0.955 }, { 0.94, 0.955 } }) do
			local d = frame(root, "Ornament", UDim2.fromScale(pos[1], pos[2]), UDim2.fromScale(0.055, 0.032), tier.ink)
			d.AnchorPoint = Vector2.new(0.5, 0.5)
			d.Rotation = 45
			d.ZIndex = 6
		end
	end
	if tier.ornament == 4 then
		-- a second band, so a Prism card is a different object from a Radiant one
		local band = frame(root, "Prism band", UDim2.fromScale(0.5, 0.028), UDim2.fromScale(0.5, 0.006), Color3.fromRGB(232, 226, 214))
		band.AnchorPoint = Vector2.new(0.5, 0.5)
		band.ZIndex = 6
	end

	-- top strip: crest, rarity gem, level
	local strip = frame(root, "Top", UDim2.fromScale(0, 0), UDim2.fromScale(1, 0.2), INK)
	strip.BackgroundTransparency = 1
	strip.ZIndex = 3
	crest(strip, g.crest, g.familyColour, 0.5)

	local gem = frame(strip, "Rarity gem", UDim2.fromScale(0.845, 0.42), UDim2.fromScale(0.13, 0.2), tier.ink)
	gem.AnchorPoint = Vector2.new(0.5, 0.5)
	gem.Rotation = 45
	gem.ZIndex = 4
	local gemCore = frame(strip, "Rarity core", UDim2.fromScale(0.845, 0.42), UDim2.fromScale(0.05, 0.08), g.familyColour)
	gemCore.AnchorPoint = Vector2.new(0.5, 0.5)
	gemCore.Rotation = 45
	gemCore.ZIndex = 5

	local rarityWord = Instance.new("TextLabel")
	rarityWord.Name = "Rarity"
	rarityWord.BackgroundTransparency = 1
	rarityWord.Position = UDim2.fromScale(0.12, 0.22)
	rarityWord.Size = UDim2.fromScale(0.5, 0.38)
	rarityWord.Font = Enum.Font.GothamBold
	rarityWord.TextSize = 9
	rarityWord.TextScaled = true
	rarityWord.TextXAlignment = Enum.TextXAlignment.Left
	rarityWord.TextColor3 = tier.ink
	rarityWord.Text = tier.word
	rarityWord.ZIndex = 4
	rarityWord.Parent = strip

	local level = Instance.new("TextLabel")
	level.Name = "Level"
	level.BackgroundTransparency = 1
	level.AnchorPoint = Vector2.new(1, 0.5)
	level.Position = UDim2.fromScale(0.72, 0.42)
	level.Size = UDim2.fromScale(0.16, 0.34)
	level.Font = Enum.Font.GothamBold
	level.TextScaled = true
	level.TextXAlignment = Enum.TextXAlignment.Right
	level.TextColor3 = PAPER
	level.Text = "LV " .. tostring(g.level or 1)
	level.ZIndex = 4
	level.Parent = strip

	if g.rarity == "Prism" then
		strip.BackgroundTransparency = 0
		strip.BackgroundColor3 = Color3.fromRGB(236, 230, 218)
		rarityWord.TextColor3 = INK
		level.TextColor3 = INK
	end

	-- Pass 118: the drawn head is ALWAYS built and the picture is laid over it, so an image that fails to load
	-- leaves her drawn face instead of an empty band. The picture sits at ZIndex 2: over the drawn head (1) and
	-- under everything the frame draws on top of that band (the rarity strip and crest at 3 to 5, the number at 6).
	portrait(root, g)
	if CardArt.hasPicture(g) then
		local picture = Instance.new("ImageLabel")
		picture.Name = "Picture"
		picture.BackgroundColor3 = INK
		picture.BackgroundTransparency = 1
		picture.Position = UDim2.fromScale(CardArt.PICTURE.x, CardArt.PICTURE.y)
		picture.Size = UDim2.fromScale(CardArt.PICTURE.w, CardArt.PICTURE.h)
		picture.Image = "rbxassetid://" .. tostring(CardArt.artId(g))
		picture.ScaleType = Enum.ScaleType.Crop
		picture.ZIndex = 2
		-- the card's own corner, so the picture does not square off the frame's rounded top
		local pictureCorner = Instance.new("UICorner")
		pictureCorner.CornerRadius = UDim.new(0.04, 0)
		pictureCorner.Parent = picture
		picture.Parent = root
	end

	-- name plate: the five things above, drawn for every girl by one function
	plate(root, g, bond)

	-- un met: dark, quiet, and still a card
	if not met then
		local veil = frame(root, "Not met", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), Color3.fromRGB(12, 10, 14))
		veil.BackgroundTransparency = 0.45
		veil.ZIndex = 7
		local tag = Instance.new("TextLabel")
		tag.Name = "Tag"
		tag.BackgroundTransparency = 1
		tag.AnchorPoint = Vector2.new(0.5, 0.5)
		tag.Position = UDim2.fromScale(0.5, 0.52)
		tag.Size = UDim2.fromScale(0.8, 0.14)
		tag.Font = Enum.Font.GothamBold
		tag.TextScaled = true
		tag.TextColor3 = Color3.fromRGB(196, 186, 172)
		tag.Text = "NOT MET"
		tag.ZIndex = 8
		tag.Parent = veil
		local where = Instance.new("TextLabel")
		where.Name = "Where"
		where.BackgroundTransparency = 1
		where.AnchorPoint = Vector2.new(0.5, 0.5)
		where.Position = UDim2.fromScale(0.5, 0.62)
		where.Size = UDim2.fromScale(0.82, 0.1)
		where.Font = Enum.Font.Gotham
		where.TextScaled = true
		where.TextColor3 = Color3.fromRGB(140, 130, 120)
		where.Text = g.zoneName or ""
		where.ZIndex = 8
		where.Parent = veil
	end

	return root
end

-- ---------------------------------------------------------------- the tap page
-- What sits under the card when she is tapped: her name, the ability name, the whole sentence, and then gem,
-- trade and rarity in one quiet line. Same numbers as the plate, so the two always agree.
function CardArt.page(parent, g, opts)
	opts = opts or {}
	if not g then
		return nil
	end
	for _, c in ipairs(parent:GetChildren()) do
		if c:IsA("Frame") or c:IsA("TextLabel") then
			c:Destroy()
		end
	end
	local page = frame(parent, "Page", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), INK)
	page.BackgroundTransparency = 0.04
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.04, 0)
	corner.Parent = page

	local heading = text(page, "Name", { x = 0.07, y = 0.05, w = 0.86, h = 0.16 }, SERIF, PAPER, g.name)
	heading.TextXAlignment = Enum.TextXAlignment.Left

	local abilityName = abilityParts(g)
	local pill = frame(page, "Ability pill", UDim2.fromScale(0.07, 0.24), UDim2.fromScale(0.56, 0.10),
		tint(Color3.fromRGB(40, 34, 36), clothOf(g), 0.30))
	pill.ZIndex = 4
	local pillCorner = Instance.new("UICorner")
	pillCorner.CornerRadius = UDim.new(0.5, 0)
	pillCorner.Parent = pill
	local pillText = text(pill, "Ability name", { x = 0.06, y = 0.06, w = 0.88, h = 0.88 }, Enum.Font.GothamBold, PAPER, abilityName)
	pillText.ZIndex = 5

	local sentence = text(page, "Ability sentence", { x = 0.07, y = 0.37, w = 0.86, h = 0.36 }, Enum.Font.Gotham,
		Color3.fromRGB(228, 222, 212), g.ability)
	sentence.TextWrapped = true
	sentence.TextYAlignment = Enum.TextYAlignment.Top

	local facts = text(page, "Facts", { x = 0.07, y = 0.78, w = 0.86, h = 0.09 }, Enum.Font.Gotham, trimOf(g),
		string.format("%s gem   ·   %s trade   ·   %s", g.family or "", g.role or "", g.rarity or ""))
	facts.TextXAlignment = Enum.TextXAlignment.Left
	-- Pass 108: heritage is a plain label on the tap page only. It never shows on the card face.
	if g.heritage and g.heritage ~= "" then
		local heritageLine = text(page, "Heritage", { x = 0.07, y = 0.87, w = 0.86, h = 0.07 }, Enum.Font.Gotham,
			trimOf(g), g.heritage)
		heritageLine.TextXAlignment = Enum.TextXAlignment.Left
		heritageLine.TextTransparency = 0.25
	end
	return page
end

return CardArt
