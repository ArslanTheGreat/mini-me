--!nonstrict
-- ReplicatedStorage/Shared/Roster
-- Pass 61: every girl is one row. Adding a 44th is one line in ROWS. Cards, the collection,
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
	-- the 7 live-only mining girls are not placed yet (docs/GIRLS-LIVE-AUDIT.md update)
	notyet = { name = "not placed yet", base = Vector3.new(0, 0, 0), built = false },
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

	-- Live-only mining girls from the live 50-girl table (docs/GIRLS-LIVE-AUDIT.md update): zone notyet,
	-- not placed, no card art. Their hair/skin/cloth/style are absent from the repo read, so the fallbacks
	-- below keep the old default colours; role mirrors their live mining role.
	{ "roselle", "Roselle", "Ember", "Polished", "prospecting", "Bead Light: rare finds on rose quartz faces.", "", "", "", "", "notyet", 1 },
	{ "isolde", "Isolde", "Umbra", "Lustrous", "excavation", "Obsidian Edge: progress on glass-hard seams.", "", "", "", "", "notyet", 2 },
	{ "nellmoon", "Nell", "Tide", "Lustrous", "surveying", "Crescent Lantern: survey range in total dark.", "", "", "", "", "notyet", 3 },
	{ "sakura", "Sakura", "Verdant", "Lustrous", "preservation", "Petal Press: intact yield from brittle rose seams.", "", "", "", "", "notyet", 4 },
	{ "oren", "Oren", "Radiant", "Radiant", "prospecting", "Resin Cast: rare finds inside fossil seams.", "", "", "", "", "notyet", 5 },
	{ "vireo", "Vireo", "Verdant", "Prism", "endurance", "Serpent Scale: full efficiency time after a knockdown.", "", "", "", "", "notyet", 6 },
	{ "halo", "Halo", "Radiant", "Prism", "precision", "Diamond Set: clean cuts on faceted seams.", "", "", "", "", "notyet", 7 },
}

-- ---------------------------------------------------------------- live mining table
-- The live BETA `ReplicatedStorage.Shared.GemkinMining` 50-girl table, copied from
-- docs/GIRLS-LIVE-READ-RAW.md section 1.3. Live `GemkinMine` reads `Roster.byId[id].mining` for
-- stats and swing cycle, loops `Roster.all` for `girl.mining.abilities`, and `HudButtons` reads
-- `girl.mining.role` and `girl.mining.mineral`. Without this field the runner saw zero girls.
-- pippa, anwe, lyn and letty keep both first-ability names: the Roster sentence above stays as the
-- repo wrote it, and the live mining name stays here. Which name is canonical is an open owner call.
local MINING = {
	sable = {
		tier = 5, rarity = "Diamond", mineral = "Amethyst", role = "surveying",
		Power = 503, Speed = 551, Luck = 958, Endurance = 384, total = 2396,
		personality = "Counts echoes on her fingers.",
		abilities = {
			{ name = "Nightglass", type = "conditional", quality = 10, bonusPercent = 105, effect = "rare finds in unlit seams", offline = true },
			{ name = "Violet Lens", type = "passive", quality = 7, bonusPercent = 37, effect = "survey range", offline = false },
		},
	},
	orla = {
		tier = 5, rarity = "Mythical", mineral = "Heliodor", role = "support",
		Power = 583, Speed = 760, Luck = 431, Endurance = 760, total = 2534,
		personality = "Leaves a warm lantern by every bunk.",
		abilities = {
			{ name = "Dawn Quill", type = "conditional", quality = 13, bonusPercent = 96, effect = "crew progress at dawn", offline = true },
			{ name = "First Light", type = "passive", quality = 12, bonusPercent = 38, effect = "crew progress", offline = true },
		},
	},
	ines = {
		tier = 4, rarity = "Legendary", mineral = "Garnet", role = "multiplication",
		Power = 342, Speed = 120, Luck = 315, Endurance = 148, total = 925,
		personality = "Taps out a waltz before each shift.",
		abilities = {
			{ name = "Hot Chisel", type = "triggered", quality = 16, bonusPercent = 79, effect = "extra chips on every third cut", offline = true },
			{ name = "Kiln Song", type = "passive", quality = 17, bonusPercent = 36, effect = "chip yield", offline = true },
		},
	},
	brannoc = {
		tier = 4, rarity = "Mythical", mineral = "Celestine", role = "exploration",
		Power = 218, Speed = 436, Luck = 278, Endurance = 278, total = 1210,
		personality = "Races her shadow to each new marker.",
		abilities = {
			{ name = "Long Sight", type = "conditional", quality = 19, bonusPercent = 117, effect = "survey range on unmapped routes", offline = false },
			{ name = "Cloud Line", type = "passive", quality = 8, bonusPercent = 32, effect = "mapping speed", offline = false },
		},
	},
	ysolde = {
		tier = 3, rarity = "Epic", mineral = "Epidote", role = "endurance",
		Power = 102, Speed = 70, Luck = 43, Endurance = 176, total = 391,
		personality = "Names the sprouts in her lunch tin.",
		abilities = {
			{ name = "Root Tonic", type = "conditional", quality = 11, bonusPercent = 44, effect = "full efficiency time near roots", offline = true },
			{ name = "Sap Reserve", type = "passive", quality = 13, bonusPercent = 24, effect = "full efficiency time", offline = true },
		},
	},
	corin = {
		tier = 3, rarity = "Legendary", mineral = "Kyanite", role = "preservation",
		Power = 83, Speed = 74, Luck = 124, Endurance = 132, total = 413,
		personality = "Checks the pack seals twice.",
		abilities = {
			{ name = "Tide Wall", type = "conditional", quality = 14, bonusPercent = 74, effect = "intact yield in flooded shafts", offline = true },
			{ name = "Blue Brace", type = "passive", quality = 18, bonusPercent = 38, effect = "intact yield", offline = true },
		},
	},
	wrenna = {
		tier = 2, rarity = "Rare", mineral = "Apatite", role = "surveying",
		Power = 35, Speed = 38, Luck = 66, Endurance = 26, total = 165,
		personality = "Knows each tunnel by its drip.",
		abilities = {
			{ name = "Quick Ear", type = "conditional", quality = 17, bonusPercent = 36, effect = "survey range near running water", offline = false },
			{ name = "Ripple Map", type = "passive", quality = 9, bonusPercent = 13, effect = "survey range", offline = false },
		},
	},
	cass = {
		tier = 2, rarity = "Epic", mineral = "Pyrope", role = "transport",
		Power = 56, Speed = 47, Luck = 14, Endurance = 58, total = 175,
		personality = "Always has room for one more sample.",
		abilities = {
			{ name = "Full Sack", type = "conditional", quality = 20, bonusPercent = 60, effect = "haul speed above half capacity", offline = true },
			{ name = "Sling Knot", type = "passive", quality = 14, bonusPercent = 25, effect = "haul speed", offline = true },
		},
	},
	nell = {
		tier = 2, rarity = "Rare", mineral = "Peridot", role = "excavation",
		Power = 72, Speed = 33, Luck = 15, Endurance = 31, total = 151,
		personality = "Wishes good morning to the roots.",
		abilities = {
			{ name = "Green Hand", type = "conditional", quality = 12, bonusPercent = 30, effect = "progress under roots", offline = true },
			{ name = "Leaf Wedge", type = "passive", quality = 19, bonusPercent = 19, effect = "progress", offline = true },
		},
	},
	ode = {
		tier = 3, rarity = "Uncommon", mineral = "Selenite", role = "exploration",
		Power = 53, Speed = 107, Luck = 68, Endurance = 68, total = 296,
		personality = "Whistles only on the way home.",
		abilities = {
			{ name = "Light Step", type = "conditional", quality = 15, bonusPercent = 21, effect = "mapping speed on narrow ledges", offline = false },
			{ name = "Breeze Mark", type = "passive", quality = 10, bonusPercent = 9, effect = "mapping speed", offline = false },
		},
	},
	tamsin = {
		tier = 4, rarity = "Rare", mineral = "Onyx", role = "endurance",
		Power = 196, Speed = 136, Luck = 83, Endurance = 339, total = 754,
		personality = "Prefers the last watch and cold tea.",
		abilities = {
			{ name = "Shade Guard", type = "conditional", quality = 18, bonusPercent = 38, effect = "full efficiency time in darkness", offline = true },
			{ name = "Velvet Rest", type = "passive", quality = 15, bonusPercent = 17, effect = "full efficiency time", offline = true },
		},
	},
	rook = {
		tier = 2, rarity = "Legendary", mineral = "Citrine", role = "prospecting",
		Power = 34, Speed = 34, Luck = 87, Endurance = 26, total = 181,
		personality = "Polishes the lamp before her boots.",
		abilities = {
			{ name = "Lamp Hand", type = "conditional", quality = 10, bonusPercent = 63, effect = "rare finds in lamplight", offline = true },
			{ name = "Honey Glow", type = "passive", quality = 20, bonusPercent = 40, effect = "rare find chance", offline = true },
		},
	},
	mira = {
		tier = 2, rarity = "Uncommon", mineral = "Halite", role = "refinement",
		Power = 28, Speed = 41, Luck = 44, Endurance = 20, total = 133,
		personality = "Folds each cloth into a tiny boat.",
		abilities = {
			{ name = "Salt Cloth", type = "conditional", quality = 13, bonusPercent = 20, effect = "clean yield from brine", offline = true },
			{ name = "Fine Rinse", type = "passive", quality = 11, bonusPercent = 9, effect = "clean yield", offline = true },
		},
	},
	pippa = {
		tier = 1, rarity = "Rare", mineral = "Sunstone", role = "support",
		Power = 17, Speed = 22, Luck = 12, Endurance = 22, total = 73,
		personality = "Talks through every shower of sparks.",
		abilities = {
			{ name = "Spark Chorus", type = "conditional", quality = 16, bonusPercent = 35, effect = "crew progress on paired cuts", offline = true },
			{ name = "Good Cheer", type = "passive", quality = 16, bonusPercent = 18, effect = "crew progress", offline = true },
		},
	},
	bess = {
		tier = 1, rarity = "Uncommon", mineral = "Hematite", role = "excavation",
		Power = 32, Speed = 15, Luck = 7, Endurance = 12, total = 66,
		personality = "Laughs loudest at her own mistakes.",
		abilities = {
			{ name = "Sure Blow", type = "conditional", quality = 19, bonusPercent = 24, effect = "progress on cracked seams", offline = true },
			{ name = "Red Heel", type = "passive", quality = 7, bonusPercent = 7, effect = "progress", offline = true },
		},
	},
	ivo = {
		tier = 2, rarity = "Common", mineral = "Sodalite", role = "preservation",
		Power = 21, Speed = 22, Luck = 36, Endurance = 38, total = 117,
		personality = "Keeps a tidy ledger of close calls.",
		abilities = {
			{ name = "Brace", type = "conditional", quality = 11, bonusPercent = 11, effect = "intact yield from loose shale", offline = true },
			{ name = "Firm Set", type = "passive", quality = 12, bonusPercent = 6, effect = "intact yield", offline = true },
		},
	},
	lune = {
		tier = 1, rarity = "Epic", mineral = "Moonstone", role = "preservation",
		Power = 17, Speed = 17, Luck = 25, Endurance = 28, total = 87,
		personality = "Catches falling leaves for luck.",
		abilities = {
			{ name = "Soft Fall", type = "conditional", quality = 14, bonusPercent = 50, effect = "intact yield on steep slopes", offline = true },
			{ name = "Down Lining", type = "passive", quality = 17, bonusPercent = 27, effect = "intact yield", offline = true },
		},
	},
	sera = {
		tier = 3, rarity = "Rare", mineral = "Lepidolite", role = "surveying",
		Power = 83, Speed = 80, Luck = 141, Endurance = 58, total = 362,
		personality = "Can tell a draft from a sigh.",
		abilities = {
			{ name = "Wind Read", type = "conditional", quality = 17, bonusPercent = 36, effect = "survey range in open vents", offline = false },
			{ name = "Air Trace", type = "passive", quality = 8, bonusPercent = 13, effect = "survey range", offline = false },
		},
	},
	odile = {
		tier = 4, rarity = "Uncommon", mineral = "Smoky Quartz", role = "precision",
		Power = 183, Speed = 195, Luck = 151, Endurance = 101, total = 630,
		personality = "Hums so quietly only her lamp knows.",
		abilities = {
			{ name = "Quiet Cut", type = "conditional", quality = 20, bonusPercent = 25, effect = "clean cuts on brittle crystals", offline = true },
			{ name = "Silk Edge", type = "passive", quality = 13, bonusPercent = 10, effect = "clean cut chance", offline = true },
		},
	},
	fen = {
		tier = 2, rarity = "Uncommon", mineral = "Golden Beryl", role = "support",
		Power = 29, Speed = 37, Luck = 21, Endurance = 37, total = 124,
		personality = "Packs a spare cup for a stranger.",
		abilities = {
			{ name = "Warm Cup", type = "triggered", quality = 12, bonusPercent = 19, effect = "crew stamina after a break", offline = false },
			{ name = "Tea Round", type = "passive", quality = 18, bonusPercent = 11, effect = "crew progress", offline = true },
		},
	},
	greta = {
		tier = 1, rarity = "Common", mineral = "Magnetite", role = "transport",
		Power = 18, Speed = 14, Luck = 5, Endurance = 18, total = 55,
		personality = "Insists the uphill path is shorter.",
		abilities = {
			{ name = "Iron Back", type = "conditional", quality = 15, bonusPercent = 13, effect = "capacity for iron ore", offline = true },
			{ name = "Broad Strap", type = "passive", quality = 9, bonusPercent = 5, effect = "haul speed", offline = true },
		},
	},
	pip = {
		tier = 1, rarity = "Uncommon", mineral = "Aquamarine", role = "adaptation",
		Power = 16, Speed = 20, Luck = 11, Endurance = 15, total = 62,
		personality = "Times her jokes to the tide.",
		abilities = {
			{ name = "Low Tide", type = "conditional", quality = 18, bonusPercent = 24, effect = "progress in shallows", offline = true },
			{ name = "Foam Step", type = "passive", quality = 14, bonusPercent = 10, effect = "progress", offline = true },
		},
	},
	anwe = {
		tier = 2, rarity = "Common", mineral = "Serpentine", role = "endurance",
		Power = 28, Speed = 19, Luck = 12, Endurance = 49, total = 108,
		personality = "Keeps a pressed fern in her cap.",
		abilities = {
			{ name = "Bark Wrap", type = "conditional", quality = 10, bonusPercent = 10, effect = "full efficiency time in tangled roots", offline = true },
			{ name = "Green Rest", type = "passive", quality = 19, bonusPercent = 8, effect = "full efficiency time", offline = true },
		},
	},
	dora = {
		tier = 3, rarity = "Epic", mineral = "Barite", role = "transport",
		Power = 131, Speed = 99, Luck = 36, Endurance = 130, total = 396,
		personality = "Stacks lunch boxes by weight.",
		abilities = {
			{ name = "Tall Stack", type = "conditional", quality = 13, bonusPercent = 48, effect = "capacity for boxed crystals", offline = true },
			{ name = "Level Load", type = "passive", quality = 10, bonusPercent = 21, effect = "haul speed", offline = true },
		},
	},
	tove = {
		tier = 2, rarity = "Rare", mineral = "Topaz", role = "transformation",
		Power = 34, Speed = 25, Luck = 63, Endurance = 32, total = 154,
		personality = "Saves every offcut in a numbered jar.",
		abilities = {
			{ name = "Clean Break", type = "triggered", quality = 16, bonusPercent = 35, effect = "dust conversion yield on second passes", offline = true },
			{ name = "Gold Sieve", type = "passive", quality = 15, bonusPercent = 17, effect = "dust conversion yield", offline = true },
		},
	},
	mica = {
		tier = 1, rarity = "Common", mineral = "Mica", role = "precision",
		Power = 17, Speed = 18, Luck = 12, Endurance = 9, total = 56,
		personality = "Listens to the moss before she speaks.",
		abilities = {
			{ name = "Steady Hand", type = "triggered", quality = 19, bonusPercent = 15, effect = "clean cuts on the first seam each day", offline = true },
			{ name = "Thin Sheet", type = "passive", quality = 20, bonusPercent = 8, effect = "clean cut chance", offline = true },
		},
	},
	tavi = {
		tier = 1, rarity = "Common", mineral = "Flint", role = "prospecting",
		Power = 10, Speed = 10, Luck = 25, Endurance = 8, total = 53,
		personality = "Has a dry joke ready for every delay.",
		abilities = {
			{ name = "Flint Spark", type = "conditional", quality = 11, bonusPercent = 11, effect = "rare finds on fresh faces", offline = true },
			{ name = "Ember Fleck", type = "passive", quality = 11, bonusPercent = 6, effect = "rare find chance", offline = true },
		},
	},
	hild = {
		tier = 1, rarity = "Common", mineral = "Cuprite", role = "excavation",
		Power = 23, Speed = 12, Luck = 6, Endurance = 9, total = 50,
		personality = "Never lends out her lucky gloves.",
		abilities = {
			{ name = "Sure Grip", type = "conditional", quality = 14, bonusPercent = 12, effect = "progress on slick rock", offline = true },
			{ name = "Palm Fit", type = "passive", quality = 16, bonusPercent = 7, effect = "progress", offline = true },
		},
	},
	mara = {
		tier = 1, rarity = "Uncommon", mineral = "Chrysocolla", role = "adaptation",
		Power = 18, Speed = 22, Luck = 10, Endurance = 16, total = 66,
		personality = "Collects rain in chipped blue mugs.",
		abilities = {
			{ name = "Wet Stone", type = "conditional", quality = 17, bonusPercent = 23, effect = "progress on dripping seams", offline = true },
			{ name = "Pool Rhythm", type = "passive", quality = 7, bonusPercent = 7, effect = "progress", offline = true },
		},
	},
	nan = {
		tier = 2, rarity = "Common", mineral = "Malachite", role = "transport",
		Power = 38, Speed = 29, Luck = 10, Endurance = 38, total = 115,
		personality = "Mends torn straps with green thread.",
		abilities = {
			{ name = "Moss Pack", type = "conditional", quality = 20, bonusPercent = 15, effect = "haul speed in low tunnels", offline = true },
			{ name = "Soft Sling", type = "passive", quality = 12, bonusPercent = 6, effect = "haul speed", offline = true },
		},
	},
	tobit = {
		tier = 2, rarity = "Uncommon", mineral = "Gypsum", role = "surveying",
		Power = 26, Speed = 29, Luck = 50, Endurance = 19, total = 124,
		personality = "Sketches each bend as a little bird.",
		abilities = {
			{ name = "Watch", type = "conditional", quality = 12, bonusPercent = 19, effect = "survey range at forks", offline = false },
			{ name = "Chalk Arrow", type = "passive", quality = 17, bonusPercent = 11, effect = "survey range", offline = false },
		},
	},
	elska = {
		tier = 3, rarity = "Common", mineral = "Black Spinel", role = "prospecting",
		Power = 47, Speed = 55, Luck = 124, Endurance = 37, total = 263,
		personality = "Can pick out a familiar footfall in the dark.",
		abilities = {
			{ name = "Dark Eyes", type = "conditional", quality = 15, bonusPercent = 13, effect = "rare finds after dusk", offline = true },
			{ name = "Black Gleam", type = "passive", quality = 8, bonusPercent = 5, effect = "rare find chance", offline = true },
		},
	},
	wren = {
		tier = 1, rarity = "Common", mineral = "Calcite", role = "support",
		Power = 12, Speed = 15, Luck = 9, Endurance = 16, total = 52,
		personality = "Saves the last wick for a friend.",
		abilities = {
			{ name = "Small Light", type = "conditional", quality = 18, bonusPercent = 14, effect = "crew progress near a lantern", offline = true },
			{ name = "Wick Trim", type = "passive", quality = 13, bonusPercent = 6, effect = "crew progress", offline = true },
		},
	},
	kit = {
		tier = 1, rarity = "Uncommon", mineral = "Carnelian", role = "exploration",
		Power = 11, Speed = 21, Luck = 14, Endurance = 13, total = 59,
		personality = "Draws smiling faces on trail signs.",
		abilities = {
			{ name = "Cinder Trail", type = "conditional", quality = 10, bonusPercent = 18, effect = "mapping speed on return trips", offline = false },
			{ name = "Coal Mark", type = "passive", quality = 18, bonusPercent = 11, effect = "mapping speed", offline = false },
		},
	},
	sook = {
		tier = 1, rarity = "Common", mineral = "Turquoise", role = "preservation",
		Power = 10, Speed = 11, Luck = 16, Endurance = 17, total = 54,
		personality = "Wraps even the smallest chip with care.",
		abilities = {
			{ name = "Cool Cloth", type = "conditional", quality = 13, bonusPercent = 12, effect = "intact yield from hot seams", offline = true },
			{ name = "Mist Wrap", type = "passive", quality = 9, bonusPercent = 5, effect = "intact yield", offline = true },
		},
	},
	bree = {
		tier = 2, rarity = "Rare", mineral = "Jade", role = "exploration",
		Power = 31, Speed = 54, Luck = 34, Endurance = 35, total = 154,
		personality = "Always takes the path with more ferns.",
		abilities = {
			{ name = "Hedge Path", type = "conditional", quality = 16, bonusPercent = 35, effect = "mapping speed in root tunnels", offline = false },
			{ name = "Fern Compass", type = "passive", quality = 14, bonusPercent = 16, effect = "mapping speed", offline = false },
		},
	},
	coby = {
		tier = 1, rarity = "Common", mineral = "Dolomite", role = "transport",
		Power = 17, Speed = 15, Luck = 6, Endurance = 18, total = 56,
		personality = "Balances two bags by ear.",
		abilities = {
			{ name = "Even Load", type = "conditional", quality = 19, bonusPercent = 15, effect = "haul speed with paired sacks", offline = true },
			{ name = "Side Buckle", type = "passive", quality = 19, bonusPercent = 8, effect = "haul speed", offline = true },
		},
	},
	lyn = {
		tier = 3, rarity = "Uncommon", mineral = "Fluorite", role = "preservation",
		Power = 55, Speed = 58, Luck = 84, Endurance = 92, total = 289,
		personality = "Pockets smooth stones to share later.",
		abilities = {
			{ name = "Low Cradle", type = "conditional", quality = 11, bonusPercent = 18, effect = "intact yield from low seams", offline = true },
			{ name = "Violet Pad", type = "passive", quality = 10, bonusPercent = 9, effect = "intact yield", offline = true },
		},
	},
	peg = {
		tier = 1, rarity = "Common", mineral = "Pyrite", role = "refinement",
		Power = 12, Speed = 15, Luck = 16, Endurance = 7, total = 50,
		personality = "Sorts shiny flecks into constellations.",
		abilities = {
			{ name = "Bright Load", type = "conditional", quality = 14, bonusPercent = 12, effect = "clean yield from mixed gravel", offline = true },
			{ name = "Brass Mesh", type = "passive", quality = 15, bonusPercent = 7, effect = "clean yield", offline = true },
		},
	},
	letty = {
		tier = 1, rarity = "Rare", mineral = "Fire Opal", role = "transformation",
		Power = 17, Speed = 13, Luck = 32, Endurance = 17, total = 79,
		personality = "Bakes bread in the cooling kiln.",
		abilities = {
			{ name = "Hearth Bloom", type = "conditional", quality = 17, bonusPercent = 36, effect = "dust conversion yield near heat", offline = true },
			{ name = "Kiln Sweep", type = "passive", quality = 20, bonusPercent = 20, effect = "dust conversion yield", offline = true },
		},
	},
	ria = {
		tier = 1, rarity = "Common", mineral = "Larimar", role = "adaptation",
		Power = 14, Speed = 17, Luck = 8, Endurance = 14, total = 53,
		personality = "Skips puddles in perfect time.",
		abilities = {
			{ name = "Wave Step", type = "conditional", quality = 20, bonusPercent = 15, effect = "progress on submerged seams", offline = true },
			{ name = "Ebb Beat", type = "passive", quality = 11, bonusPercent = 6, effect = "progress", offline = true },
		},
	},
	june = {
		tier = 1, rarity = "Uncommon", mineral = "Moss Agate", role = "excavation",
		Power = 29, Speed = 13, Luck = 6, Endurance = 12, total = 60,
		personality = "Plants a seed at each old dig.",
		abilities = {
			{ name = "Root Cut", type = "conditional", quality = 12, bonusPercent = 19, effect = "progress below moss", offline = true },
			{ name = "Green Notch", type = "passive", quality = 16, bonusPercent = 11, effect = "progress", offline = true },
		},
	},
	ede = {
		tier = 2, rarity = "Common", mineral = "Quartz", role = "precision",
		Power = 35, Speed = 37, Luck = 29, Endurance = 19, total = 120,
		personality = "Carves tiny stars into scrap wood.",
		abilities = {
			{ name = "Thin Edge", type = "conditional", quality = 15, bonusPercent = 13, effect = "clean cuts on small seams", offline = true },
			{ name = "Feather Tip", type = "passive", quality = 7, bonusPercent = 5, effect = "clean cut chance", offline = true },
		},
	},
	roselle = {
		tier = 1, rarity = "Uncommon", mineral = "Quartz", role = "prospecting",
		Power = 16, Speed = 17, Luck = 21, Endurance = 12, total = 66,
		personality = "Keeps a rosehip in her pocket for luck.",
		abilities = {
			{ name = "Bead Light", type = "conditional", quality = 13, bonusPercent = 22, effect = "rare finds on rose quartz faces", offline = true },
			{ name = "Rosehip Charm", type = "passive", quality = 9, bonusPercent = 9, effect = "rare find chance", offline = true },
		},
	},
	isolde = {
		tier = 2, rarity = "Rare", mineral = "Obsidian", role = "excavation",
		Power = 54, Speed = 31, Luck = 22, Endurance = 61, total = 168,
		personality = "Pulls her gloves tighter before the first swing.",
		abilities = {
			{ name = "Obsidian Edge", type = "conditional", quality = 17, bonusPercent = 38, effect = "progress on glass-hard seams", offline = true },
			{ name = "Ember Grip", type = "passive", quality = 12, bonusPercent = 11, effect = "progress", offline = true },
		},
	},
	nellmoon = {
		tier = 1, rarity = "Rare", mineral = "Moonstone", role = "surveying",
		Power = 14, Speed = 21, Luck = 33, Endurance = 11, total = 79,
		personality = "Hangs her lantern where the dark is deepest.",
		abilities = {
			{ name = "Crescent Lantern", type = "conditional", quality = 18, bonusPercent = 39, effect = "survey range in total dark", offline = false },
			{ name = "Moon Sheen", type = "passive", quality = 15, bonusPercent = 17, effect = "survey range", offline = false },
		},
	},
	sakura = {
		tier = 1, rarity = "Epic", mineral = "Rhodonite", role = "preservation",
		Power = 21, Speed = 24, Luck = 18, Endurance = 34, total = 97,
		personality = "Wraps each find twice and labels the paper.",
		abilities = {
			{ name = "Petal Press", type = "conditional", quality = 19, bonusPercent = 56, effect = "intact yield from brittle rose seams", offline = true },
			{ name = "Curator Wrap", type = "passive", quality = 16, bonusPercent = 27, effect = "intact yield", offline = true },
		},
	},
	oren = {
		tier = 2, rarity = "Legendary", mineral = "Amber", role = "prospecting",
		Power = 71, Speed = 44, Luck = 63, Endurance = 36, total = 214,
		personality = "Knows every pocket of her coat by touch.",
		abilities = {
			{ name = "Resin Cast", type = "conditional", quality = 18, bonusPercent = 84, effect = "rare finds inside fossil seams", offline = true },
			{ name = "Deep Pocket", type = "passive", quality = 14, bonusPercent = 33, effect = "rare find chance", offline = true },
		},
	},
	vireo = {
		tier = 2, rarity = "Mythical", mineral = "Serpentine", role = "endurance",
		Power = 62, Speed = 74, Luck = 41, Endurance = 82, total = 259,
		personality = "Turns her bangle when she is thinking.",
		abilities = {
			{ name = "Serpent Scale", type = "conditional", quality = 19, bonusPercent = 111, effect = "full efficiency time after a knockdown", offline = true },
			{ name = "Gold Vein", type = "passive", quality = 17, bonusPercent = 46, effect = "full efficiency time", offline = true },
		},
	},
	halo = {
		tier = 3, rarity = "Diamond", mineral = "Diamond", role = "precision",
		Power = 198, Speed = 141, Luck = 122, Endurance = 177, total = 638,
		personality = "Sets her crown straight, then never moves again.",
		abilities = {
			{ name = "Diamond Set", type = "conditional", quality = 20, bonusPercent = 143, effect = "clean cuts on faceted seams", offline = true },
			{ name = "White Measure", type = "passive", quality = 18, bonusPercent = 57, effect = "clean cut chance", offline = true },
		},
	},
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
}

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
	g.zoneName = Roster.zones[g.zone].name
	g.line = g.ability
	-- the live GemkinMine, Party and HudButtons readers: every row carries her mining data
	g.mining = MINING[g.id]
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
