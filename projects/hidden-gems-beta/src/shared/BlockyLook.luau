--!strict
-- Shared/BlockyLook
-- The blocky kid look for the stock R6 player body: two public Roblox catalog classic clothing
-- asset IDs. This table is the one place the IDs live.
--
-- Brightness pass 1 (18 Dec 2026): the two catalog clothes were "Basic Black Jacket with White
-- T-Shirt" (asset 122826810369690) and "Black Pants White Shoes" (asset 8844410314). Their white
-- T-shirt front, white cuffs and white shoes read as blown-out whites on the R6 body, and a classic
-- clothing texture cannot be recoloured with a plain Color3. Both IDs are now 0, so BlockyBody's
-- classicAssetOk refuses them and leaves both slots blank: the stock R6 body keeps its plain dark
-- StarterCharacter colours, with no white clothing part. The old IDs stay in this comment only.
--
-- BlockyBody checks each ID is the right classic clothing type before it uses it; if an ID
-- fails to load, that slot stays blank (the clean stock description is never given the
-- player's own clothes). The drawn PNGs in assets/look/ are reference art only; nothing is
-- uploaded.

local BlockyLook = {
	-- Classic Shirt asset ID (torso and arms). 0 = blank slot, plain dark body (brightness pass 1).
	shirtAssetId = 0,
	-- Classic Pants asset ID (torso and legs). 0 = blank slot, plain dark body (brightness pass 1).
	pantsAssetId = 0,
	-- The drawn reference textures, under projects/hidden-gems-beta/.
	shirtFile = "assets/look/shirt-blocky-kid.png",
	pantsFile = "assets/look/pants-blocky-kid.png",
}

return BlockyLook
