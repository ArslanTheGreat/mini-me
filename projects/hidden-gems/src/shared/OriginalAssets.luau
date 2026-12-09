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
		assetId = 75290600801264,
		displayName = "Hidden Gems starter pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeSteel",
		assetId = 133631876670174,
		displayName = "Hidden Gems steel pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeTitanium",
		assetId = 119708386496791,
		displayName = "Hidden Gems titanium pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeObsidian",
		assetId = 96667199858487,
		displayName = "Hidden Gems obsidian pickaxe (original)",
		targetSize = 3.9,
	},
	{
		key = "PickaxeVoid",
		assetId = 130277032260092,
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
