--!strict
-- Gem Muses: the relationship layer for the twelve living gems.
--
-- The cards already give each gem a portrait, a colour and a playable stat line. A Muse
-- is the same character seen as a companion rather than a loadout slot. Bond points are
-- earned by shattering veins while that Muse is selected; they unlock a rank title, a
-- spoken line and a warmer spirit companion. There are no random rolls, no stat bonuses
-- and no purchasable affection: the bond is a record of time spent together.
--
-- Pure Luau, no Roblox globals, so the headless specs can pin all thresholds and text.

local Mining = require("./Mining")

local Muses = {}

export type Muse = {
	id: string,
	name: string,
	title: string,
	rarity: string,
	territory: string,
	style: string,
	color: { number },
	blurb: string,
	lines: { string },
}

export type Bonds = { [string]: number }

-- Rank 0 is "just met"; rank 5 is the long-term keepsake. A player reaches the first
-- companion after three breaks (roughly twelve swings), which is short enough to teach
-- the loop in one session and rare enough that a full roster is a months-long album.
local THRESHOLDS: { number } = { 0, 3, 7, 12, 20, 30 }
local MAX_RANK = 5
local MAX_POINTS = THRESHOLDS[#THRESHOLDS]

local RANK_NAMES: { string } = { "New Bond", "Kindred", "Confidante", "Luminary", "Soulbound", "Eternal" }

type Lore = {
	title: string,
	-- Index by rank, so lines[1] is the first line after the first rank-up.
	lines: { string },
}

local LORE: { [string]: Lore } = {
	mica = {
		title = "Keeper of the First Seam",
		lines = {
			"New Bond — the first seam remembers your name.",
			"You came back. That is a beginning.",
			"Your swing has a rhythm. I can hear it through the rock.",
			"I saved the clearest shard for you.",
			"The whole quarry sounds different when you are here.",
			"Wherever the next seam opens, we open it together.",
		},
	},
	sable = {
		title = "Reader of the Dark",
		lines = {
			"New Bond — a quiet welcome from the dark.",
			"You do not flinch at the unlit tunnels. Good.",
			"I marked a ledge for you. It is safer than it looks.",
			"Stay close. The dark is kinder when it knows two names.",
			"You keep my maps honest, and I keep your footsteps quiet.",
			"Let the others chase the light. We know where the real veins sleep.",
		},
	},
	cinder = {
		title = "The Ember Dancer",
		lines = {
			"New Bond — a spark catches.",
			"Ha! You swing like you mean it.",
			"Keep that heat. The deep rock respects a warm hand.",
			"I wrote your name in embers. It is still glowing.",
			"Every strike is a step. Every step is a dance.",
			"When the last vein cools, I will still be dancing beside you.",
		},
	},
	halcyon = {
		title = "The Gilded Dawn",
		lines = {
			"New Bond — a calm, golden light.",
			"Your patience is a rare material.",
			"The morning follows you down the shaft.",
			"I kept a little daylight in my hand for you.",
			"You make the long climb feel like a short walk.",
			"My dawn is not a place anymore. It is wherever you are.",
		},
	},
	lumen = {
		title = "Lantern of the Deep",
		lines = {
			"New Bond — a lamp is lit.",
			"Welcome back to the quiet part of the map.",
			"I left a light on for your return.",
			"The calcite hums when you pass. Listen.",
			"You carry your own light now. I am glad I could lend you mine.",
			"Even the deepest gallery feels like home when we walk it together.",
		},
	},
	vesper = {
		title = "The Quiet Veil",
		lines = {
			"New Bond — a veil lifts, just a little.",
			"You move softly. The cavern approves.",
			"I can find you by the sound of your footsteps now.",
			"Some things are easier to say in the dark. So: thank you.",
			"The veil is not a hiding place when you are on the other side.",
			"Stay. The quiet has room for both of us.",
		},
	},
	amara = {
		title = "The Amethyst Bloom",
		lines = {
			"New Bond — a bloom opens.",
			"You have a gentler hand than most miners.",
			"The amethyst leans toward you. I am not jealous.",
			"I grew this colour because you kept coming back.",
			"Every tunnel we clear is a garden waiting for a name.",
			"Let us leave the dark more beautiful than we found it.",
		},
	},
	selene = {
		title = "The Still Reflection",
		lines = {
			"New Bond — the water stills.",
			"I saw you coming in the reflection.",
			"You do not disturb the pool. I notice these things.",
			"Your reflection is steadier than it was before.",
			"The silver wreath was always meant to be shared.",
			"Walk on. The whole cavern is reflected in what we built.",
		},
	},
	petra = {
		title = "Crown of Ruins",
		lines = {
			"New Bond — an old stone turns.",
			"These ruins have waited a long time for a careful visitor.",
			"You read the masonry instead of breaking it. Good.",
			"I set a garnet in the fallen crown. It fits.",
			"History is not a cage. You proved that.",
			"Let the gate stay open. We have more ruins to remember.",
		},
	},
	juno = {
		title = "The Jade Surveyor",
		lines = {
			"New Bond — a line is drawn on the map.",
			"Your route is efficient. I approve.",
			"There is a shortcut behind the old arch. I marked it.",
			"I measured the whole frontier twice. You are still my favourite coordinate.",
			"The jade chisel is old, but it knows a good seam when it sees one.",
			"Wherever the survey ends, I want my name beside yours.",
		},
	},
	auric = {
		title = "The Sunlit Chisel",
		lines = {
			"New Bond — a shaft of gold finds the floor.",
			"You brought the light with you this time.",
			"Gold is patient. So am I.",
			"I turned the old shaft's noon into a working lamp for you.",
			"Every good strike leaves a little sunlight in the stone.",
			"Keep the chisel. Keep the light. Keep coming back.",
		},
	},
	aster = {
		title = "The Relic Prism",
		lines = {
			"New Bond — a prism catches a new colour.",
			"Fascinating. You refract differently every visit.",
			"I recorded the angle of your last swing. For science.",
			"The relic remembers every hand that held it. Yours is warm.",
			"One colour was missing from the prism. It was the one you brought.",
			"The expedition is complete enough. The company is not.",
		},
	},
}

local CATALOG: { Muse } = {}
local BY_ID: { [string]: Muse } = {}

local function build_catalog(): ()
	for _, territory in Mining.territories() do
		for _, gem in Mining.gems(territory) do
			local lore = LORE[gem.id]
			assert(lore ~= nil, "Gem Muse is missing lore for " .. gem.id)
			local muse: Muse = {
				id = gem.id,
				name = gem.name,
				title = lore.title,
				rarity = gem.rarity,
				territory = gem.territory,
				style = gem.style,
				color = gem.color,
				blurb = gem.blurb,
				lines = lore.lines,
			}
			table.insert(CATALOG, muse)
			BY_ID[muse.id] = muse
		end
	end
end

build_catalog()

function Muses.list(): { Muse }
	return CATALOG
end

function Muses.by_id(id: string): Muse?
	return BY_ID[id]
end

function Muses.require(id: string): Muse
	local muse = BY_ID[id]
	assert(muse ~= nil, "unknown Muse " .. id)
	return muse
end

function Muses.thresholds(): { number }
	return THRESHOLDS
end

function Muses.rank_names(): { string }
	return RANK_NAMES
end

function Muses.max_points(): number
	return MAX_POINTS
end

function Muses.max_rank(): number
	return MAX_RANK
end

-- Points are always clamped to the authored ceiling. A corrupt save can never unlock
-- rank 6, and adding one break to a finished bond is a no-op.
function Muses.add(points: number, amount: number): number
	local current = math.clamp(math.floor(points), 0, MAX_POINTS)
	local gain = math.max(0, math.floor(amount))
	return math.min(MAX_POINTS, current + gain)
end

function Muses.rank(points: number): number
	local value = math.max(0, math.floor(points))
	local rank = 0
	for index, threshold in THRESHOLDS do
		if value >= threshold then
			rank = index - 1
		end
	end
	return rank
end

-- Returns rank, points at the current threshold and the next threshold (nil at rank 5).
function Muses.progress(points: number): (number, number, number?)
	local value = math.clamp(math.floor(points), 0, MAX_POINTS)
	local rank = Muses.rank(value)
	local current = THRESHOLDS[rank + 1]
	local nextThreshold = if rank < MAX_RANK then THRESHOLDS[rank + 2] else nil
	return rank, current, nextThreshold
end

function Muses.rank_name(rank: number): string
	local clamped = math.clamp(math.floor(rank), 0, MAX_RANK)
	return RANK_NAMES[clamped + 1]
end

function Muses.line(id: string, rank: number): string
	local muse = Muses.require(id)
	local clamped = math.clamp(math.floor(rank), 0, MAX_RANK)
	return muse.lines[clamped + 1]
end

-- The album is global, not territory-scoped. Boot publishes this list from every
-- discovery so the gallery never mistakes another territory's Muse for a locked one.
function Muses.album_ids(discovered: { [string]: boolean }): { string }
	local ids: { string } = {}
	for _, muse in CATALOG do
		if discovered[muse.id] then
			table.insert(ids, muse.id)
		end
	end
	return ids
end

function Muses.bonded(bonds: Bonds): number
	local count = 0
	for _, muse in CATALOG do
		if Muses.rank(bonds[muse.id] or 0) > 0 then
			count += 1
		end
	end
	return count
end

function Muses.total_rank(bonds: Bonds): number
	local total = 0
	for _, muse in CATALOG do
		total += Muses.rank(bonds[muse.id] or 0)
	end
	return total
end

function Muses.completed(bonds: Bonds): number
	local count = 0
	for _, muse in CATALOG do
		if Muses.rank(bonds[muse.id] or 0) == MAX_RANK then
			count += 1
		end
	end
	return count
end

-- A companion appears at Kindred, not at first meeting. That keeps the first rank-up
-- visible and gives the player a reason to spend one more session with a favourite.
function Muses.companion_visible(bonds: Bonds, id: string): boolean
	return (Muses.by_id(id) ~= nil) and Muses.rank(bonds[id] or 0) >= 1
end

-- Stable packed attribute: every Muse is present, including zeroes, so the gallery can
-- render an empty five-star track without a second lookup.
function Muses.encode(bonds: Bonds): string
	local rows: { string } = {}
	for _, muse in CATALOG do
		local points = math.clamp(math.floor(bonds[muse.id] or 0), 0, MAX_POINTS)
		table.insert(rows, string.format("%s|%d", muse.id, points))
	end
	return table.concat(rows, ";")
end

function Muses.decode(text: string): Bonds
	local bonds: Bonds = {}
	if type(text) ~= "string" then
		return bonds
	end
	for id, raw in string.gmatch(text, "([%w_%-]+)|(%d+)") do
		if BY_ID[id] then
			bonds[id] = math.clamp(tonumber(raw) or 0, 0, MAX_POINTS)
		end
	end
	return bonds
end

return Muses
