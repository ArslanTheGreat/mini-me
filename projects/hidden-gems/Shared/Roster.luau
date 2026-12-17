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

	-- Pass 50: the seven new girls have no find spot yet, so they wait here. built = false keeps them out of
	-- Roster.placed(), so the map and the plinths stay exactly as they are.
	notyet = { name = "not placed yet", base = Vector3.new(4160, 34, 786), built = false },
	-- Pass 187: the six map girls. Neither map is built yet, so each girl waits in her own area and
	-- Roster.placed keeps her out of the BETA world. base is a placeholder until the map lands.
	lanternhalls = { name = "Lantern halls", base = Vector3.new(4160, 34, 786), built = false },
	fungusterraces = { name = "Fungus terraces", base = Vector3.new(4160, 34, 786), built = false },
	drownedstair = { name = "The drowned stair", base = Vector3.new(4160, 34, 786), built = false },
	seamfloor = { name = "The seam floor", base = Vector3.new(4160, 34, 786), built = false },
	brokenbridge = { name = "The broken bridge", base = Vector3.new(4160, 34, 786), built = false },
	farwall = { name = "The far wall", base = Vector3.new(4160, 34, 786), built = false },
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

	-- Pass 50: the seven new girls, rows 44 to 50. None has a find spot yet, so each waits in `notyet` and
	-- Roster.placed keeps her out of the world until the owner picks a place for her.
	-- Their band is the old five-band scale that the card and the bond read; their miner tier and grade are
	-- in miningById below, which is the tier I..III and the rarity word the owner set.
	{ "roselle", "Roselle", "Ember", "Polished", "prospecting", "Rosehip Brooch: points to the sweetest quartz in a seam.", "red", "warm", "ivory", "bob", "notyet", 1 },
	{ "isolde", "Isolde", "Umbra", "Lustrous", "excavation", "Obsidian Edge: splits a glass-hard seam without a chip.", "black", "pale", "charcoal", "short", "notyet", 2 },
	{ "nellmoon", "Nell Moon", "Tide", "Lustrous", "surveying", "Crescent Lantern: the dark ahead of her lamp is never empty.", "silver", "pale", "ivory", "bob", "notyet", 3 },
	{ "sakura", "Sakura", "Verdant", "Lustrous", "preservation", "Petal Press: keeps a brittle seam whole on the way up.", "red", "warm", "ivory", "braid", "notyet", 4 },
	{ "oren", "Oren", "Radiant", "Radiant", "prospecting", "Resin Cast: a fossil seam gives up all that it holds.", "gold", "warm", "gold", "long", "notyet", 5 },
	{ "vireo", "Vireo", "Verdant", "Prism", "endurance", "Serpent Scale: she is on her feet before the dust settles.", "brown", "warm", "moss", "long", "notyet", 6 },
	{ "halo", "Halo", "Radiant", "Prism", "precision", "Diamond Set: every cut lands on the facet line.", "silver", "pale", "ivory", "long", "notyet", 7 },
	-- Pass 187: the six map girls. Each is locked to one map. Her mine tier, grade, role and stats are in
	-- miningById below; her band here is the card scale, as for every row above. No BETA pool row names
	-- her: her row lives in her own map, which is built later.
	{ "tamwick", "Tam Wick", "Ember", "Lustrous", "guard", "Wax Seal: a dipped seam comes up whole, never chipped.", "red", "warm", "rust", "short", "lanternhalls", 1 },

	{ "nessagill", "Nessa Gill", "Verdant", "Lustrous", "healer", "Spore Bloom: broken ore gives up a little more in her hands.", "brown", "pale", "moss", "braid", "fungusterraces", 2 },

	{ "orieltallow", "Oriel Tallow", "Radiant", "Prism", "precision", "Lamp Cage: every cut lands on the facet line while her light holds.", "gold", "pale", "charcoal", "long", "drownedstair", 3 },

	{ "astrapell", "Astra Pell", "Radiant", "Lustrous", "cutter", "Star Chalk: her mark shows the seam line before the first cut.", "silver", "pale", "slate", "short", "seamfloor", 1 },

	{ "vesperloam", "Vesper Loam", "Gale", "Lustrous", "scout", "Bridge Line: she finds the way across broken ground without a slip.", "ash", "warm", "grey", "long", "brokenbridge", 2 },

	{ "cygnetrill", "Cygnet Rill", "Umbra", "Radiant", "light-bearer", "Sighting Brass: her brass sight reads the far wall and marks what the dark hides.", "dark", "pale", "charcoal", "long", "farwall", 3 },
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
	{ id = "ysolde", heritage = "Mixed, Black and white", hair = Color3.fromRGB(90, 59, 38), cloth = Color3.fromRGB(74, 107, 60), skin = Color3.fromRGB(176, 122, 82), eye = Color3.fromRGB(95, 132, 71), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "corin", heritage = "Black", hair = Color3.fromRGB(58, 42, 34), cloth = Color3.fromRGB(63, 95, 128), skin = Color3.fromRGB(138, 84, 51), eye = Color3.fromRGB(63, 100, 132), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "wrenna", heritage = "White, pale", hair = Color3.fromRGB(217, 196, 138), cloth = Color3.fromRGB(47, 85, 112), skin = Color3.fromRGB(240, 220, 203), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "cass", heritage = "Latina", hair = Color3.fromRGB(110, 51, 36), cloth = Color3.fromRGB(158, 58, 44), skin = Color3.fromRGB(211, 161, 115), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "nell", heritage = "Mixed, Black and white", hair = Color3.fromRGB(74, 51, 36), cloth = Color3.fromRGB(85, 122, 62), skin = Color3.fromRGB(162, 110, 72), eye = Color3.fromRGB(107, 143, 74), trim = Color3.fromRGB(79, 107, 58) },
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
	{ id = "fen", heritage = "Mixed, Black and white", hair = Color3.fromRGB(210, 214, 214), cloth = Color3.fromRGB(230, 220, 196), skin = Color3.fromRGB(169, 115, 71), eye = Color3.fromRGB(176, 122, 44), trim = Color3.fromRGB(176, 138, 62) },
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
	{ id = "bree", heritage = "Mixed, Black and white", hair = Color3.fromRGB(220, 199, 154), cloth = Color3.fromRGB(168, 192, 154), skin = Color3.fromRGB(184, 131, 90), eye = Color3.fromRGB(107, 143, 74), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "coby", heritage = "Black", hair = Color3.fromRGB(194, 168, 121), cloth = Color3.fromRGB(168, 179, 159), skin = Color3.fromRGB(143, 92, 55), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "lyn", heritage = "East Asian", hair = Color3.fromRGB(32, 31, 38), cloth = Color3.fromRGB(59, 66, 80), skin = Color3.fromRGB(232, 201, 173), eye = Color3.fromRGB(123, 106, 147), trim = Color3.fromRGB(74, 63, 92) },
	{ id = "peg", heritage = "Latina", hair = Color3.fromRGB(217, 185, 99), cloth = Color3.fromRGB(231, 214, 168), skin = Color3.fromRGB(217, 172, 128), eye = Color3.fromRGB(138, 90, 48), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "letty", heritage = "Middle Eastern", hair = Color3.fromRGB(122, 58, 36), cloth = Color3.fromRGB(127, 52, 36), skin = Color3.fromRGB(192, 144, 95), eye = Color3.fromRGB(122, 83, 52), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "ria", heritage = "South Asian", hair = Color3.fromRGB(34, 33, 42), cloth = Color3.fromRGB(63, 88, 113), skin = Color3.fromRGB(156, 97, 54), eye = Color3.fromRGB(63, 100, 132), trim = Color3.fromRGB(51, 86, 110) },
	{ id = "june", heritage = "Mixed, Black and white", hair = Color3.fromRGB(67, 48, 31), cloth = Color3.fromRGB(69, 96, 60), skin = Color3.fromRGB(164, 113, 74), eye = Color3.fromRGB(78, 122, 63), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "ede", heritage = "White, pale", hair = Color3.fromRGB(179, 184, 182), cloth = Color3.fromRGB(181, 188, 187), skin = Color3.fromRGB(241, 221, 205), eye = Color3.fromRGB(138, 143, 150), trim = Color3.fromRGB(111, 114, 104) },
	-- Pass 50: the seven new girls. Their colours come from the brief; heritage is a placeholder, because the
	-- owner has not set it. Her trim stays her family colour, as for the other 43.
	{ id = "roselle", heritage = "Mixed", hair = Color3.fromRGB(214, 146, 156), cloth = Color3.fromRGB(150, 92, 100), skin = Color3.fromRGB(240, 214, 196), eye = Color3.fromRGB(176, 96, 104), trim = Color3.fromRGB(168, 84, 58) },
	{ id = "isolde", heritage = "Mixed", hair = Color3.fromRGB(30, 28, 32), cloth = Color3.fromRGB(58, 50, 54), skin = Color3.fromRGB(236, 210, 190), eye = Color3.fromRGB(186, 56, 46), trim = Color3.fromRGB(84, 70, 100) },
	{ id = "nellmoon", heritage = "Mixed", hair = Color3.fromRGB(226, 230, 232), cloth = Color3.fromRGB(208, 208, 198), skin = Color3.fromRGB(242, 224, 210), eye = Color3.fromRGB(124, 168, 200), trim = Color3.fromRGB(74, 108, 122) },
	{ id = "sakura", heritage = "Mixed", hair = Color3.fromRGB(212, 154, 160), cloth = Color3.fromRGB(186, 148, 148), skin = Color3.fromRGB(238, 208, 190), eye = Color3.fromRGB(158, 96, 104), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "oren", heritage = "Mixed", hair = Color3.fromRGB(196, 152, 76), cloth = Color3.fromRGB(142, 104, 64), skin = Color3.fromRGB(228, 188, 150), eye = Color3.fromRGB(200, 136, 44), trim = Color3.fromRGB(196, 168, 108) },
	{ id = "vireo", heritage = "Mixed", hair = Color3.fromRGB(78, 118, 78), cloth = Color3.fromRGB(72, 98, 82), skin = Color3.fromRGB(208, 172, 140), eye = Color3.fromRGB(176, 152, 68), trim = Color3.fromRGB(96, 124, 78) },
	{ id = "halo", heritage = "Mixed", hair = Color3.fromRGB(234, 228, 210), cloth = Color3.fromRGB(226, 222, 212), skin = Color3.fromRGB(246, 230, 216), eye = Color3.fromRGB(206, 186, 132), trim = Color3.fromRGB(196, 168, 108) },
	-- Pass 187: the six map girls, from the look in the brief. Heritage is a placeholder, as for Pass 50;
	-- the trim stays the family colour.
	{ id = "tamwick", heritage = "Mixed", hair = Color3.fromRGB(176, 92, 58), cloth = Color3.fromRGB(122, 86, 62), skin = Color3.fromRGB(240, 214, 190), eye = Color3.fromRGB(214, 150, 48), trim = Color3.fromRGB(138, 59, 38) },
	{ id = "nessagill", heritage = "Mixed", hair = Color3.fromRGB(86, 110, 70), cloth = Color3.fromRGB(150, 140, 110), skin = Color3.fromRGB(238, 206, 182), eye = Color3.fromRGB(110, 120, 70), trim = Color3.fromRGB(79, 107, 58) },
	{ id = "orieltallow", heritage = "Mixed", hair = Color3.fromRGB(226, 206, 150), cloth = Color3.fromRGB(40, 40, 48), skin = Color3.fromRGB(232, 204, 182), eye = Color3.fromRGB(120, 140, 160), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "astrapell", heritage = "Mixed", hair = Color3.fromRGB(232, 232, 236), cloth = Color3.fromRGB(90, 100, 140), skin = Color3.fromRGB(242, 220, 204), eye = Color3.fromRGB(96, 150, 220), trim = Color3.fromRGB(176, 138, 62) },
	{ id = "vesperloam", heritage = "Mixed", hair = Color3.fromRGB(124, 142, 160), cloth = Color3.fromRGB(140, 124, 96), skin = Color3.fromRGB(230, 198, 172), eye = Color3.fromRGB(110, 120, 130), trim = Color3.fromRGB(111, 114, 104) },
	{ id = "cygnetrill", heritage = "Mixed", hair = Color3.fromRGB(92, 66, 132), cloth = Color3.fromRGB(44, 40, 62), skin = Color3.fromRGB(226, 198, 182), eye = Color3.fromRGB(110, 90, 150), trim = Color3.fromRGB(74, 63, 92) },
}

-- the truth table is an array; key it by id once, so every lookup below finds the row
local BY_ID = {}
for _, row in ipairs(COLOURS) do
	if type(row) == "table" and row.id then
		BY_ID[row.id] = row
	end
end

-- Mining v0.3. Independent of legacy grades, levels and bond rewards.
local function ability(name, kind, quality, percent, effect, offline)
	return {name=name, type=kind, quality=quality, bonusPercent=percent,
		effect=string.format("+%d%% %s", percent, effect), offline=offline,
		scope=if kind == "passive" then "general" else "specialised"}
end

local function profile(tier, rarity, mineral, role, power, speed, luck, endurance, personality, first, second)
	return {tier=tier, rarity=rarity, mineral=mineral, role=role, level=1,
		stats={Power=power, Speed=speed, Luck=luck, Endurance=endurance},
		total=power+speed+luck+endurance, personality=personality, abilities={first, second}}
end

local miningById = {
	sable = profile(5, "Diamond", "Amethyst", "surveying", 503, 551, 958, 384,
		"Counts echoes on her fingers.",
		ability("Nightglass", "conditional", 10, 105, "rare finds in unlit seams", true),
		ability("Violet Lens", "passive", 7, 37, "survey range", false)),
	orla = profile(5, "Mythical", "Heliodor", "support", 583, 760, 431, 760,
		"Leaves a warm lantern by every bunk.",
		ability("Dawn Quill", "conditional", 13, 96, "crew progress at dawn", true),
		ability("First Light", "passive", 12, 38, "crew progress", true)),
	ines = profile(4, "Legendary", "Garnet", "multiplication", 342, 120, 315, 148,
		"Taps out a waltz before each shift.",
		ability("Hot Chisel", "triggered", 16, 79, "extra chips on every third cut", true),
		ability("Kiln Song", "passive", 17, 36, "chip yield", true)),
	brannoc = profile(4, "Mythical", "Celestine", "exploration", 218, 436, 278, 278,
		"Races her shadow to each new marker.",
		ability("Long Sight", "conditional", 19, 117, "survey range on unmapped routes", false),
		ability("Cloud Line", "passive", 8, 32, "mapping speed", false)),
	ysolde = profile(3, "Epic", "Epidote", "endurance", 102, 70, 43, 176,
		"Names the sprouts in her lunch tin.",
		ability("Root Tonic", "conditional", 11, 44, "full efficiency time near roots", true),
		ability("Sap Reserve", "passive", 13, 24, "full efficiency time", true)),
	corin = profile(3, "Legendary", "Kyanite", "preservation", 83, 74, 124, 132,
		"Checks the pack seals twice.",
		ability("Tide Wall", "conditional", 14, 74, "intact yield in flooded shafts", true),
		ability("Blue Brace", "passive", 18, 38, "intact yield", true)),
	wrenna = profile(2, "Rare", "Apatite", "surveying", 35, 38, 66, 26,
		"Knows each tunnel by its drip.",
		ability("Quick Ear", "conditional", 17, 36, "survey range near running water", false),
		ability("Ripple Map", "passive", 9, 13, "survey range", false)),
	cass = profile(2, "Epic", "Pyrope", "transport", 56, 47, 14, 58,
		"Always has room for one more sample.",
		ability("Full Sack", "conditional", 20, 60, "haul speed above half capacity", true),
		ability("Sling Knot", "passive", 14, 25, "haul speed", true)),
	nell = profile(2, "Rare", "Peridot", "excavation", 72, 33, 15, 31,
		"Wishes good morning to the roots.",
		ability("Green Hand", "conditional", 12, 30, "progress under roots", true),
		ability("Leaf Wedge", "passive", 19, 19, "progress", true)),
	ode = profile(3, "Uncommon", "Selenite", "exploration", 53, 107, 68, 68,
		"Whistles only on the way home.",
		ability("Light Step", "conditional", 15, 21, "mapping speed on narrow ledges", false),
		ability("Breeze Mark", "passive", 10, 9, "mapping speed", false)),
	tamsin = profile(4, "Rare", "Onyx", "endurance", 196, 136, 83, 339,
		"Prefers the last watch and cold tea.",
		ability("Shade Guard", "conditional", 18, 38, "full efficiency time in darkness", true),
		ability("Velvet Rest", "passive", 15, 17, "full efficiency time", true)),
	rook = profile(2, "Legendary", "Citrine", "prospecting", 34, 34, 87, 26,
		"Polishes the lamp before her boots.",
		ability("Lamp Hand", "conditional", 10, 63, "rare finds in lamplight", true),
		ability("Honey Glow", "passive", 20, 40, "rare find chance", true)),
	mira = profile(2, "Uncommon", "Halite", "refinement", 28, 41, 44, 20,
		"Folds each cloth into a tiny boat.",
		ability("Salt Cloth", "conditional", 13, 20, "clean yield from brine", true),
		ability("Fine Rinse", "passive", 11, 9, "clean yield", true)),
	pippa = profile(1, "Rare", "Sunstone", "support", 17, 22, 12, 22,
		"Talks through every shower of sparks.",
		ability("Spark Chorus", "conditional", 16, 35, "crew progress on paired cuts", true),
		ability("Good Cheer", "passive", 16, 18, "crew progress", true)),
	bess = profile(1, "Uncommon", "Hematite", "excavation", 32, 15, 7, 12,
		"Laughs loudest at her own mistakes.",
		ability("Sure Blow", "conditional", 19, 24, "progress on cracked seams", true),
		ability("Red Heel", "passive", 7, 7, "progress", true)),
	ivo = profile(2, "Common", "Sodalite", "preservation", 21, 22, 36, 38,
		"Keeps a tidy ledger of close calls.",
		ability("Brace", "conditional", 11, 11, "intact yield from loose shale", true),
		ability("Firm Set", "passive", 12, 6, "intact yield", true)),
	lune = profile(1, "Epic", "Moonstone", "preservation", 17, 17, 25, 28,
		"Catches falling leaves for luck.",
		ability("Soft Fall", "conditional", 14, 50, "intact yield on steep slopes", true),
		ability("Down Lining", "passive", 17, 27, "intact yield", true)),
	sera = profile(3, "Rare", "Lepidolite", "surveying", 83, 80, 141, 58,
		"Can tell a draft from a sigh.",
		ability("Wind Read", "conditional", 17, 36, "survey range in open vents", false),
		ability("Air Trace", "passive", 8, 13, "survey range", false)),
	odile = profile(4, "Uncommon", "Smoky Quartz", "precision", 183, 195, 151, 101,
		"Hums so quietly only her lamp knows.",
		ability("Quiet Cut", "conditional", 20, 25, "clean cuts on brittle crystals", true),
		ability("Silk Edge", "passive", 13, 10, "clean cut chance", true)),
	fen = profile(2, "Uncommon", "Golden Beryl", "support", 29, 37, 21, 37,
		"Packs a spare cup for a stranger.",
		ability("Warm Cup", "triggered", 12, 19, "crew stamina after a break", false),
		ability("Tea Round", "passive", 18, 11, "crew progress", true)),
	greta = profile(1, "Common", "Magnetite", "transport", 18, 14, 5, 18,
		"Insists the uphill path is shorter.",
		ability("Iron Back", "conditional", 15, 13, "capacity for iron ore", true),
		ability("Broad Strap", "passive", 9, 5, "haul speed", true)),
	pip = profile(1, "Uncommon", "Aquamarine", "adaptation", 16, 20, 11, 15,
		"Times her jokes to the tide.",
		ability("Low Tide", "conditional", 18, 24, "progress in shallows", true),
		ability("Foam Step", "passive", 14, 10, "progress", true)),
	anwe = profile(2, "Common", "Serpentine", "endurance", 28, 19, 12, 49,
		"Keeps a pressed fern in her cap.",
		ability("Bark Wrap", "conditional", 10, 10, "full efficiency time in tangled roots", true),
		ability("Green Rest", "passive", 19, 8, "full efficiency time", true)),
	dora = profile(3, "Epic", "Barite", "transport", 131, 99, 36, 130,
		"Stacks lunch boxes by weight.",
		ability("Tall Stack", "conditional", 13, 48, "capacity for boxed crystals", true),
		ability("Level Load", "passive", 10, 21, "haul speed", true)),
	tove = profile(2, "Rare", "Topaz", "transformation", 34, 25, 63, 32,
		"Saves every offcut in a numbered jar.",
		ability("Clean Break", "triggered", 16, 35, "dust conversion yield on second passes", true),
		ability("Gold Sieve", "passive", 15, 17, "dust conversion yield", true)),
	mica = profile(1, "Common", "Mica", "precision", 17, 18, 12, 9,
		"Listens to the moss before she speaks.",
		ability("Steady Hand", "triggered", 19, 15, "clean cuts on the first seam each day", true),
		ability("Thin Sheet", "passive", 20, 8, "clean cut chance", true)),
	tavi = profile(1, "Common", "Flint", "prospecting", 10, 10, 25, 8,
		"Has a dry joke ready for every delay.",
		ability("Flint Spark", "conditional", 11, 11, "rare finds on fresh faces", true),
		ability("Ember Fleck", "passive", 11, 6, "rare find chance", true)),
	hild = profile(1, "Common", "Cuprite", "excavation", 23, 12, 6, 9,
		"Never lends out her lucky gloves.",
		ability("Sure Grip", "conditional", 14, 12, "progress on slick rock", true),
		ability("Palm Fit", "passive", 16, 7, "progress", true)),
	mara = profile(1, "Uncommon", "Chrysocolla", "adaptation", 18, 22, 10, 16,
		"Collects rain in chipped blue mugs.",
		ability("Wet Stone", "conditional", 17, 23, "progress on dripping seams", true),
		ability("Pool Rhythm", "passive", 7, 7, "progress", true)),
	nan = profile(2, "Common", "Malachite", "transport", 38, 29, 10, 38,
		"Mends torn straps with green thread.",
		ability("Moss Pack", "conditional", 20, 15, "haul speed in low tunnels", true),
		ability("Soft Sling", "passive", 12, 6, "haul speed", true)),
	tobit = profile(2, "Uncommon", "Gypsum", "surveying", 26, 29, 50, 19,
		"Sketches each bend as a little bird.",
		ability("Watch", "conditional", 12, 19, "survey range at forks", false),
		ability("Chalk Arrow", "passive", 17, 11, "survey range", false)),
	elska = profile(3, "Common", "Black Spinel", "prospecting", 47, 55, 124, 37,
		"Can pick out a familiar footfall in the dark.",
		ability("Dark Eyes", "conditional", 15, 13, "rare finds after dusk", true),
		ability("Black Gleam", "passive", 8, 5, "rare find chance", true)),
	wren = profile(1, "Common", "Calcite", "support", 12, 15, 9, 16,
		"Saves the last wick for a friend.",
		ability("Small Light", "conditional", 18, 14, "crew progress near a lantern", true),
		ability("Wick Trim", "passive", 13, 6, "crew progress", true)),
	kit = profile(1, "Uncommon", "Carnelian", "exploration", 11, 21, 14, 13,
		"Draws smiling faces on trail signs.",
		ability("Cinder Trail", "conditional", 10, 18, "mapping speed on return trips", false),
		ability("Coal Mark", "passive", 18, 11, "mapping speed", false)),
	sook = profile(1, "Common", "Turquoise", "preservation", 10, 11, 16, 17,
		"Wraps even the smallest chip with care.",
		ability("Cool Cloth", "conditional", 13, 12, "intact yield from hot seams", true),
		ability("Mist Wrap", "passive", 9, 5, "intact yield", true)),
	bree = profile(2, "Rare", "Jade", "exploration", 31, 54, 34, 35,
		"Always takes the path with more ferns.",
		ability("Hedge Path", "conditional", 16, 35, "mapping speed in root tunnels", false),
		ability("Fern Compass", "passive", 14, 16, "mapping speed", false)),
	coby = profile(1, "Common", "Dolomite", "transport", 17, 15, 6, 18,
		"Balances two bags by ear.",
		ability("Even Load", "conditional", 19, 15, "haul speed with paired sacks", true),
		ability("Side Buckle", "passive", 19, 8, "haul speed", true)),
	lyn = profile(3, "Uncommon", "Fluorite", "preservation", 55, 58, 84, 92,
		"Pockets smooth stones to share later.",
		ability("Low Cradle", "conditional", 11, 18, "intact yield from low seams", true),
		ability("Violet Pad", "passive", 10, 9, "intact yield", true)),
	peg = profile(1, "Common", "Pyrite", "refinement", 12, 15, 16, 7,
		"Sorts shiny flecks into constellations.",
		ability("Bright Load", "conditional", 14, 12, "clean yield from mixed gravel", true),
		ability("Brass Mesh", "passive", 15, 7, "clean yield", true)),
	letty = profile(1, "Rare", "Fire Opal", "transformation", 17, 13, 32, 17,
		"Bakes bread in the cooling kiln.",
		ability("Hearth Bloom", "conditional", 17, 36, "dust conversion yield near heat", true),
		ability("Kiln Sweep", "passive", 20, 20, "dust conversion yield", true)),
	ria = profile(1, "Common", "Larimar", "adaptation", 14, 17, 8, 14,
		"Skips puddles in perfect time.",
		ability("Wave Step", "conditional", 20, 15, "progress on submerged seams", true),
		ability("Ebb Beat", "passive", 11, 6, "progress", true)),
	june = profile(1, "Uncommon", "Moss Agate", "excavation", 29, 13, 6, 12,
		"Plants a seed at each old dig.",
		ability("Root Cut", "conditional", 12, 19, "progress below moss", true),
		ability("Green Notch", "passive", 16, 11, "progress", true)),
	ede = profile(2, "Common", "Quartz", "precision", 35, 37, 29, 19,
		"Carves tiny stars into scrap wood.",
		ability("Thin Edge", "conditional", 15, 13, "clean cuts on small seams", true),
		ability("Feather Tip", "passive", 7, 5, "clean cut chance", true)),

	-- Pass 50: rows 44 to 50. Four stats sum inside the Config.Gemkin levelOneBudget of her tier and rarity;
	-- each ability percent sits inside abilityPercent for her rarity, quality inside 1..20.
	roselle = profile(1, "Uncommon", "Quartz", "prospecting", 16, 17, 21, 12,
		"Keeps a rosehip in her pocket for luck.",
		ability("Bead Light", "conditional", 13, 22, "rare finds on rose quartz faces", true),
		ability("Rosehip Charm", "passive", 9, 9, "rare find chance", true)),
	isolde = profile(2, "Rare", "Obsidian", "excavation", 54, 31, 22, 61,
		"Pulls her gloves tighter before the first swing.",
		ability("Obsidian Edge", "conditional", 17, 38, "progress on glass-hard seams", true),
		ability("Ember Grip", "passive", 12, 11, "progress", true)),
	nellmoon = profile(1, "Rare", "Moonstone", "surveying", 14, 21, 33, 11,
		"Hangs her lantern where the dark is deepest.",
		ability("Crescent Lantern", "conditional", 18, 39, "survey range in total dark", false),
		ability("Moon Sheen", "passive", 15, 17, "survey range", false)),
	sakura = profile(1, "Epic", "Rhodonite", "preservation", 21, 24, 18, 34,
		"Wraps each find twice and labels the paper.",
		ability("Petal Press", "conditional", 19, 56, "intact yield from brittle rose seams", true),
		ability("Curator Wrap", "passive", 16, 27, "intact yield", true)),
	oren = profile(2, "Legendary", "Amber", "prospecting", 71, 44, 63, 36,
		"Knows every pocket of her coat by touch.",
		ability("Resin Cast", "conditional", 18, 84, "rare finds inside fossil seams", true),
		ability("Deep Pocket", "passive", 14, 33, "rare find chance", true)),
	vireo = profile(2, "Mythical", "Serpentine", "endurance", 62, 74, 41, 82,
		"Turns her bangle when she is thinking.",
		ability("Serpent Scale", "conditional", 19, 111, "full efficiency time after a knockdown", true),
		ability("Gold Vein", "passive", 17, 46, "full efficiency time", true)),
	halo = profile(3, "Diamond", "Diamond", "precision", 198, 141, 122, 177,
		"Sets her crown straight, then never moves again.",
		ability("Diamond Set", "conditional", 20, 143, "clean cuts on faceted seams", true),
		ability("White Measure", "passive", 18, 57, "clean cut chance", true)),
	-- Pass 187: the six map girls. Four stats inside Config.Gemkin.levelOneBudget of her tier and grade;
	-- each ability percent inside abilityPercent for her grade, quality inside 1..20.
	tamwick = profile(2, "Rare", "Tallowstone", "preservation", 34, 30, 38, 54,
		"Wipes the lamp glass before every shift.",
		ability("Wax Seal", "conditional", 13, 26, "intact yield near lamp light", true),
		ability("Tallow Bank", "passive", 9, 14, "intact yield", true)),

	nessagill = profile(2, "Epic", "Sporestone", "refinement", 40, 36, 56, 46,
		"Smells the ore before she cuts it.",
		ability("Spore Bloom", "conditional", 15, 40, "rare finds in damp seams", true),
		ability("Soft Spores", "passive", 10, 22, "rare find chance", true)),

	orieltallow = profile(3, "Mythical", "Lumenite", "precision", 132, 118, 150, 140,
		"Sets the lamp down before she speaks.",
		ability("Lamp Cage", "conditional", 18, 86, "clean cuts on faceted seams", true),
		ability("Steady Glass", "passive", 14, 38, "clean cut chance", true)),

	astrapell = profile(2, "Rare", "Starstone", "precision", 46, 38, 42, 28,
		"Marks the seam, then checks the mark.",
		ability("Star Chalk", "conditional", 13, 30, "clean cuts on faceted seams", true),
		ability("Pouch Measure", "passive", 8, 13, "rare find chance", true)),

	vesperloam = profile(2, "Epic", "Nightclay", "exploration", 34, 64, 38, 40,
		"Counts the planks she crosses.",
		ability("Bridge Line", "conditional", 16, 44, "mapping speed on narrow ledges", false),
		ability("Rope Coil", "passive", 11, 20, "mapping speed", false)),

	cygnetrill = profile(3, "Legendary", "Meridianite", "surveying", 88, 70, 128, 86,
		"Reads the far wall the way others read a page.",
		ability("Sighting Brass", "conditional", 17, 62, "rare finds in unlit seams", true),
		ability("Far Wall Eye", "passive", 14, 30, "survey range", true)),
}

-- Pass 187: the map each girl is locked to. Every girl not listed here is BETA, so the BETA map, its
-- pools and its rows stay exactly as they were. The six listed here have no row in BETA.
local MAP_OF = {
	tamwick = "HollowLanterns",
	nessagill = "HollowLanterns",
	orieltallow = "HollowLanterns",
	astrapell = "LostMeridian",
	vesperloam = "LostMeridian",
	cygnetrill = "LostMeridian",
}

Roster.mapOf = MAP_OF
Roster.maps = { "BETA", "HollowLanterns", "LostMeridian" }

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
	g.rank = ({ Prism = "S", Radiant = "A", Lustrous = "B", Polished = "C", Rough = "D" })[g.rarity]
	g.level = Roster.tierRank[g.rarity] * 2 - 1
	g.bondMax = Roster.tierMax[g.rarity] or 100
	g.cutBond = Roster.tierBond[g.rarity].cut
	g.fightBond = Roster.tierBond[g.rarity].fight
	g.chibiSize = Roster.tierSize[g.rarity]
	g.zoneName = Roster.zones[g.zone].name
	g.line = g.ability
	g.mining = miningById[g.id]
	g.map = MAP_OF[g.id] or "BETA"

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

-- PASS 186: the channel and the condition of every ability, written out. GemkinMine reads this table and
-- never guesses a channel from English words again. channel: progress, luck or endurance.
Roster.ABILITY_PLAN = {
	["Air Trace"] = { channel = "progress", condition = "cracked" },
	["Bark Wrap"] = { channel = "endurance", condition = "cracked" },
	["Bead Light"] = { channel = "luck", condition = "cracked" },
	["Black Gleam"] = { channel = "luck", condition = "cracked" },
	["Blue Brace"] = { channel = "luck", condition = "cracked" },
	["Brace"] = { channel = "luck", condition = "cracked" },
	["Brass Mesh"] = { channel = "luck", condition = "cracked" },
	["Breeze Mark"] = { channel = "progress", condition = "cracked" },
	["Bright Load"] = { channel = "luck", condition = "cracked" },
	["Broad Strap"] = { channel = "progress", condition = "cracked" },
	["Chalk Arrow"] = { channel = "progress", condition = "cracked" },
	["Cinder Trail"] = { channel = "progress", condition = "cracked" },
	["Clean Break"] = { channel = "luck", condition = "cracked" },
	["Cloud Line"] = { channel = "progress", condition = "cracked" },
	["Coal Mark"] = { channel = "progress", condition = "cracked" },
	["Cool Cloth"] = { channel = "luck", condition = "cracked" },
	["Crescent Lantern"] = { channel = "progress", condition = "deep" },
	["Curator Wrap"] = { channel = "luck", condition = "cracked" },
	["Dark Eyes"] = { channel = "luck", condition = "deep" },
	["Dawn Quill"] = { channel = "progress", condition = "cracked" },
	["Deep Pocket"] = { channel = "luck", condition = "cracked" },
	["Diamond Set"] = { channel = "luck", condition = "cracked" },
	["Down Lining"] = { channel = "luck", condition = "cracked" },
	["Ebb Beat"] = { channel = "progress", condition = "cracked" },
	["Ember Fleck"] = { channel = "luck", condition = "cracked" },
	["Ember Grip"] = { channel = "progress", condition = "cracked" },
	["Even Load"] = { channel = "progress", condition = "cracked" },
	["Feather Tip"] = { channel = "luck", condition = "cracked" },
	["Fern Compass"] = { channel = "progress", condition = "cracked" },
	["Fine Rinse"] = { channel = "luck", condition = "cracked" },
	["Firm Set"] = { channel = "luck", condition = "cracked" },
	["First Light"] = { channel = "progress", condition = "cracked" },
	["Flint Spark"] = { channel = "luck", condition = "first" },
	["Foam Step"] = { channel = "progress", condition = "cracked" },
	["Full Sack"] = { channel = "progress", condition = "cracked" },
	["Gold Sieve"] = { channel = "luck", condition = "cracked" },
	["Gold Vein"] = { channel = "endurance", condition = "cracked" },
	["Good Cheer"] = { channel = "progress", condition = "cracked" },
	["Green Hand"] = { channel = "progress", condition = "cracked" },
	["Green Notch"] = { channel = "progress", condition = "cracked" },
	["Green Rest"] = { channel = "endurance", condition = "cracked" },
	["Hearth Bloom"] = { channel = "luck", condition = "cracked" },
	["Hedge Path"] = { channel = "progress", condition = "cracked" },
	["Honey Glow"] = { channel = "luck", condition = "cracked" },
	["Hot Chisel"] = { channel = "progress", condition = "cracked" },
	["Iron Back"] = { channel = "progress", condition = "cracked" },
	["Kiln Song"] = { channel = "progress", condition = "cracked" },
	["Kiln Sweep"] = { channel = "luck", condition = "cracked" },
	["Lamp Hand"] = { channel = "luck", condition = "cracked" },
	["Leaf Wedge"] = { channel = "progress", condition = "cracked" },
	["Level Load"] = { channel = "progress", condition = "cracked" },
	["Light Step"] = { channel = "progress", condition = "cracked" },
	["Long Sight"] = { channel = "progress", condition = "cracked" },
	["Low Cradle"] = { channel = "luck", condition = "cracked" },
	["Low Tide"] = { channel = "progress", condition = "cracked" },
	["Mist Wrap"] = { channel = "luck", condition = "cracked" },
	["Moon Sheen"] = { channel = "progress", condition = "cracked" },
	["Moss Pack"] = { channel = "progress", condition = "cracked" },
	["Nightglass"] = { channel = "luck", condition = "deep" },
	["Obsidian Edge"] = { channel = "progress", condition = "cracked" },
	["Palm Fit"] = { channel = "progress", condition = "cracked" },
	["Petal Press"] = { channel = "luck", condition = "cracked" },
	["Pool Rhythm"] = { channel = "progress", condition = "cracked" },
	["Quick Ear"] = { channel = "progress", condition = "cracked" },
	["Quiet Cut"] = { channel = "luck", condition = "cracked" },
	["Red Heel"] = { channel = "progress", condition = "cracked" },
	["Resin Cast"] = { channel = "luck", condition = "cracked" },
	["Ripple Map"] = { channel = "progress", condition = "cracked" },
	["Root Cut"] = { channel = "progress", condition = "cracked" },
	["Root Tonic"] = { channel = "endurance", condition = "cracked" },
	["Rosehip Charm"] = { channel = "luck", condition = "cracked" },
	["Salt Cloth"] = { channel = "luck", condition = "cracked" },
	["Sap Reserve"] = { channel = "endurance", condition = "cracked" },
	["Serpent Scale"] = { channel = "endurance", condition = "cracked" },
	["Shade Guard"] = { channel = "endurance", condition = "deep" },
	["Side Buckle"] = { channel = "progress", condition = "cracked" },
	["Silk Edge"] = { channel = "luck", condition = "cracked" },
	["Sling Knot"] = { channel = "progress", condition = "cracked" },
	["Small Light"] = { channel = "progress", condition = "cracked" },
	["Soft Fall"] = { channel = "luck", condition = "cracked" },
	["Soft Sling"] = { channel = "progress", condition = "cracked" },
	["Spark Chorus"] = { channel = "progress", condition = "cracked" },
	["Steady Hand"] = { channel = "luck", condition = "first" },
	["Sure Blow"] = { channel = "progress", condition = "cracked" },
	["Sure Grip"] = { channel = "progress", condition = "cracked" },
	["Tall Stack"] = { channel = "progress", condition = "cracked" },
	["Tea Round"] = { channel = "progress", condition = "cracked" },
	["Thin Edge"] = { channel = "luck", condition = "cracked" },
	["Thin Sheet"] = { channel = "luck", condition = "cracked" },
	["Tide Wall"] = { channel = "luck", condition = "cracked" },
	["Velvet Rest"] = { channel = "endurance", condition = "cracked" },
	["Violet Lens"] = { channel = "progress", condition = "cracked" },
	["Violet Pad"] = { channel = "luck", condition = "cracked" },
	["Warm Cup"] = { channel = "endurance", condition = "cracked" },
	["Watch"] = { channel = "progress", condition = "cracked" },
	["Wave Step"] = { channel = "progress", condition = "cracked" },
	["Wet Stone"] = { channel = "progress", condition = "cracked" },
	["White Measure"] = { channel = "luck", condition = "cracked" },
	["Wick Trim"] = { channel = "progress", condition = "cracked" },
	
	-- Pass 187: the six map girls
	["Wax Seal"] = { channel = "endurance", condition = "cracked" },
	["Tallow Bank"] = { channel = "endurance", condition = "cracked" },
	["Spore Bloom"] = { channel = "luck", condition = "cracked" },
	["Soft Spores"] = { channel = "luck", condition = "cracked" },
	["Lamp Cage"] = { channel = "progress", condition = "cracked" },
	["Steady Glass"] = { channel = "progress", condition = "cracked" },
	["Star Chalk"] = { channel = "progress", condition = "cracked" },
	["Pouch Measure"] = { channel = "luck", condition = "cracked" },
	["Bridge Line"] = { channel = "progress", condition = "cracked" },
	["Rope Coil"] = { channel = "progress", condition = "cracked" },
	["Sighting Brass"] = { channel = "luck", condition = "deep" },
	["Far Wall Eye"] = { channel = "luck", condition = "cracked" },

["Wind Read"] = { channel = "progress", condition = "cracked" },
}

return Roster

