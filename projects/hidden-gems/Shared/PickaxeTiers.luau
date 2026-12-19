--!nonstrict
-- ReplicatedStorage/Shared/PickaxeTiers
-- The five pickaxes built by the pass-122 Blender plan, and the animation ids that drive them.
--
-- Every id here is a real upload recorded in projects/hidden-gems/assets/ASSET-IDS.md. If an id is missing
-- there, the asset does not exist: nobody places an unrecorded asset.
--
-- `pick` is the level `BETA_Pick` carries. `mesh` is the uploaded GLB (Model asset id, used as the MeshPart
-- MeshId). `tris` is the count the builder measured, at or under the 8,000 budget. `scale` lifts the 1.15 m
-- authored blade to a size that reads in a third-person hand.
--
-- ANIMATION IDS: the swing itself is keyframed in Shared/PickaxeSwing.luau, on the Motor6D channel, so it
-- plays with no upload. The four slots below are for the day the clips are baked and uploaded as Animation
-- assets; while a slot is 0 the keyframe track is used and nothing else changes.

local PickaxeTiers = {}

PickaxeTiers.animations = {
	idle = 0, -- the character's own idle clip owns this
	swing = 74454413073147, -- the uploaded Animation asset built by scripts/pickaxe_swing_clip.py; 20 frames at
	-- 30 fps (0.667 s) on the owner's spec, so the asset itself must be re-uploaded by the studio chat
	breaking = 74454413073147, -- the same clip; a break blow reads its weight from the seam, not a second clip
	coreCut = 0, -- the core cut keeps the 2.00 s key track in PickaxeSwing
}

-- The imported CC0 pickaxe (grab3d.com, CC0 1.0) and the mesh asset Roblox made out of it. The uploaded Model
-- id is the record; the mesh id is what the placed MeshPart in ReplicatedStorage.ToolMeshes.starter carries. It
-- stays here as the record of the pass-142 mesh; each tier row now points at its own borrowed template.
PickaxeTiers.mesh = {
	asset = 90558398660798,
	meshPart = 135832411190704,
	template = "starter",
	triangles = 5640,
	glb = "projects/hidden-gems/assets/cc0/grab3d/pickaxe/pickaxe.glb",
}

-- Pass 165: the tiers are the ladder, row for row. Eight rows (wood to uranium), because the owner's guide clip
-- sells eight. Pass 170: each row's `template` is the ladder's `borrow`, and its mesh metadata comes from that
-- borrowed mesh, so wood/stone use starter, copper/iron steel, gold/crystal titanium, obsidian obsidian and
-- uranium void. No rung copies a template name or a triangle count of its own.
local Ladder = require(script.Parent:WaitForChild("PickaxeLadder"))

PickaxeTiers.ladder = Ladder
PickaxeTiers.MAX_TIER = Ladder.MAX_TIER

PickaxeTiers.tiers = {}
-- Pass 51 round 01: a non-table Ladder.rows list must not error module load.
if type(Ladder.rows) ~= "table" then
	Ladder.rows = {}
end
-- Pass 51 round 03: non-table Ladder metadata tables must not error module load.
if type(Ladder.OWNED_MESHES) ~= "table" then
	Ladder.OWNED_MESHES = {}
end
if type(Ladder.OWNED_META) ~= "table" then
	Ladder.OWNED_META = {}
end
for i, row in ipairs(Ladder.rows) do
	-- Pass 51 round 02: a non-table row entry must not be indexed.
	if type(row) ~= "table" then
		continue
	end
	local borrow = row.borrow
	-- Pass 53 round 08: a non-string borrow key must not index the ladder metadata tables.
	if type(borrow) ~= "string" then
		borrow = ""
	end
	local ownedMesh = Ladder.OWNED_MESHES[borrow]
	local meta = Ladder.OWNED_META[borrow]
	-- Pass 51 round 03: a missing or non-table metadata row must not be read.
	if type(meta) ~= "table" then
		meta = { tris = 0, glb = "" }
	end
	-- Pass 52 round 20: malformed speed inputs must not error math.min at module load.
	local safeSpeed = row.speed
	if type(safeSpeed) ~= "number" or safeSpeed ~= safeSpeed or safeSpeed <= 0 or math.abs(safeSpeed) == math.huge then
		safeSpeed = 1
		row.speed = safeSpeed
	end
	if type(Ladder.MAX_SPEED) ~= "number" or Ladder.MAX_SPEED ~= Ladder.MAX_SPEED or Ladder.MAX_SPEED <= 0 or math.abs(Ladder.MAX_SPEED) == math.huge then
		Ladder.MAX_SPEED = 1.5
	end
	-- Pass 54 round 03: malformed ladder price values must not reach the tier record.
	if type(row.price) ~= "number" or row.price ~= row.price or math.abs(row.price) == math.huge or row.price < 0 then
		row.price = 0
	end
	if type(row.glimmer) ~= "number" or row.glimmer ~= row.glimmer or math.abs(row.glimmer) == math.huge or row.glimmer < 0 then
		row.glimmer = 0
	end
	-- Pass 55 round 01: non-string ladder keys and names must not reach the tier record.
	if type(row.key) ~= "string" then
		row.key = ""
	end
	if type(row.name) ~= "string" then
		row.name = ""
	end
	PickaxeTiers.tiers[i] = {
		key = row.key,
		pick = i,
		name = row.name,
		mesh = ownedMesh,
		meshPart = ownedMesh,
		template = borrow,
		tris = meta.tris,
		glb = meta.glb,
		-- the ladder's own numbers, so nothing writes a price or a glow twice
		price = row.price,
		glimmer = row.glimmer,
		-- the speed column now feeds the gap only; the clip is the same 0.667 s on every rung
		speed = math.min(Ladder.MAX_SPEED, row.speed),
		gap = Ladder.gapFor(i),
		clip = Ladder.CLIP_SECONDS,
		glow = row.glow,
		borrow = borrow,
		borrowMesh = ownedMesh,
		borrowTris = meta.tris,
	}
end

-- The imported GLB is 0.857 m long and arrives at 1 unit = 1 stud, so it must be measured after the mesh loads
-- and scaled to read in a third-person hand: 3.3 studs on the longest axis, a head span of about 2.2 studs. The
-- fit reads the loaded Handle and calls ScaleTo, so the shape is never stretched unevenly.
PickaxeTiers.TARGET_STUDS = 3.3

-- Tier look pass: grounded colours and trim for the dim hazy mine. No neon, no bright gold, no purple.
-- `tint` multiplies the mesh SurfaceAppearance colour map (or sets the fallback part colour).
-- `trim` colours the head collar and pommel cap; `wrap` colours the grip band.
-- `flat = true` removes the SurfaceAppearance so the mesh reads as one grounded material.
PickaxeTiers.LOOK = {
	wood = {
		tint = { 188, 154, 112 },
		trim = { 104, 78, 52 },
		wrap = { 86, 64, 44 },
		material = "Wood",
		trimMaterial = "Wood",
		wrapMaterial = "Fabric",
		flat = false,
	},
	stone = {
		tint = { 148, 152, 150 },
		trim = { 92, 98, 100 },
		wrap = { 70, 72, 70 },
		material = "Slate",
		trimMaterial = "Slate",
		wrapMaterial = "Fabric",
		flat = false,
	},
	copper = {
		tint = { 176, 116, 78 },
		trim = { 120, 78, 54 },
		wrap = { 78, 58, 44 },
		material = "Metal",
		trimMaterial = "Metal",
		wrapMaterial = "Fabric",
		flat = false,
	},
	iron = {
		tint = { 142, 148, 152 },
		trim = { 86, 92, 98 },
		wrap = { 62, 64, 68 },
		material = "Metal",
		trimMaterial = "Metal",
		wrapMaterial = "Fabric",
		flat = false,
	},
	gold = {
		tint = { 176, 148, 92 },
		trim = { 118, 96, 58 },
		wrap = { 74, 60, 42 },
		material = "Metal",
		trimMaterial = "Metal",
		wrapMaterial = "Fabric",
		flat = false,
	},
	crystal = {
		tint = { 132, 156, 164 },
		trim = { 78, 102, 112 },
		wrap = { 54, 68, 76 },
		material = "Metal",
		trimMaterial = "Metal",
		wrapMaterial = "Fabric",
		flat = false,
	},
	obsidian = {
		tint = { 54, 58, 64 },
		trim = { 82, 90, 98 },
		wrap = { 38, 40, 44 },
		material = "Slate",
		trimMaterial = "Slate",
		wrapMaterial = "Fabric",
		flat = true,
	},
	uranium = {
		tint = { 132, 148, 126 },
		trim = { 78, 94, 78 },
		wrap = { 56, 64, 54 },
		material = "Slate",
		trimMaterial = "Slate",
		wrapMaterial = "Fabric",
		flat = true,
	},
}

-- Pass 167: the clip is 20 frames at 30 fps (0.667 s), the same on every tier - the owner's spec. `HIT_INTERVAL`
-- is now the BASE gap between swings, and a tier shortens it through `tier.gap`; it never goes under
-- Ladder.GAP_MIN (0.70 s), which is past the clip's own 0.6667 s, so two strikes never overlap.
PickaxeTiers.HIT_INTERVAL = Ladder.GAP_BASE
PickaxeTiers.SEAM_HITS = 3
PickaxeTiers.CORE_CUT_SECONDS = 2.0

function PickaxeTiers.forPick(pick): any
	-- Pass 43 round 15: a non-table tier list must not be indexed or walked.
	if type(PickaxeTiers.tiers) ~= "table" then
		return nil
	end
	-- Pass 29 round 4: a non-number, non-string pick level must not be passed to tonumber.
	if type(pick) ~= "number" and type(pick) ~= "string" then
		pick = 1
	end
	local n = tonumber(pick) or 1
	-- Pass 23 round 4: a non-finite pick level must read as the first tier, not the top.
	if n ~= n or math.abs(n) == math.huge then
		n = 1
	end
	local best = PickaxeTiers.tiers[1]
	for _, tier in ipairs(PickaxeTiers.tiers) do
		-- Pass 44 round 1: a non-table tier entry or non-number pick must not be compared.
		if type(tier) == "table" and type(tier.pick) == "number" and n >= tier.pick then
			best = tier
		end
	end
	-- Pass 44 round 1: a non-table best entry must not be returned as a tier.
	if type(best) ~= "table" then
		return nil
	end
	return best
end

function PickaxeTiers.byKey(key): any
	-- Pass 43 round 14: a non-table tier list must not be walked with ipairs.
	if type(PickaxeTiers.tiers) ~= "table" then
		return nil
	end
	for _, tier in ipairs(PickaxeTiers.tiers) do
		-- Pass 44 round 2: a non-table tier entry must not be indexed for its key.
		if type(tier) == "table" and tier.key == key then
			return tier
		end
	end
	return nil
end

function PickaxeTiers.lookFor(tier): any
	if type(PickaxeTiers.LOOK) ~= "table" then
		return nil
	end
	local key = tier
	if type(key) == "number" then
		local record = PickaxeTiers.forPick(key)
		key = record and record.key
	end
	if type(key) ~= "string" then
		return nil
	end
	local look = PickaxeTiers.LOOK[key]
	if type(look) ~= "table" then
		return nil
	end
	return look
end

-- The meshes the ferry and the forge use, recorded here so a builder reads one table.
PickaxeTiers.structures = {
	tideferry = { mesh = 79697472158784, tris = 4136, glb = "projects/hidden-gems/assets/original/tideferry/tideferry-v2.glb" },
	volcanicforge = { mesh = 76288193469596, tris = 3452, glb = "projects/hidden-gems/assets/original/world/structure/structure_volcanicforge-v2.glb" },
}

return PickaxeTiers
