--!nonstrict
-- ReplicatedStorage/Shared/GemkinData
-- The canon Gemkin data: the six families and the three starters. Text, colours and card ids
-- only. Nothing here makes a model; the world girls come from DeepWell.GIRLS, whose ids match
-- the starter ids below so gear, pulls and the shelf keep working.

local GemkinData = {}

GemkinData.FAMILIES = {
	{
		id = "ember",
		name = "Ember",
		colour = Color3.fromRGB(168, 52, 38),
		accent = Color3.fromRGB(255, 138, 64),
		mood = "warm, quick-tempered, brave",
	},
	{
		id = "tide",
		name = "Tide",
		colour = Color3.fromRGB(30, 120, 124),
		accent = Color3.fromRGB(110, 214, 198),
		mood = "calm, patient, sad",
	},
	{
		id = "verdant",
		name = "Verdant",
		colour = Color3.fromRGB(78, 124, 66),
		accent = Color3.fromRGB(150, 206, 120),
		mood = "growing, curious, stubborn",
	},
	{
		id = "gale",
		name = "Gale",
		colour = Color3.fromRGB(164, 180, 192),
		accent = Color3.fromRGB(222, 236, 246),
		mood = "restless, light, funny",
	},
	{
		id = "umbra",
		name = "Umbra",
		colour = Color3.fromRGB(62, 48, 90),
		accent = Color3.fromRGB(150, 120, 206),
		mood = "quiet, watchful, kind underneath",
	},
	{
		id = "radiant",
		name = "Radiant",
		colour = Color3.fromRGB(198, 172, 108),
		accent = Color3.fromRGB(255, 246, 214),
		mood = "proud, clear, a little cold",
	},
}

-- Grades are PROPOSED: the canon names the starter but not its grade.
GemkinData.STARTERS = {
	{
		id = "miner",
		name = "Mica Vale",
		family = "Verdant",
		grade = "A", -- PROPOSED
		mood = "quiet, watches you before she trusts you",
		greeting = { "You came down again. The moss remembers you.", "Stand still a moment. I am listening." },
		guide = { "Moss terraces grow over the old cuts. Follow the green.", "She does not speak first, but she always answers." },
		cardFull = 136479811434286,
		cardFace = 130878102501568,
	},
	{
		id = "fighter",
		name = "Pippa Posy",
		family = "Radiant",
		grade = "A", -- PROPOSED
		mood = "bright, chatty, delighted by everything",
		greeting = { "There you are! I found a whole wall of sparks.", "Look at that light. Just look at it." },
		guide = { "Radiant glass rings when it is struck. It is how she hears you coming.", "She talks to fill the dark. Let her." },
		cardFull = 92382036670473,
		cardFace = 84652587344688,
	},
	{
		id = "tavi",
		name = "Tavi Flint",
		family = "Ember",
		grade = "B", -- PROPOSED
		mood = "sharp, dry, quick to laugh",
		greeting = { "You are late. The good seam is not going to wait.", "Say the thing. I can hear you thinking it." },
		guide = { "Ember cut burns cold on the outside. Tavi finds that funny.", "She will say the thing nobody else will. Then she will help." },
		cardFull = 127242001315149,
		cardFace = 98394842335483,
		-- data only this pass: no model in the world, no gear yet
		model = false,
	},
}

GemkinData.byId = {}
GemkinData.familyById = {}
for _, family in ipairs(GemkinData.FAMILIES) do
	GemkinData.familyById[family.id] = family
end
for _, starter in ipairs(GemkinData.STARTERS) do
	GemkinData.byId[starter.id] = starter
end

-- The girl the world model shows, by its DeepWell id, and the family colour that tags it.
function GemkinData.familyOf(starterId: string)
	local starter = GemkinData.byId[starterId]
	if not starter then
		return nil
	end
	return GemkinData.familyById[string.lower(starter.family)]
end

-- Pass 187: the six girls locked to one map each. Their pool rows live in their own map and never in
-- BETA: GemkinPools.rows names only the BETA girls. area is her find spot inside that map.
GemkinData.MAP_GIRLS = {
	{ key = "tamwick", name = "Tam Wick", map = "HollowLanterns", area = "Lantern halls" },
	{ key = "nessagill", name = "Nessa Gill", map = "HollowLanterns", area = "Fungus terraces" },
	{ key = "orieltallow", name = "Oriel Tallow", map = "HollowLanterns", area = "The drowned stair" },
	{ key = "astrapell", name = "Astra Pell", map = "LostMeridian", area = "The seam floor" },
	{ key = "vesperloam", name = "Vesper Loam", map = "LostMeridian", area = "The broken bridge" },
	{ key = "cygnetrill", name = "Cygnet Rill", map = "LostMeridian", area = "The far wall" },
}

GemkinData.mapOf = {}
for _, row in ipairs(GemkinData.MAP_GIRLS) do
	GemkinData.mapOf[row.key] = row.map
end

return GemkinData
