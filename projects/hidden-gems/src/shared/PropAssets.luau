--!strict
-- Uploaded CC0 KayKit Resource Bits models used as cave dressing.
-- Source: https://kaylousberg.itch.io/resource-bits (free tier).
-- Licence: CC0 1.0, credit optional. The GLB sources and licence live in
-- projects/hidden-gems/assets/kaykit/resource-bits/.
--
-- Only the free stone/ore props are listed here. KayKit's gems, containers, food and
-- money models are part of the paid EXTRA tier, so they are deliberately absent.

export type PropSpec = {
	key: string,
	assetId: number,
	displayName: string,
	-- Longest dimension in studs after scaling. The original GLB is about one stud across.
	targetSize: number,
}

export type PropAssetsModule = {
	specs: { PropSpec },
	by_id: (string) -> PropSpec?,
}

local specs: { PropSpec } = {
	{
		key = "StoneLarge",
		assetId = 130077066219520,
		displayName = "Stone Chunks Large",
		targetSize = 5,
	},
	{
		key = "StoneSmall",
		assetId = 106698638396835,
		displayName = "Stone Chunks Small",
		targetSize = 3,
	},
	{
		key = "IronNugget",
		assetId = 82518313847407,
		displayName = "Iron Nugget",
		targetSize = 1.7,
	},
	{
		key = "CopperNugget",
		assetId = 109201891677684,
		displayName = "Copper Nugget",
		targetSize = 1.7,
	},
	{
		key = "GoldNugget",
		assetId = 107221981826740,
		displayName = "Gold Nugget",
		targetSize = 1.7,
	},
}

local PropAssets: PropAssetsModule = {
	specs = specs,
	by_id = function(key: string): PropSpec?
		for _, spec in specs do
			if spec.key == key then
				return spec
			end
		end
		return nil
	end,
}

return PropAssets
