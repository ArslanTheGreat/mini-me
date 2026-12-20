--!nonstrict
-- ReplicatedStorage/Shared/CardArt
-- The card is one design, drawn at 132 x 200 px and scaled up to the slot it is given. The HERO
-- portrait is 128 x 112 at 2, 2; the DATA window is 128 x 84 at 2, 114 and holds her name, ability
-- line and stat line. The PICTURE art window is 84 x 50 at 6, 40, with a 1 px inset hairline and a
-- 1 px art edge. Rarity is a band, a shape and a word at once, and never gold: gold belongs to the
-- doors, rims and the town, not to a card.
--
-- A slot under 132 x 200 keeps scale 1, and the panel gives that width two columns instead of smaller
-- cards (HudLayout.cardColumns).
--
-- No card-face label is TextScaled and no card-face label carries a UITextSizeConstraint, so the
-- player's own Text Size setting reaches every word. The tap page uses its own text helper.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))

local CardArt = {}

CardArt.byId = Roster.byId
CardArt.all = Roster.all

-- ---------------------------------------------------------------- the uploaded art, one id per girl
-- Every id is 0 today. 0 means "draw the fallback card" from her roster row, which is what CardArt.draw does.
-- CardArtIds overrides these ids at runtime when that table exists, and nothing else about this table changes.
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
			local n = tonumber(asset) or 0
			if n ~= n or n == math.huge or n == -math.huge or n <= 0 or math.floor(n) ~= n then
				n = 0
			end
			CardArt.ART[id] = n
			if n ~= 0 then
				filled += 1
			end
		end
	end
	print(string.format("[CardArt] %d of 43 cards have a painted picture", filled))
else
	print("[CardArt] no CardArtIds table, every card is drawn from her roster row")
end

-- 0 for every girl means every card is drawn, not photographed. This is the one switch the art changes.
-- pass 231: only a finite, whole, positive id counts; anything else is 0, so a bad upload falls back
local function cleanArtId(value)
	if type(value) ~= "string" and type(value) ~= "number" then
		return 0
	end
	local id = tonumber(value)
	if not id or id ~= id or id == math.huge or id == -math.huge or id <= 0 or math.floor(id) ~= id then
		return 0
	end
	return id
end

function CardArt.artId(g)
	if type(g) ~= "table" then
		return 0
	end
	local id = g.id
	if id == nil then
		return 0
	end
	if type(id) == "number" and (id ~= id or id == math.huge or id == -math.huge) then
		return 0
	end
	if type(id) ~= "string" and type(id) ~= "number" then
		return 0
	end
	return cleanArtId(CardArt.ART[g.id])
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

-- Pass 77: optional host check for an installed local drop-in file. Roblox cannot read the project disk,
-- so live play leaves this nil and keeps the uploaded-id switch above unchanged. A preview or proof host
-- sets it to a function that checks the path under the project root; a missing file then falls back.
CardArt.artFileExists = nil

-- true when this girl has a picture to show
function CardArt.hasPicture(g)
	-- Pass 63: a missing or invalid art path falls back to the drawn plate before any image is made.
	if CardArt.artId(g) ~= 0 and CardArt.artAssetPathFor ~= nil and CardArt.artAssetPathFor(g) == "" then
		return false
	end
	if CardArt.artId(g) ~= 0 and type(CardArt.artFileExists) == "function" then
		local path = CardArt.artAssetPathFor and CardArt.artAssetPathFor(g) or ""
		if path == "" then
			return false
		end
		local okFile, present = pcall(CardArt.artFileExists, path)
		if not okFile or not present then
			return false
		end
	end
	return CardArt.artId(g) ~= 0
end

-- true when her painted card is finished but the image is not uploaded yet: the plate draws alone, never empty
function CardArt.awaitsPicture(g)
	if type(g) ~= "table" then
		return false
	end
	if g == nil or CardArt.artId(g) ~= 0 then
		return false
	end
	if type(g.id) ~= "string" then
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
CardArt.W = 132
CardArt.H = 200
-- Pass 76: the largest dropped art file the checker accepts, one byte limit in the lane source.
CardArt.ART_MAX_BYTES = 512 * 1024
CardArt.PAD = 6
CardArt.RADIUS = 8
CardArt.FRAME_W = 2
CardArt.NAME_SIZE = 16
CardArt.NAME_MIN = 13
-- pass 151: her name is never cut. The row holds two lines, and the name takes 16 px, then 14, then 13,
-- whichever size fits all of it inside the row.
CardArt.NAME_SIZES = { 16, 14, 13 }
-- Pass 62: last-resort size for an impossible name; real roster names all fit at 13 or larger.
CardArt.NAME_FALLBACK = 12
CardArt.PHONE_MIN_W = 280
CardArt.LINE_SIZE = 14
-- pass 231: the card is 132 x 200 (ratio 0.66), so the art window is 84 x 50 at 6, 40, under a solid title bar.
CardArt.PICTURE = { x = 6, y = 40, w = 84, h = 50 }
-- pass 232: 1 px inset hairline inside the art window, 2 px from each edge
CardArt.ART_INSET = { x = 2, y = 2, w = 80, h = 46 }
-- pass 232: 2 px dark floor line at the bottom of the art window
CardArt.ART_FLOOR = { x = 6, y = 88, w = 84, h = 2 }
-- the drawn face sits in a 54 x 50 stage inside the wide art window, so her face keeps the old
-- 60 x 56 proportion (1.08 over 1.07) instead of stretching across 84 px
CardArt.STAGE = { x = 15, y = 0, w = 54, h = 50 }
-- the title bar at the top, like a Yu-Gi-Oh! name bar: 84 x 32 at 6, 6 with a 1 px rule at 6, 37
CardArt.TITLE_BAR = { x = 6, y = 6, w = 84, h = 32 }
CardArt.TITLE_RULE = { x = 6, y = 37, w = 84, h = 1 }
-- pass 232: a 1 px stony highlight along the top of the title bar for a bevel
CardArt.TITLE_HIGHLIGHT = { x = 6, y = 6, w = 84, h = 1 }
CardArt.NAME = { x = 10, y = 6, w = 76, h = 32 }
-- the rarity strip: 84 x 14 at 6, 91, solid, between the art window and the text box
CardArt.RARITY_BAR = { x = 6, y = 91, w = 84, h = 14 }
CardArt.RARITY = { x = 10, y = 91, w = 76, h = 14 }
-- pass 232: right-side rank badge in the rarity strip, 14 x 14 at 72, 91
CardArt.RANK_BADGE = { x = 72, y = 91, w = 14, h = 14 }
-- one static 1 px shine line on the top edge of the rarity strip, at 35% transparency
CardArt.SHINE = { x = 6, y = 91, w = 84, h = 1 }
-- pass 232: short static sheen line on the bottom right of the rarity strip
CardArt.SHINE_TIP = { x = 70, y = 104, w = 20, h = 1 }
-- pass 3: 1 x 4 static rank-colour notch meets the sheen at the right end of the rarity strip
CardArt.SHINE_NOTCH = { x = 69, y = 100, w = 1, h = 4 }
-- pass 232: 1 px bottom edge closes the rarity strip
CardArt.RARITY_EDGE = { x = 6, y = 104, w = 84, h = 1 }
-- the rarity band down the left, 3 x 128 at 6, 6, and the 10 x 10 shape token in the art top right
CardArt.BAND = { x = 6, y = 6, w = 3, h = 128 }
-- pass 4: 3 x 1 rank-colour foot closes the bottom of the rarity band
CardArt.BAND_FOOT = { x = 6, y = 134, w = 3, h = 1 }
CardArt.TOKEN = { x = 80, y = 40, w = 10, h = 10 }
-- pass 232: round dark medallion plate behind the shape token
CardArt.TOKEN_PLATE = { x = 78, y = 38, w = 14, h = 14 }
-- the framed text box under the strip: 84 x 28 at 6, 106, with an ability row and a stat row
CardArt.TEXT_BOX = { x = 6, y = 106, w = 84, h = 28 }
CardArt.ABILITY = { x = 10, y = 107, w = 76, h = 13 }
CardArt.STAT = { x = 10, y = 121, w = 76, h = 13 }
-- pass 232: a 1 px rule between the ability row and the stat row inside the text box
CardArt.TEXT_RULE = { x = 10, y = 120, w = 76, h = 1 }
-- pass 232: a 1 px frame foot under the text box closes the bottom of the frame
CardArt.FRAME_FOOT = { x = 6, y = 135, w = 84, h = 1 }
-- pass 39: the redesigned face is wider and taller. The top half is a clear portrait that fills the
-- inner width edge to edge; the bottom half holds her name and all of her data.
-- pass 41: the card is a vertical portrait, 132 x 200. The HERO portrait owns the larger top
-- portion at 128 x 112, and the DATA window at 128 x 84 holds her name and data with room so
-- nothing is clipped.
CardArt.HERO = { x = 2, y = 2, w = 128, h = 112 }
CardArt.DATA = { x = 2, y = 114, w = 128, h = 84 }
CardArt.HERO_NAME = { x = 10, y = 3, w = 84, h = 32 }
CardArt.HERO_RANK = { x = 98, y = 4, w = 20, h = 20 }
CardArt.HERO_TOKEN = { x = 105, y = 26, w = 10, h = 10 }
CardArt.HERO_STAT_W = 108
-- pass 44: minimum face row size and finite-number guard for long or missing values
CardArt.FACE_ROW_MIN = 1
-- pass 43: explicit face rows inside DATA; tests keep every row inside the 128 x 84 lower half
CardArt.HERO_RARITY = { x = 10, y = 35, w = 84, h = 15 }
CardArt.HERO_ABILITY = { x = 10, y = 52, w = 108, h = 15 }
CardArt.HERO_STATS = { x = 10, y = 67, w = 108, h = 15 }
CardArt.FACE_ROWS = {
	{ name = "name", x = 10, y = 3, w = 84, h = 32 },
	{ name = "rarity", x = 10, y = 35, w = 84, h = 15 },
	{ name = "rank", x = 98, y = 4, w = 20, h = 20 },
	{ name = "token", x = 105, y = 26, w = 10, h = 10 },
	{ name = "rule", x = 10, y = 51, w = 108, h = 1 },
	{ name = "ability", x = 10, y = 52, w = 108, h = 15 },
	{ name = "stats", x = 10, y = 67, w = 108, h = 15 },
}

local INK = Color3.fromRGB(18, 16, 14) -- #12100E, the card background
local FRAME = Color3.fromRGB(54, 47, 40) -- #362F28, the stone frame plate
local FRAME_RIM = Color3.fromRGB(110, 103, 92) -- #6E675C, the 2 px rim and the title rule
local FRAME_INK = Color3.fromRGB(23, 19, 16) -- #171310, the inner hairline and box edges
local FOOTER_INK = Color3.fromRGB(28, 25, 22) -- #1C1916, the footer plate: one step up from the card
local TITLE_BAR_INK = Color3.fromRGB(42, 36, 32) -- #2A2420, the title bar at the top
local TITLE_HIGHLIGHT_INK = Color3.fromRGB(78, 70, 62) -- #4E463E, top bevel highlight
local RARITY_BAR_INK = Color3.fromRGB(25, 22, 20) -- #191614, the rarity strip
local TEXT_BOX_INK = Color3.fromRGB(22, 19, 17) -- #161311, the framed text box
local PAPER = Color3.fromRGB(252, 248, 238) -- #FCF8EE, the name (pass 232: brighter for small screens)
local LINE_INK = Color3.fromRGB(224, 217, 206) -- #E0D9CE, stat line (pass 232: brighter contrast)
local PAGE_INK = Color3.fromRGB(246, 240, 230)

-- Rank per rarity: the band colour and the shape token that carries the rank when colour cannot.
local RANK = {
	Rough = { rank = "D", colour = Color3.fromRGB(206, 212, 214), token = "square" },
	Polished = { rank = "C", colour = Color3.fromRGB(138, 206, 120), token = "circle" },
	Lustrous = { rank = "B", colour = Color3.fromRGB(78, 224, 230), token = "triangle" },
	Radiant = { rank = "A", colour = Color3.fromRGB(176, 132, 242), token = "diamond" },
	Prism = { rank = "S", colour = Color3.fromRGB(255, 255, 255), token = "ring" },
}

CardArt.RANK = RANK

-- Pass 64: one rank source. Roster.rankLetters drives the card letter, so the card, the page and
-- the world find label can never drift apart. The RANK table keeps colour and shape token.
function CardArt.rankFor(g)
	local key = type(g) == "table" and type(g.rarity) == "string" and g.rarity or "Rough"
	local base = RANK[key] or RANK.Rough
	local letter = (Roster.rankForRarity and Roster.rankForRarity(key)) or base.rank
	return { rank = letter, colour = base.colour, token = base.token }
end

function CardArt.artMode(g)
	if type(g) == "table" and CardArt.hasPicture(g) then
		return "picture"
	end
	return "drawn"
end
CardArt.artMode = CardArt.artMode

for rarity, entry in pairs(RANK) do
	local letter = (Roster.rankForRarity and Roster.rankForRarity(rarity)) or entry.rank
	entry.rank = letter
end
CardArt.rarityInk = {}
for key, row in pairs(RANK) do
	CardArt.rarityInk[key] = row.colour
end

-- pass 41: the collection grid grows the cards on wide screens instead of leaving empty
-- space. Columns aim for a 170 px card (2 on a phone, 3 at 720, 5 at 1024, 7 at 1280,
-- 8 at 1920), never more than 8; unknown or bad width falls back to 2.
function CardArt.columns(width, gap)
	if type(gap) ~= "string" and type(gap) ~= "number" then
		gap = 6
	end
	local g = tonumber(gap) or 6
	if g ~= g or g == math.huge or g == -math.huge or g < 0 then
		g = 6
	end
	if type(width) ~= "string" and type(width) ~= "number" then
		return 2
	end
	local w = tonumber(width)
	if not w or w ~= w or w < 1 then
		return 2
	end
	if w == math.huge then
		return 2
	end
	local fit = math.floor((w + g) / (CardArt.W + g))
	if fit < 2 then
		return 2
	end
	local cols = math.floor((w + g) / (170 + g))
	if cols < 2 then
		cols = 2
	end
	return math.min(8, cols)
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
	return g.clothColour or g.cloth or g.familyColour or INK
end

local function trimOf(g)
	return g.trimColour or g.familyColour or FRAME_RIM
end

-- Pass 81: pick one of the two existing stone inks that reads best on the ground colour.
function CardArt.edgeOf(colour)
	if type(colour) ~= "table" or type(colour.R) ~= "number" or type(colour.G) ~= "number" or type(colour.B) ~= "number" then
		return FRAME_INK
	end
	local lum = 0.2126 * colour.R + 0.7152 * colour.G + 0.0722 * colour.B
	if lum > 0.55 then
		return FRAME_INK
	end
	return PAPER
end

function CardArt.edgeStroke(part, colour)
	local stroke = Instance.new("UIStroke")
	stroke.Name = "Edge"
	stroke.Color = colour or FRAME_INK
	stroke.Thickness = 1
	stroke.Transparency = 0.2
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	stroke.Parent = part
	return stroke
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
		q.ZIndex = box.ZIndex + 1
	end
	if kind == "moon" then
		box.BackgroundTransparency = 0
		local cutout = frame(box, "Crest part", UDim2.fromScale(0.66, 0.42), UDim2.fromScale(0.34, 0.34), INK)
		cutout.AnchorPoint = Vector2.new(0.5, 0.5)
		cutout.ZIndex = box.ZIndex + 1
	end
	return box
end

-- ---------------------------------------------------------------- portrait
local function portrait(parent, g)
	-- pass 231: the 84 x 50 art window is wider than the old 60 x 56 one; a 54 x 50 stage keeps
	-- her drawn face the same shape as before. The parts and colours are unchanged.
	local stage = frame(parent, "Portrait stage", UDim2.fromOffset(CardArt.STAGE.x, CardArt.STAGE.y),
		UDim2.fromOffset(CardArt.STAGE.w, CardArt.STAGE.h), clothOf(g))
	stage.BackgroundTransparency = 1
	stage.ClipsDescendants = true
	local head = frame(stage, "Portrait", UDim2.fromScale(0.09, 0.26), UDim2.fromScale(0.82, 0.42), clothOf(g))
	head.BackgroundTransparency = 0
	head.ClipsDescendants = true
	local shade = Instance.new("UIGradient")
	shade.Color = ColorSequence.new(Color3.fromRGB(24, 20, 26), clothOf(g))
	shade.Rotation = 90
	shade.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(1, 0.02) })
	shade.Parent = head

	-- shoulders and neck
	frame(head, "Shoulders", UDim2.fromScale(0.14, 0.76), UDim2.fromScale(0.72, 0.3), clothOf(g))
	local collar = frame(head, "Collar", UDim2.fromScale(0.26, 0.71), UDim2.fromScale(0.48, 0.08), trimOf(g))
	CardArt.edgeStroke(collar, CardArt.edgeOf(clothOf(g)))

	-- hair behind
	local style = g.style or "bob"
	local back = frame(head, "Hair back", UDim2.fromScale(0.18, 0.1), UDim2.fromScale(0.64, 0.64), g.hairColour or g.hair)
	back.BackgroundTransparency = 0
	CardArt.edgeStroke(back, CardArt.edgeOf(clothOf(g)))
	if style == "long" or style == "braid" then
		back.Size = UDim2.fromScale(0.56, 0.74)
		back.Position = UDim2.fromScale(0.22, 0.12)
		if style == "braid" then
			local braid = frame(head, "Braid", UDim2.fromScale(0.72, 0.5), UDim2.fromScale(0.1, 0.42), g.hairColour or g.hair)
			CardArt.edgeStroke(braid, CardArt.edgeOf(clothOf(g)))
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
	CardArt.edgeStroke(fringe, CardArt.edgeOf(g.skinColour or g.skin))
	if style == "short" then
		fringe.Size = UDim2.fromScale(0.46, 0.12)
	elseif style == "tied" then
		local tie = frame(head, "Hair tie", UDim2.fromScale(0.74, 0.26), UDim2.fromScale(0.1, 0.1), trimOf(g))
		CardArt.edgeStroke(tie, CardArt.edgeOf(g.hairColour or g.hair))
	elseif style == "braid" then
		-- braid already drawn behind
	elseif style == "bob" then
		local sideLeft = frame(head, "Hair side", UDim2.fromScale(0.2, 0.28), UDim2.fromScale(0.1, 0.34), g.hairColour or g.hair)
		CardArt.edgeStroke(sideLeft, CardArt.edgeOf(clothOf(g)))
		local sideRight = frame(head, "Hair side", UDim2.fromScale(0.7, 0.28), UDim2.fromScale(0.1, 0.34), g.hairColour or g.hair)
		CardArt.edgeStroke(sideRight, CardArt.edgeOf(clothOf(g)))
	end
	-- eyes and brows
	local eyeY = 0.47
	for _, x in ipairs({ 0.38, 0.62 }) do
		local eyeEdge = frame(head, "Eye edge", UDim2.fromScale(x, eyeY), UDim2.fromScale(0.068, 0.08), CardArt.edgeOf(g.skinColour or g.skin))
		eyeEdge.AnchorPoint = Vector2.new(0.5, 0.5)
		local eye = frame(head, "Eye", UDim2.fromScale(x, eyeY), UDim2.fromScale(0.045, 0.055), g.eyeColour or Color3.fromRGB(34, 28, 30))
		eye.AnchorPoint = Vector2.new(0.5, 0.5)
		local brow = frame(head, "Brow", UDim2.fromScale(x, eyeY - 0.06), UDim2.fromScale(0.055, 0.014), g.hairColour or g.hair)
		brow.AnchorPoint = Vector2.new(0.5, 0.5)
	end
	local mouthEdge = frame(head, "Mouth edge", UDim2.fromScale(0.5, 0.58), UDim2.fromScale(0.12, 0.045), CardArt.edgeOf(g.skinColour or g.skin))
	mouthEdge.AnchorPoint = Vector2.new(0.5, 0.5)
	local mouth = frame(head, "Mouth", UDim2.fromScale(0.5, 0.58), UDim2.fromScale(0.09, 0.02), Color3.fromRGB(120, 74, 70))
	mouth.AnchorPoint = Vector2.new(0.5, 0.5)
	return head
end

-- pass 39: the big top-half portrait. Same girl, same colours and parts, drawn to fill the hero window.
local function heroPortrait(parent, g)
	local stage = frame(parent, "Hero stage", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), clothOf(g))
	stage.BackgroundTransparency = 1
	stage.ClipsDescendants = true
	local head = frame(stage, "Hero head", UDim2.fromScale(0.17, 0.08), UDim2.fromScale(0.66, 0.86), clothOf(g))
	head.BackgroundTransparency = 0
	head.ClipsDescendants = true
	local shade = Instance.new("UIGradient")
	shade.Color = ColorSequence.new(Color3.fromRGB(24, 20, 26), clothOf(g))
	shade.Rotation = 90
	shade.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(1, 0.02) })
	shade.Parent = head

	frame(head, "Hero shoulders", UDim2.fromScale(0.14, 0.76), UDim2.fromScale(0.72, 0.3), clothOf(g))
	local collar = frame(head, "Hero collar", UDim2.fromScale(0.26, 0.71), UDim2.fromScale(0.48, 0.08), trimOf(g))
	CardArt.edgeStroke(collar, CardArt.edgeOf(clothOf(g)))

	local style = g.style or "bob"
	local back = frame(head, "Hero hair back", UDim2.fromScale(0.18, 0.1), UDim2.fromScale(0.64, 0.64), g.hairColour or g.hair)
	back.BackgroundTransparency = 0
	CardArt.edgeStroke(back, CardArt.edgeOf(clothOf(g)))
	if style == "long" or style == "braid" then
		back.Size = UDim2.fromScale(0.56, 0.74)
		back.Position = UDim2.fromScale(0.22, 0.12)
		if style == "braid" then
			local braid = frame(head, "Hero braid", UDim2.fromScale(0.72, 0.5), UDim2.fromScale(0.1, 0.42), g.hairColour or g.hair)
			CardArt.edgeStroke(braid, CardArt.edgeOf(clothOf(g)))
		end
	end
	local face = frame(head, "Hero face", UDim2.fromScale(0.26, 0.24), UDim2.fromScale(0.48, 0.48), g.skinColour or g.skin)
	local faceCorner = Instance.new("UICorner")
	faceCorner.CornerRadius = UDim.new(0.5, 0)
	faceCorner.Parent = face
	local fringe = frame(head, "Hero hair fringe", UDim2.fromScale(0.2, 0.16), UDim2.fromScale(0.6, 0.16), g.hairColour or g.hair)
	fringe.Rotation = -3
	CardArt.edgeStroke(fringe, CardArt.edgeOf(g.skinColour or g.skin))
	if style == "short" then
		fringe.Size = UDim2.fromScale(0.46, 0.12)
	elseif style == "tied" then
		local tie = frame(head, "Hero hair tie", UDim2.fromScale(0.74, 0.26), UDim2.fromScale(0.1, 0.1), trimOf(g))
		CardArt.edgeStroke(tie, CardArt.edgeOf(g.hairColour or g.hair))
	elseif style == "bob" then
		local sideLeft = frame(head, "Hero hair side", UDim2.fromScale(0.2, 0.28), UDim2.fromScale(0.1, 0.34), g.hairColour or g.hair)
		CardArt.edgeStroke(sideLeft, CardArt.edgeOf(clothOf(g)))
		local sideRight = frame(head, "Hero hair side", UDim2.fromScale(0.7, 0.28), UDim2.fromScale(0.1, 0.34), g.hairColour or g.hair)
		CardArt.edgeStroke(sideRight, CardArt.edgeOf(clothOf(g)))
	end
	local eyeY = 0.47
	for _, x in ipairs({ 0.38, 0.62 }) do
		local eyeEdge = frame(head, "Hero eye edge", UDim2.fromScale(x, eyeY), UDim2.fromScale(0.068, 0.08), CardArt.edgeOf(g.skinColour or g.skin))
		eyeEdge.AnchorPoint = Vector2.new(0.5, 0.5)
		local eye = frame(head, "Hero eye", UDim2.fromScale(x, eyeY), UDim2.fromScale(0.045, 0.055), g.eyeColour or Color3.fromRGB(34, 28, 30))
		eye.AnchorPoint = Vector2.new(0.5, 0.5)
		local brow = frame(head, "Hero brow", UDim2.fromScale(x, eyeY - 0.06), UDim2.fromScale(0.055, 0.014), g.hairColour or g.hair)
		brow.AnchorPoint = Vector2.new(0.5, 0.5)
	end
	local mouthEdge = frame(head, "Hero mouth edge", UDim2.fromScale(0.5, 0.58), UDim2.fromScale(0.12, 0.045), CardArt.edgeOf(g.skinColour or g.skin))
	mouthEdge.AnchorPoint = Vector2.new(0.5, 0.5)
	local mouth = frame(head, "Hero mouth", UDim2.fromScale(0.5, 0.58), UDim2.fromScale(0.09, 0.02), Color3.fromRGB(120, 74, 70))
	mouth.AnchorPoint = Vector2.new(0.5, 0.5)
	return head
end

-- "Steady Hand: the first cut of the day is clean." splits into the name and the plain line.
local function abilityParts(g)
	local raw = type(g.ability) == "string" and g.ability or ""
	local full = string.gsub(raw, "%c+", " ")
	if raw ~= "" and string.find(full, "%S") == nil then
		full = "?"
	end
	local head, rest = string.match(full, "^([^:]+):%s*(.+)$")
	if head and rest and string.find(head, "%S") then
		return head, rest
	end
	return full, ""
end
CardArt.abilityParts = abilityParts

-- pass 7: bad option or state values are accepted only as numbers or numeric strings
local function safeNumber(value)
	if type(value) == "number" then
		return value
	end
	if type(value) == "string" then
		return tonumber(value)
	end
	return nil
end

-- pass 6: every card label takes text through this helper so a table, nil, NaN or infinity never lands in .Text
local function safeText(value)
	if type(value) == "string" then
		return value
	end
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return tostring(value)
	end
	return ""
end

-- pass 8: copy a row before draw or page when a colour field is not a Color3, so bad colour data falls back to stone
function CardArt.safeRow(g)
	if type(g) ~= "table" then
		return g
	end
	local fields = { "clothColour", "cloth", "familyColour", "trimColour", "skinColour", "skin", "hairColour", "hair", "eyeColour", "trim", "eye" }
	local needsCopy = false
	for _, field in ipairs(fields) do
		if g[field] ~= nil and typeof(g[field]) ~= "Color3" then
			needsCopy = true
		end
	end
	if not needsCopy then
		return g
	end
	local copy = {}
	for key, value in pairs(g) do
		copy[key] = value
	end
	for _, field in ipairs(fields) do
		if copy[field] ~= nil and typeof(copy[field]) ~= "Color3" then
			copy[field] = nil
		end
	end
	return copy
end

-- pass 47: merge fresh session state over the roster row so the open detail and floating faces follow live level, bond and reveal.
local function liveRow(live, fallback)
	local copy = {}
	if type(fallback) == "table" then
		for key, value in pairs(fallback) do
			copy[key] = value
		end
	elseif type(live) == "table" then
		for key, value in pairs(live) do
			copy[key] = value
		end
	end
	if type(live) == "table" then
		for _, key in ipairs({ "name", "ability", "family", "role", "rarity", "zoneName", "rank", "line", "level", "bond", "bondMax", "met", "revealed", "seat", "crest", "style", "familyColour", "clothColour", "trimColour", "skinColour", "hairColour", "eyeColour" }) do
			if live[key] ~= nil then
				copy[key] = live[key]
			end
		end
	end
	return copy
end
CardArt.liveRow = liveRow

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
	t.Text = safeText(value)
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
	-- pass 231: measure inside pcall so a TextService error never breaks a card; control characters
	-- are turned into spaces first, and an empty name falls back to the smallest size
	-- pass 26: a non-string name falls to the smallest size without measuring its text
	if type(name) ~= "string" then
		return CardArt.NAME_MIN
	end
	local safe = string.gsub(tostring(name or ""), "%c+", " ")
	if safe == "" then
		return CardArt.NAME_MIN
	end
	if not string.find(safe, "%S") then
		return CardArt.NAME_MIN
	end
	local ok, size = pcall(function()
		local TextService = game:GetService("TextService")
		for _, candidate in ipairs(CardArt.NAME_SIZES) do
			local bounds = TextService:GetTextSize(safe, candidate, Enum.Font.BuilderSansBold,
				Vector2.new(CardArt.NAME.w, 1000))
			local widest = 0
			for word in string.gmatch(safe, "%S+") do
				local one = TextService:GetTextSize(word, candidate, Enum.Font.BuilderSansBold, Vector2.new(1000, 1000))
				widest = math.max(widest, one.X)
			end
			if bounds.X <= CardArt.NAME.w + 0.5 and bounds.Y <= CardArt.NAME.h + 0.5 and widest <= CardArt.NAME.w + 0.5 then
				return candidate
			end
		end
		return CardArt.NAME_MIN
	end)
	if ok and type(size) == "number" and size >= CardArt.NAME_MIN and size <= CardArt.NAME_SIZE then
		return size
	end
	return CardArt.NAME_MIN
end

CardArt.nameSize = getNameSize

-- pass 41: the hero name row is 84 x 32 inside the data window, not the old 76 x 32 hidden title
-- bar, so the measured name size fits the row it is drawn in and wraps without clipping.
local getHeroNameSize = nil
getHeroNameSize = function(name: string): number
	if type(name) ~= "string" then
		return CardArt.NAME_MIN
	end
	local safe = string.gsub(tostring(name or ""), "%c+", " ")
	if safe == "" then
		return CardArt.NAME_MIN
	end
	if string.find(safe, "%S") == nil then
		return CardArt.NAME_MIN
	end
	local ok, size = pcall(function()
		local TextService = game:GetService("TextService")
		for _, candidate in ipairs(CardArt.NAME_SIZES) do
			local bounds = TextService:GetTextSize(safe, candidate, Enum.Font.BuilderSansBold,
				Vector2.new(CardArt.HERO_NAME.w, 1000))
			local widest = 0
			for word in string.gmatch(safe, "%S+") do
				local one = TextService:GetTextSize(word, candidate, Enum.Font.BuilderSansBold, Vector2.new(1000, 1000))
				widest = math.max(widest, one.X)
			end
			if bounds.X <= CardArt.HERO_NAME.w + 0.5 and bounds.Y <= CardArt.HERO_NAME.h + 0.5 and widest <= CardArt.HERO_NAME.w + 0.5 then
				return candidate
			end
		end
		return CardArt.NAME_MIN
	end)
	if ok and type(size) == "number" and size >= CardArt.NAME_MIN and size <= CardArt.NAME_SIZE then
		return size
	end
	return CardArt.NAME_MIN
end

CardArt.heroNameSize = getHeroNameSize

-- pass 42: a name too long for the 84 x 32 hero row at the 13 px floor is shortened at the end
-- instead of spilling outside DATA. Normal names keep the full two-line wrap with no cut.
local heroNameFits = nil
heroNameFits = function(name: string): boolean
	if type(name) ~= "string" then
		return false
	end
	local safe = string.gsub(name, "%c+", " ")
	if string.find(safe, "%S") == nil then
		return true
	end
	local ok, fits = pcall(function()
		local TextService = game:GetService("TextService")
		local bounds = TextService:GetTextSize(safe, CardArt.NAME_MIN, Enum.Font.BuilderSansBold,
			Vector2.new(CardArt.HERO_NAME.w, 1000))
		if bounds.X > CardArt.HERO_NAME.w + 0.5 or bounds.Y > CardArt.HERO_NAME.h + 0.5 then
			return false
		end
		for word in string.gmatch(safe, "%S+") do
			local one = TextService:GetTextSize(word, CardArt.NAME_MIN, Enum.Font.BuilderSansBold, Vector2.new(1000, 1000))
			if one.X > CardArt.HERO_NAME.w + 0.5 then
				return false
			end
		end
		return true
	end)
	return ok and fits == true
end
CardArt.heroNameFits = heroNameFits

-- pass 45: real-data face helpers. Every field gets a clean non-empty fallback, the longest real
-- ability shows her short ability name on the face, and the widest stat line shrinks without clipping.
local function faceSafeField(value, fallback): string
	if type(value) ~= "string" then
		return fallback
	end
	local clean = string.gsub(value, "%c+", " ")
	clean = string.gsub(clean, "^%s+", "")
	clean = string.gsub(clean, "%s+$", "")
	if string.find(clean, "%S") == nil then
		return fallback
	end
	return clean
end
CardArt.faceSafeField = faceSafeField

-- pass 48: cut labels by UTF-8 character, never in the middle of an accented letter.
local function cutFaceChars(value, limit): string
	local count = utf8.len(value)
	if not count or count <= limit then
		return value
	end
	local stop = utf8.offset(value, limit + 1)
	if not stop or stop <= 1 then
		return value
	end
	return string.sub(value, 1, stop - 1)
end
CardArt.cutFaceChars = cutFaceChars

-- pass 49: cut a long label to its character cap and then to its row width, adding "..." only when
-- the text had to be cut. A single long word never spills out of its row on a phone screen.
local function fitFaceText(value, limit, width, size, font): string
	local cut = cutFaceChars(value, limit)
	local total = utf8.len(value) or #value
	local cutCount = utf8.len(cut) or #cut
	local function fits(candidate)
		if width == nil or width <= 0 then
			return true
		end
		local ok, bounds = pcall(function()
			local TextService = game:GetService("TextService")
			return TextService:GetTextSize(candidate, size, font, Vector2.new(1000, 1000))
		end)
		if ok and typeof(bounds) == "Vector2" then
			return bounds.X <= width + 0.5
		end
		return true
	end
	if cutCount == total and fits(cut) then
		return cut
	end
	for n = cutCount, 1, -1 do
		local candidate = cutFaceChars(value, n) .. "..."
		if fits(candidate) then
			return candidate
		end
	end
	return "..."
end
CardArt.fitFaceText = fitFaceText

local function faceAbilityLabel(value): string
	local clean = faceSafeField(value, "Ability")
	if clean == "?" then
		clean = "Ability"
	end
	local colon = string.find(clean, ":")
	if colon then
		local head = faceSafeField(string.sub(clean, 1, colon - 1), "Ability")
		return CardArt.fitFaceText(head, 18, 108, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold)
	end
	return CardArt.fitFaceText(clean, 18, 108, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold)
end
CardArt.faceAbilityLabel = faceAbilityLabel

local function faceNameText(value): string
	local clean = faceSafeField(value, "?")
	return CardArt.fitFaceText(clean, 20, 84, CardArt.NAME_MIN, Enum.Font.BuilderSansBold)
end
CardArt.faceNameText = faceNameText

-- Pass 81: her first letter for the drawn fallback badge.
function CardArt.heroLetter(value)
	local clean = faceSafeField(value, "?")
	local first = string.sub(clean, 1, 1)
	if first == "" then
		return "?"
	end
	return string.upper(first)
end

local function faceRarityLabel(value): string
	local clean = string.upper(faceSafeField(value, "ROUGH"))
	return CardArt.fitFaceText(clean, 12, 84, CardArt.LINE_SIZE, Enum.Font.BuilderSans)
end
CardArt.faceRarityLabel = faceRarityLabel

local function faceStatLine(level, bondPercent)
	local lvl = tonumber(level) or 1
	if lvl ~= lvl or lvl == math.huge or lvl == -math.huge then
		lvl = 1
	end
	lvl = math.max(1, math.min(999, math.floor(lvl)))
	local bond = tonumber(bondPercent) or 0
	if bond ~= bond or bond == math.huge or bond == -math.huge then
		bond = 0
	end
	bond = math.max(0, math.min(100, math.floor(bond)))
	local full = string.format("LV %d - BOND %d%%", lvl, bond)
	local compact = string.format("L%d %d%%", lvl, bond)
	local text = compact
	if #full <= 14 then
		text = full
	else
		local ok, bounds = pcall(function()
			local TextService = game:GetService("TextService")
			return TextService:GetTextSize(full, CardArt.LINE_SIZE, Enum.Font.BuilderSansExtraBold, Vector2.new(1000, 1000))
		end)
		if ok and typeof(bounds) == "Vector2" and bounds.X <= 108 then
			text = full
		end
	end
	local size = CardArt.fitLineSize(text, 108, { CardArt.LINE_SIZE }, Enum.Font.BuilderSansExtraBold)
	return text, size
end
CardArt.faceStatLine = faceStatLine

CardArt.FACE_ORDER = {
	"picture", "name", "rarity", "ability", "stats",
}

-- face order check: picture sits above DATA; the name, rarity, ability and stat rows stay in order.
local function faceOrderOk(): boolean
	local hero = CardArt.HERO
	local data = CardArt.DATA
	local name = CardArt.HERO_NAME
	local rarity = CardArt.HERO_RARITY
	local ability = CardArt.HERO_ABILITY
	local stats = CardArt.HERO_STATS
	if type(hero) ~= "table" or type(data) ~= "table" or type(name) ~= "table" or type(rarity) ~= "table" or type(ability) ~= "table" or type(stats) ~= "table" then
		return false
	end
	if hero.y + hero.h > data.y then
		return false
	end
	if not (name.y < rarity.y and rarity.y < ability.y and ability.y < stats.y) then
		return false
	end
	if stats.y + stats.h > data.y + data.h then
		return false
	end
	return CardArt.FACE_ORDER[1] == "picture" and CardArt.FACE_ORDER[2] == "name" and CardArt.FACE_ORDER[3] == "rarity" and CardArt.FACE_ORDER[4] == "ability" and CardArt.FACE_ORDER[5] == "stats"
end
CardArt.faceOrderOk = faceOrderOk

local function faceWorstCaseOk(): boolean
	if not CardArt.faceOrderOk() then
		return false
	end
	if type(CardArt.faceRowsFit) == "function" and not CardArt.faceRowsFit() then
		return false
	end
	if type(CardArt.faceSlackOk) == "function" and not CardArt.faceSlackOk() then
		return false
	end
	local label = CardArt.faceAbilityLabel("Nightglass: bends the lamp light so seams show through rock.")
	if label ~= "Nightglass" then
		return false
	end
	local statTextValue = CardArt.faceStatLine(999, 100)
	return #statTextValue <= 12
end
CardArt.faceWorstCaseOk = faceWorstCaseOk

local function descriptionText(value): string
	return faceSafeField(value, "No ability recorded.")
end
CardArt.descriptionText = descriptionText

local function descriptionMetrics(text, pageW, pageH)
	local clean = faceSafeField(text, "No ability recorded.")
	local w = tonumber(pageW) or 320
	local h = tonumber(pageH) or 360
	if w ~= w or w < 1 or w == math.huge then w = 320 end
	if h ~= h or h < 1 or h == math.huge then h = 360 end
	local boxW = w * 0.82
	local boxH = h * 0.34
	local size = CardArt.LINE_SIZE
	local charCount = utf8.len(clean) or #clean
	local function linesAt(fontSize)
		local perLine = math.max(1, math.floor((boxW - 16) / (fontSize * 0.56)))
		return math.max(1, math.ceil(charCount / perLine))
	end
	return { text = clean, size = size, width = boxW, height = boxH, lines = linesAt(size) }
end
CardArt.descriptionMetrics = descriptionMetrics

CardArt.PAGE_ORDER = {
	"picture", "name", "description", "stats",
}

local function pageOrderOk(): boolean
	local order = CardArt.PAGE_ORDER
	if type(order) ~= "table" or #order ~= 4 then
		return false
	end
	return order[1] == "picture" and order[2] == "name" and order[3] == "description" and order[4] == "stats"
end
CardArt.pageOrderOk = pageOrderOk

local function pageNameText(value): string
	local clean = faceSafeField(value, "Unknown girl")
	if clean == "?" then
		return "Unknown girl"
	end
	return CardArt.fitFaceText(clean, 26, 219, 16, Enum.Font.BuilderSansBold)
end
CardArt.pageNameText = pageNameText

local function binderSummary(met, total): string
	local m = tonumber(met) or 0
	local t = tonumber(total) or 0
	if m ~= m or m < 0 or m == math.huge then m = 0 end
	if t ~= t or t < 0 or t == math.huge then t = 0 end
	m = math.floor(m)
	t = math.floor(t)
	if m > t then m = t end
	return string.format("%d / %d met", m, t)
end
CardArt.binderSummary = binderSummary
CardArt.LOCKED_NAME = "? ? ?"
CardArt.LOCKED_ABILITY = "? ? ?"
CardArt.LOCKED_STATS = "LOCKED"
CardArt.LOCKED_TITLE = "CARD - NOT MET"

local function gridMetrics(count, width, gap)
	local n = tonumber(count) or 0
	if n ~= n or n < 0 or n == math.huge then n = 0 end
	n = math.floor(n)
	local cols = CardArt.columns(width, gap)
	local w = tonumber(width) or 320
	if w ~= w or w < 1 or w == math.huge then w = 320 end
	local g = tonumber(gap) or 6
	if g ~= g or g < 0 or g == math.huge then g = 6 end
	local cellW = math.clamp(math.floor((w - g * (cols - 1)) / cols), CardArt.W, 220)
	local cellH = math.floor(cellW * CardArt.H / CardArt.W + 0.5)
	local rows = math.max(1, math.ceil(n / cols))
	local gridH = rows * (cellH + g) - g
	return { cols = cols, cellW = cellW, cellH = cellH, rows = rows, gridH = gridH }
end
CardArt.gridMetrics = gridMetrics

-- pass 46: phone touch, scroll, tab and asset-path helpers.
CardArt.TOUCH_MIN = 44

local function touchTargetOk(width, height): boolean
	local w = tonumber(width) or 0
	local h = tonumber(height) or 0
	if w ~= w or h ~= h or w == math.huge or h == math.huge then
		return false
	end
	return w >= CardArt.TOUCH_MIN and h >= CardArt.TOUCH_MIN
end
CardArt.touchTargetOk = touchTargetOk

local function filterLayoutMetrics(count, width)
	local n = math.max(1, math.floor(tonumber(count) or 1))
	local w = tonumber(width) or 320
	if w ~= w or w < 1 or w == math.huge then
		w = 320
	end
	w = math.max(58, w - 24)
	-- Pass 61: a rank label with its count needs about 69 px, so narrow phones use fewer wider cells.
	local minTouch = 58
	local minLabel = 69
	local cols = math.max(1, math.min(n, math.floor((w + 6) / (minLabel + 6))))
	local cellW = math.floor((w - 6 * (cols - 1)) / cols)
	local rows = math.ceil(n / cols)
	local barH = rows * 44 + (rows - 1) * 6
	return { cols = cols, cellW = cellW, rows = rows, barH = barH }
end
CardArt.filterLayoutMetrics = filterLayoutMetrics

local function scrollClamp(value, contentH, viewH)
	local y = tonumber(value) or 0
	if y ~= y or y == math.huge or y == -math.huge then
		y = 0
	end
	local content = tonumber(contentH) or 0
	local view = tonumber(viewH) or 0
	if content ~= content or content < 0 or content == math.huge then content = 0 end
	if view ~= view or view < 0 or view == math.huge then view = 0 end
	local maxScroll = math.max(0, content - view)
	return math.max(0, math.min(maxScroll, y))
end
CardArt.scrollClamp = scrollClamp

local function artAssetPath(id)
	if type(id) ~= "string" then
		return ""
	end
	if id == "" or #id > 32 then
		return ""
	end
	if string.match(id, "^[a-z0-9_]+$") == nil then
		return ""
	end
	return "assets/card-art/" .. id .. ".jpg"
end
CardArt.artAssetPath = artAssetPath

local function artAssetPathFor(g)
	if type(g) ~= "table" then
		return ""
	end
	return artAssetPath(g.id)
end
CardArt.artAssetPathFor = artAssetPathFor

local function artImage(g)
	local id = CardArt.artId(g)
	if id <= 0 then
		return ""
	end
	return "rbxassetid://" .. tostring(id)
end
CardArt.artImage = artImage

-- Pass 63: a picture that fails to load is hidden and leaves the drawn portrait and full title visible.
local function hideBrokenPicture(picture)
	if typeof(picture) ~= "Instance" then
		return false
	end
	local ok = pcall(function()
		picture.Visible = false
		picture.ImageTransparency = 1
		picture:SetAttribute("LoadState", "fallback")
	end)
	return ok
end
CardArt.hideBrokenPicture = hideBrokenPicture

local function watchPicture(picture)
	if typeof(picture) ~= "Instance" then
		return false
	end
	-- Pass 77: if a host wired the local drop-in check and the installed file is missing, hide the picture
	-- before pending so the drawn portrait and full title show, the same fallback as a failed load.
	local path = nil
	pcall(function()
		path = picture:GetAttribute("AssetPath")
	end)
	if type(path) == "string" and path ~= "" and type(CardArt.artFileExists) == "function" then
		local okFile, present = pcall(CardArt.artFileExists, path)
		if not okFile or not present then
			hideBrokenPicture(picture)
			return false
		end
	end
	local okMark = pcall(function()
		picture:SetAttribute("LoadState", "pending")
	end)
	if not okMark then
		return false
	end
	task.spawn(function()
		local okLoad = pcall(function()
			local ContentProvider = game:GetService("ContentProvider")
			ContentProvider:PreloadAsync({ picture })
		end)
		if not okLoad then
			hideBrokenPicture(picture)
			return
		end
		local okProp, loaded = pcall(function()
			return picture.IsLoaded
		end)
		if okProp and loaded == false then
			hideBrokenPicture(picture)
			return
		end
		pcall(function()
			picture:SetAttribute("LoadState", "ready")
		end)
	end)
	return true
end
CardArt.watchPicture = watchPicture

local function faceImageOk(): boolean
	local hero = CardArt.HERO
	local data = CardArt.DATA
	if type(hero) ~= "table" or type(data) ~= "table" then
		return false
	end
	if hero.y ~= 2 then
		return false
	end
	if hero.y + hero.h > data.y then
		return false
	end
	if hero.y + hero.h > CardArt.H / 2 then
		return false
	end
	return hero.w == 128 and hero.h == 112 and Enum.ScaleType.Crop ~= nil
end
CardArt.faceImageOk = faceImageOk

-- pass 232: keep the stat line whole on a narrow card; use the short bond form when the full line will not fit
local function statText(level: number, bondPercent: number): string
	if type(level) ~= "number" or level ~= level or level == math.huge or level == -math.huge then
		level = 0
	end
	level = math.max(0, math.min(999, math.floor(level)))
	if type(bondPercent) ~= "number" or bondPercent ~= bondPercent or bondPercent == math.huge or bondPercent == -math.huge then
		bondPercent = 0
	end
	bondPercent = math.max(0, math.min(100, math.floor(bondPercent)))
	local full = string.format("LV %d - BOND %d%%", level, bondPercent)
	local statW = CardArt.HERO_STAT_W or CardArt.STAT.w
	local ok, bounds = pcall(function()
		local TextService = game:GetService("TextService")
		return TextService:GetTextSize(full, CardArt.LINE_SIZE, Enum.Font.BuilderSansExtraBold, Vector2.new(1000, 1000))
	end)
	if ok and typeof(bounds) == "Vector2" and bounds.X <= statW then
		return full
	end
	if level > 99 then
		return string.format("L%d %d%%", level, bondPercent)
	end
	return string.format("LV %d - %d%%", level, bondPercent)
end

CardArt.statText = statText

-- pass 42: shrink a face line through the given sizes until it fits its row; bad sizes or a
-- measurement failure fall back to the smallest size so no label spills out of DATA.
local function fitLineSize(value, width, sizes, font)
	if type(sizes) ~= "table" or #sizes == 0 then
		return CardArt.LINE_SIZE
	end
	local widestAllowed = tonumber(width) or 0
	if widestAllowed ~= widestAllowed or widestAllowed < 1 or widestAllowed == math.huge then
		return sizes[#sizes]
	end
	local safe = safeText(value)
	if safe == "" then
		return sizes[1]
	end
	local ok, picked = pcall(function()
		local TextService = game:GetService("TextService")
		for _, candidate in ipairs(sizes) do
			local bounds = TextService:GetTextSize(safe, candidate, font, Vector2.new(1000, 1000))
			if bounds.X <= widestAllowed + 0.5 then
				return candidate
			end
		end
		return sizes[#sizes]
	end)
	if ok and type(picked) == "number" and picked == picked and picked >= sizes[#sizes] and picked <= sizes[1] then
		return picked
	end
	return sizes[#sizes]
end
CardArt.fitLineSize = fitLineSize

local function finiteNumber(value)
	local n = tonumber(value)
	return n ~= nil and n == n and n ~= math.huge and n ~= -math.huge
end

local function finiteRect(r)
	if type(r) ~= "table" then
		return false
	end
	return finiteNumber(r.x) and finiteNumber(r.y) and finiteNumber(r.w) and finiteNumber(r.h)
end

-- pass 43: the face split keeps the image on top and all text in the lower DATA box
function CardArt.faceSplitOk()
	if type(CardArt.HERO) ~= "table" or type(CardArt.DATA) ~= "table" then
		return false
	end
	if not finiteRect(CardArt.HERO) or not finiteRect(CardArt.DATA) then
		return false
	end
	return CardArt.HERO.x == CardArt.DATA.x
		and CardArt.HERO.w == CardArt.DATA.w
		and CardArt.DATA.y == CardArt.HERO.y + CardArt.HERO.h
		and CardArt.HERO.h >= CardArt.DATA.h
		and CardArt.DATA.y - (CardArt.HERO.y + CardArt.HERO.h) == 0
end

function CardArt.faceRowsFit()
	if type(CardArt.FACE_ROWS) ~= "table" or type(CardArt.DATA) ~= "table" then
		return false
	end
	local rows = CardArt.FACE_ROWS
	local seen = {}
	for i, row in ipairs(rows) do
		if type(row) ~= "table" then
			return false
		end
		if type(row.name) ~= "string" or row.name == "" or seen[row.name] then
			return false
		end
		seen[row.name] = true
		local x, y, w, h = tonumber(row.x), tonumber(row.y), tonumber(row.w), tonumber(row.h)
		if not x or not y or not w or not h then
			return false
		end
		if not finiteNumber(row.x) or not finiteNumber(row.y) or not finiteNumber(row.w) or not finiteNumber(row.h) then
			return false
		end
		if w < CardArt.FACE_ROW_MIN or h < CardArt.FACE_ROW_MIN then
			return false
		end
		if x < 0 or y < 0 or x + w > CardArt.DATA.w or y + h > CardArt.DATA.h then
			return false
		end
		for j = i + 1, #rows do
			local other = rows[j]
			if type(other) == "table" then
				local ox, oy, ow, oh = tonumber(other.x), tonumber(other.y), tonumber(other.w), tonumber(other.h)
				if ox and oy and ow and oh then
					local apart = x + w <= ox or ox + ow <= x or y + h <= oy or oy + oh <= y
					if not apart then
						return false
					end
				end
			end
		end
	end
	return true
end

function CardArt.faceBottomSlack()
	if type(CardArt.DATA) ~= "table" or type(CardArt.HERO_STATS) ~= "table" then
		return -1
	end
	local bottom = (tonumber(CardArt.HERO_STATS.y) or 0) + (tonumber(CardArt.HERO_STATS.h) or 0)
	local slack = (tonumber(CardArt.DATA.h) or 0) - bottom
	return math.max(0, slack)
end

function CardArt.faceSlackOk()
	if not finiteRect(CardArt.DATA) or not finiteRect(CardArt.HERO_STATS) then
		return false
	end
	if CardArt.HERO_STATS.w <= 0 or CardArt.HERO_STATS.h <= 0 then
		return false
	end
	local slack = CardArt.DATA.h - (CardArt.HERO_STATS.y + CardArt.HERO_STATS.h)
	return slack >= 2
end

-- pass 5: state bond is 0..100; bad, NaN or infinite values fall to 0 and clamp 0..1
function CardArt.bondFraction(value)
	if type(value) ~= "string" and type(value) ~= "number" then
		return 0
	end
	local raw = tonumber(value) or 0
	if raw ~= raw or raw == math.huge or raw == -math.huge then
		raw = 0
	end
	return math.max(0, math.min(1, raw / 100))
end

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
	t.Text = safeText(value)
	t.Parent = parent
	return t
end

-- The shape token: 10 x 10 at 80, 40, in the art top right. Square for C, circle for B, triangle for A,
-- diamond for S, ring for SS, so a player who cannot see the colour still reads the rank.
local function token(parent, kind, colour)
	local at = frame(parent, "Token", UDim2.fromOffset(CardArt.TOKEN.x, CardArt.TOKEN.y),
		UDim2.fromOffset(CardArt.TOKEN.w, CardArt.TOKEN.h), colour)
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
	if type(opts) ~= "table" then
		opts = {}
	end
	if not g then
		return nil
	end
	if type(g) ~= "table" then
		return nil
	end
	if typeof(parent) ~= "Instance" then
		return nil
	end
	g = CardArt.safeRow(g)
	for _, c in ipairs(parent:GetChildren()) do
		if c:IsA("Frame") or c:IsA("TextLabel") then
			c:Destroy()
		end
	end
	local rarityKey = type(g.rarity) == "string" and g.rarity or "Rough"
	local rank = RANK[rarityKey] or RANK.Rough
	local met = opts.met ~= false
	local word = string.upper(rarityKey)
	if not RANK[rarityKey] then
		word = "ROUGH"
	end
	local displayName = type(g.name) == "string" and g.name or tostring(g.name or "")
	displayName = string.gsub(displayName, "%c+", " ")
	if type(g.name) ~= "string" then
		displayName = ""
	end
	if type(g.name) == "string" and not string.find(displayName, "%S") then
		displayName = type(g.id) == "string" and g.id or ""
	end
	if type(g.name) == "string" and displayName == "" and type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge then
		displayName = tostring(g.id)
	end
	if type(g.name) == "string" and string.match(displayName, "%S") == nil then
		displayName = "?"
	end
	if string.find(displayName, "%S") == nil and (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) then
		displayName = string.gsub(tostring(g.id), "%c+", " ")
	end
	if string.find(displayName, "%S") == nil then
		displayName = "?"
	end
	if string.find(displayName, "%c") then
		displayName = string.gsub(tostring(displayName), "%c+", " ")
		if string.find(displayName, "%S") == nil then
			displayName = "?"
		end
	end
	local zoneName = type(g.zoneName) == "string" and g.zoneName or ""
	zoneName = string.gsub(zoneName, "%c+", " ")
	if not string.find(zoneName, "%S") then
		zoneName = "?"
	end
	local attackName, attackText = abilityParts(g)
	local rawCount = safeNumber(opts.count) or safeNumber(g.level) or 0
	if rawCount ~= rawCount or rawCount == math.huge or rawCount == -math.huge then
		rawCount = 0
	end
	local level = math.max(1, math.floor(rawCount))
	if level > 999 then level = 999 end
	local rawBond = safeNumber(opts.bond) or 0
	if rawBond ~= rawBond or rawBond == math.huge or rawBond == -math.huge then
		rawBond = 0
	end
	rawBond = math.max(0, math.min(1, rawBond))
	local bondPercent = math.floor(rawBond * 100 + 0.5)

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
	root:SetAttribute("ArtMode", CardArt.artMode(g))
	if not met then
		root:SetAttribute("Rank", nil)
		root:SetAttribute("Token", nil)
		root:SetAttribute("Word", nil)
	end
	root.Parent = parent
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, CardArt.RADIUS)
	corner.Parent = root
	local frameGrad = Instance.new("UIGradient")
	frameGrad.Name = "Frame bevel"
	frameGrad.Color = ColorSequence.new(Color3.fromRGB(62, 54, 48), Color3.fromRGB(43, 37, 33))
	frameGrad.Rotation = 90
	frameGrad.Parent = root

	-- 0. the bold stone frame: 2 px rim and a 1 px hairline; one shape for every girl
	local rim = Instance.new("UIStroke")
	rim.Name = "Rim"
	rim.Color = FRAME_RIM
	rim.Thickness = CardArt.FRAME_W
	rim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	rim.Parent = root
	local inner = frame(root, "Frame", UDim2.fromOffset(CardArt.FRAME_W, CardArt.FRAME_W),
		UDim2.fromOffset(CardArt.W - CardArt.FRAME_W * 2, CardArt.H - CardArt.FRAME_W * 2), FRAME)
	inner.BackgroundTransparency = 1
	inner.ZIndex = 1
	local innerLine = Instance.new("UIStroke")
	innerLine.Name = "Frame line"
	innerLine.Color = FRAME_INK
	innerLine.Thickness = 1
	innerLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	innerLine.Parent = inner

	-- the design is 132 x 200: a bigger slot is the same card, and a smaller one never scales the card down.
	-- A card under its design size loses its words, so the floor is 1 and the panel gives two columns instead.
	local scale = Instance.new("UIScale")
	scale.Parent = root
	local function fit()
		local slot = parent.AbsoluteSize
		if slot.X ~= slot.X or slot.Y ~= slot.Y then
			scale.Scale = 1
			return
		end
		if slot.X < 1 or slot.Y < 1 then
			scale.Scale = 1
			return
		end
		if slot.X == math.huge or slot.Y == math.huge then
			scale.Scale = 1
			return
		end
		scale.Scale = math.max(1, math.min(slot.X / CardArt.W, slot.Y / CardArt.H))
		local scaleValue = scale.Scale
		if scaleValue ~= scaleValue or scaleValue == math.huge or scaleValue < 1 then
			scale.Scale = 1
		end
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

	-- 1a. the title bar: 84 x 32 at 6, 6, solid, with a 1 px rule at 6, 37; the name reads at the top
	local titleBar = frame(root, "Title bar", UDim2.fromOffset(CardArt.TITLE_BAR.x, CardArt.TITLE_BAR.y),
		UDim2.fromOffset(CardArt.TITLE_BAR.w, CardArt.TITLE_BAR.h), TITLE_BAR_INK)
	titleBar.ZIndex = 1
	local titleGrad = Instance.new("UIGradient")
	titleGrad.Name = "Title bevel"
	titleGrad.Color = ColorSequence.new(Color3.fromRGB(58, 50, 44), Color3.fromRGB(38, 33, 29))
	titleGrad.Rotation = 90
	titleGrad.Parent = titleBar
	local titleTop = frame(root, "Title highlight", UDim2.fromOffset(CardArt.TITLE_HIGHLIGHT.x, CardArt.TITLE_HIGHLIGHT.y),
		UDim2.fromOffset(CardArt.TITLE_HIGHLIGHT.w, CardArt.TITLE_HIGHLIGHT.h), TITLE_HIGHLIGHT_INK)
	titleTop.ZIndex = 2
	local titleRule = frame(root, "Title rule", UDim2.fromOffset(CardArt.TITLE_RULE.x, CardArt.TITLE_RULE.y),
		UDim2.fromOffset(CardArt.TITLE_RULE.w, CardArt.TITLE_RULE.h), FRAME_RIM)
	titleRule.ZIndex = 2
	local titleRuleCapLeft = frame(root, "Title rule cap left", UDim2.fromOffset(5, 36), UDim2.fromOffset(1, 3), FRAME_RIM)
	titleRuleCapLeft.BackgroundTransparency = 0.5
	titleRuleCapLeft.ZIndex = 4
	local titleRuleCapRight = frame(root, "Title rule cap right", UDim2.fromOffset(90, 36), UDim2.fromOffset(1, 3), FRAME_RIM)
	titleRuleCapRight.BackgroundTransparency = 0.5
	titleRuleCapRight.ZIndex = 4
	local titleBase = frame(root, "Title base", UDim2.fromOffset(6, 38), UDim2.fromOffset(84, 1), FRAME_INK)
	titleBase.BackgroundTransparency = 0.55
	titleBase.ZIndex = 2
	local titleBaseCapLeft = frame(root, "Title base cap left", UDim2.fromOffset(5, 37), UDim2.fromOffset(1, 4), FRAME_RIM)
	titleBaseCapLeft.BackgroundTransparency = 0.55
	titleBaseCapLeft.ZIndex = 4
	local titleBaseCapRight = frame(root, "Title base cap right", UDim2.fromOffset(90, 37), UDim2.fromOffset(1, 4), FRAME_RIM)
	titleBaseCapRight.BackgroundTransparency = 0.55
	titleBaseCapRight.ZIndex = 4
	local titleEnd = frame(root, "Title end", UDim2.fromOffset(89, 7), UDim2.fromOffset(1, 30), FRAME_INK)
	titleEnd.BackgroundTransparency = 0.5
	titleEnd.ZIndex = 2
	local titleStart = frame(root, "Title start", UDim2.fromOffset(6, 7), UDim2.fromOffset(1, 30), FRAME_RIM)
	titleStart.BackgroundTransparency = 0.6
	titleStart.ZIndex = 2
	local titleCap = frame(root, "Title cap", UDim2.fromOffset(10, 7), UDim2.fromOffset(1, 29), FRAME_RIM)
	titleCap.BackgroundTransparency = 0.6
	titleCap.ZIndex = 2
	local titleLip = frame(root, "Title lip", UDim2.fromOffset(8, 7), UDim2.fromOffset(80, 1), Color3.fromRGB(186, 176, 158))
	titleLip.BackgroundTransparency = 0.45
	titleLip.ZIndex = 2
	local titleLipCapLeft = frame(root, "Title lip cap left", UDim2.fromOffset(7, 6), UDim2.fromOffset(1, 3), FRAME_RIM)
	titleLipCapLeft.BackgroundTransparency = 0.5
	titleLipCapLeft.ZIndex = 4
	local titleLipCapRight = frame(root, "Title lip cap right", UDim2.fromOffset(88, 6), UDim2.fromOffset(1, 3), FRAME_RIM)
	titleLipCapRight.BackgroundTransparency = 0.5
	titleLipCapRight.ZIndex = 4
	local titleAccent = frame(root, "Title accent", UDim2.fromOffset(10, 34), UDim2.fromOffset(76, 2), rank.colour)
	titleAccent.BackgroundTransparency = 0.5
	titleAccent.ZIndex = 2
	local titleAccentCapLeft = frame(root, "Title accent cap left", UDim2.fromOffset(9, 33), UDim2.fromOffset(1, 4), FRAME_RIM)
	titleAccentCapLeft.BackgroundTransparency = 0.5
	titleAccentCapLeft.ZIndex = 4
	local titleAccentCapRight = frame(root, "Title accent cap right", UDim2.fromOffset(86, 33), UDim2.fromOffset(1, 4), FRAME_RIM)
	titleAccentCapRight.BackgroundTransparency = 0.5
	titleAccentCapRight.ZIndex = 4
	local namePlate = frame(root, "Name plate", UDim2.fromOffset(8, 9), UDim2.fromOffset(80, 27), INK)
	namePlate.BackgroundTransparency = 0.3
	namePlate.ZIndex = 2
	local namePlateTop = frame(root, "Name plate top", UDim2.fromOffset(10, 10), UDim2.fromOffset(76, 1), Color3.fromRGB(186, 176, 158))
	namePlateTop.BackgroundTransparency = 0.65
	namePlateTop.ZIndex = 4
	local nameInkPlate = frame(root, "Name ink plate", UDim2.fromOffset(10, 11), UDim2.fromOffset(76, 23), INK)
	nameInkPlate.BackgroundTransparency = 0.35
	nameInkPlate.ZIndex = 2
	local namePlateBase = frame(root, "Name plate base", UDim2.fromOffset(10, 34), UDim2.fromOffset(76, 1), FRAME_INK)
	namePlateBase.BackgroundTransparency = 0.5
	namePlateBase.ZIndex = 4
	local namePlateLeft = frame(root, "Name plate left", UDim2.fromOffset(10, 12), UDim2.fromOffset(1, 21), FRAME_RIM)
	namePlateLeft.BackgroundTransparency = 0.65
	namePlateLeft.ZIndex = 4
	local namePlateRight = frame(root, "Name plate right", UDim2.fromOffset(85, 12), UDim2.fromOffset(1, 21), FRAME_RIM)
	namePlateRight.BackgroundTransparency = 0.65
	namePlateRight.ZIndex = 4
	local namePlateCornerLeft = frame(root, "Name plate corner left", UDim2.fromOffset(10, 11), UDim2.fromOffset(1, 1), FRAME_RIM)
	namePlateCornerLeft.BackgroundTransparency = 0.65
	namePlateCornerLeft.ZIndex = 4

	local namePlateCornerRight = frame(root, "Name plate corner right", UDim2.fromOffset(85, 11), UDim2.fromOffset(1, 1), FRAME_RIM)
	namePlateCornerRight.BackgroundTransparency = 0.65
	namePlateCornerRight.ZIndex = 4
	local namePlateBaseCornerLeft = frame(root, "Name plate base corner left", UDim2.fromOffset(10, 33), UDim2.fromOffset(1, 1), FRAME_RIM)
	namePlateBaseCornerLeft.BackgroundTransparency = 0.65
	namePlateBaseCornerLeft.ZIndex = 4
	local namePlateBaseCornerRight = frame(root, "Name plate base corner right", UDim2.fromOffset(85, 33), UDim2.fromOffset(1, 1), FRAME_RIM)
	namePlateBaseCornerRight.BackgroundTransparency = 0.65
	namePlateBaseCornerRight.ZIndex = 4
	local titleEdge = frame(root, "Title edge", UDim2.fromOffset(7, 9), UDim2.fromOffset(3, 26), Color3.fromRGB(186, 176, 158))
	titleEdge.BackgroundTransparency = 0.25
	titleEdge.ZIndex = 3
	local titleEdgeCapTop = frame(root, "Title edge cap top", UDim2.fromOffset(6, 8), UDim2.fromOffset(5, 1), FRAME_RIM)
	titleEdgeCapTop.BackgroundTransparency = 0.4
	titleEdgeCapTop.ZIndex = 4
	local titleEdgeCapBottom = frame(root, "Title edge cap bottom", UDim2.fromOffset(6, 35), UDim2.fromOffset(5, 1), FRAME_RIM)
	titleEdgeCapBottom.BackgroundTransparency = 0.4
	titleEdgeCapBottom.ZIndex = 4
	local nameBar = frame(root, "Name bar", UDim2.fromOffset(8, 33), UDim2.fromOffset(80, 3), rank.colour)
	nameBar.BackgroundTransparency = 0.4
	nameBar.ZIndex = 3
	local nameBarEndLeft = frame(root, "Name bar end left", UDim2.fromOffset(7, 32), UDim2.fromOffset(1, 5), FRAME_RIM)
	nameBarEndLeft.BackgroundTransparency = 0.5
	nameBarEndLeft.ZIndex = 4
	local nameBarEndRight = frame(root, "Name bar end right", UDim2.fromOffset(88, 32), UDim2.fromOffset(1, 5), FRAME_RIM)
	nameBarEndRight.BackgroundTransparency = 0.5
	nameBarEndRight.ZIndex = 4
	local titleFoot = frame(root, "Title foot", UDim2.fromOffset(6, 37), UDim2.fromOffset(84, 2), Color3.fromRGB(186, 176, 158))
	titleFoot.BackgroundTransparency = 0.35
	titleFoot.ZIndex = 3
	-- 2. the art window: 84 x 50 at 6, 40. Her drawn head is always built, and a picture is laid over it, so a
	-- picture that fails to load leaves her face instead of an empty window.
	local art = frame(root, "Art", UDim2.fromOffset(CardArt.PICTURE.x, CardArt.PICTURE.y),
		UDim2.fromOffset(CardArt.PICTURE.w, CardArt.PICTURE.h), clothOf(g))
	art.ClipsDescendants = true
	art.ZIndex = 2
	local artGrad = Instance.new("UIGradient")
	artGrad.Name = "Art depth"
	artGrad.Color = ColorSequence.new(clothOf(g), INK)
	artGrad.Rotation = 90
	artGrad.Parent = art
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
		picture.Image = CardArt.artImage(g)
		picture:SetAttribute("AssetPath", CardArt.artAssetPathFor(g))
		picture.ScaleType = Enum.ScaleType.Crop
		picture.ZIndex = 2
		picture.Parent = root
		CardArt.watchPicture(picture)
	end
	local artInset = frame(art, "Art inset", UDim2.fromOffset(CardArt.ART_INSET.x, CardArt.ART_INSET.y),
		UDim2.fromOffset(CardArt.ART_INSET.w, CardArt.ART_INSET.h), FRAME_INK)
	artInset.BackgroundTransparency = 1
	artInset.ZIndex = 3
	local artInsetLeft = frame(art, "Art inset left", UDim2.fromOffset(3, 3), UDim2.fromOffset(1, 44), FRAME_RIM)
	artInsetLeft.BackgroundTransparency = 0.6
	artInsetLeft.ZIndex = 4
	local artInsetRight = frame(art, "Art inset right", UDim2.fromOffset(80, 3), UDim2.fromOffset(1, 44), FRAME_RIM)
	artInsetRight.BackgroundTransparency = 0.65
	artInsetRight.ZIndex = 4
	local artInsetTop = frame(art, "Art inset top", UDim2.fromOffset(3, 3), UDim2.fromOffset(78, 1), FRAME_RIM)
	artInsetTop.BackgroundTransparency = 0.65
	artInsetTop.ZIndex = 4
	local artInsetBottom = frame(art, "Art inset bottom", UDim2.fromOffset(3, 46), UDim2.fromOffset(78, 1), FRAME_RIM)
	artInsetBottom.BackgroundTransparency = 0.65
	artInsetBottom.ZIndex = 4
	local artInnerCornerTopLeft = frame(art, "Art inner corner top left", UDim2.fromOffset(3, 3), UDim2.fromOffset(2, 2), FRAME_RIM)
	artInnerCornerTopLeft.BackgroundTransparency = 0.6
	artInnerCornerTopLeft.ZIndex = 4
	local artInnerCornerTopRight = frame(art, "Art inner corner top right", UDim2.fromOffset(79, 3), UDim2.fromOffset(2, 2), FRAME_RIM)
	artInnerCornerTopRight.BackgroundTransparency = 0.6
	artInnerCornerTopRight.ZIndex = 4
	local artInnerCornerBottomLeft = frame(art, "Art inner corner bottom left", UDim2.fromOffset(3, 46), UDim2.fromOffset(2, 2), FRAME_RIM)
	artInnerCornerBottomLeft.BackgroundTransparency = 0.6
	artInnerCornerBottomLeft.ZIndex = 4
	local artInnerCornerBottomRight = frame(art, "Art inner corner bottom right", UDim2.fromOffset(79, 46), UDim2.fromOffset(2, 2), FRAME_RIM)
	artInnerCornerBottomRight.BackgroundTransparency = 0.6
	artInnerCornerBottomRight.ZIndex = 4
	local artInsetLine = Instance.new("UIStroke")
	artInsetLine.Name = "Art inset line"
	artInsetLine.Color = FRAME_RIM
	artInsetLine.Thickness = 1
	artInsetLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	artInsetLine.Parent = artInset
	local artFloor = frame(root, "Art floor", UDim2.fromOffset(CardArt.ART_FLOOR.x, CardArt.ART_FLOOR.y),
		UDim2.fromOffset(CardArt.ART_FLOOR.w, CardArt.ART_FLOOR.h), FRAME_INK)
	artFloor.BackgroundTransparency = 0.35
	artFloor.ZIndex = 3
	local artFloorEndLeft = frame(root, "Art floor end left", UDim2.fromOffset(5, 87), UDim2.fromOffset(1, 4), FRAME_RIM)
	artFloorEndLeft.BackgroundTransparency = 0.55
	artFloorEndLeft.ZIndex = 4
	local artFloorEndRight = frame(root, "Art floor end right", UDim2.fromOffset(90, 87), UDim2.fromOffset(1, 4), FRAME_RIM)
	artFloorEndRight.BackgroundTransparency = 0.55
	artFloorEndRight.ZIndex = 4
	local artTop = frame(root, "Art top", UDim2.fromOffset(CardArt.PICTURE.x, CardArt.PICTURE.y),
		UDim2.fromOffset(CardArt.PICTURE.w, 1), FRAME_RIM)
	artTop.BackgroundTransparency = 0.55
	artTop.ZIndex = 3
	local artTopCapLeft = frame(root, "Art top cap left", UDim2.fromOffset(5, 39), UDim2.fromOffset(1, 3), FRAME_RIM)
	artTopCapLeft.BackgroundTransparency = 0.55
	artTopCapLeft.ZIndex = 4
	local artTopCapRight = frame(root, "Art top cap right", UDim2.fromOffset(90, 39), UDim2.fromOffset(1, 3), FRAME_RIM)
	artTopCapRight.BackgroundTransparency = 0.55
	artTopCapRight.ZIndex = 4
	local artBase = frame(root, "Art base", UDim2.fromOffset(6, 89), UDim2.fromOffset(84, 1), FRAME_INK)
	artBase.BackgroundTransparency = 0.55
	artBase.ZIndex = 3
	local artBaseCapLeft = frame(root, "Art base cap left", UDim2.fromOffset(5, 88), UDim2.fromOffset(1, 3), FRAME_RIM)
	artBaseCapLeft.BackgroundTransparency = 0.55
	artBaseCapLeft.ZIndex = 4
	local artBaseCapRight = frame(root, "Art base cap right", UDim2.fromOffset(90, 88), UDim2.fromOffset(1, 3), FRAME_RIM)
	artBaseCapRight.BackgroundTransparency = 0.55
	artBaseCapRight.ZIndex = 4
	local artRankLine = frame(root, "Art rank line", UDim2.fromOffset(6, 88), UDim2.fromOffset(84, 1), rank.colour)
	artRankLine.BackgroundTransparency = 0.5
	artRankLine.ZIndex = 4
	local artRankLineCapLeft = frame(root, "Art rank line cap left", UDim2.fromOffset(5, 87), UDim2.fromOffset(1, 3), FRAME_RIM)
	artRankLineCapLeft.BackgroundTransparency = 0.5
	artRankLineCapLeft.ZIndex = 5
	local artRankLineCapRight = frame(root, "Art rank line cap right", UDim2.fromOffset(90, 87), UDim2.fromOffset(1, 3), FRAME_RIM)
	artRankLineCapRight.BackgroundTransparency = 0.5
	artRankLineCapRight.ZIndex = 5
	local artHeader = frame(root, "Art header", UDim2.fromOffset(6, 40), UDim2.fromOffset(84, 4), INK)
	artHeader.BackgroundTransparency = 0.5
	artHeader.ZIndex = 4
	local artHeaderEndLeft = frame(root, "Art header end left", UDim2.fromOffset(5, 39), UDim2.fromOffset(1, 6), FRAME_RIM)
	artHeaderEndLeft.BackgroundTransparency = 0.5
	artHeaderEndLeft.ZIndex = 5
	local artHeaderEndRight = frame(root, "Art header end right", UDim2.fromOffset(90, 39), UDim2.fromOffset(1, 6), FRAME_RIM)
	artHeaderEndRight.BackgroundTransparency = 0.5
	artHeaderEndRight.ZIndex = 5
	local artFootBand = frame(root, "Art foot band", UDim2.fromOffset(6, 85), UDim2.fromOffset(84, 4), INK)
	artFootBand.BackgroundTransparency = 0.45
	artFootBand.ZIndex = 4
	local artFootBandEndLeft = frame(root, "Art foot band end left", UDim2.fromOffset(5, 84), UDim2.fromOffset(1, 6), FRAME_RIM)
	artFootBandEndLeft.BackgroundTransparency = 0.5
	artFootBandEndLeft.ZIndex = 5
	local artFootBandEndRight = frame(root, "Art foot band end right", UDim2.fromOffset(90, 84), UDim2.fromOffset(1, 6), FRAME_RIM)
	artFootBandEndRight.BackgroundTransparency = 0.5
	artFootBandEndRight.ZIndex = 5
	local tokenBacking = frame(root, "Token backing", UDim2.fromOffset(74, 35), UDim2.fromOffset(18, 18), INK)
	tokenBacking.BackgroundTransparency = 0.2
	tokenBacking.ZIndex = 2
	local tokenBackingCorner = Instance.new("UICorner")
	tokenBackingCorner.CornerRadius = UDim.new(1, 0)
	tokenBackingCorner.Parent = tokenBacking

	-- pass 11: four static picture-frame corner brackets inside the art window, like a TCG art border
	for _, bracket in ipairs({
		{ 8, 42, 5, 1 }, { 8, 42, 1, 5 },
		{ 83, 42, 5, 1 }, { 87, 42, 1, 5 },
		{ 8, 87, 5, 1 }, { 8, 83, 1, 5 },
		{ 83, 87, 5, 1 }, { 87, 83, 1, 5 },
	}) do
		local cornerMark = frame(root, "Art corner", UDim2.fromOffset(bracket[1], bracket[2]),
			UDim2.fromOffset(bracket[3], bracket[4]), FRAME_RIM)
		cornerMark.BackgroundTransparency = 0.35
		cornerMark.ZIndex = 4
	end
	for _, bracket in ipairs({
		{ 11, 45, 8, 2 }, { 11, 45, 2, 8 },
		{ 77, 45, 8, 2 }, { 85, 45, 2, 8 },
		{ 11, 83, 8, 2 }, { 11, 77, 2, 8 },
		{ 77, 83, 8, 2 }, { 85, 77, 2, 8 },
	}) do
		local artBracket = frame(root, "Art bracket", UDim2.fromOffset(bracket[1], bracket[2]),
			UDim2.fromOffset(bracket[3], bracket[4]), Color3.fromRGB(186, 176, 158))
		artBracket.BackgroundTransparency = 0.45
		artBracket.ZIndex = 4
	end

	-- 2b. the rarity strip: 84 x 14 at 6, 91, solid, between the art window and the text box
	local rarityStrip = frame(root, "Rarity strip", UDim2.fromOffset(CardArt.RARITY_BAR.x, CardArt.RARITY_BAR.y),
		UDim2.fromOffset(CardArt.RARITY_BAR.w, CardArt.RARITY_BAR.h), RARITY_BAR_INK)
	rarityStrip.ZIndex = 1
	local rarityGrad = Instance.new("UIGradient")
	rarityGrad.Name = "Rarity bevel"
	rarityGrad.Color = ColorSequence.new(Color3.fromRGB(32, 28, 25), Color3.fromRGB(20, 18, 16))
	rarityGrad.Rotation = 0
	rarityGrad.Parent = rarityStrip
	local rarityEdge = frame(root, "Rarity edge", UDim2.fromOffset(CardArt.RARITY_EDGE.x, CardArt.RARITY_EDGE.y),
		UDim2.fromOffset(CardArt.RARITY_EDGE.w, CardArt.RARITY_EDGE.h), FRAME_INK)
	rarityEdge.ZIndex = 2
	local rarityStart = frame(root, "Rarity start", UDim2.fromOffset(6, 92), UDim2.fromOffset(1, 12), FRAME_RIM)
	rarityStart.BackgroundTransparency = 0.55
	rarityStart.ZIndex = 4
	local rarityLip = frame(root, "Rarity lip", UDim2.fromOffset(6, 103), UDim2.fromOffset(84, 1), FRAME_RIM)
	rarityLip.BackgroundTransparency = 0.6
	rarityLip.ZIndex = 4
	local rarityEnd = frame(root, "Rarity end", UDim2.fromOffset(89, 92), UDim2.fromOffset(1, 12), FRAME_INK)
	rarityEnd.BackgroundTransparency = 0.5
	rarityEnd.ZIndex = 4
	local rarityTopRail = frame(root, "Rarity top rail", UDim2.fromOffset(7, 92), UDim2.fromOffset(82, 1), Color3.fromRGB(186, 176, 158))
	rarityTopRail.BackgroundTransparency = 0.55
	rarityTopRail.ZIndex = 4
	local rarityBaseRail = frame(root, "Rarity base rail", UDim2.fromOffset(7, 103), UDim2.fromOffset(82, 1), Color3.fromRGB(186, 176, 158))
	rarityBaseRail.BackgroundTransparency = 0.45
	rarityBaseRail.ZIndex = 5
	local tierPlate = frame(root, "Tier plate", UDim2.fromOffset(10, 92), UDim2.fromOffset(58, 12), INK)
	tierPlate.BackgroundTransparency = 0.35
	tierPlate.ZIndex = 4
	local tierInkPlate = frame(root, "Tier ink plate", UDim2.fromOffset(11, 93), UDim2.fromOffset(56, 10), INK)
	tierInkPlate.BackgroundTransparency = 0.3
	tierInkPlate.ZIndex = 5
	local tierInkPlateRailLeft = frame(tierInkPlate, "Tier ink plate rail left", UDim2.fromScale(0.02, 0.15), UDim2.fromScale(0.02, 0.70), FRAME_RIM)
	tierInkPlateRailLeft.BackgroundTransparency = 0.65
	tierInkPlateRailLeft.ZIndex = 6
	local tierInkPlateRailRight = frame(tierInkPlate, "Tier ink plate rail right", UDim2.fromScale(0.96, 0.15), UDim2.fromScale(0.02, 0.70), FRAME_RIM)
	tierInkPlateRailRight.BackgroundTransparency = 0.65
	tierInkPlateRailRight.ZIndex = 6
	local tierInkPlateRailCapTopLeft = frame(tierInkPlate, "Tier ink plate rail cap top left", UDim2.fromScale(0.02, 0.11), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	tierInkPlateRailCapTopLeft.BackgroundTransparency = 0.65
	tierInkPlateRailCapTopLeft.ZIndex = 6
	local tierInkPlateRailCapTopRight = frame(tierInkPlate, "Tier ink plate rail cap top right", UDim2.fromScale(0.96, 0.11), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	tierInkPlateRailCapTopRight.BackgroundTransparency = 0.65
	tierInkPlateRailCapTopRight.ZIndex = 6
	local tierInkPlateRailFootLeft = frame(tierInkPlate, "Tier ink plate rail foot left", UDim2.fromScale(0.02, 0.85), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	tierInkPlateRailFootLeft.BackgroundTransparency = 0.65
	tierInkPlateRailFootLeft.ZIndex = 6
	local tierInkPlateRailFootRight = frame(tierInkPlate, "Tier ink plate rail foot right", UDim2.fromScale(0.96, 0.85), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	tierInkPlateRailFootRight.BackgroundTransparency = 0.65
	tierInkPlateRailFootRight.ZIndex = 6
	local rarityStrap = frame(root, "Rarity strap", UDim2.fromOffset(6, 91), UDim2.fromOffset(84, 3), rank.colour)
	rarityStrap.BackgroundTransparency = 0.55
	rarityStrap.ZIndex = 3
	local rarityStrapEndLeft = frame(root, "Rarity strap end left", UDim2.fromOffset(5, 91), UDim2.fromOffset(1, 3), FRAME_RIM)
	rarityStrapEndLeft.BackgroundTransparency = 0.5
	rarityStrapEndLeft.ZIndex = 4
	local rarityStrapEndRight = frame(root, "Rarity strap end right", UDim2.fromOffset(90, 91), UDim2.fromOffset(1, 3), FRAME_RIM)
	rarityStrapEndRight.BackgroundTransparency = 0.5
	rarityStrapEndRight.ZIndex = 4
	local tierUnderline = frame(root, "Tier underline", UDim2.fromOffset(10, 102), UDim2.fromOffset(76, 2), rank.colour)
	tierUnderline.BackgroundTransparency = 0.35
	tierUnderline.ZIndex = 4
	local tierUnderlineCapLeft = frame(root, "Tier underline cap left", UDim2.fromOffset(9, 101), UDim2.fromOffset(1, 4), FRAME_RIM)
	tierUnderlineCapLeft.BackgroundTransparency = 0.5
	tierUnderlineCapLeft.ZIndex = 5
	local tierUnderlineCapRight = frame(root, "Tier underline cap right", UDim2.fromOffset(86, 101), UDim2.fromOffset(1, 4), FRAME_RIM)
	tierUnderlineCapRight.BackgroundTransparency = 0.5
	tierUnderlineCapRight.ZIndex = 5

	-- 2c. the framed text box: 84 x 28 at 6, 106, 1 px border, down to the inner bottom pad
	local textBox = frame(root, "Text box", UDim2.fromOffset(CardArt.TEXT_BOX.x, CardArt.TEXT_BOX.y),
		UDim2.fromOffset(CardArt.TEXT_BOX.w, CardArt.TEXT_BOX.h), TEXT_BOX_INK)
	textBox.ZIndex = 1
	local textBoxEdge = Instance.new("UIStroke")
	textBoxEdge.Name = "Text box edge"
	textBoxEdge.Color = FRAME_RIM
	textBoxEdge.Thickness = 1
	textBoxEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	textBoxEdge.Parent = textBox
	local textBoxTop = frame(root, "Text box top", UDim2.fromOffset(10, 107), UDim2.fromOffset(76, 1), Color3.fromRGB(186, 176, 158))
	textBoxTop.BackgroundTransparency = 0.6
	textBoxTop.ZIndex = 4
	local textBoxTopCornerLeft = frame(root, "Text box top corner left", UDim2.fromOffset(8, 107), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	textBoxTopCornerLeft.BackgroundTransparency = 0.6
	textBoxTopCornerLeft.ZIndex = 4

	local textBoxTopCornerRight = frame(root, "Text box top corner right", UDim2.fromOffset(86, 107), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	textBoxTopCornerRight.BackgroundTransparency = 0.6
	textBoxTopCornerRight.ZIndex = 4
	local textBoxSide = frame(root, "Text box side", UDim2.fromOffset(8, 108), UDim2.fromOffset(1, 24), FRAME_RIM)
	textBoxSide.BackgroundTransparency = 0.55
	textBoxSide.ZIndex = 4
	local textBoxRight = frame(root, "Text box right", UDim2.fromOffset(87, 108), UDim2.fromOffset(1, 24), FRAME_RIM)
	textBoxRight.BackgroundTransparency = 0.55
	textBoxRight.ZIndex = 4
	local textBoxRightRail = frame(root, "Text box right rail", UDim2.fromOffset(88, 110), UDim2.fromOffset(2, 20), Color3.fromRGB(186, 176, 158))
	textBoxRightRail.BackgroundTransparency = 0.5
	textBoxRightRail.ZIndex = 4
	local textBoxRightRailFoot = frame(root, "Text box right rail foot", UDim2.fromOffset(88, 130), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	textBoxRightRailFoot.BackgroundTransparency = 0.5
	textBoxRightRailFoot.ZIndex = 4
local textBoxRightCapTop = Instance.new("Frame")
textBoxRightCapTop.Name = "Text box right cap top"
textBoxRightCapTop.Position = UDim2.fromOffset(88, 108)
textBoxRightCapTop.Size = UDim2.fromOffset(2, 2)
textBoxRightCapTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
textBoxRightCapTop.BackgroundTransparency = 0.6
textBoxRightCapTop.BorderSizePixel = 0
textBoxRightCapTop.ZIndex = 4
textBoxRightCapTop.Parent = root
	local textBoxRail = frame(root, "Text box rail", UDim2.fromOffset(7, 110), UDim2.fromOffset(2, 20), Color3.fromRGB(186, 176, 158))
	textBoxRail.BackgroundTransparency = 0.5
	textBoxRail.ZIndex = 4
	local textBoxRailFoot = frame(root, "Text box rail foot", UDim2.fromOffset(7, 130), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	textBoxRailFoot.BackgroundTransparency = 0.5
	textBoxRailFoot.ZIndex = 4
	local textBoxBase = frame(root, "Text box base", UDim2.fromOffset(10, 131), UDim2.fromOffset(76, 1), FRAME_INK)
	textBoxBase.BackgroundTransparency = 0.5
	textBoxBase.ZIndex = 4
	local textBoxBaseCornerLeft = frame(root, "Text box base corner left", UDim2.fromOffset(8, 131), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	textBoxBaseCornerLeft.BackgroundTransparency = 0.6
	textBoxBaseCornerLeft.ZIndex = 4
	local textBoxBaseCornerRight = frame(root, "Text box base corner right", UDim2.fromOffset(86, 131), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	textBoxBaseCornerRight.BackgroundTransparency = 0.6
	textBoxBaseCornerRight.ZIndex = 4
	local abilityPlate = frame(root, "Ability plate", UDim2.fromOffset(11, 108), UDim2.fromOffset(74, 11), INK)
	abilityPlate.BackgroundTransparency = 0.4
	abilityPlate.ZIndex = 4
	local abilityPlateRailLeft = frame(abilityPlate, "Ability plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	abilityPlateRailLeft.BackgroundTransparency = 0.65
	abilityPlateRailLeft.ZIndex = 5
	local abilityPlateRailRight = frame(abilityPlate, "Ability plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	abilityPlateRailRight.BackgroundTransparency = 0.65
	abilityPlateRailRight.ZIndex = 5
	local abilityPlateRailFootLeft = frame(abilityPlate, "Ability plate rail foot left", UDim2.fromScale(0.02, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	abilityPlateRailFootLeft.BackgroundTransparency = 0.65
	abilityPlateRailFootLeft.ZIndex = 5
	local abilityPlateRailFootRight = frame(abilityPlate, "Ability plate rail foot right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	abilityPlateRailFootRight.BackgroundTransparency = 0.65
	abilityPlateRailFootRight.ZIndex = 5
	local abilityRule = frame(root, "Ability rule bold", UDim2.fromOffset(10, 120), UDim2.fromOffset(76, 2), Color3.fromRGB(186, 176, 158))
	abilityRule.BackgroundTransparency = 0.35
	abilityRule.ZIndex = 5
	local abilityRuleCapLeft = frame(abilityRule, "Ability rule cap left", UDim2.fromOffset(0, -1), UDim2.fromOffset(2, 4), Color3.fromRGB(186, 176, 158))
	abilityRuleCapLeft.BackgroundTransparency = 0.55
	abilityRuleCapLeft.ZIndex = 5
	local abilityRuleCapRight = frame(abilityRule, "Ability rule cap right", UDim2.new(1, -2, 0, -1), UDim2.fromOffset(2, 4), Color3.fromRGB(186, 176, 158))
	abilityRuleCapRight.BackgroundTransparency = 0.55
	abilityRuleCapRight.ZIndex = 5
	local textRule = frame(root, "Text rule", UDim2.fromOffset(CardArt.TEXT_RULE.x, CardArt.TEXT_RULE.y),
		UDim2.fromOffset(CardArt.TEXT_RULE.w, CardArt.TEXT_RULE.h), FRAME_INK)
	textRule.ZIndex = 4
	local statUnderline = frame(root, "Stat underline", UDim2.fromOffset(10, 132), UDim2.fromOffset(76, 2), rank.colour)
	statUnderline.BackgroundTransparency = 0.4
	statUnderline.ZIndex = 4
	local statUnderlineCapLeft = frame(root, "Stat underline cap left", UDim2.fromOffset(9, 131), UDim2.fromOffset(1, 4), FRAME_RIM)
	statUnderlineCapLeft.BackgroundTransparency = 0.5
	statUnderlineCapLeft.ZIndex = 5
	local statUnderlineCapRight = frame(root, "Stat underline cap right", UDim2.fromOffset(86, 131), UDim2.fromOffset(1, 4), FRAME_RIM)
	statUnderlineCapRight.BackgroundTransparency = 0.5
	statUnderlineCapRight.ZIndex = 5
	local statPlate = frame(root, "Stat plate", UDim2.fromOffset(11, 122), UDim2.fromOffset(74, 11), INK)
	statPlate.BackgroundTransparency = 0.4
	statPlate.ZIndex = 4
	local statPlateRailLeft = frame(statPlate, "Stat plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	statPlateRailLeft.BackgroundTransparency = 0.65
	statPlateRailLeft.ZIndex = 5
	local statPlateRailRight = frame(statPlate, "Stat plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	statPlateRailRight.BackgroundTransparency = 0.65
	statPlateRailRight.ZIndex = 5
	local statPlateRailCapTopLeft = frame(statPlate, "Stat plate rail cap top left", UDim2.fromScale(0.02, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	statPlateRailCapTopLeft.BackgroundTransparency = 0.65
	statPlateRailCapTopLeft.ZIndex = 5
	local statPlateRailCapTopRight = frame(statPlate, "Stat plate rail cap top right", UDim2.fromScale(0.96, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	statPlateRailCapTopRight.BackgroundTransparency = 0.65
	statPlateRailCapTopRight.ZIndex = 5
	local statPlateRailFootLeft = frame(statPlate, "Stat plate rail foot left", UDim2.fromScale(0.02, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	statPlateRailFootLeft.BackgroundTransparency = 0.65
	statPlateRailFootLeft.ZIndex = 5
	local statPlateRailFootRight = frame(statPlate, "Stat plate rail foot right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	statPlateRailFootRight.BackgroundTransparency = 0.65
	statPlateRailFootRight.ZIndex = 5
	local frameFoot = frame(root, "Frame foot", UDim2.fromOffset(CardArt.FRAME_FOOT.x, CardArt.FRAME_FOOT.y),
		UDim2.fromOffset(CardArt.FRAME_FOOT.w, CardArt.FRAME_FOOT.h), FRAME_INK)
	frameFoot.ZIndex = 2
	local frameBase = frame(root, "Frame base", UDim2.fromOffset(6, 136), UDim2.fromOffset(84, 1), FRAME_RIM)
	frameBase.BackgroundTransparency = 0.65
	frameBase.ZIndex = 2
	local frameBaseEdge = frame(root, "Frame base edge", UDim2.fromOffset(6, 137), UDim2.fromOffset(84, 1), FRAME_INK)
	frameBaseEdge.BackgroundTransparency = 0.5
	frameBaseEdge.ZIndex = 2
	local frameBaseBar = frame(root, "Frame base bar", UDim2.fromOffset(6, 136), UDim2.fromOffset(84, 2), Color3.fromRGB(186, 176, 158))
	frameBaseBar.BackgroundTransparency = 0.3
	frameBaseBar.ZIndex = 3
	local frameBaseBarCapLeft = frame(root, "Frame base bar cap left", UDim2.fromOffset(5, 135), UDim2.fromOffset(1, 4), FRAME_RIM)
	frameBaseBarCapLeft.BackgroundTransparency = 0.5
	frameBaseBarCapLeft.ZIndex = 4
	local frameBaseBarCapRight = frame(root, "Frame base bar cap right", UDim2.fromOffset(90, 135), UDim2.fromOffset(1, 4), FRAME_RIM)
	frameBaseBarCapRight.BackgroundTransparency = 0.5
	frameBaseBarCapRight.ZIndex = 4
	local frameSide = frame(root, "Frame side", UDim2.fromOffset(93, 6), UDim2.fromOffset(1, 128), FRAME_RIM)
	frameSide.BackgroundTransparency = 0.65
	frameSide.ZIndex = 2
	local frameTop = frame(root, "Frame top", UDim2.fromOffset(2, 2), UDim2.fromOffset(92, 1), FRAME_RIM)
	frameTop.BackgroundTransparency = 0.7
	frameTop.ZIndex = 2
	local frameLeft = frame(root, "Frame left", UDim2.fromOffset(2, 6), UDim2.fromOffset(1, 128), FRAME_RIM)
	frameLeft.BackgroundTransparency = 0.7
	frameLeft.ZIndex = 2
	for _, cap in ipairs({
		{ 3, 3, 4, 1 }, { 3, 3, 1, 4 },
		{ 89, 3, 4, 1 }, { 92, 3, 1, 4 },
		{ 3, 134, 4, 1 }, { 3, 130, 1, 4 },
		{ 89, 134, 4, 1 }, { 92, 130, 1, 4 },
	}) do
		local frameCorner = frame(root, "Frame corner", UDim2.fromOffset(cap[1], cap[2]),
			UDim2.fromOffset(cap[3], cap[4]), FRAME_RIM)
		frameCorner.BackgroundTransparency = 0.45
		frameCorner.ZIndex = 2
	end
	for _, bracket in ipairs({
		{ 3, 3, 12, 2 }, { 3, 3, 2, 12 },
		{ 81, 3, 12, 2 }, { 91, 3, 2, 12 },
		{ 3, 135, 12, 2 }, { 3, 125, 2, 12 },
		{ 81, 135, 12, 2 }, { 91, 125, 2, 12 },
	}) do
		local frameBracket = frame(root, "Frame bracket", UDim2.fromOffset(bracket[1], bracket[2]),
			UDim2.fromOffset(bracket[3], bracket[4]), Color3.fromRGB(186, 176, 158))
		frameBracket.BackgroundTransparency = 0.45
		frameBracket.ZIndex = 2
	end
	local frameRailLeft = frame(root, "Frame rail left", UDim2.fromOffset(3, 15), UDim2.fromOffset(2, 110), Color3.fromRGB(186, 176, 158))
	frameRailLeft.BackgroundTransparency = 0.65
	frameRailLeft.ZIndex = 2
	local frameRailRight = frame(root, "Frame rail right", UDim2.fromOffset(91, 15), UDim2.fromOffset(2, 110), Color3.fromRGB(186, 176, 158))
	frameRailRight.BackgroundTransparency = 0.65
	frameRailRight.ZIndex = 2
	local frameRailFootLeft = frame(root, "Frame rail foot left", UDim2.fromOffset(3, 125), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	frameRailFootLeft.BackgroundTransparency = 0.65
	frameRailFootLeft.ZIndex = 2
	local frameRailFootRight = frame(root, "Frame rail foot right", UDim2.fromOffset(91, 125), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))
	frameRailFootRight.BackgroundTransparency = 0.65
	frameRailFootRight.ZIndex = 2
	local frameTopLip = frame(root, "Frame top lip", UDim2.fromOffset(15, 4), UDim2.fromOffset(66, 1), Color3.fromRGB(186, 176, 158))
	frameTopLip.BackgroundTransparency = 0.5
	frameTopLip.ZIndex = 2
	local frameTopLipCapLeft = frame(root, "Frame top lip cap left", UDim2.fromOffset(14, 3), UDim2.fromOffset(1, 3), FRAME_RIM)
	frameTopLipCapLeft.BackgroundTransparency = 0.5
	frameTopLipCapLeft.ZIndex = 2
	local frameTopLipCapRight = frame(root, "Frame top lip cap right", UDim2.fromOffset(81, 3), UDim2.fromOffset(1, 3), FRAME_RIM)
	frameTopLipCapRight.BackgroundTransparency = 0.5
	frameTopLipCapRight.ZIndex = 2

	-- 2d. one static 1 px shine line in the rank colour, on the top edge of the strip: quiet, no tween
	local shine = frame(root, "Rarity shine", UDim2.fromOffset(CardArt.SHINE.x, CardArt.SHINE.y),
		UDim2.fromOffset(CardArt.SHINE.w, CardArt.SHINE.h), rank.colour)
	shine.BackgroundTransparency = 0.35
	shine.ZIndex = 4
	local sheen = frame(root, "Rarity sheen", UDim2.fromOffset(CardArt.SHINE_TIP.x, CardArt.SHINE_TIP.y),
		UDim2.fromOffset(CardArt.SHINE_TIP.w, CardArt.SHINE_TIP.h), rank.colour)
	sheen.BackgroundTransparency = 0.55
	sheen.ZIndex = 4
	local notch = frame(root, "Rarity notch", UDim2.fromOffset(CardArt.SHINE_NOTCH.x, CardArt.SHINE_NOTCH.y),
		UDim2.fromOffset(CardArt.SHINE_NOTCH.w, CardArt.SHINE_NOTCH.h), rank.colour)
	notch.BackgroundTransparency = 0.55
	notch.ZIndex = 4

	-- 3. the rarity edge band: 3 x 128 at 6, 6, full inner height inside the padding
	local band = frame(root, "Band", UDim2.fromOffset(CardArt.BAND.x, CardArt.BAND.y),
		UDim2.fromOffset(CardArt.BAND.w, CardArt.BAND.h), rank.colour)
	band.ZIndex = 3
	local bandCap = frame(root, "Band top cap", UDim2.fromOffset(CardArt.BAND.x, CardArt.BAND.y), UDim2.fromOffset(CardArt.BAND.w, 1), rank.colour)
	bandCap.BackgroundTransparency = 0.4
	bandCap.ZIndex = 4
	local bandFoot = frame(root, "Band foot", UDim2.fromOffset(CardArt.BAND_FOOT.x, CardArt.BAND_FOOT.y),
		UDim2.fromOffset(CardArt.BAND_FOOT.w, CardArt.BAND_FOOT.h), rank.colour)
	bandFoot.BackgroundTransparency = 0.45
	bandFoot.ZIndex = 4
	local bandRule = frame(root, "Band rule", UDim2.fromOffset(9, 6), UDim2.fromOffset(1, 128), FRAME_INK)
	bandRule.BackgroundTransparency = 0.6
	bandRule.ZIndex = 3
	local bandRuleCapTop = frame(root, "Band rule cap top", UDim2.fromOffset(8, 5), UDim2.fromOffset(3, 1), FRAME_RIM)
	bandRuleCapTop.BackgroundTransparency = 0.55
	bandRuleCapTop.ZIndex = 4
	local bandRuleCapBottom = frame(root, "Band rule cap bottom", UDim2.fromOffset(8, 134), UDim2.fromOffset(3, 1), FRAME_RIM)
	bandRuleCapBottom.BackgroundTransparency = 0.55
	bandRuleCapBottom.ZIndex = 4
	local bandLip = frame(root, "Band lip", UDim2.fromOffset(8, 6), UDim2.fromOffset(1, 128), Color3.fromRGB(186, 176, 158))
	bandLip.BackgroundTransparency = 0.4
	bandLip.ZIndex = 4
	local bandLipCapTop = frame(root, "Band lip cap top", UDim2.fromOffset(7, 5), UDim2.fromOffset(3, 1), FRAME_RIM)
	bandLipCapTop.BackgroundTransparency = 0.4
	bandLipCapTop.ZIndex = 5
	local bandLipCapBottom = frame(root, "Band lip cap bottom", UDim2.fromOffset(7, 134), UDim2.fromOffset(3, 1), FRAME_RIM)
	bandLipCapBottom.BackgroundTransparency = 0.4
	bandLipCapBottom.ZIndex = 5

	-- 4. the shape token in the top right corner of the art, on a dark round medallion plate
	local tokenPlate = frame(root, "Token plate", UDim2.fromOffset(CardArt.TOKEN_PLATE.x, CardArt.TOKEN_PLATE.y),
		UDim2.fromOffset(CardArt.TOKEN_PLATE.w, CardArt.TOKEN_PLATE.h), TITLE_BAR_INK)
	tokenPlate.ZIndex = 3
	local plateCorner = Instance.new("UICorner")
	plateCorner.CornerRadius = UDim.new(1, 0)
	plateCorner.Parent = tokenPlate
	local plateEdge = Instance.new("UIStroke")
	plateEdge.Name = "Plate edge"
	plateEdge.Color = FRAME_RIM
	plateEdge.Thickness = 1
	plateEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	plateEdge.Parent = tokenPlate
	local plateRing = frame(tokenPlate, "Plate ring", UDim2.fromOffset(2, 2), UDim2.fromOffset(10, 10), INK)
	plateRing.BackgroundTransparency = 1
	plateRing.ZIndex = 4
	local plateRingLine = Instance.new("UIStroke")
	plateRingLine.Color = rank.colour
	plateRingLine.Thickness = 1
	plateRingLine.Transparency = 0.65
	plateRingLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	plateRingLine.Parent = plateRing
	local plateTop = frame(tokenPlate, "Plate top", UDim2.fromOffset(3, 2), UDim2.fromOffset(8, 1), TITLE_HIGHLIGHT_INK)
	plateTop.BackgroundTransparency = 0.55
	plateTop.ZIndex = 5
	local plateLeft = frame(tokenPlate, "Token plate left", UDim2.fromOffset(2, 4), UDim2.fromOffset(1, 6), FRAME_RIM)
	plateLeft.BackgroundTransparency = 0.6
	plateLeft.ZIndex = 5
	local plateRight = frame(tokenPlate, "Token plate right", UDim2.fromOffset(11, 4), UDim2.fromOffset(1, 6), FRAME_RIM)
	plateRight.BackgroundTransparency = 0.6
	plateRight.ZIndex = 5
	local plateBase = frame(tokenPlate, "Plate base", UDim2.fromOffset(3, 11), UDim2.fromOffset(8, 1), FRAME_INK)
	plateBase.BackgroundTransparency = 0.55
	plateBase.ZIndex = 5
	local plateFootRail = frame(tokenPlate, "Token plate foot rail", UDim2.fromOffset(3, 10), UDim2.fromOffset(8, 1), FRAME_RIM)
	plateFootRail.BackgroundTransparency = 0.6
	plateFootRail.ZIndex = 5
	local plateCornerTopLeft = frame(tokenPlate, "Token plate corner top left", UDim2.fromOffset(2, 3), UDim2.fromOffset(1, 1), FRAME_RIM)
	plateCornerTopLeft.BackgroundTransparency = 0.6
	plateCornerTopLeft.ZIndex = 5
	local plateCornerTopRight = frame(tokenPlate, "Token plate corner top right", UDim2.fromOffset(11, 3), UDim2.fromOffset(1, 1), FRAME_RIM)
	plateCornerTopRight.BackgroundTransparency = 0.6
	plateCornerTopRight.ZIndex = 5
	local plateCornerBottomLeft = frame(tokenPlate, "Token plate corner bottom left", UDim2.fromOffset(2, 10), UDim2.fromOffset(1, 1), FRAME_RIM)
	plateCornerBottomLeft.BackgroundTransparency = 0.6
	plateCornerBottomLeft.ZIndex = 5
	local plateCornerBottomRight = frame(tokenPlate, "Token plate corner bottom right", UDim2.fromOffset(11, 10), UDim2.fromOffset(1, 1), FRAME_RIM)
	plateCornerBottomRight.BackgroundTransparency = 0.6
	plateCornerBottomRight.ZIndex = 5
	token(root, rank.token, rank.colour)

	-- 5. her name: BuilderSansBold at the measured size, wrapped to two lines, never cut
	local nameLabel = line(root, "Name", CardArt.NAME.x, CardArt.NAME.y, CardArt.NAME.w, CardArt.NAME.h,
		getNameSize(displayName), Enum.Font.BuilderSansBold, PAPER, displayName)
	nameLabel.TextWrapped = true
	nameLabel.TextTruncate = Enum.TextTruncate.None
	nameLabel.TextYAlignment = Enum.TextYAlignment.Center
	-- pass 232: a quiet dark stroke keeps thin letters crisp on phones
	nameLabel.TextStrokeColor3 = TITLE_BAR_INK
	nameLabel.TextStrokeTransparency = 0.6
	nameLabel:SetAttribute("NameSize", nameLabel.TextSize)
	nameLabel.ZIndex = 5
	nameLabel.TextStrokeTransparency = 0.35

	-- 6. the second row of the footer: 12 px BuilderSans, the rarity word, in the band's colour
	local wordLabel = line(root, "Rarity", CardArt.RARITY.x, CardArt.RARITY.y, CardArt.RARITY.w, CardArt.RARITY.h,
		CardArt.LINE_SIZE, Enum.Font.BuilderSans, rank.colour, word)
	wordLabel.ZIndex = 5
	wordLabel.TextStrokeColor3 = TITLE_BAR_INK
	wordLabel.TextStrokeTransparency = 0.7
	local rankTick = frame(root, "Rank tick", UDim2.fromOffset(69, 94), UDim2.fromOffset(1, 8), FRAME_RIM)
	rankTick.BackgroundTransparency = 0.4
	rankTick.ZIndex = 4
	local rarityDivider = frame(root, "Rarity divider", UDim2.fromOffset(68, 94), UDim2.fromOffset(1, 8), FRAME_INK)
	rarityDivider.BackgroundTransparency = 0.55
	rarityDivider.ZIndex = 4
	local rarityDividerCapTop = frame(root, "Rarity divider cap top", UDim2.fromOffset(67, 93), UDim2.fromOffset(3, 1), FRAME_RIM)
	rarityDividerCapTop.BackgroundTransparency = 0.55
	rarityDividerCapTop.ZIndex = 4
	local rarityDividerCapBottom = frame(root, "Rarity divider cap bottom", UDim2.fromOffset(67, 102), UDim2.fromOffset(3, 1), FRAME_RIM)
	rarityDividerCapBottom.BackgroundTransparency = 0.55
	rarityDividerCapBottom.ZIndex = 4
	local rankBadge = line(root, "Rank", CardArt.RANK_BADGE.x, CardArt.RANK_BADGE.y, CardArt.RANK_BADGE.w, CardArt.RANK_BADGE.h,
		CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, rank.colour, rank.rank, true)
	rankBadge.ZIndex = 5
	rankBadge.BackgroundColor3 = TITLE_BAR_INK
	rankBadge.BackgroundTransparency = 0
	local rankBadgeCorner = Instance.new("UICorner")
	rankBadgeCorner.CornerRadius = UDim.new(0, 2)
	rankBadgeCorner.Parent = rankBadge
	local badgeTop = frame(rankBadge, "Badge top", UDim2.fromOffset(1, 1), UDim2.fromOffset(12, 1), TITLE_HIGHLIGHT_INK)
	badgeTop.BackgroundTransparency = 0.35
	badgeTop.ZIndex = 6
	local badgeSideLeft = frame(rankBadge, "Rank badge side left", UDim2.fromOffset(1, 3), UDim2.fromOffset(1, 8), FRAME_RIM)
	badgeSideLeft.BackgroundTransparency = 0.6
	badgeSideLeft.ZIndex = 6
	local badgeSideRight = frame(rankBadge, "Rank badge side right", UDim2.fromOffset(12, 3), UDim2.fromOffset(1, 8), FRAME_RIM)
	badgeSideRight.BackgroundTransparency = 0.6
	badgeSideRight.ZIndex = 6
	local badgeFoot = frame(rankBadge, "Badge foot", UDim2.fromOffset(1, 12), UDim2.fromOffset(12, 1), FRAME_INK)
	badgeFoot.BackgroundTransparency = 0.55
	badgeFoot.ZIndex = 6
	local badgeCornerTopLeft = frame(rankBadge, "Rank badge corner top left", UDim2.fromOffset(1, 2), UDim2.fromOffset(1, 1), FRAME_RIM)
	badgeCornerTopLeft.BackgroundTransparency = 0.6
	badgeCornerTopLeft.ZIndex = 6
	local badgeCornerTopRight = frame(rankBadge, "Rank badge corner top right", UDim2.fromOffset(12, 2), UDim2.fromOffset(1, 1), FRAME_RIM)
	badgeCornerTopRight.BackgroundTransparency = 0.6
	badgeCornerTopRight.ZIndex = 6
	local badgeCornerBottomLeft = frame(rankBadge, "Rank badge corner bottom left", UDim2.fromOffset(1, 11), UDim2.fromOffset(1, 1), FRAME_RIM)
	badgeCornerBottomLeft.BackgroundTransparency = 0.6
	badgeCornerBottomLeft.ZIndex = 6
	local badgeCornerBottomRight = frame(rankBadge, "Rank badge corner bottom right", UDim2.fromOffset(12, 11), UDim2.fromOffset(1, 1), FRAME_RIM)
	badgeCornerBottomRight.BackgroundTransparency = 0.6
	badgeCornerBottomRight.ZIndex = 6
	local badgeEdge = Instance.new("UIStroke")
	badgeEdge.Name = "Badge edge"
	badgeEdge.Color = rank.colour
	badgeEdge.Thickness = 1
	badgeEdge.Transparency = 0.55
	badgeEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	badgeEdge.Parent = rankBadge
	rankBadge.TextStrokeColor3 = TITLE_BAR_INK
	rankBadge.TextStrokeTransparency = 0.65
	local rankBadgeBack = frame(root, "Rank badge back", UDim2.fromOffset(70, 89), UDim2.fromOffset(18, 18), TITLE_BAR_INK)
	rankBadgeBack.BackgroundTransparency = 0.3
	rankBadgeBack.ZIndex = 3
	local rankBadgeBackCorner = Instance.new("UICorner")
	rankBadgeBackCorner.CornerRadius = UDim.new(0, 3)
	rankBadgeBackCorner.Parent = rankBadgeBack
	local rankBadgeBackFoot = frame(rankBadgeBack, "Rank badge back foot", UDim2.fromOffset(2, 15), UDim2.fromOffset(14, 1), FRAME_RIM)
	rankBadgeBackFoot.BackgroundTransparency = 0.55
	rankBadgeBackFoot.ZIndex = 4

	local rankBadgeBackCornerLeft = frame(rankBadgeBack, "Rank badge back corner left", UDim2.fromOffset(1, 15), UDim2.fromOffset(1, 1), FRAME_RIM)
	rankBadgeBackCornerLeft.BackgroundTransparency = 0.55
	rankBadgeBackCornerLeft.ZIndex = 4
	local rankBadgeBackCornerRight = frame(rankBadgeBack, "Rank badge back corner right", UDim2.fromOffset(16, 15), UDim2.fromOffset(1, 1), FRAME_RIM)
	rankBadgeBackCornerRight.BackgroundTransparency = 0.55
	rankBadgeBackCornerRight.ZIndex = 4
	-- 6b. the ability line in the text box: the short ability name at 12 px BuilderSansBold, never cut
	local attackLabel = line(root, "Ability", CardArt.ABILITY.x, CardArt.ABILITY.y, CardArt.ABILITY.w, CardArt.ABILITY.h,
		CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, PAPER, attackName)
	attackLabel.ZIndex = 5
	attackLabel.TextStrokeColor3 = TITLE_BAR_INK
	attackLabel.TextStrokeTransparency = 0.6
	attackLabel.TextStrokeTransparency = 0.3

	-- 7. the stat strip: "LV n - BOND p%" when it fits, short bond form otherwise, at 12 px BuilderSansExtraBold
	local playerStat = statText(level, bondPercent)
	local statLabel = line(root, "Stats", CardArt.STAT.x, CardArt.STAT.y, CardArt.STAT.w, CardArt.STAT.h,
		CardArt.LINE_SIZE,
			Enum.Font.BuilderSansExtraBold, LINE_INK, playerStat)
	statLabel.ZIndex = 5
	statLabel.TextStrokeColor3 = TITLE_BAR_INK
	statLabel.TextStrokeTransparency = 0.55
	statLabel.TextStrokeTransparency = 0.25

	-- not met: dark, quiet, and still a card
	if not met then
		local veil = frame(root, "Not met", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), Color3.fromRGB(12, 10, 14))
		veil.BackgroundTransparency = 0.45
		veil.ZIndex = 7
		-- pass 231: both veil lines sit centred inside the 84 x 50 art window (6..90, 40..90), so they
		-- never land on the title bar, rarity strip or text box
		local tagPlate = frame(veil, "Tag plate", UDim2.fromOffset(22, 48), UDim2.fromOffset(52, 16), INK)
		tagPlate.BackgroundTransparency = 0.45
		tagPlate.ZIndex = 8
		local tag = line(veil, "Tag", 6, 48, 84, 16, 12, Enum.Font.BuilderSansBold,
			Color3.fromRGB(196, 186, 172), "NOT MET", true)
		tag.ZIndex = 8
		tag.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
		tag.TextStrokeTransparency = 0.35
		local where = line(veil, "Where", 6, 64, 84, 16, 12, Enum.Font.BuilderSans,
			PAPER, zoneName, true)
		where.ZIndex = 8
		where.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
		where.TextStrokeTransparency = 0.45
	end

	-- pass 39: the redesigned face sits above the old hidden face. Top half is the big portrait,
	-- edge to edge inside the frame; bottom half is her name and all of her data.
	local cover = frame(root, "Redesign", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), FRAME)
	cover.ZIndex = 20
	cover.ClipsDescendants = true
	local coverCorner = Instance.new("UICorner")
	coverCorner.CornerRadius = UDim.new(0, CardArt.RADIUS)
	coverCorner.Parent = cover
	local hero = frame(cover, "Hero", UDim2.fromOffset(CardArt.HERO.x, CardArt.HERO.y),
		UDim2.fromOffset(CardArt.HERO.w, CardArt.HERO.h), clothOf(g))
	hero.ClipsDescendants = true
	hero.ZIndex = 21
	heroPortrait(hero, g)
	if CardArt.hasPicture(g) then
		local picture = Instance.new("ImageLabel")
		picture.Name = "Hero picture"
		picture.BackgroundColor3 = INK
		picture.BackgroundTransparency = 1
		picture.Position = UDim2.fromScale(0, 0)
		picture.Size = UDim2.fromScale(1, 1.08)
		picture.Image = CardArt.artImage(g)
		picture:SetAttribute("AssetPath", CardArt.artAssetPathFor(g))
		picture.ScaleType = Enum.ScaleType.Crop
		picture.ZIndex = 23
					picture.Parent = hero
			if not met then
				picture:SetAttribute("AssetPath", nil)
			end
			if met then
				CardArt.watchPicture(picture)
			end
		end
	-- Pass 81: drawn fallback only: family crest and first-letter badge, both in existing palette and font.
	if not CardArt.hasPicture(g) then
		local heroCrest = crest(hero, g.crest, g.familyColour, 0.04)
		heroCrest.AnchorPoint = Vector2.new(0, 0)
		heroCrest.Position = UDim2.fromOffset(4, 4)
		heroCrest.Size = UDim2.fromOffset(20, 20)
		heroCrest.ZIndex = 26
		local heroLetterLabel = line(hero, "Hero letter", 106, 4, 18, 18, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, PAPER, CardArt.heroLetter(displayName), true)
		heroLetterLabel.BackgroundColor3 = TITLE_BAR_INK
		heroLetterLabel.BackgroundTransparency = 0
		heroLetterLabel.ZIndex = 26
		heroLetterLabel.TextStrokeColor3 = TITLE_BAR_INK
		heroLetterLabel.TextStrokeTransparency = 0.35
		local heroLetterCorner = Instance.new("UICorner")
		heroLetterCorner.CornerRadius = UDim.new(0, 3)
		heroLetterCorner.Parent = heroLetterLabel
		local letterEdge = Instance.new("UIStroke")
		letterEdge.Name = "Letter edge"
		letterEdge.Color = rank.colour
		letterEdge.Thickness = 1
		letterEdge.Transparency = 0.4
		letterEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		letterEdge.Parent = heroLetterLabel
	end
	local heroEdge = frame(cover, "Hero edge", UDim2.fromOffset(CardArt.HERO.x, CardArt.HERO.y + CardArt.HERO.h - 1),
		UDim2.fromOffset(CardArt.HERO.w, 1), FRAME_INK)
	heroEdge.ZIndex = 24
	local data = frame(cover, "Data", UDim2.fromOffset(CardArt.DATA.x, CardArt.DATA.y),
		UDim2.fromOffset(CardArt.DATA.w, CardArt.DATA.h), FOOTER_INK)
	data.ZIndex = 22
	data.ClipsDescendants = true
	local dataTop = frame(cover, "Data accent", UDim2.fromOffset(CardArt.DATA.x, CardArt.DATA.y),
		UDim2.fromOffset(CardArt.DATA.w, 2), rank.colour)
	dataTop.BackgroundTransparency = 0.25
	dataTop.ZIndex = 25
	local heroName = line(data, "Hero name", 10, 3, 84, 32, getHeroNameSize(displayName), Enum.Font.BuilderSansBold, PAPER, displayName)
	heroName.TextWrapped = true
	heroName.TextTruncate = Enum.TextTruncate.None
	if not CardArt.heroNameFits(displayName) then
		heroName.TextTruncate = Enum.TextTruncate.AtEnd
	end
	heroName.TextYAlignment = Enum.TextYAlignment.Center
	heroName.TextStrokeColor3 = TITLE_BAR_INK
	heroName.TextStrokeTransparency = 0.35
	heroName.ZIndex = 27
	heroName:SetAttribute("NameSize", heroName.TextSize)
	heroName.Text = CardArt.faceNameText(displayName)
	if not CardArt.heroNameFits(displayName) then
		-- Pass 62: never clip a long name with dots; drop to the fallback size and keep the whole name.
		heroName.TextSize = CardArt.NAME_FALLBACK
		heroName.TextTruncate = Enum.TextTruncate.None
		heroName.Text = displayName
		heroName:SetAttribute("NameSize", heroName.TextSize)
	end
	local heroRarity = line(data, "Hero rarity", 10, 35, 84, 15, CardArt.LINE_SIZE, Enum.Font.BuilderSans, rank.colour, word)
	heroRarity.TextSize = CardArt.fitLineSize(word, 84, { CardArt.LINE_SIZE }, Enum.Font.BuilderSans)
	heroRarity.Text = CardArt.faceRarityLabel(word)
	heroRarity.TextSize = CardArt.fitLineSize(heroRarity.Text, 84, { CardArt.LINE_SIZE }, Enum.Font.BuilderSans)
	heroRarity.ZIndex = 27
	heroRarity.TextStrokeColor3 = TITLE_BAR_INK
	heroRarity.TextStrokeTransparency = 0.5
	local heroRank = line(data, "Hero rank", 98, 4, 20, 20, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, rank.colour, rank.rank, true)
	heroRank.Position = UDim2.fromOffset(CardArt.HERO_RANK.x, CardArt.HERO_RANK.y)
	heroRank.Size = UDim2.fromOffset(CardArt.HERO_RANK.w, CardArt.HERO_RANK.h)
	heroRank.ZIndex = 27
	heroRank.BackgroundColor3 = TITLE_BAR_INK
	heroRank.BackgroundTransparency = 0
	local heroRankCorner = Instance.new("UICorner")
	heroRankCorner.CornerRadius = UDim.new(0, 3)
	heroRankCorner.Parent = heroRank
	heroRank.TextStrokeColor3 = TITLE_BAR_INK
	heroRank.TextStrokeTransparency = 0.55
	local heroRankEdge = Instance.new("UIStroke")
	heroRankEdge.Name = "Hero rank edge"
	heroRankEdge.Color = rank.colour
	heroRankEdge.Thickness = 1
	heroRankEdge.Transparency = 0.5
	heroRankEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	heroRankEdge.Parent = heroRank
	local heroToken = frame(data, "Hero token", UDim2.fromOffset(105, 26), UDim2.fromOffset(10, 10), rank.colour)
	heroToken.Position = UDim2.fromOffset(CardArt.HERO_TOKEN.x, CardArt.HERO_TOKEN.y)
	heroToken.Size = UDim2.fromOffset(CardArt.HERO_TOKEN.w, CardArt.HERO_TOKEN.h)
	heroToken.ZIndex = 27
	if rank.token == "circle" or rank.token == "ring" then
		local round = Instance.new("UICorner")
		round.CornerRadius = UDim.new(0.5, 0)
		round.Parent = heroToken
	end
	if rank.token == "ring" then
		heroToken.BackgroundTransparency = 1
		local ring = Instance.new("UIStroke")
		ring.Color = rank.colour
		ring.Thickness = 2
		ring.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		ring.Parent = heroToken
	elseif rank.token == "diamond" then
		heroToken.Rotation = 45
	elseif rank.token == "triangle" then
		heroToken.BackgroundTransparency = 1
		for row = 1, 4 do
			local w = 2 + (row - 1) * 2
			local bar = frame(heroToken, "Step", UDim2.fromOffset((10 - w) / 2, (row - 1) * 2.5), UDim2.fromOffset(w, 2.5), rank.colour)
			bar.ZIndex = 27
		end
	end
	local dataRule = frame(data, "Data rule", UDim2.fromOffset(10, 51), UDim2.fromOffset(108, 1), FRAME_RIM)
	dataRule.BackgroundTransparency = 0.55
	dataRule.ZIndex = 26
	local heroAbility = line(data, "Hero ability", 10, 52, 108, 15, CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, PAPER, attackName)
	heroAbility.TextSize = CardArt.fitLineSize(attackName, 108, { CardArt.LINE_SIZE }, Enum.Font.BuilderSansBold)
	heroAbility.Text = CardArt.faceAbilityLabel(attackName)
	heroAbility.TextSize = CardArt.LINE_SIZE
	heroAbility.ZIndex = 27
	heroAbility.TextStrokeColor3 = TITLE_BAR_INK
	heroAbility.TextStrokeTransparency = 0.35
	local heroStats = line(data, "Hero stats", 10, 67, 108, 15, CardArt.LINE_SIZE, Enum.Font.BuilderSansExtraBold, LINE_INK, statText(level, bondPercent))
	heroStats.TextSize = CardArt.fitLineSize(playerStat, 108, { CardArt.LINE_SIZE }, Enum.Font.BuilderSansExtraBold)
	local faceStatText, faceStatSize = CardArt.faceStatLine(level, bondPercent)
	heroStats.Text = faceStatText
	heroStats.TextSize = faceStatSize
	heroStats.ZIndex = 27
	heroStats.TextStrokeColor3 = TITLE_BAR_INK
	heroStats.TextStrokeTransparency = 0.35
	if not met then
		nameLabel.Text = CardArt.LOCKED_NAME
		wordLabel.Text = "?"
		attackLabel.Text = CardArt.LOCKED_ABILITY
		statLabel.Text = CardArt.LOCKED_STATS
		heroName.Text = CardArt.LOCKED_NAME
		heroRarity.Text = "?"
		heroRank.Text = "?"
		heroAbility.Text = CardArt.LOCKED_ABILITY
		heroStats.Text = CardArt.LOCKED_STATS
		-- Pass 62: a locked card hides all portrait art and rarity colour, leaving only the lock look.
		hero.Visible = false
		hero.BackgroundColor3 = FRAME
		heroToken.Visible = false
		dataTop.BackgroundColor3 = FRAME_RIM
		heroRarity.TextColor3 = PAPER
		heroRank.TextColor3 = PAPER
		heroRankEdge.Color = FRAME_RIM
	end
	if not met then
		local coverVeil = frame(cover, "Redesign veil", UDim2.fromOffset(0, 0), UDim2.fromOffset(CardArt.W, CardArt.H), Color3.fromRGB(12, 10, 14))
		coverVeil.BackgroundTransparency = 0.35
		coverVeil.ZIndex = 28
		local coverTag = line(coverVeil, "Redesign tag", 0, 24, CardArt.W, 18, CardArt.LINE_SIZE,
			Enum.Font.BuilderSansBold, PAPER, "NOT MET", true)
		coverTag.ZIndex = 29
		coverTag.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
		coverTag.TextStrokeTransparency = 0.35
		local coverWhere = line(coverVeil, "Redesign where", 0, 42, CardArt.W, 18, CardArt.LINE_SIZE,
			Enum.Font.BuilderSans, PAPER, zoneName, true)
		coverWhere.ZIndex = 29
		coverWhere.TextStrokeColor3 = Color3.fromRGB(23, 19, 16)
		coverWhere.TextStrokeTransparency = 0.45
	end

	_ = LINE_INK
	_ = attackText
	return root
end

-- ---------------------------------------------------------------- the tap page
-- What sits under the card when she is tapped: her name, the ability name, the whole sentence, and then gem,
-- trade and rarity in one quiet line. Same numbers as the plate, so the two always agree.
function CardArt.page(parent, g, opts)
	opts = opts or {}
	if type(opts) ~= "table" then
		opts = {}
	end
	if not g then
		return nil
	end
	if type(g) ~= "table" then
		return nil
	end
	if typeof(parent) ~= "Instance" then
		return nil
	end
	g = CardArt.safeRow(g)
	for _, c in ipairs(parent:GetChildren()) do
		if c:IsA("Frame") or c:IsA("TextLabel") then
			c:Destroy()
		end
	end
	if type(opts.count) ~= "number" and type(opts.count) ~= "string" then
		opts = { count = nil, bond = opts.bond, met = opts.met }
	end
	if type(opts.bond) ~= "number" and type(opts.bond) ~= "string" then
		opts = { count = opts.count, bond = nil, met = opts.met }
	end
	if type(g.level) ~= "string" and type(g.level) ~= "number" then
		local safeLevelRow = {}
		for key, value in pairs(g) do
			safeLevelRow[key] = value
		end
		safeLevelRow.level = 0
		g = safeLevelRow
	end
	local met = opts.met ~= false
	local rarityKey = type(g.rarity) == "string" and g.rarity or "Rough"
	local rank = RANK[rarityKey] or RANK.Rough
	-- pass 232: same level and bond guards as the card face, shown on the page as a bond bar
	local rawCount = tonumber(opts.count) or tonumber(g.level) or 0
	if rawCount ~= rawCount or rawCount == math.huge or rawCount == -math.huge then
		rawCount = 0
	end
	local level = math.max(1, math.floor(rawCount))
	if level > 999 then level = 999 end
	local rawBond = tonumber(opts.bond) or 0
	if rawBond ~= rawBond or rawBond == math.huge or rawBond == -math.huge then
		rawBond = 0
	end
	rawBond = math.max(0, math.min(1, rawBond))
	local bondPercent = math.floor(rawBond * 100 + 0.5)
	-- the framed description page: same stone frame, rank band and title bar as the card face
	local page = frame(parent, "Page", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), FRAME)
	page.BackgroundTransparency = 0
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, CardArt.RADIUS)
	corner.Parent = page
	local rim = Instance.new("UIStroke")
	rim.Name = "Page rim"
	rim.Color = FRAME_RIM
	rim.Thickness = CardArt.FRAME_W
	rim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	rim.Parent = page
	local pageBevel = Instance.new("UIGradient")
	pageBevel.Name = "Page bevel"
	pageBevel.Color = ColorSequence.new(Color3.fromRGB(62, 54, 48), Color3.fromRGB(43, 37, 33))
	pageBevel.Rotation = 90
	pageBevel.Parent = page
	local inner = frame(page, "Page frame", UDim2.fromOffset(CardArt.FRAME_W, CardArt.FRAME_W),
		UDim2.new(1, -CardArt.FRAME_W * 2, 1, -CardArt.FRAME_W * 2), FRAME)
	inner.BackgroundTransparency = 1
	inner.ZIndex = 1
	local innerLine = Instance.new("UIStroke")
	innerLine.Color = FRAME_INK
	innerLine.Thickness = 1
	innerLine.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	innerLine.Parent = inner
	local pageBase = frame(page, "Page base", UDim2.fromScale(0.06, 0.985), UDim2.fromScale(0.88, 0.004), FRAME_INK)
	pageBase.BackgroundTransparency = 0.55
	pageBase.ZIndex = 2
	local pageBaseBar = frame(page, "Page base bar", UDim2.fromScale(0.06, 0.975), UDim2.fromScale(0.88, 0.014), Color3.fromRGB(186, 176, 158))
	pageBaseBar.BackgroundTransparency = 0.35
	pageBaseBar.ZIndex = 3
	local pageBaseEdge = frame(page, "Page base edge", UDim2.fromScale(0.06, 0.990), UDim2.fromScale(0.88, 0.003), FRAME_INK)
	pageBaseEdge.BackgroundTransparency = 0.55
	pageBaseEdge.ZIndex = 2
	local pageBaseCapLeft = frame(page, "Page base cap left", UDim2.fromScale(0.057, 0.975), UDim2.fromScale(0.006, 0.018), FRAME_RIM)
	pageBaseCapLeft.BackgroundTransparency = 0.5
	pageBaseCapLeft.ZIndex = 3
	local pageBaseCapRight = frame(page, "Page base cap right", UDim2.fromScale(0.937, 0.975), UDim2.fromScale(0.006, 0.018), FRAME_RIM)
	pageBaseCapRight.BackgroundTransparency = 0.5
	pageBaseCapRight.ZIndex = 3
	local pageTop = frame(page, "Page top", UDim2.fromScale(0.06, 0.034), UDim2.fromScale(0.88, 0.003), FRAME_RIM)
	pageTop.BackgroundTransparency = 0.6
	pageTop.ZIndex = 2
	for _, cap in ipairs({
		{ 0.02, 0.022, 0.018, 0.005 }, { 0.02, 0.022, 0.005, 0.012 },
		{ 0.962, 0.022, 0.018, 0.005 }, { 0.975, 0.022, 0.005, 0.012 },
		{ 0.02, 0.973, 0.018, 0.005 }, { 0.02, 0.966, 0.005, 0.012 },
		{ 0.962, 0.973, 0.018, 0.005 }, { 0.975, 0.966, 0.005, 0.012 },
	}) do
		local pageCorner = frame(page, "Page corner", UDim2.fromScale(cap[1], cap[2]),
			UDim2.fromScale(cap[3], cap[4]), FRAME_RIM)
		pageCorner.BackgroundTransparency = 0.5
		pageCorner.ZIndex = 2
	end
	local pageTopLip = frame(page, "Page top lip", UDim2.fromScale(0.06, 0.026), UDim2.fromScale(0.88, 0.004), Color3.fromRGB(186, 176, 158))
	pageTopLip.BackgroundTransparency = 0.5
	pageTopLip.ZIndex = 2
	local pageTopLipCapLeft = frame(page, "Page top lip cap left", UDim2.fromScale(0.056, 0.024), UDim2.fromScale(0.006, 0.008), FRAME_RIM)
	pageTopLipCapLeft.BackgroundTransparency = 0.55
	pageTopLipCapLeft.ZIndex = 2
	local pageTopLipCapRight = frame(page, "Page top lip cap right", UDim2.fromScale(0.938, 0.024), UDim2.fromScale(0.006, 0.008), FRAME_RIM)
	pageTopLipCapRight.BackgroundTransparency = 0.55
	pageTopLipCapRight.ZIndex = 2
	local pageTopCornerLeft = frame(page, "Page top corner left", UDim2.fromScale(0.06, 0.030), UDim2.fromScale(0.004, 0.004), FRAME_RIM)
	pageTopCornerLeft.BackgroundTransparency = 0.6
	pageTopCornerLeft.ZIndex = 2
	local pageTopCornerRight = frame(page, "Page top corner right", UDim2.fromScale(0.936, 0.030), UDim2.fromScale(0.004, 0.004), FRAME_RIM)
	pageTopCornerRight.BackgroundTransparency = 0.6
	pageTopCornerRight.ZIndex = 2
	local pageSideLeft = frame(page, "Page side left", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.004, 0.88), FRAME_RIM)
	pageSideLeft.BackgroundTransparency = 0.65
	pageSideLeft.ZIndex = 2
	local pageSideRight = frame(page, "Page side right", UDim2.fromScale(0.976, 0.06), UDim2.fromScale(0.004, 0.88), FRAME_RIM)
	pageSideRight.BackgroundTransparency = 0.65
	pageSideRight.ZIndex = 2

	local band = frame(page, "Page band", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.025, 0.92), rank.colour)
	band.ZIndex = 3
	local pageBandCap = frame(page, "Page band cap", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.025, 0.005), rank.colour)
	pageBandCap.BackgroundTransparency = 0.4
	pageBandCap.ZIndex = 3
	local pageBandFoot = frame(page, "Page band foot", UDim2.fromScale(0.02, 0.955), UDim2.fromScale(0.025, 0.005), rank.colour)
	pageBandFoot.BackgroundTransparency = 0.4
	pageBandFoot.ZIndex = 3
	local pageBandEdge = frame(page, "Page band edge", UDim2.fromScale(0.044, 0.04), UDim2.fromScale(0.004, 0.92), Color3.fromRGB(186, 176, 158))
	pageBandEdge.BackgroundTransparency = 0.45
	pageBandEdge.ZIndex = 3
	local pageBandEdgeCap = frame(page, "Page band edge cap", UDim2.fromScale(0.044, 0.04), UDim2.fromScale(0.004, 0.005), Color3.fromRGB(186, 176, 158))
	pageBandEdgeCap.BackgroundTransparency = 0.45
	pageBandEdgeCap.ZIndex = 3
	local pageBandEdgeFoot = frame(page, "Page band edge foot", UDim2.fromScale(0.044, 0.955), UDim2.fromScale(0.004, 0.005), Color3.fromRGB(186, 176, 158))
	pageBandEdgeFoot.BackgroundTransparency = 0.45
	pageBandEdgeFoot.ZIndex = 3
	local titleBar = frame(page, "Page title bar", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.88, 0.13), TITLE_BAR_INK)
	titleBar.ZIndex = 1
	local pageTitleGrad = Instance.new("UIGradient")
	pageTitleGrad.Name = "Page title bevel"
	pageTitleGrad.Color = ColorSequence.new(Color3.fromRGB(58, 50, 44), Color3.fromRGB(38, 33, 29))
	pageTitleGrad.Rotation = 90
	pageTitleGrad.Parent = titleBar
	local pageTitleTop = frame(page, "Page title highlight", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.88, 0.005), TITLE_HIGHLIGHT_INK)
	pageTitleTop.ZIndex = 2
	local pageTitleBase = frame(page, "Page title base", UDim2.fromScale(0.06, 0.164), UDim2.fromScale(0.88, 0.004), FRAME_INK)
	pageTitleBase.BackgroundTransparency = 0.55
	pageTitleBase.ZIndex = 2
	local pageTitleStart = frame(page, "Page title start", UDim2.fromScale(0.066, 0.05), UDim2.fromScale(0.004, 0.11), FRAME_RIM)
	pageTitleStart.BackgroundTransparency = 0.6
	pageTitleStart.ZIndex = 2
	local pageTitleEnd = frame(page, "Page title end", UDim2.fromScale(0.934, 0.05), UDim2.fromScale(0.004, 0.11), FRAME_INK)
	pageTitleEnd.BackgroundTransparency = 0.5
	pageTitleEnd.ZIndex = 2
	local pageTitleLip = frame(page, "Page title lip", UDim2.fromScale(0.066, 0.150), UDim2.fromScale(0.868, 0.008), Color3.fromRGB(186, 176, 158))
	pageTitleLip.BackgroundTransparency = 0.5
	pageTitleLip.ZIndex = 2
	local pageTitleLipCapLeft = frame(page, "Page title lip cap left", UDim2.fromScale(0.060, 0.144), UDim2.fromScale(0.010, 0.020), Color3.fromRGB(186, 176, 158))
	pageTitleLipCapLeft.BackgroundTransparency = 0.5
	pageTitleLipCapLeft.ZIndex = 2
	local pageTitleLipCapRight = frame(page, "Page title lip cap right", UDim2.fromScale(0.930, 0.144), UDim2.fromScale(0.010, 0.020), Color3.fromRGB(186, 176, 158))
	pageTitleLipCapRight.BackgroundTransparency = 0.5
	pageTitleLipCapRight.ZIndex = 2
	local pageTitleAccent = frame(page, "Page title accent", UDim2.fromScale(0.073, 0.055), UDim2.fromScale(0.006, 0.10), rank.colour)
	pageTitleAccent.BackgroundTransparency = 0.35
	pageTitleAccent.ZIndex = 3
	local pageTitleStrap = frame(page, "Page title strap", UDim2.fromScale(0.06, 0.05), UDim2.fromScale(0.02, 0.11), rank.colour)
	pageTitleStrap.BackgroundTransparency = 0.3
	pageTitleStrap.ZIndex = 4
	local pageTitleBand = frame(page, "Page title band", UDim2.fromScale(0.06, 0.152), UDim2.fromScale(0.88, 0.014), rank.colour)
	pageTitleBand.BackgroundTransparency = 0.45
	pageTitleBand.ZIndex = 3
	local pageTitleBandCapLeft = frame(page, "Page title band cap left", UDim2.fromScale(0.056, 0.148), UDim2.fromScale(0.006, 0.022), FRAME_RIM)
	pageTitleBandCapLeft.BackgroundTransparency = 0.55
	pageTitleBandCapLeft.ZIndex = 3
	local pageTitleBandCapRight = frame(page, "Page title band cap right", UDim2.fromScale(0.938, 0.148), UDim2.fromScale(0.006, 0.022), FRAME_RIM)
	pageTitleBandCapRight.BackgroundTransparency = 0.55
	pageTitleBandCapRight.ZIndex = 3
	local pageTitleCornerLeft = frame(page, "Page title corner left", UDim2.fromScale(0.066, 0.16), UDim2.fromScale(0.004, 0.004), FRAME_RIM)
	pageTitleCornerLeft.BackgroundTransparency = 0.6
	pageTitleCornerLeft.ZIndex = 2
	local pageTitleCornerRight = frame(page, "Page title corner right", UDim2.fromScale(0.934, 0.16), UDim2.fromScale(0.004, 0.004), FRAME_RIM)
	pageTitleCornerRight.BackgroundTransparency = 0.6
	pageTitleCornerRight.ZIndex = 2
	local pageTitleTopCornerRight = frame(page, "Page title top corner right", UDim2.fromScale(0.934, 0.04), UDim2.fromScale(0.006, 0.01), FRAME_RIM)
	pageTitleTopCornerRight.BackgroundTransparency = 0.6
	pageTitleTopCornerRight.ZIndex = 2
	local pageTitleTopCornerLeft = frame(page, "Page title top corner left", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.006, 0.01), FRAME_RIM)
	pageTitleTopCornerLeft.BackgroundTransparency = 0.6
	pageTitleTopCornerLeft.ZIndex = 2
	local pageDivider = frame(page, "Page divider", UDim2.fromScale(0.06, 0.178), UDim2.fromScale(0.88, 0.004), FRAME_RIM)
	pageDivider.BackgroundTransparency = 0.45
	pageDivider.ZIndex = 2
	local pageDividerBase = frame(page, "Page divider base", UDim2.fromScale(0.06, 0.184), UDim2.fromScale(0.88, 0.004), FRAME_INK)
	pageDividerBase.BackgroundTransparency = 0.55
	pageDividerBase.ZIndex = 2
	local pageDividerLeft = frame(page, "Page divider left", UDim2.fromScale(0.06, 0.178), UDim2.fromScale(0.004, 0.010), FRAME_RIM)
	pageDividerLeft.BackgroundTransparency = 0.5
	pageDividerLeft.ZIndex = 3
	local pageDividerRight = frame(page, "Page divider right", UDim2.fromScale(0.936, 0.178), UDim2.fromScale(0.004, 0.010), FRAME_RIM)
	pageDividerRight.BackgroundTransparency = 0.5
	pageDividerRight.ZIndex = 3
	local heading = text(page, "Name", { x = 0.09, y = 0.045, w = 0.82, h = 0.12 }, DISPLAY, PAGE_INK, g.name)
	heading.TextXAlignment = Enum.TextXAlignment.Left
	heading.ZIndex = 5
	heading.Text = string.gsub(type(g.name) == "string" and g.name or tostring(g.name or ""), "%c+", " ")
	if not (type(g.name) == "string") then heading.Text = "" end
	heading.TextTruncate = Enum.TextTruncate.AtEnd
	if type(g.name) == "string" and not string.find(heading.Text, "%S") then
		heading.Text = (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) and tostring(g.id) or ""
	end
	if heading.Text == "" then
		local headingFallback = (type(g.id) == "string" or (type(g.id) == "number" and g.id == g.id and g.id ~= math.huge and g.id ~= -math.huge)) and tostring(g.id) or ""
		if headingFallback ~= "" then
			heading.Text = headingFallback
		end
	end
	heading.Text = string.gsub(heading.Text, "%c+", " ")

	if string.match(heading.Text, "%S") == nil then
		heading.Text = "?"
	end
	heading.TextScaled = false
	heading.TextSize = 16
	heading.Text = CardArt.pageNameText(heading.Text)
	local pageTitleCore = frame(page, "Page title core", UDim2.fromScale(0.09, 0.05), UDim2.fromScale(0.82, 0.10), INK)
	pageTitleCore.BackgroundTransparency = 0.3
	pageTitleCore.ZIndex = 2
	local pageTitleCoreRailLeft = frame(pageTitleCore, "Page title core rail left", UDim2.fromScale(0.008, 0.14), UDim2.fromScale(0.012, 0.72), FRAME_RIM)
	pageTitleCoreRailLeft.BackgroundTransparency = 0.65
	pageTitleCoreRailLeft.ZIndex = 3
	local pageTitleCoreRailRight = frame(pageTitleCore, "Page title core rail right", UDim2.fromScale(0.98, 0.14), UDim2.fromScale(0.012, 0.72), FRAME_RIM)
	pageTitleCoreRailRight.BackgroundTransparency = 0.65
	pageTitleCoreRailRight.ZIndex = 3
	heading.TextStrokeColor3 = TITLE_BAR_INK
	heading.TextStrokeTransparency = 0.45

	local abilityName = abilityParts(g)
	if not string.find(abilityName, "%S") or abilityName == "?" then
		abilityName = "Ability"
	end
	local pill = frame(page, "Ability pill", UDim2.fromScale(0.07, 0.21), UDim2.fromScale(0.62, 0.09),
		tint(Color3.fromRGB(40, 34, 36), clothOf(g), 0.30))
	pill.ZIndex = 4
	local pillCorner = Instance.new("UICorner")
	pillCorner.CornerRadius = UDim.new(0.5, 0)
	pillCorner.Parent = pill
	local pillEdge = Instance.new("UIStroke")
	pillEdge.Name = "Ability pill edge"
	pillEdge.Color = rank.colour
	pillEdge.Thickness = 1
	pillEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	pillEdge.Parent = pill
	local pillText = text(pill, "Ability name", { x = 0.06, y = 0.06, w = 0.88, h = 0.88 }, Enum.Font.BuilderSansBold, PAGE_INK, abilityName)
	pillText.ZIndex = 5
	pillText.TextScaled = false
	pillText.TextSize = CardArt.LINE_SIZE
	pillText.TextStrokeColor3 = TITLE_BAR_INK
	pillText.TextStrokeTransparency = 0.5
	local pillCore = frame(pill, "Pill core", UDim2.fromScale(0.02, 0.08), UDim2.fromScale(0.94, 0.84), INK)
	pillCore.BackgroundTransparency = 0.4
	pillCore.ZIndex = 4
	pillText.TextStrokeTransparency = 0.3
	local pagePillTop = frame(pill, "Page pill top", UDim2.fromScale(0.05, 0.1), UDim2.fromScale(0.9, 0.12), TITLE_HIGHLIGHT_INK)
	pagePillTop.BackgroundTransparency = 0.55
	pagePillTop.ZIndex = 4
	local pagePillBase = frame(pill, "Page pill base", UDim2.fromScale(0.05, 0.80), UDim2.fromScale(0.9, 0.12), FRAME_INK)
	pagePillBase.BackgroundTransparency = 0.55
	pagePillBase.ZIndex = 4
	local pagePillRailLeft = frame(pill, "Page pill rail left", UDim2.fromScale(0.05, 0.22), UDim2.fromScale(0.02, 0.58), FRAME_RIM)
	pagePillRailLeft.BackgroundTransparency = 0.65
	pagePillRailLeft.ZIndex = 4
	local pagePillRailRight = frame(pill, "Page pill rail right", UDim2.fromScale(0.93, 0.22), UDim2.fromScale(0.02, 0.58), FRAME_RIM)
	pagePillRailRight.BackgroundTransparency = 0.65
	pagePillRailRight.ZIndex = 4
	local pagePillCornerTopLeft = frame(pill, "Page pill corner top left", UDim2.fromScale(0.05, 0.10), UDim2.fromScale(0.03, 0.14), FRAME_RIM)
	pagePillCornerTopLeft.BackgroundTransparency = 0.6
	pagePillCornerTopLeft.ZIndex = 4
	local pagePillCornerTopRight = frame(pill, "Page pill corner top right", UDim2.fromScale(0.92, 0.10), UDim2.fromScale(0.03, 0.14), FRAME_RIM)
	pagePillCornerTopRight.BackgroundTransparency = 0.6
	pagePillCornerTopRight.ZIndex = 4
	local pagePillCornerBottomLeft = frame(pill, "Page pill corner bottom left", UDim2.fromScale(0.05, 0.78), UDim2.fromScale(0.03, 0.14), FRAME_RIM)
	pagePillCornerBottomLeft.BackgroundTransparency = 0.6
	pagePillCornerBottomLeft.ZIndex = 4
	local pagePillCornerBottomRight = frame(pill, "Page pill corner bottom right", UDim2.fromScale(0.92, 0.78), UDim2.fromScale(0.03, 0.14), FRAME_RIM)
	pagePillCornerBottomRight.BackgroundTransparency = 0.6
	pagePillCornerBottomRight.ZIndex = 4
	local pagePillEdge = frame(page, "Page pill edge", UDim2.fromScale(0.076, 0.222), UDim2.fromScale(0.006, 0.066), Color3.fromRGB(186, 176, 158))
	pagePillEdge.BackgroundTransparency = 0.5
	pagePillEdge.ZIndex = 5
	local pagePillLead = frame(page, "Page pill lead", UDim2.fromScale(0.07, 0.22), UDim2.fromScale(0.018, 0.07), rank.colour)
	pagePillLead.BackgroundTransparency = 0.35
	pagePillLead.ZIndex = 4
	local pageRank = frame(page, "Page rank badge", UDim2.fromScale(0.72, 0.21), UDim2.fromScale(0.21, 0.09), RARITY_BAR_INK)
	pageRank.ZIndex = 4
	local pageRankCorner = Instance.new("UICorner")
	pageRankCorner.CornerRadius = UDim.new(0, 4)
	pageRankCorner.Parent = pageRank
	local pageRankEdge = Instance.new("UIStroke")
	pageRankEdge.Name = "Page rank edge"
	pageRankEdge.Color = rank.colour
	pageRankEdge.Thickness = 1
	pageRankEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	pageRankEdge.Parent = pageRank
	local pageRankText = text(pageRank, "Rank letter", { x = 0.05, y = 0.05, w = 0.9, h = 0.9 }, Enum.Font.BuilderSansExtraBold, rank.colour, rank.rank)
	pageRankText.TextXAlignment = Enum.TextXAlignment.Center
	pageRankText.TextStrokeColor3 = RARITY_BAR_INK
	pageRankText.TextStrokeTransparency = 0.55
	pageRankText.ZIndex = 5
	pageRankText.TextScaled = false
	pageRankText.TextSize = CardArt.LINE_SIZE
	local pageRankTop = frame(pageRank, "Page rank top", UDim2.fromScale(0.08, 0.08), UDim2.fromScale(0.84, 0.12), TITLE_HIGHLIGHT_INK)
	pageRankTop.BackgroundTransparency = 0.35
	pageRankTop.ZIndex = 6
	local pageRankFoot = frame(pageRank, "Page rank foot", UDim2.fromScale(0.08, 0.8), UDim2.fromScale(0.84, 0.12), TITLE_BAR_INK)
	pageRankFoot.BackgroundTransparency = 0.55
	pageRankFoot.ZIndex = 6
	local pageRankSideLeft = frame(pageRank, "Page rank side left", UDim2.fromScale(0.04, 0.2), UDim2.fromScale(0.04, 0.6), FRAME_RIM)
	pageRankSideLeft.BackgroundTransparency = 0.6
	pageRankSideLeft.ZIndex = 6
	local pageRankSideRight = frame(pageRank, "Page rank side right", UDim2.fromScale(0.92, 0.2), UDim2.fromScale(0.04, 0.6), FRAME_RIM)
	pageRankSideRight.BackgroundTransparency = 0.6
	pageRankSideRight.ZIndex = 6

	local pageRankCornerTopLeft = frame(pageRank, "Page rank corner top left", UDim2.fromScale(0.04, 0.08), UDim2.fromScale(0.04, 0.12), FRAME_RIM)
	pageRankCornerTopLeft.BackgroundTransparency = 0.6
	pageRankCornerTopLeft.ZIndex = 6
	local pageRankCornerTopRight = frame(pageRank, "Page rank corner top right", UDim2.fromScale(0.92, 0.08), UDim2.fromScale(0.04, 0.12), FRAME_RIM)
	pageRankCornerTopRight.BackgroundTransparency = 0.6
	pageRankCornerTopRight.ZIndex = 6
	local pageRankCornerBottomLeft = frame(pageRank, "Page rank corner bottom left", UDim2.fromScale(0.04, 0.80), UDim2.fromScale(0.04, 0.12), FRAME_RIM)
	pageRankCornerBottomLeft.BackgroundTransparency = 0.6
	pageRankCornerBottomLeft.ZIndex = 6
	local pageRankCornerBottomRight = frame(pageRank, "Page rank corner bottom right", UDim2.fromScale(0.92, 0.80), UDim2.fromScale(0.04, 0.12), FRAME_RIM)
	pageRankCornerBottomRight.BackgroundTransparency = 0.6
	pageRankCornerBottomRight.ZIndex = 6
	local sentenceBox = frame(page, "Description box", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.88, 0.38), TEXT_BOX_INK)
	sentenceBox.ZIndex = 1
	local sentenceEdge = Instance.new("UIStroke")
	sentenceEdge.Name = "Description box edge"
	sentenceEdge.Color = FRAME_RIM
	sentenceEdge.Thickness = 1
	sentenceEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	sentenceEdge.Parent = sentenceBox
	local sentenceTop = frame(sentenceBox, "Description top", UDim2.fromScale(0.04, 0.04), UDim2.fromScale(0.92, 0.02), TITLE_HIGHLIGHT_INK)
	sentenceTop.BackgroundTransparency = 0.5
	sentenceTop.ZIndex = 2
	local sentenceTopCapLeft = frame(sentenceBox, "Description top cap left", UDim2.fromScale(0.032, 0.034), UDim2.fromScale(0.012, 0.032), FRAME_RIM)
	sentenceTopCapLeft.BackgroundTransparency = 0.55
	sentenceTopCapLeft.ZIndex = 2
	local sentenceTopCapRight = frame(sentenceBox, "Description top cap right", UDim2.fromScale(0.956, 0.034), UDim2.fromScale(0.012, 0.032), FRAME_RIM)
	sentenceTopCapRight.BackgroundTransparency = 0.7
	sentenceTopCapRight.ZIndex = 2
	local sentenceFoot = frame(sentenceBox, "Description foot", UDim2.fromScale(0.04, 0.94), UDim2.fromScale(0.92, 0.04), FRAME_RIM)
	sentenceFoot.BackgroundTransparency = 0.6
	sentenceFoot.ZIndex = 2
	local sentenceFootCapLeft = frame(sentenceBox, "Description foot cap left", UDim2.fromScale(0.032, 0.932), UDim2.fromScale(0.012, 0.056), FRAME_RIM)
	sentenceFootCapLeft.BackgroundTransparency = 0.55
	sentenceFootCapLeft.ZIndex = 2
	local sentenceFootCapRight = frame(sentenceBox, "Description foot cap right", UDim2.fromScale(0.956, 0.932), UDim2.fromScale(0.012, 0.056), FRAME_RIM)
	sentenceFootCapRight.BackgroundTransparency = 0.7
	sentenceFootCapRight.ZIndex = 2
	local sentenceFootInner = frame(sentenceBox, "Description foot inner", UDim2.fromScale(0.04, 0.92), UDim2.fromScale(0.92, 0.02), FRAME_INK)
	sentenceFootInner.BackgroundTransparency = 0.55
	sentenceFootInner.ZIndex = 3
	local sentenceSide = frame(sentenceBox, "Description side", UDim2.fromScale(0.04, 0.12), UDim2.fromScale(0.015, 0.76), FRAME_RIM)
	sentenceSide.BackgroundTransparency = 0.55
	sentenceSide.ZIndex = 2
	local sentenceCornerLeft = frame(sentenceBox, "Description top corner left", UDim2.fromScale(0.04, 0.06), UDim2.fromScale(0.015, 0.06), FRAME_RIM)
	sentenceCornerLeft.BackgroundTransparency = 0.55
	sentenceCornerLeft.ZIndex = 2
	local sentenceRight = frame(sentenceBox, "Description right", UDim2.fromScale(0.945, 0.12), UDim2.fromScale(0.015, 0.76), FRAME_RIM)
	sentenceRight.BackgroundTransparency = 0.7
	sentenceRight.ZIndex = 2
	local sentenceCornerRight = frame(sentenceBox, "Description top corner right", UDim2.fromScale(0.945, 0.06), UDim2.fromScale(0.015, 0.06), FRAME_RIM)
	sentenceCornerRight.BackgroundTransparency = 0.7
	sentenceCornerRight.ZIndex = 2
	local sentenceFootCornerLeft = frame(sentenceBox, "Description foot corner left", UDim2.fromScale(0.04, 0.88), UDim2.fromScale(0.015, 0.06), FRAME_RIM)
	sentenceFootCornerLeft.BackgroundTransparency = 0.55
	sentenceFootCornerLeft.ZIndex = 2
	local sentenceFootCornerRight = frame(sentenceBox, "Description foot corner right", UDim2.fromScale(0.945, 0.88), UDim2.fromScale(0.015, 0.06), FRAME_RIM)
	sentenceFootCornerRight.BackgroundTransparency = 0.7
	sentenceFootCornerRight.ZIndex = 2
	local sentenceAccent = frame(page, "Description accent", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.88, 0.008), rank.colour)
	sentenceAccent.BackgroundTransparency = 0.55
	sentenceAccent.ZIndex = 3
	local sentenceAccentCapLeft = frame(page, "Description accent cap left", UDim2.fromScale(0.057, 0.336), UDim2.fromScale(0.006, 0.016), FRAME_RIM)
	sentenceAccentCapLeft.BackgroundTransparency = 0.5
	sentenceAccentCapLeft.ZIndex = 4
	local sentenceAccentCapRight = frame(page, "Description accent cap right", UDim2.fromScale(0.937, 0.336), UDim2.fromScale(0.006, 0.016), FRAME_RIM)
	sentenceAccentCapRight.BackgroundTransparency = 0.5
	sentenceAccentCapRight.ZIndex = 4
	local descriptionStrap = frame(page, "Description strap", UDim2.fromScale(0.06, 0.34), UDim2.fromScale(0.03, 0.38), rank.colour)
	descriptionStrap.BackgroundTransparency = 0.4
	descriptionStrap.ZIndex = 4
	local descriptionStrapCapTop = frame(page, "Description strap cap top", UDim2.fromScale(0.058, 0.333), UDim2.fromScale(0.034, 0.014), FRAME_RIM)
	descriptionStrapCapTop.BackgroundTransparency = 0.5
	descriptionStrapCapTop.ZIndex = 5
	local descriptionStrapCapBottom = frame(page, "Description strap cap bottom", UDim2.fromScale(0.058, 0.706), UDim2.fromScale(0.034, 0.014), FRAME_RIM)
	descriptionStrapCapBottom.BackgroundTransparency = 0.5
	descriptionStrapCapBottom.ZIndex = 5
	local descriptionStrapCapLeft = frame(page, "Description strap cap left", UDim2.fromScale(0.055, 0.35), UDim2.fromScale(0.008, 0.36), FRAME_RIM)
	descriptionStrapCapLeft.BackgroundTransparency = 0.55
	descriptionStrapCapLeft.ZIndex = 5
	local descriptionStrapCapRight = frame(page, "Description strap cap right", UDim2.fromScale(0.087, 0.35), UDim2.fromScale(0.008, 0.36), FRAME_RIM)
	descriptionStrapCapRight.BackgroundTransparency = 0.60
	descriptionStrapCapRight.ZIndex = 5
	local descriptionStrapCornerTopLeft = frame(page, "Description strap corner top left", UDim2.fromScale(0.058, 0.333), UDim2.fromScale(0.006, 0.006), FRAME_RIM)
	descriptionStrapCornerTopLeft.BackgroundTransparency = 0.55
	descriptionStrapCornerTopLeft.ZIndex = 6
	local descriptionStrapCornerTopRight = frame(page, "Description strap corner top right", UDim2.fromScale(0.086, 0.333), UDim2.fromScale(0.006, 0.006), FRAME_RIM)
	descriptionStrapCornerTopRight.BackgroundTransparency = 0.55
	descriptionStrapCornerTopRight.ZIndex = 6
	local descriptionStrapCornerBottomLeft = frame(page, "Description strap corner bottom left", UDim2.fromScale(0.058, 0.714), UDim2.fromScale(0.006, 0.006), FRAME_RIM)
	descriptionStrapCornerBottomLeft.BackgroundTransparency = 0.55
	descriptionStrapCornerBottomLeft.ZIndex = 6
	local descriptionStrapCornerBottomRight = frame(page, "Description strap corner bottom right", UDim2.fromScale(0.086, 0.714), UDim2.fromScale(0.006, 0.006), FRAME_RIM)
	descriptionStrapCornerBottomRight.BackgroundTransparency = 0.55
	descriptionStrapCornerBottomRight.ZIndex = 6
	local sentencePlate = frame(page, "Sentence plate", UDim2.fromScale(0.09, 0.35), UDim2.fromScale(0.82, 0.36), INK)
	sentencePlate.BackgroundTransparency = 0.35
	sentencePlate.ZIndex = 2
	local sentencePlateRailLeft = frame(sentencePlate, "Sentence plate rail left", UDim2.fromScale(0.015, 0.12), UDim2.fromScale(0.012, 0.76), FRAME_RIM)
	sentencePlateRailLeft.BackgroundTransparency = 0.65
	sentencePlateRailLeft.ZIndex = 3
	local sentencePlateRailRight = frame(sentencePlate, "Sentence plate rail right", UDim2.fromScale(0.973, 0.12), UDim2.fromScale(0.012, 0.76), FRAME_RIM)
	sentencePlateRailRight.BackgroundTransparency = 0.65
	sentencePlateRailRight.ZIndex = 3
	local sentencePlateRailCapTopLeft = frame(sentencePlate, "Sentence plate rail cap top left", UDim2.fromScale(0.012, 0.10), UDim2.fromScale(0.018, 0.03), FRAME_RIM)
	sentencePlateRailCapTopLeft.BackgroundTransparency = 0.55
	sentencePlateRailCapTopLeft.ZIndex = 4
	local sentencePlateRailCapTopRight = frame(sentencePlate, "Sentence plate rail cap top right", UDim2.fromScale(0.970, 0.10), UDim2.fromScale(0.018, 0.03), FRAME_RIM)
	sentencePlateRailCapTopRight.BackgroundTransparency = 0.55
	sentencePlateRailCapTopRight.ZIndex = 4
	local sentencePlateRailCapBottomLeft = frame(sentencePlate, "Sentence plate rail cap bottom left", UDim2.fromScale(0.012, 0.88), UDim2.fromScale(0.018, 0.03), FRAME_RIM)
	sentencePlateRailCapBottomLeft.BackgroundTransparency = 0.55
	sentencePlateRailCapBottomLeft.ZIndex = 4
	local sentencePlateRailCapBottomRight = frame(sentencePlate, "Sentence plate rail cap bottom right", UDim2.fromScale(0.970, 0.88), UDim2.fromScale(0.018, 0.03), FRAME_RIM)
	sentencePlateRailCapBottomRight.BackgroundTransparency = 0.55
	sentencePlateRailCapBottomRight.ZIndex = 4
	local sentenceRaw = type(g.ability) == "string" and g.ability or ""
	local sentenceText = string.gsub(sentenceRaw, "%c+", " ")
	local sentence = text(page, "Ability sentence", { x = 0.09, y = 0.36, w = 0.82, h = 0.34 }, Enum.Font.BuilderSans,
		Color3.fromRGB(228, 222, 212), sentenceText)
	sentence.TextWrapped = true
	sentence.TextTruncate = Enum.TextTruncate.AtEnd
	sentence.TextYAlignment = Enum.TextYAlignment.Top
	sentence.ZIndex = 5
	sentence.TextScaled = false
	sentence.TextSize = CardArt.LINE_SIZE
	sentence.TextStrokeColor3 = TITLE_BAR_INK
	sentence.TextStrokeTransparency = 0.55
	sentence.Text = CardArt.descriptionText(sentence.Text)

	local statStrip = frame(page, "Page stat strip", UDim2.fromScale(0.06, 0.76), UDim2.fromScale(0.88, 0.09), RARITY_BAR_INK)
	statStrip.ZIndex = 1
	local statEdge = Instance.new("UIStroke")
	statEdge.Name = "Page stat strip edge"
	statEdge.Color = FRAME_RIM
	statEdge.Thickness = 1
	statEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	statEdge.Parent = statStrip
	local statTop = frame(statStrip, "Page stat top", UDim2.fromScale(0.04, 0.08), UDim2.fromScale(0.92, 0.1), TITLE_HIGHLIGHT_INK)
	statTop.BackgroundTransparency = 0.5
	statTop.ZIndex = 2
	local statFoot = frame(statStrip, "Page stat foot", UDim2.fromScale(0.04, 0.86), UDim2.fromScale(0.92, 0.1), FRAME_INK)
	statFoot.BackgroundTransparency = 0.55
	statFoot.ZIndex = 2
	local statSide = frame(statStrip, "Page stat side", UDim2.fromScale(0.04, 0.24), UDim2.fromScale(0.015, 0.52), FRAME_RIM)
	statSide.BackgroundTransparency = 0.6
	statSide.ZIndex = 2
	local statLip = frame(statStrip, "Page stat lip", UDim2.fromScale(0.04, 0.74), UDim2.fromScale(0.92, 0.08), Color3.fromRGB(186, 176, 158))
	statLip.BackgroundTransparency = 0.55
	statLip.ZIndex = 3
	local statLipCapLeft = frame(statStrip, "Page stat lip cap left", UDim2.fromScale(0.03, 0.72), UDim2.fromScale(0.015, 0.12), Color3.fromRGB(186, 176, 158))
	statLipCapLeft.BackgroundTransparency = 0.55
	statLipCapLeft.ZIndex = 3
	local statLipCapRight = frame(statStrip, "Page stat lip cap right", UDim2.fromScale(0.955, 0.72), UDim2.fromScale(0.015, 0.12), Color3.fromRGB(186, 176, 158))
	statLipCapRight.BackgroundTransparency = 0.55
	statLipCapRight.ZIndex = 3
	local statRight = frame(statStrip, "Page stat right", UDim2.fromScale(0.965, 0.24), UDim2.fromScale(0.015, 0.52), FRAME_RIM)
	statRight.BackgroundTransparency = 0.7
	statRight.ZIndex = 2
	local statCornerLeft = frame(statStrip, "Page stat corner left", UDim2.fromScale(0.04, 0.18), UDim2.fromScale(0.015, 0.06), FRAME_RIM)
	statCornerLeft.BackgroundTransparency = 0.6
	statCornerLeft.ZIndex = 2

	local statCornerRight = frame(statStrip, "Page stat corner right", UDim2.fromScale(0.965, 0.18), UDim2.fromScale(0.015, 0.06), FRAME_RIM)
	statCornerRight.BackgroundTransparency = 0.7
	statCornerRight.ZIndex = 2
	local statCornerBottomLeft = frame(statStrip, "Page stat corner bottom left", UDim2.fromScale(0.04, 0.76), UDim2.fromScale(0.015, 0.10), FRAME_RIM)
	statCornerBottomLeft.BackgroundTransparency = 0.6
	statCornerBottomLeft.ZIndex = 2
	local statCornerBottomRight = frame(statStrip, "Page stat corner bottom right", UDim2.fromScale(0.965, 0.76), UDim2.fromScale(0.015, 0.10), FRAME_RIM)
	statCornerBottomRight.BackgroundTransparency = 0.7
	statCornerBottomRight.ZIndex = 2
	local pageFactsRule = frame(page, "Page facts rule", UDim2.fromScale(0.06, 0.748), UDim2.fromScale(0.88, 0.012), Color3.fromRGB(186, 176, 158))
	pageFactsRule.BackgroundTransparency = 0.35
	pageFactsRule.ZIndex = 3
	local pageFactsLeft = frame(page, "Page facts left", UDim2.fromScale(0.06, 0.744), UDim2.fromScale(0.006, 0.020), FRAME_RIM)
	pageFactsLeft.BackgroundTransparency = 0.5
	pageFactsLeft.ZIndex = 3
	local pageFactsRight = frame(page, "Page facts right", UDim2.fromScale(0.934, 0.744), UDim2.fromScale(0.006, 0.020), FRAME_RIM)
	pageFactsRight.BackgroundTransparency = 0.5
	pageFactsRight.ZIndex = 3
	local factsPlate = frame(page, "Facts plate", UDim2.fromScale(0.08, 0.755), UDim2.fromScale(0.84, 0.10), INK)
	factsPlate.BackgroundTransparency = 0.4
	factsPlate.ZIndex = 4
	local factsPlateTop = frame(factsPlate, "Facts plate top rail", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.96, 0.04), TITLE_HIGHLIGHT_INK)
	factsPlateTop.BackgroundTransparency = 0.55
	factsPlateTop.ZIndex = 5
	local factsPlateBase = frame(factsPlate, "Facts plate base rail", UDim2.fromScale(0.02, 0.90), UDim2.fromScale(0.96, 0.04), FRAME_RIM)
	factsPlateBase.BackgroundTransparency = 0.6
	factsPlateBase.ZIndex = 5
	local factsPlateRailLeft = frame(factsPlate, "Facts plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	factsPlateRailLeft.BackgroundTransparency = 0.6
	factsPlateRailLeft.ZIndex = 5
	local factsPlateRailRight = frame(factsPlate, "Facts plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	factsPlateRailRight.BackgroundTransparency = 0.6
	factsPlateRailRight.ZIndex = 5
	local factsPlateCornerBottomRight = frame(factsPlate, "Facts plate corner bottom right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	factsPlateCornerBottomRight.BackgroundTransparency = 0.6
	factsPlateCornerBottomRight.ZIndex = 5
	local factsPlateCornerBottomLeft = frame(factsPlate, "Facts plate corner bottom left", UDim2.fromScale(0.02, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	factsPlateCornerBottomLeft.BackgroundTransparency = 0.6
	factsPlateCornerBottomLeft.ZIndex = 5
	local factsPlateCornerTopRight = frame(factsPlate, "Facts plate corner top right", UDim2.fromScale(0.96, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	factsPlateCornerTopRight.BackgroundTransparency = 0.6
	factsPlateCornerTopRight.ZIndex = 5
	local factsPlateCornerTopLeft = frame(factsPlate, "Facts plate corner top left", UDim2.fromScale(0.02, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	factsPlateCornerTopLeft.BackgroundTransparency = 0.6
	factsPlateCornerTopLeft.ZIndex = 5
	if type(g.family) ~= "string" or type(g.role) ~= "string" or type(g.rarity) ~= "string" then
		local safeFactsRow = {}
		for key, value in pairs(g) do
			safeFactsRow[key] = value
		end
		if type(safeFactsRow.family) ~= "string" then
			safeFactsRow.family = ""
		end
		if type(safeFactsRow.role) ~= "string" then
			safeFactsRow.role = ""
		end
		if type(safeFactsRow.rarity) ~= "string" then
			safeFactsRow.rarity = "Rough"
		end
		g = safeFactsRow
	end
	local facts = text(page, "Facts", { x = 0.09, y = 0.765, w = 0.82, h = 0.08 }, Enum.Font.BuilderSans, rank.colour,
		string.format("%s  -  %s  -  %s", g.family or "", g.role or "", g.rarity or ""))
	facts.TextXAlignment = Enum.TextXAlignment.Left
	facts.ZIndex = 5
	facts.TextStrokeColor3 = RARITY_BAR_INK
	facts.TextStrokeTransparency = 0.5
	local familyText = type(g.family) == "string" and string.gsub(g.family, "%c+", " ") or ""
	local roleText = type(g.role) == "string" and string.gsub(g.role, "%c+", " ") or ""
	local rarityLabel = RANK[rarityKey] and rarityKey or "Rough"
	facts.Text = string.format("%s  -  %s  -  %s", familyText, roleText, rarityLabel)
	if not string.find(familyText, "%S") then
		familyText = "?"
	end
	if not string.find(roleText, "%S") then
		roleText = "?"
	end
	if familyText == "?" or roleText == "?" then
		facts.Text = string.format("%s  -  %s  -  %s", familyText, roleText, rarityLabel)
	end
	facts.TextScaled = false
	facts.TextSize = CardArt.LINE_SIZE
	local bondTrack = frame(page, "Bond track", UDim2.fromScale(0.09, 0.86), UDim2.fromScale(0.82, 0.022), RARITY_BAR_INK)
	bondTrack.ZIndex = 2
	local bondTrackCorner = Instance.new("UICorner")
	bondTrackCorner.CornerRadius = UDim.new(1, 0)
	bondTrackCorner.Parent = bondTrack
	local bondTrackEdge = Instance.new("UIStroke")
	bondTrackEdge.Name = "Bond track edge"
	bondTrackEdge.Color = FRAME_RIM
	bondTrackEdge.Thickness = 1
	bondTrackEdge.Transparency = 0.4
	bondTrackEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	bondTrackEdge.Parent = bondTrack
	local bondTrackLip = frame(bondTrack, "Bond track lip", UDim2.fromScale(0.02, 0.18), UDim2.fromScale(0.96, 0.28), Color3.fromRGB(186, 176, 158))
	bondTrackLip.BackgroundTransparency = 0.65
	bondTrackLip.ZIndex = 4
	local bondTrackTop = frame(bondTrack, "Bond track top rail", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.96, 0.12), FRAME_RIM)
	bondTrackTop.BackgroundTransparency = 0.65
	bondTrackTop.ZIndex = 4
	local bondTrackTopCapLeft = frame(bondTrack, "Bond track top rail cap left", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.02, 0.12), FRAME_RIM)
	bondTrackTopCapLeft.BackgroundTransparency = 0.65
	bondTrackTopCapLeft.ZIndex = 4
	local bondTrackTopCapRight = frame(bondTrack, "Bond track top rail cap right", UDim2.fromScale(0.96, 0.04), UDim2.fromScale(0.02, 0.12), FRAME_RIM)
	bondTrackTopCapRight.BackgroundTransparency = 0.65
	bondTrackTopCapRight.ZIndex = 4
	local bondTrackLeft = frame(bondTrack, "Bond track left", UDim2.fromScale(0.02, 0.18), UDim2.fromScale(0.02, 0.64), FRAME_RIM)
	bondTrackLeft.BackgroundTransparency = 0.6
	bondTrackLeft.ZIndex = 4
	local bondTrackRight = frame(bondTrack, "Bond track right", UDim2.fromScale(0.96, 0.18), UDim2.fromScale(0.02, 0.64), FRAME_RIM)
	bondTrackRight.BackgroundTransparency = 0.6
	bondTrackRight.ZIndex = 4
	local bondTrackCornerLeft = frame(bondTrack, "Bond track corner left", UDim2.fromScale(0.02, 0.16), UDim2.fromScale(0.02, 0.02), FRAME_RIM)
	bondTrackCornerLeft.BackgroundTransparency = 0.6
	bondTrackCornerLeft.ZIndex = 4
	local bondTrackCornerRight = frame(bondTrack, "Bond track corner right", UDim2.fromScale(0.96, 0.16), UDim2.fromScale(0.02, 0.02), FRAME_RIM)
	bondTrackCornerRight.BackgroundTransparency = 0.6
	bondTrackCornerRight.ZIndex = 4
	local bondTrackCornerBottomRight = frame(bondTrack, "Bond track corner bottom right", UDim2.fromScale(0.96, 0.80), UDim2.fromScale(0.02, 0.02), FRAME_RIM)
	bondTrackCornerBottomRight.BackgroundTransparency = 0.6
	bondTrackCornerBottomRight.ZIndex = 4
	local bondTrackCornerBottomLeft = frame(bondTrack, "Bond track corner bottom left", UDim2.fromScale(0.02, 0.80), UDim2.fromScale(0.02, 0.02), FRAME_RIM)
	bondTrackCornerBottomLeft.BackgroundTransparency = 0.6
	bondTrackCornerBottomLeft.ZIndex = 4
	local bondTrackBase = frame(bondTrack, "Bond track base", UDim2.fromScale(0.02, 0.78), UDim2.fromScale(0.96, 0.1), FRAME_INK)
	bondTrackBase.BackgroundTransparency = 0.55
	bondTrackBase.ZIndex = 4
	local bondBand = frame(bondTrack, "Bond band", UDim2.fromScale(0.04, 0.34), UDim2.fromScale(0.92, 0.32), Color3.fromRGB(186, 176, 158))
	bondBand.BackgroundTransparency = 0.55
	bondBand.ZIndex = 4
	local bondBandEndLeft = frame(bondTrack, "Bond band end left", UDim2.fromScale(0.04, 0.34), UDim2.fromScale(0.02, 0.32), FRAME_RIM)
	bondBandEndLeft.BackgroundTransparency = 0.55
	bondBandEndLeft.ZIndex = 5
	local bondBandEndRight = frame(bondTrack, "Bond band end right", UDim2.fromScale(0.94, 0.34), UDim2.fromScale(0.02, 0.32), FRAME_RIM)
	bondBandEndRight.BackgroundTransparency = 0.55
	bondBandEndRight.ZIndex = 5
	local bondFill = frame(bondTrack, "Bond fill", UDim2.fromScale(0, 0), UDim2.fromScale(math.clamp(rawBond, 0, 1), 1), rank.colour)
	bondFill.ZIndex = 3
	local bondFillCorner = Instance.new("UICorner")
	bondFillCorner.CornerRadius = UDim.new(1, 0)
	bondFillCorner.Parent = bondFill
	bondFill.ClipsDescendants = true
	local bondFillTop = frame(bondFill, "Bond fill top", UDim2.fromOffset(0, 0), UDim2.new(1, 0, 0, 1), TITLE_HIGHLIGHT_INK)
	bondFillTop.BackgroundTransparency = 0.55
	bondFillTop.ZIndex = 4
	local bondFillRailLeft = Instance.new("Frame")
	bondFillRailLeft.Name = "Bond fill rail left"
	bondFillRailLeft.Position = UDim2.new(0, 0, 0, 0)
	bondFillRailLeft.Size = UDim2.new(0, 1, 1, 0)
	bondFillRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	bondFillRailLeft.BackgroundTransparency = 0.65
	bondFillRailLeft.BorderSizePixel = 0
	bondFillRailLeft.ZIndex = 4
	bondFillRailLeft.Parent = bondFill
	local bondFillRailRight = Instance.new("Frame")
	bondFillRailRight.Name = "Bond fill rail right"
	bondFillRailRight.AnchorPoint = Vector2.new(1, 0)
	bondFillRailRight.Position = UDim2.new(0, 1, 0, 0)
	bondFillRailRight.Size = UDim2.new(0, 1, 1, 0)
	bondFillRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	bondFillRailRight.BackgroundTransparency = 0.65
	bondFillRailRight.BorderSizePixel = 0
	bondFillRailRight.ZIndex = 4
	bondFillRailRight.Parent = bondFill
	local bondFillBase = Instance.new("Frame")
	bondFillBase.Name = "Bond fill base"
	bondFillBase.Position = UDim2.new(0, 0, 1, -1)
	bondFillBase.Size = UDim2.new(1, 0, 0, 1)
	bondFillBase.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
	bondFillBase.BackgroundTransparency = 0.6
	bondFillBase.BorderSizePixel = 0
	bondFillBase.ZIndex = 4
	bondFillBase.Parent = bondFill
	local bondLine = text(page, "Bond line", { x = 0.09, y = 0.883, w = 0.82, h = 0.051 }, Enum.Font.BuilderSansBold, PAPER,
		string.format("LV %d - BOND %d%%", level, bondPercent))
	bondLine.TextXAlignment = Enum.TextXAlignment.Left
	bondLine.ZIndex = 5
	bondLine.TextScaled = false
	bondLine.TextSize = CardArt.LINE_SIZE
	local bondLinePlate = frame(page, "Bond line plate", UDim2.fromScale(0.09, 0.882), UDim2.fromScale(0.82, 0.052), INK)
	bondLinePlate.BackgroundTransparency = 0.4
	bondLinePlate.ZIndex = 4
	local bondLinePlateTop = frame(bondLinePlate, "Bond line plate top rail", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.96, 0.04), TITLE_HIGHLIGHT_INK)
	bondLinePlateTop.BackgroundTransparency = 0.55
	bondLinePlateTop.ZIndex = 5
	local bondLinePlateBase = frame(bondLinePlate, "Bond line plate base rail", UDim2.fromScale(0.02, 0.90), UDim2.fromScale(0.96, 0.04), FRAME_RIM)
	bondLinePlateBase.BackgroundTransparency = 0.6
	bondLinePlateBase.ZIndex = 5
	local bondLinePlateRailLeft = frame(bondLinePlate, "Bond line plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	bondLinePlateRailLeft.BackgroundTransparency = 0.6
	bondLinePlateRailLeft.ZIndex = 5
	local bondLinePlateRailRight = frame(bondLinePlate, "Bond line plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
	bondLinePlateRailRight.BackgroundTransparency = 0.6
	bondLinePlateRailRight.ZIndex = 5
	local bondLinePlateCornerBottomRight = frame(bondLinePlate, "Bond line plate corner bottom right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	bondLinePlateCornerBottomRight.BackgroundTransparency = 0.6
	bondLinePlateCornerBottomRight.ZIndex = 5
	local bondLinePlateCornerBottomLeft = frame(bondLinePlate, "Bond line plate corner bottom left", UDim2.fromScale(0.02, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	bondLinePlateCornerBottomLeft.BackgroundTransparency = 0.6
	bondLinePlateCornerBottomLeft.ZIndex = 5
	local bondLinePlateCornerTopRight = frame(bondLinePlate, "Bond line plate corner top right", UDim2.fromScale(0.96, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	bondLinePlateCornerTopRight.BackgroundTransparency = 0.6
	bondLinePlateCornerTopRight.ZIndex = 5
	local bondLinePlateCornerTopLeft = frame(bondLinePlate, "Bond line plate corner top left", UDim2.fromScale(0.02, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	bondLinePlateCornerTopLeft.BackgroundTransparency = 0.6
	bondLinePlateCornerTopLeft.ZIndex = 5
	bondLine.TextStrokeColor3 = TITLE_BAR_INK
	bondLine.TextStrokeTransparency = 0.35
	if not met then
		heading.Text = "NOT MET"
		pillText.Text = "LOCKED"
		local lockedZone = type(g.zoneName) == "string" and string.gsub(g.zoneName, "%c+", " ") or ""
		if not string.find(lockedZone, "%S") then
			lockedZone = "?"
		end
		-- Pass 52: the locked detail shows the same zone hint as the face, nothing more.
		sentence.Text = lockedZone
		facts.Text = "HIDDEN"
		bondLine.Text = "LV ? - BOND ?%"
		bondFill.Size = UDim2.fromScale(0, 1)
		-- Pass 62: locked detail carries no rarity colour, rank letter or cloth tint either.
		band.BackgroundColor3 = FRAME_RIM
		pageBandCap.BackgroundColor3 = FRAME_RIM
		pageBandFoot.BackgroundColor3 = FRAME_RIM
		pageTitleAccent.BackgroundColor3 = FRAME_RIM
		pageTitleStrap.BackgroundColor3 = FRAME_RIM
		pageTitleBand.BackgroundColor3 = FRAME_RIM
		pagePillLead.BackgroundColor3 = FRAME_RIM
		pillEdge.Color = FRAME_RIM
		pageRankEdge.Color = FRAME_RIM
		pageRankText.Text = "?"
		pageRankText.TextColor3 = PAPER
		sentenceAccent.BackgroundColor3 = FRAME_RIM
		facts.TextColor3 = PAPER
		return page
	end
	if g.heritage ~= nil and type(g.heritage) ~= "string" then
		local safeHeritageRow = {}
		for key, value in pairs(g) do
			safeHeritageRow[key] = value
		end
		safeHeritageRow.heritage = nil
		g = safeHeritageRow
	end
	-- Pass 108: heritage is a plain label on the tap page only. It never shows on the card face.
	if g.heritage and g.heritage ~= "" then
		if type(g.heritage) ~= "string" then
			return page
		end
		local heritageText = string.gsub(g.heritage, "%c+", " ")
		if not string.find(heritageText, "%S") then
			return page
		end
		local heritageRule = frame(page, "Heritage rule", UDim2.fromScale(0.09, 0.934), UDim2.fromScale(0.82, 0.004), FRAME_RIM)
		heritageRule.BackgroundTransparency = 0.5
		local heritageRuleBright = frame(page, "Heritage rule bright", UDim2.fromScale(0.09, 0.933), UDim2.fromScale(0.82, 0.007), Color3.fromRGB(186, 176, 158))
		heritageRuleBright.BackgroundTransparency = 0.3
		heritageRuleBright.ZIndex = 4
		heritageRule.ZIndex = 3
		local heritageRuleLeft = frame(page, "Heritage rule left", UDim2.fromScale(0.09, 0.931), UDim2.fromScale(0.006, 0.014), FRAME_RIM)
		heritageRuleLeft.BackgroundTransparency = 0.5
		heritageRuleLeft.ZIndex = 3
		local heritageRuleRight = frame(page, "Heritage rule right", UDim2.fromScale(0.904, 0.931), UDim2.fromScale(0.006, 0.014), FRAME_RIM)
		heritageRuleRight.BackgroundTransparency = 0.5
		heritageRuleRight.ZIndex = 3
		local heritagePlate = frame(page, "Heritage plate", UDim2.fromScale(0.09, 0.935), UDim2.fromScale(0.82, 0.052), INK)
		heritagePlate.BackgroundTransparency = 0.4
		heritagePlate.ZIndex = 4
		local heritagePlateTop = frame(heritagePlate, "Heritage plate top rail", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.96, 0.04), TITLE_HIGHLIGHT_INK)
		heritagePlateTop.BackgroundTransparency = 0.55
		heritagePlateTop.ZIndex = 5

		local heritagePlateBase = frame(heritagePlate, "Heritage plate base rail", UDim2.fromScale(0.02, 0.90), UDim2.fromScale(0.96, 0.04), FRAME_RIM)
		heritagePlateBase.BackgroundTransparency = 0.6
		heritagePlateBase.ZIndex = 5
		local heritagePlateRailLeft = frame(heritagePlate, "Heritage plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
		heritagePlateRailLeft.BackgroundTransparency = 0.6
		heritagePlateRailLeft.ZIndex = 5
		local heritagePlateRailRight = frame(heritagePlate, "Heritage plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)
		heritagePlateRailRight.BackgroundTransparency = 0.6
		heritagePlateRailRight.ZIndex = 5
	local heritagePlateCornerBottomRight = frame(heritagePlate, "Heritage plate corner bottom right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	heritagePlateCornerBottomRight.BackgroundTransparency = 0.6
	heritagePlateCornerBottomRight.ZIndex = 5
	local heritagePlateCornerBottomLeft = frame(heritagePlate, "Heritage plate corner bottom left", UDim2.fromScale(0.02, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	heritagePlateCornerBottomLeft.BackgroundTransparency = 0.6
	heritagePlateCornerBottomLeft.ZIndex = 5
	local heritagePlateCornerTopRight = frame(heritagePlate, "Heritage plate corner top right", UDim2.fromScale(0.96, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	heritagePlateCornerTopRight.BackgroundTransparency = 0.6
	heritagePlateCornerTopRight.ZIndex = 5
	local heritagePlateCornerTopLeft = frame(heritagePlate, "Heritage plate corner top left", UDim2.fromScale(0.02, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	heritagePlateCornerTopLeft.BackgroundTransparency = 0.6
	heritagePlateCornerTopLeft.ZIndex = 5
		local heritageLine = text(page, "Heritage", { x = 0.09, y = 0.94, w = 0.82, h = 0.05 }, Enum.Font.BuilderSans,
			trimOf(g), heritageText)
		heritageLine.TextXAlignment = Enum.TextXAlignment.Left
		heritageLine.TextTransparency = 0.25
		heritageLine.TextColor3 = tint(trimOf(g), PAGE_INK, 0.72)
		heritageLine.ZIndex = 5
		heritageLine.TextScaled = false
		heritageLine.TextSize = CardArt.LINE_SIZE
		heritageLine.TextStrokeColor3 = TITLE_BAR_INK
		heritageLine.TextStrokeTransparency = 0.4
		heritageLine.Position = UDim2.fromScale(0.09, 0.935)
		heritageLine.Size = UDim2.fromScale(0.82, 0.052)
	end
	return page
end

return CardArt

