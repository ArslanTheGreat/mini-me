--!nonstrict
-- ReplicatedStorage/Shared/PickaxeLadder
-- Pass 165: the pickaxe ladder from the owner's guide clip, in one table. This file is the truth.
--
-- WHAT IT OWNS
--   The eight picks, their order, their price, their swing speed and their glow colour. `PickaxeTiers.tiers`,
--   `PickaxeJuice.PROFILES` and `Config.economy.pickPrice` all read this file, so a glow colour or a price is
--   written here once. **Do not edit those three for a tier number: edit this file.**
--
-- THE EIGHT, FROM THE CLIP
--   wood, stone, copper, iron, gold, crystal, obsidian, uranium. It replaces the five we had (starter, steel,
--   titanium, obsidian, void), which were named for a different game.
--
-- THE MESHES WE OWN
--   Five Blender picks were uploaded on 12 Dec 2026 and their ids are recorded in
--   `projects/hidden-gems/assets/ASSET-IDS.md`. The ladder borrows them, in order, two tiers to a mesh, until the
--   owner sends the real models: wood and stone take the starter mesh, copper and iron the steel, gold and crystal
--   the titanium, obsidian the obsidian, uranium the void. Every pick placed today still draws the imported CC0
--   mesh in `ToolMeshes.starter`, because a script cannot write a MeshPart's id; `borrow` is the record of which
--   owned mesh a tier means.
--
-- THE PRICE CURVE
--   Wood is free, then each tier is about 2.3 to 2.7 times the one before: 0, 250, 650, 1600, 3800, 9000, 21000,
--   48000 Shards. A geometric curve keeps every tier a real decision but never a wall: the first three are a
--   session's work each, and the last three are a goal you aim at. Glimmer climbs faster than Shards, because it
--   comes only from cut seam cores, so the top of the ladder is gated by the loop the owner wants players to run.
--
-- THE SPEED CURVE
--   A better pick is faster, slowly: 1.00, 1.05, 1.10, 1.15, 1.21, 1.27, 1.34, 1.42. The swing is 20 frames at
--   30 fps, so 1.42 is under 14 frames and still reads as a swing rather than a blur. The cap is 1.50: no pick may
--   play the clip in fewer than 13 frames.

local PickaxeLadder = {}

-- The five meshes we own, by the tier key they were built for. All five are in ASSET-IDS.md.
PickaxeLadder.OWNED_MESHES = {
	starter = 86947868246397,
	steel = 140627048036560,
	titanium = 90872020148274,
	obsidian = 118844165238489,
	void = 112812882707286,
}

-- The CC0 mesh every placed pick draws today, and the MeshPart it lives in.
PickaxeLadder.ACTIVE_MESH = 90558398660798
PickaxeLadder.ACTIVE_MESHPART = 135832411190704

PickaxeLadder.MAX_SPEED = 1.5
PickaxeLadder.MAX_TIER = 8

-- The ladder, first row first. `pick` is the level `BETA_Pick` carries, and it is the row number.
-- `borrow` is which of the five owned meshes this tier means until the owner's own model arrives.
PickaxeLadder.rows = {
	{ key = "wood", name = "Wood Pickaxe", price = 0, glimmer = 0, speed = 1.00, glow = { 228, 178, 106 }, borrow = "starter" },
	{ key = "stone", name = "Stone Pickaxe", price = 250, glimmer = 20, speed = 1.05, glow = { 168, 176, 168 }, borrow = "starter" },
	{ key = "copper", name = "Copper Pickaxe", price = 650, glimmer = 45, speed = 1.10, glow = { 214, 132, 74 }, borrow = "steel" },
	{ key = "iron", name = "Iron Pickaxe", price = 1600, glimmer = 100, speed = 1.15, glow = { 138, 206, 120 }, borrow = "steel" },
	{ key = "gold", name = "Gold Pickaxe", price = 3800, glimmer = 220, speed = 1.21, glow = { 246, 206, 96 }, borrow = "titanium" },
	{ key = "crystal", name = "Crystal Pickaxe", price = 9000, glimmer = 480, speed = 1.27, glow = { 78, 224, 230 }, borrow = "titanium" },
	{ key = "obsidian", name = "Obsidian Pickaxe", price = 21000, glimmer = 1000, speed = 1.34, glow = { 176, 132, 242 }, borrow = "obsidian" },
	{ key = "uranium", name = "Uranium Pickaxe", price = 48000, glimmer = 2100, speed = 1.42, glow = { 255, 255, 255 }, borrow = "void" },
}

-- The keys in order, which is the order `BETA_Pick` counts in.
function PickaxeLadder.order(): { string }
	local keys = {}
	for i, row in ipairs(PickaxeLadder.rows) do
		keys[i] = row.key
	end
	return keys
end

function PickaxeLadder.row(index: number)
	local i = math.clamp(math.floor(tonumber(index) or 1), 1, #PickaxeLadder.rows)
	return PickaxeLadder.rows[i], i
end

function PickaxeLadder.byKey(key: string)
	for i, row in ipairs(PickaxeLadder.rows) do
		if row.key == key then
			return row, i
		end
	end
	return nil, nil
end

-- The mesh id a tier means: one of the five we own.
function PickaxeLadder.meshFor(key: string): number?
	local row = PickaxeLadder.byKey(key)
	return row and PickaxeLadder.OWNED_MESHES[row.borrow] or nil
end

-- The swing speed multiplier for a pick level, capped so the clip never reads as a blur.
function PickaxeLadder.speedFor(pick: number): number
	local row = PickaxeLadder.row(pick)
	return math.min(PickaxeLadder.MAX_SPEED, row.speed)
end

-- The prices as `Config.economy.pickPrice` wants them: [1] = { shards, glimmer }, first row free.
function PickaxeLadder.prices()
	local out = {}
	for i, row in ipairs(PickaxeLadder.rows) do
		out[i] = { shards = row.price, glimmer = row.glimmer }
	end
	return out
end

return PickaxeLadder
