--!strict
-- Shared/BlockyLook
-- The blocky kid look for the stock R6 player body: two public Roblox catalog classic clothing
-- asset IDs. This table is the one place the IDs live.
--
-- Shirt: Basic Black Jacket with White T-Shirt (classic Shirt, asset 122826810369690)
-- Pants: Black Pants White Shoes (classic Pants, asset 8844410314)
-- Both are public Roblox catalog items with flat solid colours and simple blocky shapes.
-- BlockyBody checks each ID is the right classic clothing type before it uses it; if an ID
-- fails to load, that slot stays blank (the clean stock description is never given the
-- player's own clothes). The drawn PNGs in assets/look/ are reference art only; nothing is
-- uploaded.

local BlockyLook = {
	-- Classic Shirt asset ID (torso and arms).
	shirtAssetId = 122826810369690,
	-- Classic Pants asset ID (torso and legs).
	pantsAssetId = 8844410314,
	-- The drawn reference textures, under projects/hidden-gems-beta/.
	shirtFile = "assets/look/shirt-blocky-kid.png",
	pantsFile = "assets/look/pants-blocky-kid.png",
}

return BlockyLook
