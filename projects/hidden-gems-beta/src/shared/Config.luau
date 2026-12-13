--!strict
-- BETA config. EVERY number here is provisional.
-- The vision leaves weights, level curves, Lumen values and depth gates open.
-- Change a value here; no other file should hold a magic number.

local PickaxeLadder = require(script.Parent.PickaxeLadder)

local Config = {}

Config.version = 'canon-0.1'

-- One body for every player: the blocky R15 character from the owner's clips. Server/BlockyBody sets the face,
-- the hip height and the hand grip, and switches the player's own avatar off. false gives the owner his avatar
-- back. docs/BLOCKY-BODY.md is the note on what this changes on screen.
Config.BLOCKY_BODY = true
Config.body = {
	-- Read off the shipped R15 rig: the Studio file ships HipHeight = 2. 1.35 comes from an old thread and is not
	-- this rig. CONFIRM this number on the real rig in the place before the body art is locked.
	hipHeight = 2.0,
	faceTexture = 'rbxasset://textures/face.png',
}

-- Rarity is a tier 1..5 and a grade I..V. No band names.
Config.tierWeights = { 50, 27, 14, 7, 2 }
Config.gradeWeights = { 40, 30, 18, 9, 3 }
Config.gradeNames = { 'I', 'II', 'III', 'IV', 'V' }

-- One core in three carries a gem once it is cut.
Config.coreChance = 1 / 3

-- hits = swings to break one node for one player.
Config.nodes = {
	tutorial = { hits = 3, regrow = 5, guaranteedCore = true, pick = 1 },
	tier1 = { hits = 3, regrow = 45, pick = 1 },
	tier2 = { hits = 3, regrow = 60, pick = 2 },
	seam = { hits = 3, regrow = 75, pick = 1, linked = 3 },
}

-- ORE-DROPS.md, the ore ladder. A hit every 0.4 s is the break rhythm; 3 hits land the break; a core takes
-- 2 s to cut. The code reads these, so a retune is one edit here.
Config.hitInterval = 0.4
Config.seamHits = 3
Config.coreCutSeconds = 2.0
-- ORE-DROPS.md: a revealed core lives this long before it goes, and the reveal beat is this long.
Config.coreSeconds = 60
Config.revealSeconds = 6

-- Walk speed is the base every other speed is measured against.
-- Pass 131, owner's word: a little faster, not fast. Walk 16 -> 18, sprint 24 -> 26, the board stays 34.
Config.walkSpeed = 18
Config.sprintSpeed = 26
Config.boardSpeed = 34

-- One body for every player (pass 171, hidden-gems/AVATAR-BODIES.md). The rig is the Studio StarterCharacter;
-- ServerScriptService/BetaServer/BlockyBody starts the guard, turns the player's own appearance off and puts the
-- smile on the head. Every body number the movement and the foot IK solve against lives in this row, so a change
-- of body is one edit here. Walk 18 and sprint 26 above do not move.
Config.BLOCKY_BODY = {
	enabled = true,
	hipHeight = 2.0, -- the value the shipped R15 rig carries; read once in Play and kept
	face = "rbxasset://textures/face.png",
}

Config.picks = { 'Starter pick', 'Guild pick' }

-- Dev allowance: user ids that get the dev loadout. Add a tester by adding one id here.
-- Kura_YamixX (owner)
Config.devAllow = {
	[1514171360] = true,
}

-- Equipment. One table for every item the game will have: picks, relics, consumables.
-- slot names the loadout slot an item fills. pick is the tier the mining code reads.
Config.equipment = {
	defaultPick = 'starter_pick',
	devLoadout = { 'starter_pick', 'hoverboard' },
	reapplyDelay = 0.3,
	board = {
		size = Vector3.new(4.2, 0.35, 2.2), -- the ride still uses this size
		drop = 2.9,
		hoverLift = 1.2, -- rider and board rise so the deck floats this far above the ground
		glowWideSize = Vector3.new(4.6, 0.06, 2.9),
		glowWideTransparency = 0.45,
		curve = 18, -- degrees each end turns up
		deckShare = 0.34,
		deck = Color3.fromRGB(58, 40, 30),
		deckEdge = Color3.fromRGB(84, 61, 43),
		trim = Color3.fromRGB(150, 118, 66),
		bone = Color3.fromRGB(206, 190, 158),
		glow = Color3.fromRGB(255, 178, 104),
		glowTransparency = 0.3,
		trimWidth = 0.14,
		trimHeight = 0.12,
		capWidth = 0.16,
		glowSize = Vector3.new(3.6, 0.09, 2.3),
		glowBrightness = 2.2,
		glowRange = 14,
		inlay = Vector3.new(2.2, 0.04, 0.52),
		inlayColor = Color3.fromRGB(112, 84, 58),
		ornament = Vector3.new(0.3, 0.24, 0.6),
		hornSize = Vector3.new(0.16, 0.5, 0.16),
		hornTilt = 24,
	},
	pickView = {
		shaft = Vector3.new(0.18, 3.4, 0.18),
		wrap = Vector3.new(0.3, 1.3, 0.3),
		ring = Vector3.new(0.34, 0.12, 0.34),
		collar = Vector3.new(0.34, 0.26, 0.34),
		head = Vector3.new(1.7, 0.18, 0.22),
		tip = Vector3.new(0.75, 0.13, 0.16),
		tipTilt = 28,
		wood = Color3.fromRGB(92, 64, 44),
		wrapColor = Color3.fromRGB(52, 40, 32),
		metal = Color3.fromRGB(140, 136, 126),
		brass = Color3.fromRGB(158, 126, 72),
		holdRotation = CFrame.Angles(math.rad(-15), math.rad(90), 0),
		gripLift = 0.9,
	},
	items = {
		starter_pick = {
			displayName = 'Starter pick',
			kind = 'pick',
			slot = 'pick',
			pick = 1,
			blurb = 'Breaks tier 1 seams.',
			tint = Color3.fromRGB(186, 150, 92),
			mesh = 'rbxassetid://75644963894073',
			meshName = 'HG_Beta_SurveyPick_A',
			meshSize = Vector3.new(1.3, 2.6, 0.45),
			meshColor = Color3.fromRGB(150, 122, 74),
			meshMaterial = Enum.Material.Metal,
		},
		guild_pick = {
			displayName = 'Guild pick',
			kind = 'pick',
			slot = 'pick',
			pick = 2,
			blurb = 'Breaks tier 2 seams.',
			tint = Color3.fromRGB(168, 176, 168),
		},
		hoverboard = {
			displayName = 'Hoverboard',
			kind = 'relic',
			slot = 'relic',
			speed = 34, -- Config.boardSpeed: a ride across the map, never a sprint
			blurb = 'Ride it to cross the map.',
			tint = Color3.fromRGB(214, 168, 96),
			mesh = 'rbxassetid://117304028071536',
			meshName = 'HG_Beta_RelicBoard_A',
			meshSize = Vector3.new(4.2, 0.95, 2.2),
			meshColor = Color3.fromRGB(96, 64, 42),
			meshMaterial = Enum.Material.Wood,
			-- The mesh pivot is its centre, so the deck top sits on the feet at 2.88.
			meshDrop = 2.88,
		},
	},
}

-- Sunlit Ledge, from the map. Nodes are placed inside this box.
Config.nodeArea = { min = Vector3.new(3935, -143, 296), max = Vector3.new(4255, -77, 635) }
Config.nodeLayout = {
	{ kind = 'tutorial', count = 1 },
	{ kind = 'tier1', count = 6 },
	{ kind = 'tier2', count = 2 },
	{ kind = 'seam', count = 3 },
}

Config.nodeColors = {
	tutorial = Color3.fromRGB(150, 240, 200),
	tier1 = Color3.fromRGB(120, 220, 210),
	tier2 = Color3.fromRGB(170, 130, 255),
	seam = Color3.fromRGB(255, 190, 90),
}

Config.save = { storeName = 'HiddenGemsBeta', keyPrefix = 'profile_', minInterval = 30 }

-- ---------------------------------------------------------------------------------------------
-- ECONOMY (item A of the brief). Every number the loop needs lives here and only here.
-- Keys marked PROPOSED are invented by the build and wait for the owner's word.
-- The written table is docs/ECONOMY.md; change a value here, then the doc.
-- ---------------------------------------------------------------------------------------------
Config.economy = {
	-- shardsPerTier: Shards a broken node of that kind pays, before the tool bonus.
	-- Existing behaviour, moved here from VillageCavern.DUST_BY_TIER.
	-- ORE-DROPS.md: 4 to 6 Shards per seam, so every tier pays 5.
	shardsPerTier = { timber = 5, dark = 5, vault = 5, village = 5, tutorial = 5 },
	-- shardsPerSeam: fallback when a tier is not in the table above.
	shardsPerSeam = 5,
	-- rushPay: the triple pay of a rich vein by tier. Existing behaviour, moved from SeamRush.PAY.
	rushPay = { timber = 30, dark = 45, vault = 75, village = 30 },
	-- duplicateRefund: Shards back when the Deep Well gives a Gemkin you own. Existing 25.
	duplicateRefund = 25,
	-- wellPull: Shards for one Deep Well pull, and ten for the price of nine.
	wellPull = 50,
	wellPullBulk = 450,
	wellPullBulkSize = 10,
	-- creatureShards: Shards a creature drops when it goes down. Moved from MineLife.DUST.
	creatureShards = { beetle = 3, moth = 2, crab = 6, worm = 8, bat = 4 },
	-- claimTrickleCap: the shelf pays at most this many Shards a minute. Existing 12.
	claimTrickleCap = 12,
	-- claimOfflineCapHours: the offline crew banks at most this many hours. Existing 8.
	claimOfflineCapHours = 8,
	-- toolSwingGap: seconds between swings, per pick level, read from Shared/PickaxeLadder. Pass 167: the clip is
	-- the same 0.667 s on every tier, so a better pick swings sooner, not faster; the gap shortens from 0.900 s at
	-- wood to 0.703 s at uranium and never drops under GAP_MIN 0.70 s, past the clip's own 0.6667 s.
	toolSwingGap = { PickaxeLadder.gapFor(1), PickaxeLadder.gapFor(2), PickaxeLadder.gapFor(3), PickaxeLadder.gapFor(4),
		PickaxeLadder.gapFor(5), PickaxeLadder.gapFor(6), PickaxeLadder.gapFor(7), PickaxeLadder.gapFor(8) },

	-- PROPOSED: Shards for cutting a core, by tier 1..5 and grade I..V.
	-- Read as shardPerCut[tier][gradeName]. Nothing cuts cores yet; CuttingService will read this.
	shardPerCut = {
		[1] = { I = 12, II = 18, III = 26, IV = 38, V = 55 },
		[2] = { I = 26, II = 39, III = 57, IV = 83, V = 120 },
		[3] = { I = 55, II = 83, III = 121, IV = 176, V = 253 },
		[4] = { I = 110, II = 165, III = 242, IV = 352, V = 506 },
		[5] = { I = 220, II = 330, III = 484, IV = 704, V = 1012 },
	},
	-- PROPOSED: Glimmer for cutting a seam core. Seam cores are the only cut that pays Glimmer.
	glimmerPerSeamCut = 3,
	-- ORE-DROPS.md: CUT takes 2 s to cut a core into money.
	cutHoldSeconds = 2.0,
	-- Pick prices in the Relic Market, read from Shared/PickaxeLadder: 1 wood is free, 8 uranium is the top.
	-- The ladder is the truth; a price is edited there, not here.
	pickPrice = PickaxeLadder.prices(),
	-- PROPOSED: job pay at the guild board, per job. Shards now, Glimmer for the longer ones.
	jobPay = {
		starter = { shards = 40, glimmer = 0 },
		seams = { shards = 70, glimmer = 0 },
		deepRun = { shards = 120, glimmer = 2 },
	},
	-- PROPOSED: Lumen is paid by Deep Well pulls and held in the wallet.
	-- A pull pays this much Lumen. The owner has not set a price for it yet.
	lumen = {
		perPull = 5,
		budgetPerDescent = 60, -- Lumen carried into one descent
		costLantern = 5, -- light a lantern on the way down
		costHazard = 10, -- pass one hazard check
		costLift = 15, -- ride the lift back up
		costDeepGate = 25, -- open the gate to Gloaming Reach
	},
}

-- Plot saving. false keeps the claim plots in session memory, which is what Studio needs.
-- Set true once DataStore is on for the place: Claim then reads and writes each plot.
Config.savePlots = false

-- Travel. One universe, many places: every id here must sit in universe 10783977372, because Roblox only
-- teleports inside one universe. The two map ids are a guess by name: 107283362385679 carries the three
-- HG_Hollow_Sway scripts and the spawn at (0, 0.5, -10), so it is Hollow Lanterns; 86033568702773 carries
-- HG_LostMeridian_MapConfig and the spawn at (0, 0.58, 0), so it is Lost Meridian. Swap the two if a look
-- inside says otherwise.
-- The two old map ids are separate experiences now. They are not in this table and are never used.
Config.Warp = {
	Places = {
		Wellmouth = 102583151469622,
		HollowLanterns = 107283362385679,
		LostMeridian = 86033568702773,
	},
	CooldownSeconds = 8,
}

return Config