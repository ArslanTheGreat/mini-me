--!nonstrict
-- ReplicatedStorage/Shared/Roster
-- Pass 61: every girl is one row. Adding a 44th is one line in ROWS. Cards, chibis, the collection,
-- the party and the find spots all read from here, so nothing is copied per girl.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Roster = {}

local TreeRoute = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("TreeRoute"))

-- five rarities, top to bottom
Roster.tiers = { "Prism", "Radiant", "Lustrous", "Polished", "Rough" }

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

-- chibi height in studs, a little by rarity
Roster.tierSize = { Prism = 2.4, Radiant = 2.2, Lustrous = 2.1, Polished = 2.0, Rough = 1.9 }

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
	street = { name = "Wellmouth street", base = Vector3.new(3880, 12.5, 902), built = true },
	plaza = { name = "Wellmouth plaza", base = Vector3.new(4056, 12.5, 800), built = true },
	cutting = { name = "Cutting House bench", base = Vector3.new(4148, 12.5, 764), built = true },
	cave = { name = "mine mouth", base = Vector3.new(4000, 12.5, 748), built = true },
	deep = { name = "bottom of the mine", base = Vector3.new(4046, -18, 770), built = true },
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
	{ id = "sable", hair = Color3.fromRGB(27, 22, 24), cloth = Color3.fromRGB(98, 84, 117), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(88, 67, 140), trim = Color3.fromRGB(84, 70, 100) },
	{ id = "orla", hair = Color3.fromRGB(182, 174, 160), cloth = Color3.fromRGB(117, 102, 77), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(153, 119, 64), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "ines", hair = Color3.fromRGB(126, 63, 42), cloth = Color3.fromRGB(117, 84, 77), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(166, 91, 60), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "brannoc", hair = Color3.fromRGB(131, 121, 109), cloth = Color3.fromRGB(117, 108, 77), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(172, 179, 86), trim = Color3.fromRGB(142, 140, 124) },
	{ id = "ysolde", hair = Color3.fromRGB(73, 51, 34), cloth = Color3.fromRGB(98, 117, 77), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(105, 140, 59), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "corin", hair = Color3.fromRGB(54, 40, 35), cloth = Color3.fromRGB(77, 108, 117), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(55, 130, 153), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "wrenna", hair = Color3.fromRGB(154, 118, 74), cloth = Color3.fromRGB(52, 103, 131), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(80, 135, 166), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "cass", hair = Color3.fromRGB(133, 67, 44), cloth = Color3.fromRGB(131, 76, 52), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(179, 118, 75), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "nell", hair = Color3.fromRGB(73, 51, 34), cloth = Color3.fromRGB(72, 131, 52), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(102, 140, 50), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "ode", hair = Color3.fromRGB(116, 107, 96), cloth = Color3.fromRGB(131, 133, 53), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(153, 139, 73), trim = Color3.fromRGB(142, 140, 124) },
	{ id = "tamsin", hair = Color3.fromRGB(42, 35, 38), cloth = Color3.fromRGB(108, 68, 142), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(120, 70, 166), trim = Color3.fromRGB(84, 70, 100) },
	{ id = "rook", hair = Color3.fromRGB(197, 188, 174), cloth = Color3.fromRGB(133, 114, 53), skin = Color3.fromRGB(202, 170, 144), eye = Color3.fromRGB(179, 163, 64), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "mira", hair = Color3.fromRGB(139, 108, 67), cloth = Color3.fromRGB(77, 130, 145), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(67, 132, 140), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "pippa", hair = Color3.fromRGB(166, 131, 55), cloth = Color3.fromRGB(150, 122, 79), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(153, 119, 64), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "bess", hair = Color3.fromRGB(126, 67, 42), cloth = Color3.fromRGB(145, 88, 77), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(166, 91, 60), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "ivo", hair = Color3.fromRGB(69, 51, 45), cloth = Color3.fromRGB(105, 138, 159), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(86, 135, 179), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "lune", hair = Color3.fromRGB(73, 49, 34), cloth = Color3.fromRGB(114, 145, 77), skin = Color3.fromRGB(198, 166, 140), eye = Color3.fromRGB(105, 140, 59), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "sera", hair = Color3.fromRGB(116, 106, 96), cloth = Color3.fromRGB(150, 131, 79), skin = Color3.fromRGB(202, 170, 144), eye = Color3.fromRGB(153, 136, 55), trim = Color3.fromRGB(142, 140, 124) },
	{ id = "odile", hair = Color3.fromRGB(42, 35, 37), cloth = Color3.fromRGB(124, 99, 166), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(125, 80, 166), trim = Color3.fromRGB(84, 70, 100) },
	{ id = "fen", hair = Color3.fromRGB(197, 190, 174), cloth = Color3.fromRGB(166, 153, 109), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(179, 164, 75), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "greta", hair = Color3.fromRGB(111, 52, 37), cloth = Color3.fromRGB(159, 122, 105), skin = Color3.fromRGB(202, 170, 144), eye = Color3.fromRGB(140, 56, 50), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "pip", hair = Color3.fromRGB(146, 113, 71), cloth = Color3.fromRGB(69, 152, 173), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(73, 135, 153), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "anwe", hair = Color3.fromRGB(88, 60, 41), cloth = Color3.fromRGB(117, 159, 105), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(101, 166, 70), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "dora", hair = Color3.fromRGB(131, 121, 109), cloth = Color3.fromRGB(162, 166, 109), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(171, 179, 64), trim = Color3.fromRGB(142, 140, 124) },
	{ id = "tove", hair = Color3.fromRGB(175, 168, 153), cloth = Color3.fromRGB(182, 136, 73), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(140, 104, 67), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "mica", hair = Color3.fromRGB(80, 53, 37), cloth = Color3.fromRGB(129, 173, 69), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(104, 153, 64), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "tavi", hair = Color3.fromRGB(42, 35, 37), cloth = Color3.fromRGB(173, 84, 69), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(166, 91, 60), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "hild", hair = Color3.fromRGB(133, 67, 44), cloth = Color3.fromRGB(187, 129, 99), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(179, 124, 86), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "mara", hair = Color3.fromRGB(139, 110, 67), cloth = Color3.fromRGB(99, 152, 187), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(59, 131, 140), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "nan", hair = Color3.fromRGB(80, 57, 37), cloth = Color3.fromRGB(115, 187, 99), skin = Color3.fromRGB(202, 170, 144), eye = Color3.fromRGB(99, 153, 55), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "tobit", hair = Color3.fromRGB(124, 112, 103), cloth = Color3.fromRGB(182, 148, 73), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(166, 161, 80), trim = Color3.fromRGB(142, 140, 124) },
	{ id = "elska", hair = Color3.fromRGB(49, 42, 44), cloth = Color3.fromRGB(167, 137, 190), skin = Color3.fromRGB(198, 166, 140), eye = Color3.fromRGB(142, 75, 179), trim = Color3.fromRGB(84, 70, 100) },
	{ id = "wren", hair = Color3.fromRGB(175, 167, 153), cloth = Color3.fromRGB(198, 179, 105), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(140, 96, 50), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "kit", hair = Color3.fromRGB(118, 61, 39), cloth = Color3.fromRGB(200, 141, 132), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(153, 87, 73), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "sook", hair = Color3.fromRGB(154, 124, 74), cloth = Color3.fromRGB(132, 188, 200), skin = Color3.fromRGB(198, 166, 140), eye = Color3.fromRGB(70, 132, 166), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "bree", hair = Color3.fromRGB(95, 63, 44), cloth = Color3.fromRGB(174, 200, 132), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(88, 179, 64), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "coby", hair = Color3.fromRGB(109, 99, 90), cloth = Color3.fromRGB(188, 198, 105), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(140, 119, 67), trim = Color3.fromRGB(142, 140, 124) },
	{ id = "lyn", hair = Color3.fromRGB(34, 29, 31), cloth = Color3.fromRGB(141, 103, 214), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(100, 64, 153), trim = Color3.fromRGB(84, 70, 100) },
	{ id = "peg", hair = Color3.fromRGB(190, 182, 167), cloth = Color3.fromRGB(214, 182, 141), skin = Color3.fromRGB(202, 170, 144), eye = Color3.fromRGB(166, 138, 60), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "letty", hair = Color3.fromRGB(133, 71, 44), cloth = Color3.fromRGB(214, 131, 86), skin = Color3.fromRGB(170, 134, 106), eye = Color3.fromRGB(179, 124, 86), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "ria", hair = Color3.fromRGB(139, 105, 67), cloth = Color3.fromRGB(86, 161, 214), skin = Color3.fromRGB(174, 138, 110), eye = Color3.fromRGB(59, 131, 140), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "june", hair = Color3.fromRGB(80, 54, 37), cloth = Color3.fromRGB(105, 214, 86), skin = Color3.fromRGB(178, 142, 114), eye = Color3.fromRGB(99, 153, 55), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "ede", hair = Color3.fromRGB(124, 113, 103), cloth = Color3.fromRGB(214, 189, 141), skin = Color3.fromRGB(194, 162, 136), eye = Color3.fromRGB(166, 161, 80), trim = Color3.fromRGB(142, 140, 124) },
}

Roster.all = {}
Roster.byId = {}
Roster.counts = { Prism = 0, Radiant = 0, Lustrous = 0, Polished = 0, Rough = 0 }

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
	g.hair = HAIR[g.hairName] or HAIR.brown
	g.skin = SKIN[g.skinName] or SKIN.warm
	g.cloth = CLOTH[g.clothName] or CLOTH.moss
	g.familyColour = Roster.familyColour[g.family]
	-- her own five, from COLOURS; the old name tables stay as the fallback
	local own = COLOURS[g.id]
	g.hairColour = (own and own.hair) or g.hair
	g.clothColour = (own and own.cloth) or g.cloth
	g.skinColour = (own and own.skin) or g.skin
	g.eyeColour = (own and own.eye) or g.familyColour
	g.trimColour = (own and own.trim) or g.familyColour
	g.crest = Roster.familyCrest[g.family]
	g.rank = ({ Prism = "S", Radiant = "A", Lustrous = "B", Polished = "C", Rough = "D" })[g.rarity]
	g.level = Roster.tierRank[g.rarity] * 2 - 1
	g.bondMax = Roster.tierMax[g.rarity] or 100
	g.cutBond = Roster.tierBond[g.rarity].cut
	g.fightBond = Roster.tierBond[g.rarity].fight
	g.chibiSize = Roster.tierSize[g.rarity]
	g.zoneName = Roster.zones[g.zone].name
	g.line = g.ability
	table.insert(Roster.all, g)
	Roster.byId[g.id] = g
	Roster.counts[g.rarity] += 1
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
