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
	idle = 0, -- 0 = keyframed sway in PickaxeSwing
	swing = 0, -- 0 = keyframed swing (0.40 s)
	breaking = 0, -- 0 = keyframed break blow (0.40 s, bigger pose)
	coreCut = 0, -- 0 = keyframed core cut (2.00 s, slow follow-through)
}

PickaxeTiers.tiers = {
	{
		key = "starter",
		pick = 1,
		name = "Starter Pickaxe",
		mesh = 86947868246397,
		tris = 5192,
		scale = 2.1,
		glb = "projects/hidden-gems/assets/original/pickaxes/starter.glb",
	},
	{
		key = "steel",
		pick = 2,
		name = "Steel Pickaxe",
		mesh = 140627048036560,
		tris = 8000,
		scale = 2.15,
		glb = "projects/hidden-gems/assets/original/pickaxes/steel.glb",
	},
	{
		key = "titanium",
		pick = 3,
		name = "Titanium Pickaxe",
		mesh = 90872020148274,
		tris = 8000,
		scale = 2.2,
		glb = "projects/hidden-gems/assets/original/pickaxes/titanium.glb",
	},
	{
		key = "obsidian",
		pick = 4,
		name = "Obsidian Pickaxe",
		mesh = 118844165238489,
		tris = 7998,
		scale = 2.2,
		glb = "projects/hidden-gems/assets/original/pickaxes/obsidian.glb",
	},
	{
		key = "void",
		pick = 5,
		name = "Void-Forged Pickaxe",
		mesh = 112812882707286,
		tris = 8000,
		scale = 2.25,
		glb = "projects/hidden-gems/assets/original/pickaxes/void.glb",
	},
}

-- The tool is authored 1.15 m long. A GLB comes in at 1 unit = 1 stud, so it must be measured after the mesh
-- loads and scaled to read in a third-person hand: 1.15 m x 2.86 studs per metre = 3.3 studs on the longest
-- axis. The fit reads the loaded Handle and calls ScaleTo, so the shape is never stretched unevenly.
PickaxeTiers.TARGET_STUDS = 3.3

-- one swing every 0.4 s: the break rhythm in ORE-DROPS.md
PickaxeTiers.HIT_INTERVAL = 0.4
PickaxeTiers.SEAM_HITS = 3
PickaxeTiers.CORE_CUT_SECONDS = 2.0

function PickaxeTiers.forPick(pick): any
	local n = tonumber(pick) or 1
	local best = PickaxeTiers.tiers[1]
	for _, tier in ipairs(PickaxeTiers.tiers) do
		if n >= tier.pick then
			best = tier
		end
	end
	return best
end

function PickaxeTiers.byKey(key): any
	for _, tier in ipairs(PickaxeTiers.tiers) do
		if tier.key == key then
			return tier
		end
	end
	return nil
end

-- The meshes the ferry and the forge use, recorded here so a builder reads one table.
PickaxeTiers.structures = {
	tideferry = { mesh = 79697472158784, tris = 4136, glb = "projects/hidden-gems/assets/original/tideferry/tideferry-v2.glb" },
	volcanicforge = { mesh = 76288193469596, tris = 3452, glb = "projects/hidden-gems/assets/original/world/structure/structure_volcanicforge-v2.glb" },
}

return PickaxeTiers
