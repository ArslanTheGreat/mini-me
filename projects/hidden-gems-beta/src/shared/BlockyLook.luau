--!strict
-- Shared/BlockyLook
-- The blocky kid look for the stock R6 player body: two public Roblox catalog classic clothing
-- asset IDs. This table is the one place the IDs live.
--
-- Shirt: Guitar Tee with Black Jacket (classic Shirt, asset 4047884046)
-- Pants: Black Jeans with White Shoes (classic Pants, asset 398633812)
-- Both are free, public Roblox catalog items. BlockyBody checks each ID is the right classic
-- clothing type before it uses it; if an ID fails to load, that slot keeps the player's own
-- clothes. The drawn PNGs in assets/look/ are reference art only; nothing is uploaded.

local BlockyLook = {
	-- Classic Shirt asset ID (torso and arms).
	shirtAssetId = 4047884046,
	-- Classic Pants asset ID (torso and legs).
	pantsAssetId = 398633812,
	-- The drawn reference textures, under projects/hidden-gems-beta/.
	shirtFile = "assets/look/shirt-blocky-kid.png",
	pantsFile = "assets/look/pants-blocky-kid.png",
}

return BlockyLook
