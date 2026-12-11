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
