--!strict
-- Uploaded CC0 KayKit models used by the Amberdeep quarry map and the held pickaxe.
-- Sources:
--   https://github.com/KayKit-Game-Assets/KayKit-Dungeon-Remastered-1.0 (free release: 200 assets)
--   https://kaylousberg.itch.io/rpg-tools-bits (free tier: 45+ assets, including the pickaxe)
-- Licence: CC0 1.0, commercial use allowed, credit optional.
-- Source GLBs and the licence live in projects/hidden-gems/assets/kaykit/.
--
-- The v38 Resource Bits registry stays separate so its nine cave props and pinned IDs are
-- untouched. Every asset below is from a free release; no EXTRA-tier file is included.
-- v43 adds five Forest Nature Pack models for the ring outside the quarry walls.

export type ScenerySpec = {
	key: string,
	assetId: number,
	displayName: string,
	-- Longest dimension in studs after scaling. Models are scaled to this on load.
	targetSize: number,
}

export type SceneryAssetsModule = {
	specs: { ScenerySpec },
	by_key: (key: string) -> ScenerySpec?,
}

local specs: { ScenerySpec } = {
	{ key = "FloorTile", assetId = 100960685828430, displayName = "Quarry floor tile", targetSize = 4 },
	{ key = "FloorTileRocks", assetId = 132559250537120, displayName = "Quarry rubble floor tile", targetSize = 4 },
	{ key = "Wall", assetId = 92407425870511, displayName = "Quarry stone wall", targetSize = 8 },
	{ key = "WallCorner", assetId = 108060715883783, displayName = "Quarry corner wall", targetSize = 8 },
	{ key = "WallPillar", assetId = 112185708673814, displayName = "Quarry pillar wall", targetSize = 8 },
	{ key = "WallScaffold", assetId = 122313561061064, displayName = "Timber-braced mine wall", targetSize = 8 },
	{ key = "MineDoor", assetId = 98156788322345, displayName = "Mine gate arch", targetSize = 12 },
	{ key = "ArchWindow", assetId = 133628010236367, displayName = "Stone arch", targetSize = 8 },
	{ key = "Column", assetId = 78752166617335, displayName = "Stone column", targetSize = 8 },
	{ key = "Torch", assetId = 93973336748842, displayName = "Wall torch", targetSize = 2.2 },
	{ key = "Rubble", assetId = 101678568955417, displayName = "Rock rubble", targetSize = 9 },
	{ key = "Crates", assetId = 79355233138566, displayName = "Stacked crates", targetSize = 3.2 },
	{ key = "Barrel", assetId = 123158372489721, displayName = "Stacked barrels", targetSize = 3 },
	{ key = "Lantern", assetId = 105039195318348, displayName = "Camp lantern", targetSize = 1.8 },
	{ key = "Anvil", assetId = 85707058150478, displayName = "Forge anvil", targetSize = 2.4 },
	{ key = "Pickaxe", assetId = 88024127501542, displayName = "Crystal pickaxe", targetSize = 3.2 },
	-- v43: CC0 KayKit Forest Nature Pack trees, rock and bush around the quarry rim.
	{ key = "ForestTreeTall", assetId = 76057048679379, displayName = "Tall forest tree", targetSize = 20 },
	{ key = "ForestTreeBroad", assetId = 79606874805612, displayName = "Broad forest tree", targetSize = 22 },
	{ key = "ForestTreeYoung", assetId = 109936420731869, displayName = "Young forest tree", targetSize = 13 },
	{ key = "ForestRock", assetId = 100272863884644, displayName = "Mossy forest rock", targetSize = 10 },
	{ key = "ForestBush", assetId = 70868930861323, displayName = "Forest bush", targetSize = 6 },
}

local SceneryAssets: SceneryAssetsModule = {
	specs = specs,
	by_key = function(key: string): ScenerySpec?
		for _, spec in specs do
			if spec.key == key then
				return spec
			end
		end
		return nil
	end,
}

return SceneryAssets
