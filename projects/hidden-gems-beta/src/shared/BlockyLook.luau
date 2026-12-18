--!strict
-- Shared/BlockyLook
-- The blocky kid look for the stock R6 player body: two public Roblox catalog classic clothing
-- asset IDs. This table is the one place the IDs live.
--
-- Brightness pass 2 (18 Dec 2026): the pass 1 blank slots dropped the jacket look. The pair is
-- now one free public catalog classic made by Roblox with no white areas:
--   Shirt: "ROBLOX Jacket" (classic Shirt, asset 607785314) - flat black jacket, small white
--          ROBLOX logo on the chest.
--   Pants: blank slot (0). Brightness pass 3: "Black Jeans" (asset 382537569) had light tan
--          shoes that read bright at noon, so the pants slot is blank again and the stock R6
--          legs and feet keep their plain dark StarterCharacter colour.
-- The shirt returns AssetTypeId 11, IsForSale true, PriceInRobux 0, so no asset upload is needed.
-- The old pair ("Basic Black Jacket with White T-Shirt" 122826810369690 and "Black Pants White
-- Shoes" 8844410314) had white cuffs, a white tee and white shoes that read as blown-out whites
-- on the R6 body in brightness pass 1; those IDs stay in this comment only.
--
-- BlockyBody checks each ID is the right classic clothing type before it uses it; if an ID
-- fails to load, that slot keeps the player's own clothes. The drawn PNGs in assets/look/ are
-- reference art only; nothing is uploaded.

local BlockyLook = {
	-- Classic Shirt asset ID (torso and arms): ROBLOX Jacket (brightness pass 2).
	shirtAssetId = 607785314,
	-- Classic Pants asset ID (torso and legs). 0 = blank slot, plain dark legs and shoes (brightness pass 3).
	pantsAssetId = 0,
	-- The drawn reference textures, under projects/hidden-gems-beta/.
	shirtFile = "assets/look/shirt-blocky-kid.png",
	pantsFile = "assets/look/pants-blocky-kid.png",
}

return BlockyLook
