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
--   the titanium, obsidian the obsidian, uranium the void. Each rung's `borrow` is its template name under
--   `ReplicatedStorage.ToolMeshes`, and `OWNED_META` carries the mesh's own triangles and GLB path. A script cannot
--   write a MeshPart's id, so the owner places the five MeshParts once; `Pickaxe.build` clones the borrowed one.
--
-- THE PRICE CURVE
--   Wood is free, then each tier is about 2.3 to 2.7 times the one before: 0, 250, 650, 1600, 3800, 9000, 21000,
--   48000 Shards. A geometric curve keeps every tier a real decision but never a wall: the first three are a
--   session's work each, and the last three are a goal you aim at. Glimmer rises with every rung, and the top
--   two rungs climb faster in Glimmer (2.40x, 2.50x) than in Shards, because Glimmer comes only from cut seam
--   cores, so the top of the ladder is gated by the loop the owner wants players to run.
--
-- THE CLIP IS FIXED, THE GAP SHORTENS (pass 167)
--   Every pick plays the SAME clip: 0.667 s, 20 frames at 30 fps, contact on frame 7 at 0.2333 s, the owner's spec.
--   The speed column never shortens the animation - a better pick must not make the swing shorter, or it goes
--   floaty with a new coat of paint. The speed column feeds the gap between swings and nothing else: `gap`
--   shortens as the pick rises, 0.900 s at wood to 0.703 s at uranium, so a better pick swings SOONER, not faster.
--   The gap never goes under `GAP_MIN` 0.70 s, which is past the clip's own 0.6667 s, so two swings can never
--   overlap: the next wind-up starts after the last follow-through has ended.

local PickaxeLadder = {}

-- The five meshes we own, by the tier key they were built for. All five are in ASSET-IDS.md.
PickaxeLadder.OWNED_MESHES = {
	starter = 86947868246397,
	steel = 140627048036560,
	titanium = 90872020148274,
	obsidian = 118844165238489,
	void = 112812882707286,
}

-- The metadata of the five owned meshes, keyed like OWNED_MESHES. One MeshPart per key lives at
-- ReplicatedStorage.ToolMeshes.<key>; its triangles and GLB come from ASSET-IDS.md, written once here so the tiers
-- never copy a second table.
PickaxeLadder.OWNED_META = {
	starter = { tris = 5192, glb = "projects/hidden-gems/assets/original/pickaxes/starter.glb" },
	steel = { tris = 8000, glb = "projects/hidden-gems/assets/original/pickaxes/steel.glb" },
	titanium = { tris = 8000, glb = "projects/hidden-gems/assets/original/pickaxes/titanium.glb" },
	obsidian = { tris = 7998, glb = "projects/hidden-gems/assets/original/pickaxes/obsidian.glb" },
	void = { tris = 8000, glb = "projects/hidden-gems/assets/original/pickaxes/void.glb" },
}

-- The CC0 mesh every placed pick draws today, and the MeshPart it lives in.
PickaxeLadder.ACTIVE_MESH = 90558398660798
PickaxeLadder.ACTIVE_MESHPART = 135832411190704

PickaxeLadder.MAX_SPEED = 1.5
-- the clip every pick plays, fixed: 20 frames at 30 fps
PickaxeLadder.CLIP_FRAMES = 20
PickaxeLadder.CLIP_SECONDS = 20 / 30
PickaxeLadder.CONTACT_FRAME = 7
PickaxeLadder.CONTACT_SECONDS = 7 / 30
-- the gap between swings: the base at wood, the floor no pick may pass, past the clip's own length
PickaxeLadder.GAP_BASE = 0.900
PickaxeLadder.GAP_MIN = 0.70
PickaxeLadder.MAX_TIER = 8

-- The ladder, first row first. `pick` is the level `BETA_Pick` carries, and it is the row number.
-- `borrow` is which of the five owned meshes this tier means until the owner's own model arrives.
PickaxeLadder.rows = {
	{ key = "wood", name = "Wood Pickaxe", price = 0, glimmer = 0, speed = 1.00, gap = 0.900, glow = { 228, 178, 106 }, borrow = "starter" },
	{ key = "stone", name = "Stone Pickaxe", price = 250, glimmer = 20, speed = 1.03, gap = 0.874, glow = { 168, 176, 168 }, borrow = "starter" },
	{ key = "copper", name = "Copper Pickaxe", price = 650, glimmer = 45, speed = 1.07, gap = 0.841, glow = { 214, 132, 74 }, borrow = "steel" },
	{ key = "iron", name = "Iron Pickaxe", price = 1600, glimmer = 100, speed = 1.11, gap = 0.811, glow = { 138, 206, 120 }, borrow = "steel" },
	{ key = "gold", name = "Gold Pickaxe", price = 3800, glimmer = 220, speed = 1.15, gap = 0.783, glow = { 246, 206, 96 }, borrow = "titanium" },
	{ key = "crystal", name = "Crystal Pickaxe", price = 9000, glimmer = 500, speed = 1.19, gap = 0.756, glow = { 78, 224, 230 }, borrow = "titanium" },
	{ key = "obsidian", name = "Obsidian Pickaxe", price = 21000, glimmer = 1200, speed = 1.24, gap = 0.726, glow = { 176, 132, 242 }, borrow = "obsidian" },
	{ key = "uranium", name = "Uranium Pickaxe", price = 48000, glimmer = 3000, speed = 1.28, gap = 0.703, glow = { 255, 255, 255 }, borrow = "void" },
}

-- The keys in order, which is the order `BETA_Pick` counts in.
function PickaxeLadder.order(): { string }
	-- Pass 44 round 3: a non-table rows list must not be walked with ipairs.
	if type(PickaxeLadder.rows) ~= "table" then
		return {}
	end
	local keys = {}
	for i, row in ipairs(PickaxeLadder.rows) do
		-- Pass 44 round 3: a non-table entry or non-string key must not be indexed.
		if type(row) == "table" and type(row.key) == "string" then
			keys[i] = row.key
		end
	end
	return keys
end

function PickaxeLadder.row(index: number)
	-- Pass 44 round 20: a non-table or empty rows list must not be counted or indexed.
	if type(PickaxeLadder.rows) ~= "table" or #PickaxeLadder.rows < 1 then
		return nil, 0
	end
	-- Pass 28 round 8: a table or boolean index must not be passed to tonumber.
	if type(index) ~= "number" and type(index) ~= "string" then
		index = 1
	end
	-- Pass 7 round 1: a NaN index must not fall through math.clamp into a nil row.
	local n = tonumber(index)
	if not n or not (n >= 1) then
		n = 1
	end
	-- Pass 22 round 17: +inf passes n >= 1 but math.floor(+inf) is still +inf.
	if n == math.huge or n == -math.huge then
		n = 1
	end
	local i = math.clamp(math.floor(n), 1, #PickaxeLadder.rows)
	-- Pass 52 round 17: a non-table row entry must not be returned to callers.
	local row = PickaxeLadder.rows[i]
	if type(row) ~= "table" then
		return nil, i
	end
	return row, i
end

function PickaxeLadder.byKey(key: string)
	-- Pass 44 round 4: a non-table rows list must not be walked with ipairs.
	if type(PickaxeLadder.rows) ~= "table" then
		return nil, nil
	end
	for i, row in ipairs(PickaxeLadder.rows) do
		-- Pass 44 round 4: a non-table entry must not be indexed for its key.
		if type(row) == "table" and row.key == key then
			return row, i
		end
	end
	return nil, nil
end

-- The mesh id a tier means: one of the five we own.
function PickaxeLadder.meshFor(key: string): number?
	local row = PickaxeLadder.byKey(key)
	-- Pass 43 round 16: a non-table OWNED_MESHES table must not be indexed.
	if type(PickaxeLadder.OWNED_MESHES) ~= "table" then
		return nil
	end
	-- Pass 54 round 01: a non-string borrow key must not index OWNED_MESHES.
	if row and type(row.borrow) ~= "string" then
		return nil
	end
	-- Pass 52 round 18: a non-number mesh id must not escape as a tier mesh.
	if row and type(PickaxeLadder.OWNED_MESHES[row.borrow]) ~= "number" then
		return nil
	end
	return row and PickaxeLadder.OWNED_MESHES[row.borrow] or nil
end

-- The metadata for one owned mesh key (`starter`, `steel`, `titanium`, `obsidian`, `void`).
function PickaxeLadder.metaFor(borrow: string)
	-- Pass 25 round 3: a non-string borrow must not index OWNED_META with a NaN or table key.
	if type(borrow) ~= "string" then
		return nil
	end
	-- Pass 44 round 5: a non-table OWNED_META table must not be indexed.
	if type(PickaxeLadder.OWNED_META) ~= "table" then
		return nil
	end
	-- Pass 51 round 20: a missing or non-table metadata row must not be returned.
	if type(PickaxeLadder.OWNED_META[borrow]) ~= "table" then
		return nil
	end
	return PickaxeLadder.OWNED_META[borrow]
end

-- The speed multiplier for a pick level. It is a gap factor: the clip length never changes.
function PickaxeLadder.speedFor(pick: number): number
	local row = PickaxeLadder.row(pick)
	-- Pass 47 round 13: a missing row or non-number speed must not be read.
	if type(row) ~= "table" or type(row.speed) ~= "number" or row.speed ~= row.speed or row.speed <= 0 or math.abs(row.speed) == math.huge then
		return 1
	end
	-- Pass 47 round 14: a non-finite or non-positive MAX_SPEED must fall back.
	if type(PickaxeLadder.MAX_SPEED) ~= "number" or PickaxeLadder.MAX_SPEED ~= PickaxeLadder.MAX_SPEED or PickaxeLadder.MAX_SPEED <= 0 or math.abs(PickaxeLadder.MAX_SPEED) == math.huge then
		PickaxeLadder.MAX_SPEED = 1.5
	end
	return math.min(PickaxeLadder.MAX_SPEED, row.speed)
end

-- Seconds between two swings for a pick level, never under the floor, so the strikes never overlap.
function PickaxeLadder.gapFor(pick: number): number
	local row = PickaxeLadder.row(pick)
	-- Pass 47 round 15: a missing row or non-positive speed must not divide.
	if type(row) ~= "table" or type(row.speed) ~= "number" or row.speed ~= row.speed or row.speed <= 0 or math.abs(row.speed) == math.huge then
		return PickaxeLadder.GAP_BASE
	end
	-- Pass 47 round 16: non-finite or non-positive gap bounds must fall back.
	if type(PickaxeLadder.GAP_BASE) ~= "number" or PickaxeLadder.GAP_BASE ~= PickaxeLadder.GAP_BASE or PickaxeLadder.GAP_BASE <= 0 or math.abs(PickaxeLadder.GAP_BASE) == math.huge then
		PickaxeLadder.GAP_BASE = 0.900
	end
	if type(PickaxeLadder.GAP_MIN) ~= "number" or PickaxeLadder.GAP_MIN ~= PickaxeLadder.GAP_MIN or PickaxeLadder.GAP_MIN <= 0 or math.abs(PickaxeLadder.GAP_MIN) == math.huge then
		PickaxeLadder.GAP_MIN = 0.70
	end
	local raw = PickaxeLadder.GAP_BASE / math.max(0.01, row.speed)
	local gap = math.floor(raw * 1000 + 0.5) / 1000
	return math.max(PickaxeLadder.GAP_MIN, math.min(PickaxeLadder.GAP_BASE, gap))
end

-- The clip length for every rung: the same number, whatever the pick.
function PickaxeLadder.clipFor(_pick: number): number
	-- Pass 44 round 7: a non-number, NaN, zero or infinite clip length must fall back to the clip.
	local clip = PickaxeLadder.CLIP_SECONDS
	if type(clip) ~= "number" or clip ~= clip or clip <= 0 or math.abs(clip) == math.huge then
		return 20 / 30
	end
	return clip
end

-- The prices as `Config.economy.pickPrice` wants them: [1] = { shards, glimmer }, first row free.
function PickaxeLadder.prices()
	-- Pass 44 round 6: a non-table rows list must not be walked with ipairs.
	if type(PickaxeLadder.rows) ~= "table" then
		return {}
	end
	local out = {}
	for i, row in ipairs(PickaxeLadder.rows) do
		-- Pass 44 round 6: a non-table entry must not be indexed for its prices.
		if type(row) == "table" then
			-- Pass 53 round 07: malformed price or glimmer values must not reach the price table.
			if type(row.price) ~= "number" or row.price ~= row.price or math.abs(row.price) == math.huge or row.price < 0 then
				row.price = 0
			end
			if type(row.glimmer) ~= "number" or row.glimmer ~= row.glimmer or math.abs(row.glimmer) == math.huge or row.glimmer < 0 then
				row.glimmer = 0
			end
			out[i] = { shards = row.price, glimmer = row.glimmer }
		end
	end
	return out
end

return PickaxeLadder
