--!nonstrict
-- ReplicatedStorage/Shared/CardArt
-- Pass 142: the card is built to docs/CARD-UI-SPEC.md. One design, drawn at 72 x 130 px and scaled up to
-- the slot it is given: a 60 x 56 art window at 6, 6 - the top two thirds - and a footer of three rows under
-- it: her name at 16 px BuilderSansBold, the rarity word at 12 px BuilderSans, the level at 12 px. A 3 px
-- rank edge band runs down the left and a 10 x 10 shape token sits in the corner of the art. Rarity is a
-- band, a shape and a word at once, and never gold: gold belongs to the doors, rims and the town, not to a
-- card.
--
-- Pass 230: card look redesign, after docs/CARD-LOOK-RESEARCH.md. One rounded frame shape for every girl
-- (frame plate, 2 px rim line, 1 px inner hairline), then the real card anatomy top to bottom: art window,
-- name bar, rarity strip, stat strip, and the expanded description page under the card. No gold, no purple,
-- no effect ring or foil, and the art window, her portrait and the fallback face are unchanged.
--
-- Pass 150: the card never draws smaller than this design. A slot under 72 x 114 keeps scale 1, and the
-- panel gives that width two columns instead of smaller cards (HudLayout.cardColumns).
--
-- No label on a card is TextScaled and no label carries a UITextSizeConstraint, so the player's own Text
-- Size setting reaches every word.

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

-- ---------------------------------------------------------------- the numbers, from the spec
-- Every number below is a row in docs/CARD-UI-SPEC.md at 320 px wide. The card is drawn at this size and a
-- UIScale fills whatever slot it is given, so the grid, the party edge and the reveal share one design.
CardArt.W = 72
CardArt.H = 130
CardArt.PAD = 6
CardArt.RADIUS = 8
CardArt.NAME_SIZE = 16
CardArt.NAME_MIN = 13
-- pass 151: her name is never cut. The row holds two lines, and the name takes 16 px, then 14, then 13,
-- whichever size fits all of it inside the row.
CardArt.NAME_SIZES = { 16, 14, 13 }
CardArt.LINE_SIZE = 12
-- pass 230: the frame rim line is 2 px, drawn with UIStroke in Border mode around the same 8 px corner
CardArt.FRAME_W = 2
-- the art window: 60 x 56 at 6, 6 inside the card, the full width and the top two thirds
CardArt.PICTURE = { x = 6, y = 6, w = 60, h = 56 }
-- the footer under the art: a quiet plate, then three rows - the name bar (two lines), the rarity strip,
-- the stat strip. Each row has its own solid bar so the card reads frame, art, name, rarity, stat.
CardArt.FOOTER = { x = 6, y = 62, w = 60, h = 62 }
CardArt.NAME_BAR = { x = 6, y = 62, w = 60, h = 34 }
CardArt.NAME = { x = 10, y = 62, w = 56, h = 34 }
CardArt.RARITY_BAR = { x = 6, y = 96, w = 60, h = 14 }
CardArt.RARITY = { x = 10, y = 96, w = 56, h = 14 }
CardArt.STAT_BAR = { x = 6, y = 110, w = 60, h = 14 }
CardArt.LEVEL = { x = 10, y = 110, w = 56, h = 14 }

local INK = Color3.fromRGB(18, 16, 14) -- #12100E, the card background
local FRAME = Color3.fromRGB(54, 47, 40) -- #362F28, the frame plate around the art and the bars
local FRAME_RIM = Color3.fromRGB(110, 103, 92) -- #6E675C, the 2 px rim line: stone, never gold
local FRAME_INK = Color3.fromRGB(23, 19, 16) -- #171310, the inner hairline and the art edge
local FOOTER_INK = Color3.fromRGB(28, 25, 22) -- #1C1916, the footer plate: one step up from the card
local NAME_BAR_INK = Color3.fromRGB(42, 36, 32) -- #2A2420, the name bar
local RARITY_BAR_INK = Color3.fromRGB(25, 22, 20) -- #191614, the rarity strip
local STAT_BAR_INK = Color3.fromRGB(19, 17, 16) -- #131110, the stat strip
local PAGE_BAR = Color3.fromRGB(36, 31, 27) -- #241F1B, the page header and stat strip
local PAGE_BOX = Color3.fromRGB(22, 19, 17) -- #161311, the framed description box
local PAPER = Color3.fromRGB(245, 241, 230) -- #F5F1E6, the name
local LINE_INK = Color3.fromRGB(206, 198, 186) -- #CEC6BA
local PAGE_INK = Color3.fromRGB(246, 240, 230)

-- Rank per rarity: the band colour and the shape token that carries the rank when colour cannot.
local RANK = {
	Rough = { rank = "C", colour = Color3.fromRGB(206, 212, 214), token = "square" },
	Polished = { rank = "B", colour = Color3.fromRGB(138, 206, 120), token = "circle" },
	Lustrous = { rank = "A", colour = Color3.fromRGB(78, 224, 230), token = "triangle" },
	Radiant = { rank = "S", colour = Color3.fromRGB(176, 132, 242), token = "diamond" },
	Prism = { rank = "SS", colour = Color3.fromRGB(255, 255, 255), token = "ring" },
}

CardArt.RANK = RANK
CardArt.rarityInk = {}
for key, row in pairs(RANK) do
	CardArt.rarityInk[key] = row.colour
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

-- Pass 107: the art and the page wear her own colours. The trim stays her family colour; the rule and the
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
	box.ZIndex = 3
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
		q.ZIndex = 4
	end
	if kind == "moon" then
		box.BackgroundTransparency = 0
		local cutout = frame(box, "Crest part", UDim2.fromScale(0.66, 0.42), UDim2.fromScale(0.34, 0.34), INK)
		cutout.AnchorPoint = Vector2.new(0.5, 0.5)
		cutout.ZIndex = 4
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

-- the page under a tapped card keeps its fraction layout; the card face is the one drawn in pixels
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

local DISPLAY = Enum.Font.BuilderSansExtraBold

-- ---------------------------------------------------------------- the card face
-- Pass 151: the size her name takes, measured, never guessed. The largest size in NAME_SIZES whose whole
-- name fits the two-line row wins, and 13 px is the last try. Nothing is ever cut.
local getNameSize = nil

getNameSize = function(name: string): number
	local TextService = game:GetService("TextService")
	for _, size in ipairs(CardArt.NAME_SIZES) do
		local bounds = TextService:GetTextSize(name, size, Enum.Font.BuilderSansBold,
			Vector2.new(CardArt.NAME.w, 1000))
		local widest = 0
		for word in string.gmatch(name, "%S+") do
			local one = TextService:GetTextSize(word, size, Enum.Font.BuilderSansBold, Vector2.new(1000, 1000))
			widest = math.max(widest, one.X)
		end
		if bounds.X <= CardArt.NAME.w + 0.5 and bounds.Y <= CardArt.NAME.h + 0.5 and widest <= CardArt.NAME.w + 0.5 then
			return size
		end
	end
	return CardArt.NAME_MIN
end

CardArt.nameSize = getNameSize

-- A fixed-size line: the spec gives the size in pixels, so nothing scales the text and the player's own
-- Text Size setting reaches it.
local function line(parent, name, x, y, w, h, size, font, colour, value, centre)
	local t = Instance.new("TextLabel")
	t.Name = name
	t.BackgroundTransparency = 1
	t.Position = UDim2.fromOffset(x, y)
	t.Size = UDim2.fromOffset(w, h)
	t.Font = font
	t.TextSize = size
	t.TextScaled = false
	t.TextWrapped = false
	t.TextTruncate = Enum.TextTruncate.AtEnd
	t.TextXAlignment = if centre then Enum.TextXAlignment.Center else Enum.TextXAlignment.Left
	t.TextYAlignment = Enum.TextYAlignment.Center
	t.TextColor3 = colour
	t.Text = value
	t.Parent = parent
	return t
end

-- The shape token: 10 x 10 at 56, 6. Square for C, circle for B, triangle for A, diamond for S, ring for SS,
-- so a player who cannot see the colour still reads the rank.
local function token(parent, kind, colour)
	local at = frame(parent, "Token", UDim2.fromOffset(56, 6), UDim2.fromOffset(10, 10), colour)
	at.ZIndex = 4
	if kind == "circle" or kind == "ring" then
		local round = Instance.new("UICorner")
		round.CornerRadius = UDim.new(0.5, 0)
		round.Parent = at
	end
	if kind == "ring" then
		at.BackgroundTransparency = 1
		local ring = Instance.new("UIStroke")
		ring.Color = colour
		ring.Thickness = 3
		ring.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		ring.Parent = at
	elseif kind == "diamond" then
		at.Rotation = 45
	elseif kind == "triangle" then
		-- four bars, each a little wider, read as a triangle at 10 px with no image and no upload
		at.BackgroundTransparency = 1
		for row = 1, 4 do
			local w = 2 + (row - 1) * 2
			local bar = frame(at, "Step", UDim2.fromOffset((10 - w) / 2, (row - 1) * 2.5), UDim2.fromOffset(w, 2.5), colour)
			bar.ZIndex = 4
		end
	end
	return at
end

-- one card face. The slot it is given decides the scale, never the design.
local fits = setmetatable({}, { __mode = "k" })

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
	local rank = RANK[g.rarity] or RANK.Rough
	local met = opts.met ~= false
	local word = string.upper(tostring(g.rarity or "Rough"))
	local count = tonumber(opts.count) or tonumber(g.level) or 0

	local root = Instance.new("Frame")
	root.Name = "Card"
	root.AnchorPoint = Vector2.new(0.5, 0.5)
	root.Position = UDim2.fromScale(0.5, 0.5)
	root.Size = UDim2.fromOffset(CardArt.W, CardArt.H)
	root.BackgroundColor3 = FRAME
	root.BackgroundTransparency = 0
	root.BorderSizePixel = 0
	root:SetAttribute("Rank", rank.rank)
	root:SetAttribute("Token", rank.token)
	root:SetAttribute("Word", word)
	root.Parent = parent
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, CardArt.RADIUS)
	corner.Parent = root

	-- 1a. the bold frame: a 2 px stone rim around the same 8 px corner and a 1 px inner hairline.
	-- One frame shape for every girl: the rarity stays the band, the token and the word.
	local rim = Instance.new("UIStroke")
	rim.Name = "Rim"
	rim.Color = FRAME_RIM
	rim.Thickness = CardArt.FRAME_W
	rim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	rim.Parent = root
	local inner = frame(root, "Frame", UDim2.fromOffset(2, 2), UDim2.fromOffset(CardArt.W - 4, CardArt.H - 4), INK)
	inner.BackgroundTransparency = 1
	inner.ZIndex = 1
	local innerLine = Instance.new("UIStroke")
	innerLine.Name = "Frame line"
	innerLine.Color = FRAME_INK
	innerLine.Thickness = 1
	innerLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	innerLine.Parent = inner

	-- the design is 72 x 130: a bigger slot is the same card, and a smaller one never scales the card down.
	-- A card under its design size loses its words, so the floor is 1 and the panel gives two columns instead.
	local scale = Instance.new("UIScale")
	scale.Parent = root
	local function fit()
		local slot = parent.AbsoluteSize
		if slot.X < 1 or slot.Y < 1 then
			scale.Scale = 1
			return
		end
		scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))
	end
	fit()
	local record = fits[parent]
	if not record then
		record = {}
		fits[parent] = record
		parent:GetPropertyChangedSignal("AbsoluteSize"):Connect(function()
			if record.fit then
				record.fit()
			end
		end)
	end
	record.fit = fit

	-- 1b. the footer plate: 60 x 62 at 6, 62, one step lighter than the card, under the three word rows
	local footer = frame(root, "Footer", UDim2.fromOffset(CardArt.FOOTER.x, CardArt.FOOTER.y),
		UDim2.fromOffset(CardArt.FOOTER.w, CardArt.FOOTER.h), FOOTER_INK)
	footer.ZIndex = 1

	-- 1c. the three solid bars of the card face: name bar, rarity strip, stat strip. They sit over the
	-- footer plate, so the face reads frame, art window, name bar, rarity strip, stat strip.
	local nameBar = frame(root, "Name bar", UDim2.fromOffset(CardArt.NAME_BAR.x, CardArt.NAME_BAR.y),
		UDim2.fromOffset(CardArt.NAME_BAR.w, CardArt.NAME_BAR.h), NAME_BAR_INK)
	nameBar.ZIndex = 1
	local nameRule = frame(root, "Name rule", UDim2.fromOffset(6, 95), UDim2.fromOffset(60, 1), FRAME_RIM)
	nameRule.ZIndex = 2
	local rarityStrip = frame(root, "Rarity strip", UDim2.fromOffset(CardArt.RARITY_BAR.x, CardArt.RARITY_BAR.y),
		UDim2.fromOffset(CardArt.RARITY_BAR.w, CardArt.RARITY_BAR.h), RARITY_BAR_INK)
	rarityStrip.ZIndex = 1
	local statStrip = frame(root, "Stat strip", UDim2.fromOffset(CardArt.STAT_BAR.x, CardArt.STAT_BAR.y),
		UDim2.fromOffset(CardArt.STAT_BAR.w, CardArt.STAT_BAR.h), STAT_BAR_INK)
	statStrip.ZIndex = 1

	-- 2. the art window: 60 x 56 at 6, 6, with a 1 px edge. Her drawn head is always built, and a picture is laid
	-- over it, so a picture that fails to load leaves her face instead of an empty window.
	local art = frame(root, "Art", UDim2.fromOffset(CardArt.PICTURE.x, CardArt.PICTURE.y),
		UDim2.fromOffset(CardArt.PICTURE.w, CardArt.PICTURE.h), clothOf(g))
	art.ClipsDescendants = true
	art.ZIndex = 2
	local artEdge = Instance.new("UIStroke")
	artEdge.Name = "Art edge"
	artEdge.Color = FRAME_INK
	artEdge.Thickness = 1
	artEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	artEdge.Parent = art
	portrait(art, g)
	crest(art, g.crest, g.familyColour, 0.14)
	if CardArt.hasPicture(g) then
		local picture = Instance.new("ImageLabel")
		picture.Name = "Picture"
		picture.BackgroundColor3 = INK
		picture.BackgroundTransparency = 1
		picture.Position = UDim2.fromOffset(CardArt.PICTURE.x, CardArt.PICTURE.y)
		picture.Size = UDim2.fromOffset(CardArt.PICTURE.w, CardArt.PICTURE.h)
		picture.Image = "rbxassetid://" .. tostring(CardArt.artId(g))
		picture.ScaleType = Enum.ScaleType.Crop
		picture.ZIndex = 2
		picture.Parent = root
	end

	-- 3. the rarity edge band: x 6..9, y 6..124, 3 px wide, full height inside the padding
	local band = frame(root, "Band", UDim2.fromOffset(6, 6), UDim2.fromOffset(3, 118), rank.colour)
	band.ZIndex = 3

	-- 4. the shape token in the top right corner of the art
	token(root, rank.token, rank.colour)

	-- 5. her name: BuilderSansBold at the measured size, wrapped to two lines, never cut, inside the name bar
	local nameLabel = line(root, "Name", CardArt.NAME.x, CardArt.NAME.y, CardArt.NAME.w, CardArt.NAME.h,
		getNameSize(g.name), Enum.Font.BuilderSansBold, PAPER, g.name)
	nameLabel.TextWrapped = true
	nameLabel.TextTruncate = Enum.TextTruncate.None
	nameLabel.TextYAlignment = Enum.TextYAlignment.Center
	nameLabel:SetAttribute("NameSize", nameLabel.TextSize)
	nameLabel.ZIndex = 5

	-- 6. the second row of the footer: 12 px BuilderSans, the rarity word, in the band's colour
	local wordLabel = line(root, "Rarity", CardArt.RARITY.x, CardArt.RARITY.y, CardArt.RARITY.w, CardArt.RARITY.h,
		CardArt.LINE_SIZE, Enum.Font.BuilderSans, rank.colour, word)
	wordLabel.ZIndex = 5

	-- 7. the third row of the footer: 12 px BuilderSansExtraBold digits, quiet under the name
	if count > 0 then
		local levelLabel = line(root, "Level", CardArt.LEVEL.x, CardArt.LEVEL.y, CardArt.LEVEL.w, CardArt.LEVEL.h,
			CardArt.LINE_SIZE,
			Enum.Font.BuilderSansExtraBold, LINE_INK, string.format("LEVEL %d", math.floor(count)))
		levelLabel.ZIndex = 5
	end

	-- not met: dark, quiet, and still a card
	if not met then
		local veil = frame(root, "Not met", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), Color3.fromRGB(12, 10, 14))
		veil.BackgroundTransparency = 0.45
		veil.ZIndex = 7
		-- pass 150: both veil lines sit inside the art window (6..62), so they never land on the footer rows
		local tag = line(veil, "Tag", 6, 30, 60, 16, 12, Enum.Font.BuilderSansBold,
			Color3.fromRGB(196, 186, 172), "NOT MET", true)
		tag.ZIndex = 8
		local where = line(veil, "Where", 6, 46, 60, 16, 12, Enum.Font.BuilderSans,
			Color3.fromRGB(140, 130, 120), g.zoneName or "", true)
		where.ZIndex = 8
	end

	_ = LINE_INK
	return root
end

-- ---------------------------------------------------------------- the description page
-- Pass 230: the expanded description page that sits under the girl card. Same card anatomy: framed page,
-- name bar with the rank band, ability pill, framed description box, stat strip (gem/trade/rank and
-- level/bond) and the heritage line. Same numbers as the card face, so the two always agree.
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
	local rank = RANK[g.rarity] or RANK.Rough
	local page = frame(parent, "Page", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), INK)
	page.BackgroundTransparency = 0.04
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, CardArt.RADIUS)
	corner.Parent = page
	local rim = Instance.new("UIStroke")
	rim.Name = "Rim"
	rim.Color = FRAME_RIM
	rim.Thickness = CardArt.FRAME_W
	rim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	rim.Parent = page

	-- the name bar across the top, with the rank band: the same rarity cue as the card face
	local header = frame(page, "Name bar", UDim2.fromScale(0.04, 0.03), UDim2.fromScale(0.92, 0.15), PAGE_BAR)
	header.ZIndex = 4
	local headerCorner = Instance.new("UICorner")
	headerCorner.CornerRadius = UDim.new(0, 4)
	headerCorner.Parent = header
	local headerBand = frame(header, "Rank band", UDim2.fromScale(0, 0), UDim2.fromScale(0.02, 1), rank.colour)
	headerBand.ZIndex = 5
	local heading = text(header, "Name", { x = 0.05, y = 0.06, w = 0.90, h = 0.88 }, DISPLAY, PAGE_INK, g.name)
	heading.TextXAlignment = Enum.TextXAlignment.Left
	heading.ZIndex = 6

	local abilityName = abilityParts(g)
	local pill = frame(page, "Ability pill", UDim2.fromScale(0.07, 0.21), UDim2.fromScale(0.56, 0.085),
		tint(Color3.fromRGB(40, 34, 36), clothOf(g), 0.30))
	pill.ZIndex = 4
	local pillCorner = Instance.new("UICorner")
	pillCorner.CornerRadius = UDim.new(0.5, 0)
	pillCorner.Parent = pill
	local pillText = text(pill, "Ability name", { x = 0.06, y = 0.06, w = 0.88, h = 0.88 }, Enum.Font.BuilderSansBold, PAGE_INK, abilityName)
	pillText.ZIndex = 5

	-- the description box: the whole ability sentence in one framed block, like the text box on a card
	local box = frame(page, "Description box", UDim2.fromScale(0.04, 0.32), UDim2.fromScale(0.92, 0.29), PAGE_BOX)
	box.ZIndex = 4
	local boxCorner = Instance.new("UICorner")
	boxCorner.CornerRadius = UDim.new(0, 4)
	boxCorner.Parent = box
	local boxLine = Instance.new("UIStroke")
	boxLine.Color = FRAME
	boxLine.Thickness = 1
	boxLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	boxLine.Parent = box
	local sentence = text(box, "Ability sentence", { x = 0.04, y = 0.07, w = 0.92, h = 0.86 }, Enum.Font.BuilderSans,
		Color3.fromRGB(228, 222, 212), g.ability)
	sentence.TextWrapped = true
	sentence.TextYAlignment = Enum.TextYAlignment.Top
	sentence.ZIndex = 5

	-- the stat strip: gem, trade and rank on the first line, level and bond on the second
	local stats = frame(page, "Stat strip", UDim2.fromScale(0.04, 0.64), UDim2.fromScale(0.92, 0.23), PAGE_BAR)
	stats.ZIndex = 4
	local statsCorner = Instance.new("UICorner")
	statsCorner.CornerRadius = UDim.new(0, 4)
	statsCorner.Parent = stats
	local statsLine = Instance.new("UIStroke")
	statsLine.Color = FRAME
	statsLine.Thickness = 1
	statsLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	statsLine.Parent = stats
	local facts = text(stats, "Facts", { x = 0.04, y = 0.08, w = 0.92, h = 0.38 }, Enum.Font.BuilderSans, trimOf(g),
		string.format("%s gem   -   %s trade   -   %s", g.family or "", g.role or "", g.rarity or ""))
	facts.TextXAlignment = Enum.TextXAlignment.Left
	facts.ZIndex = 5
	local level = tonumber(opts.level) or tonumber(g.level) or 0
	local bond = tonumber(opts.bond)
	local statText = string.format("LEVEL %d", math.floor(level))
	if bond and bond == bond and bond ~= math.huge and bond ~= -math.huge then
		statText = statText .. string.format("   -   BOND %d%%", math.floor(math.clamp(bond, 0, 1) * 100 + 0.5))
	end
	local statLine = text(stats, "Stat line", { x = 0.04, y = 0.54, w = 0.92, h = 0.38 }, Enum.Font.BuilderSansBold, PAGE_INK, statText)
	statLine.TextXAlignment = Enum.TextXAlignment.Left
	statLine.ZIndex = 5
	-- Pass 108: heritage is a plain label on the tap page only. It never shows on the card face.
	if g.heritage and g.heritage ~= "" then
		local heritageLine = text(page, "Heritage", { x = 0.07, y = 0.89, w = 0.86, h = 0.07 }, Enum.Font.BuilderSans,
			trimOf(g), g.heritage)
		heritageLine.TextXAlignment = Enum.TextXAlignment.Left
		heritageLine.TextTransparency = 0.25
		heritageLine.ZIndex = 5
	end
	return page
end

return CardArt

