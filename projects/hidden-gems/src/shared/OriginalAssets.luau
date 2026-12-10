--!strict
-- Original, project-owned 3D assets. These are NOT KayKit/CC0 acquisitions: the source
-- Blender files, GLBs and previews live in assets/original/. The registry keeps the asset
-- ID in one place so runtime fallback and the live inspector use the same number.

export type OriginalSpec = {
	key: string,
	assetId: number,
	displayName: string,
	-- Longest dimension in studs after scaling.
	targetSize: number,
}

export type OriginalAssetsModule = {
	specs: { OriginalSpec },
	by_key: (key: string) -> OriginalSpec?,
}

local specs: { OriginalSpec } = {
	{
		key = "Tideferry",
		-- Approved original upload, 2026-12-08 (v4 with triangle-level seat clearance).
		-- 0 means the primitive fallback is active; the runtime never asks for asset 0.
		assetId = 110614759292387,
		displayName = "Hidden Gems Tideferry (original)",
		targetSize = 15.8,
	},
	{
		key = "PickaxeStarter",
		-- Rebuilt forward crescent, approved 2026-12-10.
		assetId = 112462126218777,
		displayName = "Hidden Gems starter pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeSteel",
		-- Rebuilt forward crescent, approved 2026-12-10.
		assetId = 112833353546588,
		displayName = "Hidden Gems steel pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeTitanium",
		-- Rebuilt forward crescent, approved 2026-12-10.
		assetId = 119901978414738,
		displayName = "Hidden Gems titanium pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeObsidian",
		-- Rebuilt forward crescent, approved 2026-12-10.
		assetId = 116762893361962,
		displayName = "Hidden Gems obsidian pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeVoid",
		-- Rebuilt forward crescent, approved 2026-12-10.
		assetId = 113387822927740,
		displayName = "Hidden Gems void pickaxe (original)",
		targetSize = 3.9,
	},
}

local OriginalAssets: OriginalAssetsModule = {
	specs = specs,
	by_key = function(key: string): OriginalSpec?
		for _, spec in specs do
			if spec.key == key then
				return spec
			end
		end
		return nil
	end,
}

return OriginalAssets
