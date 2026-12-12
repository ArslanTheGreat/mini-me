-- p140: the NPC look, as data for the build chat to fold into TownDresser.luau.
-- Every number here was measured live in BETA on 12 Dec 2026 and is reported in
-- captures/p140/NPC-LOOK.md. The look was applied and proven in Play, but the people are built at
-- runtime, so nothing survives a stop and nothing was saved. This file is the copy that lasts.
--
-- Shape: one row per person, in the same order as DRESS in TownDresser.luau.
--   name, display name, family, skin, signature spec
-- family palettes are 60/30/10 by part volume.
--
-- Two differences from the current dresser:
--   1. it sets the colour of every body part by volume share, not a cloth plus a sash;
--   2. each person gets one signature piece from the job in the world, welded and massless.
-- Keep the Animate script and the 15 AnimationConstraints exactly as they are.

local LOOK = {}

LOOK.FAMILY = {
	Ember = { D = Color3.fromRGB(140, 58, 42), S = Color3.fromRGB(59, 36, 28), A = Color3.fromRGB(242, 160, 60) },
	Verdant = { D = Color3.fromRGB(53, 96, 60), S = Color3.fromRGB(30, 53, 38), A = Color3.fromRGB(201, 217, 107) },
	Tide = { D = Color3.fromRGB(32, 80, 110), S = Color3.fromRGB(18, 48, 64), A = Color3.fromRGB(127, 211, 208) },
	Radiant = { D = Color3.fromRGB(201, 162, 39), S = Color3.fromRGB(74, 58, 22), A = Color3.fromRGB(255, 233, 168) },
	Gale = { D = Color3.fromRGB(110, 127, 140), S = Color3.fromRGB(51, 63, 71), A = Color3.fromRGB(230, 237, 242) },
	Umbra = { D = Color3.fromRGB(59, 51, 72), S = Color3.fromRGB(30, 26, 38), A = Color3.fromRGB(176, 107, 224) },
}

LOOK.WOOD = Color3.fromRGB(90, 62, 40)
LOOK.METAL = Color3.fromRGB(140, 148, 155)

-- name, display name, family, skin, { parent, piece name, size, offset, key }
-- key: "A" = family accent (neon), "S" = family support, "W" = wood, "M" = metal
LOOK.PEOPLE = {
	{ "Girl_miner", "Sable", "Umbra", Color3.fromRGB(232, 185, 143),
	  { { "Head", "Sig_Lamp", { 0.55, 0.4, 0.4 }, { 0, 0.45, -0.62 }, "A" },
	    { "Head", "Sig_LampBand", { 1.35, 0.16, 1.35 }, { 0, 0.62, 0 }, "S" } } },
	{ "Girl_fighter", "Orla", "Ember", Color3.fromRGB(198, 134, 66),
	  { { "UpperTorso", "Sig_PickHandle", { 0.16, 3.2, 0.16 }, { 0, -0.1, 0.62 }, "W" },
	    { "UpperTorso", "Sig_PickHead", { 1.4, 0.28, 0.28 }, { 0, 1.4, 0.62 }, "A" } } },
	{ "Person_shopkeeper", "Marlow", "Radiant", Color3.fromRGB(242, 211, 179),
	  { { "UpperTorso", "Sig_SignPost", { 0.14, 1.4, 0.14 }, { 0.85, 0.9, 0 }, "S" },
	    { "UpperTorso", "Sig_SignLamp", { 0.6, 0.6, 0.6 }, { 0.85, 1.75, 0 }, "A" } } },
	{ "Person_queue_one", "Ida", "Verdant", Color3.fromRGB(169, 113, 75),
	  { { "UpperTorso", "Sig_Crate", { 1.1, 0.9, 0.9 }, { 0, -0.35, -0.95 }, "W" },
	    { "UpperTorso", "Sig_CrateSlat", { 1.15, 0.12, 0.95 }, { 0, -0.35, -0.95 }, "A" } } },
	{ "Person_queue_two", "Nell", "Tide", Color3.fromRGB(141, 85, 36),
	  { { "UpperTorso", "Sig_Satchel", { 1.0, 0.85, 0.45 }, { -0.95, -0.45, 0.15 }, "W" },
	    { "UpperTorso", "Sig_SatchelFlap", { 1.02, 0.3, 0.48 }, { -0.95, -0.15, 0.15 }, "A" } } },
	{ "Person_well_keeper", "Sedge", "Tide", Color3.fromRGB(238, 213, 192),
	  { { "RightHand", "Sig_Bucket", { 0.85, 0.85, 0.85 }, { 0, -0.9, 0 }, "M" },
	    { "RightHand", "Sig_BucketRim", { 0.95, 0.1, 0.95 }, { 0, -0.5, 0 }, "A" } } },
	{ "Person_smith", "Bram", "Ember", Color3.fromRGB(107, 63, 34),
	  { { "UpperTorso", "Sig_HammerHandle", { 0.16, 2.4, 0.16 }, { 0.75, 0.5, 0.45 }, "W" },
	    { "UpperTorso", "Sig_HammerHead", { 0.9, 0.45, 0.45 }, { 0.75, 1.65, 0.45 }, "A" } } },
	{ "Person_walker_one", "Toby", "Gale", Color3.fromRGB(217, 160, 102),
	  { { "UpperTorso", "Sig_StaffPole", { 0.15, 4.4, 0.15 }, { 0.95, 0.1, 0.2 }, "W" },
	    { "UpperTorso", "Sig_StaffLantern", { 0.5, 0.6, 0.5 }, { 0.95, 2.35, 0.2 }, "A" } } },
	{ "Person_walker_two", "Rowe", "Gale", Color3.fromRGB(184, 123, 91),
	  { { "UpperTorso", "Sig_Pack", { 1.35, 1.3, 0.65 }, { 0, 0.35, 0.75 }, "S" },
	    { "UpperTorso", "Sig_Bedroll", { 1.45, 0.4, 0.4 }, { 0, 1.1, 0.75 }, "A" } } },
	{ "Person_sweeper", "Pip", "Radiant", Color3.fromRGB(74, 44, 23),
	  { { "UpperTorso", "Sig_BroomPole", { 0.13, 3.4, 0.13 }, { -0.9, 0.1, 0.1 }, "W" },
	    { "UpperTorso", "Sig_BroomHead", { 0.9, 0.45, 0.35 }, { -0.9, -1.75, 0.1 }, "A" } } },
	{ "Person_sitter", "Ottilie", "Verdant", Color3.fromRGB(122, 74, 46),
	  { { "UpperTorso", "Sig_Cane", { 0.13, 2.4, 0.13 }, { 0.85, -0.55, 0.15 }, "W" },
	    { "UpperTorso", "Sig_CaneKnob", { 0.35, 0.25, 0.25 }, { 0.85, 0.68, 0.15 }, "A" } } },
}

-- The garment part that lifts four people from 57-59% to a true 60%. Size is the measured gap
-- solved as (0.605 * total - dominant) / 0.395 of volume, laid as a 1.90 x h x 1.00 panel on the
-- upper torso in the dominant colour.
LOOK.TRIM = {
	Girl_fighter = { "Look_ChestBand", 0.87 },
	Person_shopkeeper = { "Look_Apron", 0.28 },
	Person_queue_one = { "Look_ChestBand", 0.34 },
	Person_well_keeper = { "Look_Apron", 0.75 },
}

-- The rule for a recolour: sort the body parts by volume, biggest first, and give the prefix that
-- lands nearest 60% the dominant colour, the next prefix nearest 90% the support colour, and the
-- rest the accent. Leave Head, LeftHand and RightHand to the skin. Measured result after the pass:
-- 11 of 11 at 60-63%, 11 distinct head colours, 15 AnimationConstraints and the Animate script on
-- every one, walker one moving 10.11 studs in 2.5 s.

return LOOK
