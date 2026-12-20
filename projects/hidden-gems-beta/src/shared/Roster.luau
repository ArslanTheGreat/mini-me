--!nonstrict
-- ReplicatedStorage/Shared/Roster
-- Pass 61: every girl is one row. Adding a 44th is one line in ROWS. Cards, the collection,
-- the party and the find spots all read from here, so nothing is copied per girl.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Roster = {}

local TreeRoute = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("TreeRoute"))

-- five rarities, top to bottom
Roster.tiers = { "Prism", "Radiant", "Lustrous", "Polished", "Rough" }

-- Pass 63: one starter id and one art directory for the whole roster.
Roster.STARTER = "mica"
Roster.ART_DIR = "assets/card-art"
-- Pass 64: one rank letter table for the card face, the tap page and the world find label.
Roster.rankLetters = { Prism = "S", Radiant = "A", Lustrous = "B", Polished = "C", Rough = "D" }
-- Pass 68: one source for wallet currency keys and the first find award values.
Roster.walletKeys = { shards = "shards", exp = "exp", lumen = "lumen" }
Roster.firstFindAward = { shards = 25, exp = 3 }
function Roster.rankForRarity(rarity)
	if type(rarity) ~= "string" then
		return Roster.rankLetters.Rough
	end
	return Roster.rankLetters[rarity] or Roster.rankLetters.Rough
end

Roster.tierRank = { Prism = 5, Radiant = 4, Lustrous = 3, Polished = 2, Rough = 1 }

-- how fast she bonds: a cut, then a fight
-- Pass 83: bond ran at 1 to 5 a cut against a threshold of 100, so no girl could ever reveal
-- in one session (20 cuts). Every source pays five times more, so 4 cuts or 5 fights reach 100.
-- Pass 84: a reveal is earned over a few sessions, not two cuts, so the bar rises with rarity.
Roster.tierMax = {
	Prism = 120,
	Radiant = 100,
	Lustrous = 80,
	Polished = 60,
	Rough = 40,
}

Roster.tierBond = {
	Prism = { cut = 5, fight = 5 },
	Radiant = { cut = 10, fight = 10 },
	Lustrous = { cut = 15, fight = 10 },
	Polished = { cut = 20, fight = 15 },
	Rough = { cut = 25, fight = 20 },
}


Roster.families = { "Ember", "Tide", "Verdant", "Gale", "Umbra", "Radiant" }

Roster.familyColour = {
	Ember = Color3.fromRGB(168, 84, 58),
	Tide = Color3.fromRGB(74, 108, 122),
	Verdant = Color3.fromRGB(96, 124, 78),
	Gale = Color3.fromRGB(142, 140, 124),
	Umbra = Color3.fromRGB(84, 70, 100),
	Radiant = Color3.fromRGB(196, 168, 108),
}

Roster.familyCrest = {
	Ember = "flame",
	Tide = "wave",
	Verdant = "leaf",
	Gale = "feather",
	Umbra = "moon",
	Radiant = "sun",
}

-- where she is found. built = the route exists in the world today.
Roster.zones = {
	street = { name = "Wellmouth street", base = Vector3.new(3880, 0, 902), built = true },
	plaza = { name = "Wellmouth plaza", base = Vector3.new(4056, 0, 800), built = true },
	cutting = { name = "Cutting House bench", base = Vector3.new(4148, 0, 760), built = true },
	cave = { name = "Mine mouth", base = Vector3.new(4000, 12.5, 748), built = true },
	deep = { name = "Bottom of the mine", base = Vector3.new(4046, -18, 770), built = true },
	tree = { name = "Great Tree route", base = Vector3.new(4160, 34, 786), built = true },
}

-- ---------------------------------------------------------------- the table
-- id, name, family, rarity, role, ability, hair, skin, cloth, style, zone, slot
local ROWS = {
	-- Prism: two, slowest bond, deepest finds
	{ "sable", "Sable Vane", "Umbra", "Prism", "light-bearer", "Nightglass: bends the lamp light so seams show through rock.", "black", "pale", "charcoal", "long", "deep", 1 },
	{ "orla", "Orla Quill", "Radiant", "Prism", "healer", "Dawn Quill: mends the party every time a seam is cut.", "silver", "warm", "ivory", "braid", "tree", 1 },

	-- Radiant: four
	{ "ines", "Ines Marrow", "Ember", "Radiant", "cutter", "Hot Chisel: every third cut splits two seams.", "red", "warm", "rust", "tied", "deep", 2 },
	{ "brannoc", "Brannoc Wisp", "Gale", "Radiant", "scout", "Long Sight: the next find glows through walls.", "ash", "pale", "grey", "bob", "tree", 2 },
	{ "ysolde", "Ysolde Fen", "Verdant", "Radiant", "healer", "Root Tonic: a cut taken in a fight heals you.", "brown", "warm", "moss", "long", "cave", 1 },
	{ "corin", "Corin Slate", "Tide", "Radiant", "guard", "Tide Wall: one hit a minute is turned away.", "dark", "warm", "slate", "short", "cave", 2 },

	-- Lustrous: seven
	{ "wrenna", "Wrenna Pike", "Tide", "Lustrous", "scout", "Quick Ear: creatures show on the map sooner.", "fair", "pale", "sea", "tied", "street", 1 },
	{ "cass", "Cass Loom", "Ember", "Lustrous", "hauler", "Full Sack: carry twelve more shards before you slow.", "red", "warm", "rust", "bob", "street", 2 },
	{ "nell", "Nell Farrow", "Verdant", "Lustrous", "cutter", "Green Hand: seams near roots cut faster.", "brown", "warm", "moss", "braid", "street", 3 },
	{ "ode", "Ode Ashby", "Gale", "Lustrous", "scout", "Light Step: quiet feet, nothing startles.", "ash", "pale", "grey", "short", "tree", 3 },
	{ "tamsin", "Tamsin Vell", "Umbra", "Lustrous", "guard", "Shade Guard: the dark deals less.", "black", "warm", "charcoal", "long", "deep", 3 },
	{ "rook", "Rook Halloway", "Radiant", "Lustrous", "light-bearer", "Lamp Hand: your lamp reaches further.", "silver", "pale", "ivory", "short", "cave", 3 },
	{ "mira", "Mira Sedge", "Tide", "Lustrous", "healer", "Salt Cloth: bandages work in the wet.", "fair", "warm", "sea", "bob", "street", 4 },

	-- Polished: twelve
	{ "pippa", "Pippa Posy", "Radiant", "Polished", "guard", "Brave Stand: fights give more bond.", "gold", "warm", "gold", "bob", "cutting", 1 },
	{ "bess", "Bess Crag", "Ember", "Polished", "cutter", "Sure Blow: a missed swing still chips.", "red", "warm", "rust", "tied", "plaza", 1 },
	{ "ivo", "Ivo Penn", "Tide", "Polished", "guard", "Brace: stands against a shove.", "dark", "warm", "sea", "short", "plaza", 2 },
	{ "lune", "Lune Mock", "Verdant", "Polished", "hauler", "Soft Fall: dropped ore never scatters.", "brown", "pale", "moss", "long", "plaza", 3 },
	{ "sera", "Sera Thistle", "Gale", "Polished", "scout", "Wind Read: cave air warns of a drop.", "ash", "pale", "grey", "braid", "tree", 4 },
	{ "odile", "Odile Nett", "Umbra", "Polished", "cutter", "Quiet Cut: a cut makes no sound.", "black", "warm", "charcoal", "tied", "deep", 4 },
	{ "fen", "Fen Marlowe", "Radiant", "Polished", "healer", "Warm Cup: rest heals a little more.", "silver", "warm", "ivory", "bob", "cave", 4 },
	{ "greta", "Greta Sorrel", "Ember", "Polished", "hauler", "Iron Back: the sack sits lighter.", "red", "pale", "rust", "bob", "plaza", 4 },
	{ "pip", "Pip Wexley", "Tide", "Polished", "scout", "Low Tide: shallow water never slows you.", "fair", "warm", "sea", "short", "street", 5 },
	{ "anwe", "Anwe Hatch", "Verdant", "Polished", "guard", "Bark Skin: thorns do not bite.", "brown", "warm", "moss", "tied", "plaza", 5 },
	{ "dora", "Dora Penry", "Gale", "Polished", "hauler", "Tall Stack: carries a second crate.", "ash", "warm", "grey", "long", "tree", 5 },
	{ "tove", "Tove Sandry", "Radiant", "Polished", "cutter", "Clean Break: seams open on the second swing.", "silver", "pale", "ivory", "braid", "cutting", 2 },

	-- Rough: eighteen
	{ "mica", "Mica Vale", "Verdant", "Rough", "cutter", "Steady Hand: the first cut of the day is clean.", "brown", "warm", "moss", "bob", "cutting", 3 },
	{ "tavi", "Tavi Flint", "Ember", "Rough", "cutter", "Flint Spark: a spark shows the next seam.", "black", "warm", "rust", "short", "cutting", 4 },
	{ "hild", "Hild Fenwick", "Ember", "Rough", "hauler", "Sure Grip: picks do not slip.", "red", "pale", "rust", "braid", "street", 6 },
	{ "mara", "Mara Copp", "Tide", "Rough", "cutter", "Wet Stone: cuts in the wet still land.", "fair", "warm", "sea", "bob", "street", 7 },
	{ "nan", "Nan Sill", "Verdant", "Rough", "hauler", "Moss Pack: the sack never snags.", "brown", "pale", "moss", "short", "cave", 5 },
	{ "tobit", "Tobit Rye", "Gale", "Rough", "guard", "Watch: you see a fight coming.", "ash", "warm", "grey", "short", "cave", 6 },
	{ "elska", "Elska Dimm", "Umbra", "Rough", "hauler", "Dark Eyes: you carry on in the dark.", "black", "pale", "charcoal", "long", "deep", 5 },
	{ "wren", "Wren Stub", "Radiant", "Rough", "scout", "Small Light: a stub lamp that never dies.", "silver", "warm", "ivory", "bob", "cave", 7 },
	{ "kit", "Kit Tolley", "Ember", "Rough", "scout", "Cinder Trail: marks the way back.", "red", "warm", "rust", "short", "street", 8 },
	{ "sook", "Sook Fern", "Tide", "Rough", "healer", "Cool Cloth: stops a small bleed.", "fair", "pale", "sea", "long", "street", 9 },
	{ "bree", "Bree Odam", "Verdant", "Rough", "scout", "Hedge Path: finds the short way.", "brown", "warm", "moss", "tied", "cave", 8 },
	{ "coby", "Coby Hobb", "Gale", "Rough", "hauler", "Even Load: two sacks, one trip.", "ash", "pale", "grey", "bob", "plaza", 6 },
	{ "lyn", "Lyn Sallow", "Umbra", "Rough", "guard", "Low Guard: takes a bump.", "black", "warm", "charcoal", "bob", "deep", 6 },
	{ "peg", "Peg Doss", "Radiant", "Rough", "hauler", "Bright Load: ore glints in the sack.", "silver", "pale", "ivory", "braid", "plaza", 7 },
	{ "letty", "Letty Brim", "Ember", "Rough", "guard", "Hearth Guard: stands near the fire.", "red", "warm", "rust", "long", "street", 10 },
	{ "ria", "Ria Tull", "Tide", "Rough", "guard", "Wave Step: never slips on wet rock.", "fair", "warm", "sea", "braid", "street", 11 },
	{ "june", "June Moss", "Verdant", "Rough", "cutter", "Root Cut: seams under roots open.", "brown", "warm", "moss", "long", "cutting", 5 },
	{ "ede", "Ede Prowse", "Gale", "Rough", "cutter", "Thin Edge: cuts small seams fast.", "ash", "pale", "grey", "tied", "tree", 6 },
}

-- hair, skin and cloth colours, picked by name so the table stays short
local HAIR = {
	black = Color3.fromRGB(38, 32, 34),
	dark = Color3.fromRGB(58, 44, 38),
	brown = Color3.fromRGB(84, 58, 40),
	red = Color3.fromRGB(122, 62, 42),
	ash = Color3.fromRGB(120, 110, 100),
	silver = Color3.fromRGB(186, 178, 164),
	fair = Color3.fromRGB(150, 118, 74),
	gold = Color3.fromRGB(170, 132, 58),
}

local SKIN = {
	pale = Color3.fromRGB(198, 166, 140),
	warm = Color3.fromRGB(174, 138, 110),
}

local CLOTH = {
	charcoal = Color3.fromRGB(58, 52, 58),
	ivory = Color3.fromRGB(210, 198, 176),
	rust = Color3.fromRGB(122, 72, 52),
	slate = Color3.fromRGB(96, 100, 108),
	moss = Color3.fromRGB(92, 104, 70),
	sea = Color3.fromRGB(70, 94, 106),
	grey = Color3.fromRGB(128, 124, 112),
	gold = Color3.fromRGB(176, 140, 70),
}

-- ---------------------------------------------------------------- her own five colours
-- Pass 107: every girl keeps her own hair, cloth, skin and eye colour; only the thin trim stays her
-- family colour. These are placeholders until the operator's table lands: replace the values, keep the
-- five field names, and nothing else has to change.
local COLOURS = {
	-- The operator's truth table, research/cards/palettes.json, copied value for value. This is the single
	-- source: five colours per girl plus her heritage. Skin is hers alone and never a family colour; the thin
	-- trim stays her family colour. Replace a value here only by changing palettes.json to match.
	{ id = "sable", heritage = "White, pale", hair = Color3.fromRGB(28, 26, 30), cloth = Color3.fromRGB(221, 214, 196), skin = Color3.fromRGB(240, 216, 200), eye = Color3.fromRGB(168, 112, 42), trim = Color3.fromRGB(74, 63, 92) },
	{ id = "orla", heritage = "White, Irish pale", hair = Color3.fromRGB(207, 210, 212), cloth = Color3.fromRGB(236, 226, 200), skin = Color3.fromRGB(245, 224, 210), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "ines", heritage = "Latina", hair = Color3.fromRGB(138, 59, 42), cloth = Color3.fromRGB(168, 60, 42), skin = Color3.fromRGB(217, 169, 126), eye = Color3.fromRGB(138, 90, 48), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "brannoc", heritage = "White, pale", hair = Color3.fromRGB(216, 216, 214), cloth = Color3.fromRGB(207, 210, 205), skin = Color3.fromRGB(241, 222, 210), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "ysolde", heritage = "Mixed, Black and White", hair = Color3.fromRGB(90, 59, 38), cloth = Color3.fromRGB(74, 107, 60), skin = Color3.fromRGB(176, 122, 82), eye = Color3.fromRGB(95, 132, 71), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "corin", heritage = "Black", hair = Color3.fromRGB(58, 42, 34), cloth = Color3.fromRGB(63, 95, 128), skin = Color3.fromRGB(138, 84, 51), eye = Color3.fromRGB(63, 100, 132), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "wrenna", heritage = "White, pale", hair = Color3.fromRGB(217, 196, 138), cloth = Color3.fromRGB(47, 85, 112), skin = Color3.fromRGB(240, 220, 203), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "cass", heritage = "Latina", hair = Color3.fromRGB(110, 51, 36), cloth = Color3.fromRGB(158, 58, 44), skin = Color3.fromRGB(211, 161, 115), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "nell", heritage = "Mixed, Black and White", hair = Color3.fromRGB(74, 51, 36), cloth = Color3.fromRGB(85, 122, 62), skin = Color3.fromRGB(162, 110, 72), eye = Color3.fromRGB(107, 143, 74), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "ode", heritage = "South Asian", hair = Color3.fromRGB(123, 106, 88), cloth = Color3.fromRGB(201, 205, 196), skin = Color3.fromRGB(197, 140, 94), eye = Color3.fromRGB(169, 176, 180), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "tamsin", heritage = "Black", hair = Color3.fromRGB(34, 31, 36), cloth = Color3.fromRGB(59, 58, 64), skin = Color3.fromRGB(95, 58, 34), eye = Color3.fromRGB(123, 106, 147), trim = Color3.fromRGB(74, 63, 92) },
	{ id = "rook", heritage = "East Asian", hair = Color3.fromRGB(213, 216, 218), cloth = Color3.fromRGB(227, 217, 192), skin = Color3.fromRGB(242, 214, 189), eye = Color3.fromRGB(176, 122, 44), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "mira", heritage = "Latina", hair = Color3.fromRGB(201, 169, 120), cloth = Color3.fromRGB(107, 143, 163), skin = Color3.fromRGB(223, 178, 135), eye = Color3.fromRGB(92, 134, 166), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "pippa", heritage = "White, pale", hair = Color3.fromRGB(216, 180, 92), cloth = Color3.fromRGB(201, 162, 74), skin = Color3.fromRGB(243, 221, 198), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "bess", heritage = "White, freckled", hair = Color3.fromRGB(147, 65, 44), cloth = Color3.fromRGB(143, 58, 40), skin = Color3.fromRGB(238, 195, 166), eye = Color3.fromRGB(138, 90, 48), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "ivo", heritage = "Middle Eastern", hair = Color3.fromRGB(59, 43, 36), cloth = Color3.fromRGB(52, 80, 107), skin = Color3.fromRGB(201, 155, 108), eye = Color3.fromRGB(63, 100, 132), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "lune", heritage = "Black", hair = Color3.fromRGB(91, 63, 42), cloth = Color3.fromRGB(70, 96, 58), skin = Color3.fromRGB(107, 66, 39), eye = Color3.fromRGB(107, 143, 74), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "sera", heritage = "East Asian", hair = Color3.fromRGB(169, 176, 172), cloth = Color3.fromRGB(185, 191, 186), skin = Color3.fromRGB(244, 220, 196), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "odile", heritage = "Black", hair = Color3.fromRGB(30, 28, 32), cloth = Color3.fromRGB(52, 52, 58), skin = Color3.fromRGB(83, 49, 29), eye = Color3.fromRGB(123, 106, 147), trim = Color3.fromRGB(74, 63, 92) },
	{ id = "fen", heritage = "Mixed, Black and White", hair = Color3.fromRGB(210, 214, 214), cloth = Color3.fromRGB(230, 220, 196), skin = Color3.fromRGB(169, 115, 71), eye = Color3.fromRGB(176, 122, 44), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "greta", heritage = "White, ruddy", hair = Color3.fromRGB(122, 51, 35), cloth = Color3.fromRGB(150, 58, 42), skin = Color3.fromRGB(234, 192, 164), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "pip", heritage = "East Asian", hair = Color3.fromRGB(203, 176, 122), cloth = Color3.fromRGB(74, 112, 138), skin = Color3.fromRGB(236, 208, 182), eye = Color3.fromRGB(92, 134, 166), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "anwe", heritage = "Black", hair = Color3.fromRGB(87, 59, 38), cloth = Color3.fromRGB(82, 114, 74), skin = Color3.fromRGB(122, 74, 43), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "dora", heritage = "Latina", hair = Color3.fromRGB(216, 203, 166), cloth = Color3.fromRGB(195, 203, 184), skin = Color3.fromRGB(215, 168, 124), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "tove", heritage = "South Asian", hair = Color3.fromRGB(224, 211, 174), cloth = Color3.fromRGB(232, 224, 201), skin = Color3.fromRGB(184, 122, 76), eye = Color3.fromRGB(92, 134, 166), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "mica", heritage = "Black", hair = Color3.fromRGB(107, 74, 46), cloth = Color3.fromRGB(88, 124, 68), skin = Color3.fromRGB(113, 69, 42), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "tavi", heritage = "Latina", hair = Color3.fromRGB(162, 80, 44), cloth = Color3.fromRGB(180, 73, 44), skin = Color3.fromRGB(207, 154, 106), eye = Color3.fromRGB(138, 90, 48), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "hild", heritage = "White, ruddy", hair = Color3.fromRGB(111, 53, 36), cloth = Color3.fromRGB(140, 59, 43), skin = Color3.fromRGB(231, 185, 148), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "mara", heritage = "East Asian", hair = Color3.fromRGB(36, 36, 46), cloth = Color3.fromRGB(61, 90, 118), skin = Color3.fromRGB(245, 220, 198), eye = Color3.fromRGB(63, 100, 132), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "nan", heritage = "South Asian", hair = Color3.fromRGB(68, 46, 32), cloth = Color3.fromRGB(67, 89, 58), skin = Color3.fromRGB(168, 106, 65), eye = Color3.fromRGB(107, 143, 74), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "tobit", heritage = "Middle Eastern", hair = Color3.fromRGB(138, 128, 113), cloth = Color3.fromRGB(141, 154, 143), skin = Color3.fromRGB(205, 158, 112), eye = Color3.fromRGB(169, 176, 180), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "elska", heritage = "Black", hair = Color3.fromRGB(27, 26, 32), cloth = Color3.fromRGB(46, 45, 51), skin = Color3.fromRGB(70, 48, 31), eye = Color3.fromRGB(123, 106, 147), trim = Color3.fromRGB(74, 63, 92) },
	{ id = "wren", heritage = "White, pale", hair = Color3.fromRGB(226, 201, 135), cloth = Color3.fromRGB(233, 223, 198), skin = Color3.fromRGB(242, 219, 196), eye = Color3.fromRGB(92, 134, 166), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "kit", heritage = "Latina", hair = Color3.fromRGB(168, 84, 47), cloth = Color3.fromRGB(184, 78, 44), skin = Color3.fromRGB(216, 163, 115), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "sook", heritage = "East Asian", hair = Color3.fromRGB(61, 44, 36), cloth = Color3.fromRGB(78, 127, 134), skin = Color3.fromRGB(239, 211, 185), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "bree", heritage = "Mixed, Black and White", hair = Color3.fromRGB(220, 199, 154), cloth = Color3.fromRGB(168, 192, 154), skin = Color3.fromRGB(184, 131, 90), eye = Color3.fromRGB(107, 143, 74), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "coby", heritage = "Black", hair = Color3.fromRGB(194, 168, 121), cloth = Color3.fromRGB(168, 179, 159), skin = Color3.fromRGB(143, 92, 55), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "lyn", heritage = "East Asian", hair = Color3.fromRGB(32, 31, 38), cloth = Color3.fromRGB(59, 66, 80), skin = Color3.fromRGB(232, 201, 173), eye = Color3.fromRGB(123, 106, 147), trim = Color3.fromRGB(74, 63, 92) },
	{ id = "peg", heritage = "Latina", hair = Color3.fromRGB(217, 185, 99), cloth = Color3.fromRGB(231, 214, 168), skin = Color3.fromRGB(217, 172, 128), eye = Color3.fromRGB(138, 90, 48), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "letty", heritage = "Middle Eastern", hair = Color3.fromRGB(122, 58, 36), cloth = Color3.fromRGB(127, 52, 36), skin = Color3.fromRGB(192, 144, 95), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "ria", heritage = "South Asian", hair = Color3.fromRGB(34, 33, 42), cloth = Color3.fromRGB(63, 88, 113), skin = Color3.fromRGB(156, 97, 54), eye = Color3.fromRGB(63, 100, 132), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "june", heritage = "Mixed, Black and White", hair = Color3.fromRGB(67, 48, 31), cloth = Color3.fromRGB(69, 96, 60), skin = Color3.fromRGB(164, 113, 74), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "ede", heritage = "White, pale", hair = Color3.fromRGB(179, 184, 182), cloth = Color3.fromRGB(181, 188, 187), skin = Color3.fromRGB(241, 221, 205), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
}

-- Pass 63: every girl gets the one canonical local art path from her id.
function Roster.artPathFor(id)
	if type(id) ~= "string" then
		return ""
	end
	if id == "" or #id > 32 then
		return ""
	end
	if string.match(id, "^[a-z0-9_]+$") == nil then
		return ""
	end
	return Roster.ART_DIR .. "/" .. id .. ".jpg"
end

-- the truth table is an array; key it by id once, so every lookup below finds the row
local BY_ID = {}
for _, row in ipairs(COLOURS) do
	if type(row) == "table" and row.id then
		BY_ID[row.id] = row
	end
end

Roster.all = {}
Roster.byId = {}
Roster.counts = { Prism = 0, Radiant = 0, Lustrous = 0, Polished = 0, Rough = 0 }
Roster.familyCounts = {}
for _, fam in ipairs(Roster.families) do
	Roster.familyCounts[fam] = 0
end

for i, row in ipairs(ROWS) do
	local g = {
		id = row[1],
		name = row[2],
		family = row[3],
		rarity = row[4],
		role = row[5],
		ability = row[6],
		hairName = row[7],
		skinName = row[8],
		clothName = row[9],
		style = row[10],
		zone = row[11],
		slot = row[12],
		order = i,
	}
	g.starter = (g.id == Roster.STARTER)
	g.artPath = Roster.artPathFor(g.id)
	g.hair = HAIR[g.hairName] or HAIR.brown
	g.skin = SKIN[g.skinName] or SKIN.warm
	g.cloth = CLOTH[g.clothName] or CLOTH.moss
	g.familyColour = Roster.familyColour[g.family]
	-- her own five, from COLOURS; the old name tables stay as the fallback.
	-- Pass 113 cause: COLOURS is an ARRAY of rows, so COLOURS[g.id] was nil for all 43 girls and every one fell
	-- back to heritage "Mixed" and the old name tables. That is the whole of the live 43 MISMATCH.
	local own = BY_ID[g.id]
	g.hairColour = (own and own.hair) or g.hair
	g.clothColour = (own and own.cloth) or g.cloth
	g.skinColour = (own and own.skin) or g.skin
	g.eyeColour = (own and own.eye) or g.familyColour
	g.trimColour = (own and own.trim) or g.familyColour
	g.heritage = (own and own.heritage) or "Mixed"
	g.crest = Roster.familyCrest[g.family]
	g.rank = Roster.rankForRarity(g.rarity)
	g.level = Roster.tierRank[g.rarity] * 2 - 1
	g.bondMax = Roster.tierMax[g.rarity] or 100
	g.cutBond = Roster.tierBond[g.rarity].cut
	g.fightBond = Roster.tierBond[g.rarity].fight
	g.zoneName = Roster.zones[g.zone].name
	g.line = g.ability
	table.insert(Roster.all, g)
	Roster.byId[g.id] = g
	Roster.counts[g.rarity] += 1
	if Roster.familyCounts[g.family] ~= nil then
		Roster.familyCounts[g.family] += 1
	end
end

-- where she stands, from her zone and her slot
function Roster.spot(g)
	if g.zone == "tree" then
		local stop = TreeRoute.byId(g.id)
		if stop then
			return stop.pos
		end
	end
	local z = Roster.zones[g.zone]
	if not z then
		return nil
	end
	local i = g.slot or 1
	return z.base + Vector3.new(((i - 1) % 6) * 5 - 12, 0, (math.floor((i - 1) / 6)) * 5 - 2)
end

function Roster.hasFindPath(g)
	if type(g) ~= "table" then
		return false
	end
	local z = Roster.zones[g.zone]
	if not (z and z.built) then
		return false
	end
	return Roster.spot(g) ~= nil
end

function Roster.placed()
	local out = {}
	for _, g in ipairs(Roster.all) do
		local z = Roster.zones[g.zone]
		if z and z.built then
			table.insert(out, g)
		end
	end
	return out
end

function Roster.unplaced()
	local out = {}
	for _, g in ipairs(Roster.all) do
		local z = Roster.zones[g.zone]
		if not (z and z.built) then
			table.insert(out, g)
		end
	end
	return out
end

function Roster.countOf(rarity)
	return Roster.counts[rarity] or 0
end

return Roster
