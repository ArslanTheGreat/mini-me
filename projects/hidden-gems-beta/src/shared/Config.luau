--!strict
-- BETA config. EVERY number here is provisional.
-- The vision leaves weights, level curves, Lumen values and depth gates open.
-- Change a value here; no other file should hold a magic number.

local PickaxeLadder = require(script.Parent.PickaxeLadder)

local Config = {}

Config.version = 'canon-0.1'

-- Rarity is a tier 1..5 and a grade I..V. No band names.
Config.tierWeights = { 50, 27, 14, 7, 2 }
Config.gradeWeights = { 40, 30, 18, 9, 3 }
Config.gradeNames = { 'I', 'II', 'III', 'IV', 'V' }

-- One core in three carries a gem once it is cut.
-- PASS 186 legacy: the old seam nodes read this. The ore system reads economy.coreChance.
Config.coreChance = 1 / 3

-- hits = swings to break one node for one player.
-- PASS 186 legacy map-only table: the old seam nodes read it. The ore system (HG_Ores) does not.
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

-- Pass 336: one name per ladder tier, so a Pick 3+ seam names the pick it needs.
-- Pass 337 / round 15: all eight names come from PickaxeLadder.rows, so tier 1 Wood and tier 2 Stone
-- (the free pick and the guild pick) never drift from the ladder.
local picks: { string } = {}
for i = 1, #PickaxeLadder.rows do
	picks[i] = PickaxeLadder.rows[i].name
end
Config.picks = picks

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
	-- ---------------------------------------------------------------- rides (pass 169)
	-- The shop items that move. Config.walkSpeed is 18, so these speeds read as a share of a walk.
	-- Everything here is read by ServerScriptService.BetaServer.Ride; no other file holds a ride number.
	--   speed  = studs a second while the item is on
	--   normal = the flattest ground it still rolls on, as the Y of the ground normal (1 flat, 0 a wall)
	--   step   = the tallest rise it may take in one probe, in studs (a stair is taller for the bike)
	--   probe  = how far ahead it looks for that rise, in studs
	--   glide  = the share of its speed kept while coasting, coast = how long it coasts, skates only
	-- The reli-bike is 42 and not faster: the map is 5000 studs across, and above about 2.3 walks a phone
	-- touchscreen cannot steer a mount through the mine mouth or the town stalls.
	ride = {
		depth = 9, lift = 3, gap = 0.4, seat = 1.0, boardLift = 0.35,
		skates = { speed = 26, normal = 0.90, step = 1.6, probe = 4, glide = 0.85, coast = 1.1 },
		bike = { speed = 34, normal = 0.94, step = 1.6, probe = 5 },
		reli_bike = { speed = 42, normal = 0.72, step = 3.6, probe = 4 },
		-- pass 171: the hoverboard. A middle speed between the skates and the bike, flat ground only (a 15
		-- degree slope is refused), no stairs, and a short glide when the rider lets go.
		hoverboard = { speed = 30, normal = 0.995, step = 0.7, probe = 4, glide = 0.9, coast = 0.7 },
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
			blurb = 'Breaks grade I and II ore seams.',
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
			blurb = 'Breaks grade I and II ore seams.',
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
	qualitySeams = {1,1,2,3,5}, qualityHits = {3,6,8,12,16},
	qualityShardRate = {4, 10, 22, 50, 110}, qualityRespawn = {30,120,300,900,1800},
	quality = {3.3,3.3,4.7,4.9,6.3}, -- active shards per second for idle calculations
	coreChance = {0,1/3,1/2,1/2,1}, coreWork = {0,60,90,120,180},

	-- PASS 185: what a freed core pays, by grade. A grade II core used to pay 400 for 60 s of work, sixteen times

	-- that node's own seam pay; the pay now follows the grade and the work time stays as it is.

	corePay = {8, 20, 45, 90, 220},

	-- PASS 187: the pick a grade of ore needs. I and II take pick 1, III pick 3, IV pick 4, V pick 5 (pick 6 works too)

	pickByGrade = {1, 1, 3, 4, 5},
	fragmentChance = {0.12,0.25,1,1,1}, -- chance of the fragment roll per cleared seam (I..V); 1 = always
	-- fragments[q] is the amount, and also the low-ore look flag in OreArt (0 = flat rock).
	fragments = {0,0,1,2,3},

	-- PASS 185: one copy roll a node, at the last seam only. The old per-seam table gave a grade V node five rolls

	-- at 10 per cent, a 41 per cent chance of a copy and sometimes two.

	copyNodeChance = {0.01, 0.02, 0.04, 0.06, 0.10},

	-- PASS 185: fragments paid on a successful roll, by grade. fragments above stays the art flag (0 = flat rock).

	fragmentPay = {1, 1, 1, 2, 3},
	idleWorkRate = 0.02, idleTeamMax = 5, idleCap = 0.10, idleOreReset = true,
	idleCapacity = {4,8,60,210,5000}, idleGrades = {2,3,4,5,5},
	oreMap = "Wellmouth", oreReach = 13, oreStages = 3, holdGrace = 0.15, oreResetDelay = 0.25,	-- PASS 184: ore health instead of a swing ceiling. oreHealth is one whole node, grade I..V; a seam has
	-- oreHealth[q] / qualitySeams[q] of it, so a grade V node is five seams of 520. A swing takes her own damage
	-- out of it (GemkinMine.damage), scaled so the pool is the same work the swings always were.
	oreHealth = {160, 440, 900, 1800, 3400},
	-- 2026-12-19 rebalance: ten checkpoints, one every 10 per cent of seam health left.
	oreHealthMarks = {0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.0},
	oreHealthShares = {0.05, 0.07, 0.09, 0.11, 0.13, 0.14, 0.13, 0.11, 0.09, 0.08},
	-- EXP paid per node (grade I..V), split across its seams and checkpoints.
	nodeExp = {4, 8, 15, 28, 50},
	oreExpShares = {0.04, 0.06, 0.09, 0.12, 0.15, 0.16, 0.15, 0.11, 0.08, 0.04},
	-- Distance bands from Wellmouth spawn (pure XZ distance in studs from the ore Trigger).
	-- healthMult scales the seam pool; hitsMult scales the swing ceiling.
	-- Quality/rarity gradient: near spawn (bands 0-1) grade I low-rarity families only; band 2 adds
	-- grade I high rarity (Radiant, Umbra); grade II mixes in step by step from band 3 outward.
	-- Never grade III near spawn: maxGrade stays 2 on every field band (grade III+ is a later, farther field).
	oreSpawn = { x = 4000, z = 812 },
	oreLowRarity = { Ember = true, Gale = true, Tide = true, Verdant = true },
	oreHighRarity = { Radiant = true, Umbra = true },
	oreDistanceBands = {
		{ max = 1850, healthMult = 0.75, hitsMult = 1.0, maxGrade = 1, highRarity = false },
		{ max = 2400, healthMult = 1.20, hitsMult = 1.5, maxGrade = 1, highRarity = true },
		{ max = 2900, healthMult = 2.00, hitsMult = 2.0, maxGrade = 2, highRarity = true },
		{ max = 3450, healthMult = 3.00, hitsMult = 2.5, maxGrade = 2, highRarity = true },
		{ max = math.huge, healthMult = 4.00, hitsMult = 3.0, maxGrade = 2, highRarity = true },
	},
	-- Player level curve: cost from level L to L+1 is base + linear*(L-1) + quad*(L-1)^2. Level 5 = 240 lifetime EXP.
	levelCurve = { base = 30, linear = 20, quad = 5, maxLevel = 50 },
	-- Descent gate level requirement (a paid pass item is not in code yet).
	gatePass = { level = 5 },
	-- the floating bar over a node, in pixels
	oreBar = {width = 74, height = 9},
	oreBands = {5000,5400}, deepY = -70, deepStars = 3, ringShare = 0.5,
	oreArt = {
		pulse = 2, glow = 1.4, range = 8, dim = 0.35, crystals = {1,1,3,4,5},
		tints = {Color3.fromRGB(173,201,150),Color3.fromRGB(192,214,163),Color3.fromRGB(246,174,92),Color3.fromRGB(252,191,106),Color3.fromRGB(192,49,23)},
		gold = Color3.fromRGB(255,158,47), moss = Color3.fromRGB(157,173,124), rock = Color3.fromRGB(52,48,49),
		baseDrop = 0.7, tipAngle = math.rad(45), lowHeight = 0.58,
		width = 0.62, heights = {1,1.3,2,3.8,3}, slope = 0.24, inset = 0.34,
		moteRate = 3, moteSize = 0.14, speed = 1.5, life = 1, drip = -9,
	},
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
	-- 2026-12-19: EXP replaces Glimmer. A seam core cut pays this much EXP.
	expPerSeamCut = 3,
	-- EXP a node pays is nodeExp above, spread over its checkpoints.
	-- ORE-DROPS.md: CUT takes 2 s to cut a core into money.
	cutHoldSeconds = 2.0,
	-- Pick prices in the Relic Market, read from Shared/PickaxeLadder: 1 wood is free, 8 uranium is the top.
	-- The ladder is the truth; a price is edited there, not here.
	pickPrice = PickaxeLadder.prices(),
	-- PROPOSED: job pay at the guild board, per job. Shards now, EXP for the longer ones.
	jobPay = {
		starter = { shards = 40, exp = 0 },
		seams = { shards = 70, exp = 0 },
		deepRun = { shards = 120, exp = 2 },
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

-- The shop's pick_up row is the ladder's first offer for a fresh pick (tier 1). Live Outfitters rebuilds it
-- from PickaxeLadder for the next rung; keeping the static row on the same values stops a reader showing 0.
local firstPickOffer = PickaxeLadder.row(2)
Config.outfitters = {
	-- pass 170: every row also carries `short`, the word its shop card shows. Prices are unchanged; `chalk` is
	-- the one new item, and it is a look and a convenience only: no payout, no reach, no extra shards.
	items = {
		{id="pick_up",name=firstPickOffer.name,short="PICK",price=firstPickOffer.price,exp=firstPickOffer.exp,use="Equip"},
		{id="chalk",name="Miner's Chalk",short="HOLD",price=10,use="Hold / stow"},
		{id="belt_lantern",name="Lantern",short="LIGHT",price=40,use="Toggle light"},
		{id="rope",name="Rope",short="SET",price=60,use="Set / remove"},
		{id="hoverboard",name="Hoverboard",short="RIDE",price=220,use="Ride / stop"},
		{id="anchor",name="Anchor relic",short="SPOT",price=180,use="Set spot"},
		{id="skates",name="Roller skates",short="WEAR",price=90,use="Wear / take off"},
		{id="bike",name="Bike",short="RIDE",price=150,use="Ride / stop"},
		{id="reli_bike",name="Reli-bike",short="RIDE",price=300,use="Ride / stop"},
	},
	-- pass 170, from the shop research: the window is three tabs of six cards, two rows of three, so a thumb
	-- reaches every card on a 320 px phone. This table decides which card sits in which tab and in what order.
	tabs = {
		{id="tools",name="TOOLS",items={"chalk","belt_lantern","rope","pick_up"}},
		{id="handy",name="HANDY",items={"hoverboard","anchor"}},
		{id="looks",name="LOOKS",items={"skates","bike","reli_bike"}},
	},
	grid={cols=3,slots=6,gap=6,card=106},
	chalkReach=12, chalkLife=8, chalkSize=Vector3.new(0.9,0.9,0.12), chalkInk=Color3.fromRGB(236,240,255),
	steps={1,3,6,10}, rateStep=0.05, gradeStep=0.005, gradeCap=0.05,
	-- Gemkin growth. A step (a level) is bought with copies of that one Gemkin: levelCost[n] is the
	-- price of step n. Every step pays two mining effects, both read by GemGrowth:
	--   rateStep   = +5% of her share of the seam rate per step (idleWorkRate is 1 share)
	--   refillStep = the wait for a spent idle seam is 10% shorter per step, never below refillFloor
	maxLevel=4, levelCost={1,2,3,4}, refillStep=0.10, refillFloor=0.5,
	position=Vector3.new(4344,0,856), reach=14, requestGap=0.25,
	groundDepth=7, floorSlope=0.85, landing=3, clearance=Vector3.new(3,4,3),
	ladderWidth=2, ropeHeight=12, ropeRange=4, ropeLife=90, ropeWidth=0.14, rungGap=1,
	lightRange=18, brightness=2, markerSize=Vector3.new(1.6,0.42,0.7), markerOffset=CFrame.new(0,0,0.9),
	wood=Color3.fromRGB(88,55,41), brass=Color3.fromRGB(220,170,87), teal=Color3.fromRGB(36,106,100),
	counter=Vector3.new(9,2.6,3), post=Vector3.new(0.4,7,0.4), roof=Vector3.new(10,0.5,5),
	plaque=Vector3.new(8,1.3,0.3), stripeCount=7, signHeight=5.9, signRange=45,
	ui={
		width=342,height=406,margin=12,row=44,gap=6,radius=10,top=48,foot=50,
		body=14,small=12,title=18,badge=28,copyFont=11,order=70,scroll=4,
		panel=Color3.fromRGB(18,20,26), tile=Color3.fromRGB(36,39,47), gold=Color3.fromRGB(220,175,100),
		ink=Color3.fromRGB(245,241,230),mint=Color3.fromRGB(140,235,200),muted=Color3.fromRGB(192,188,181),
	},
}

-- Mining v0.3. Data only. Unique profiles are individually balanced.
Config.Gemkin = {
	-- Power is what one swing is worth; Speed is how short her swing cycle is (see progressFactor below)
	cycleSeconds = 0.58, baseFactor = 1, speedWeight = 0.5,
	tierReference = {20, 40, 80, 160, 320},
	-- Multiply relative factors (1 + Luck / (Luck + luckK[tier])) * (1 + bonus) ...
	luckK = {50, 100, 200, 400, 800},
	minLevel = 1, maxLevel = 100,
	statMultiplier = { [1] = 1.00, [50] = 1.64, [100] = 2.50 },
	abilityUpgrades = {20, 40, 60, 80, 100},
	qualityMax = 20, percentDivisor = 100,	-- ---------------------------------------------------------------- the stats mine (pass 183)
	-- progress one swing = progressFactor * Power * levelMult
	-- cycle length    = cycleSeconds / (1 + speedWeight * Speed * levelMult / tierReference[tier])
	-- Speed is in the cycle only, never in the damage: a fast girl swings more often, she does not hit harder.
	-- The two constants are tuned on the first ore on floor 0 (HG_Ore_Gem_01, a grade I Gem): Mica (Power 17,
	-- Speed 18, tier 1) lands on 1.0008 progress and a 0.40 s cycle, so she keeps her 3 swings and her 1.2 s.
	-- 1.0008 rather than 1.0000 is the margin that keeps 3 swings from rounding up to 4.
	-- A swing never does less work than today: qualityHits[q] stays the ceiling on swings per seam.
	progressFactor = 0.018,
	-- Endurance: she holds full speed this long on one ore, plus this much again per point of Endurance over
	-- her tier reference, and then her speed fades gently over enduranceFadeSeconds to enduranceFloor.
	enduranceFullSeconds = 12,
	enduranceFadeSeconds = 10,
	enduranceFloor = 0.80,
	-- The grade of seam the profile card quotes her rate on: III, the most common ore here (36 of 72 nodes).
	rateGrade = 3,

	tierGrowth = 2.2,
	-- {min, max} by tier, rounded from Tier II
	levelOneBudget = {
		Common = {{45,60}, {100,130}, {220,286}, {484,629}, {1065,1384}},
		Uncommon = {{55,70}, {115,145}, {253,319}, {557,702}, {1225,1544}},
		Rare = {{65,85}, {140,175}, {308,385}, {678,847}, {1491,1863}},
		Epic = {{80,100}, {150,200}, {330,440}, {726,968}, {1597,2130}},
		Legendary = {{90,115}, {165,230}, {363,506}, {799,1113}, {1757,2449}},
		Mythical = {{105,135}, {190,270}, {418,594}, {920,1307}, {2023,2875}},
		Diamond = {{115,150}, {200,300}, {440,660}, {968,1452}, {2130,3194}},
	},
	abilityPercent = {
		Common = {general = {3,8}, specialised = {5,15}},
		Uncommon = {general = {5,12}, specialised = {10,25}},
		Rare = {general = {8,20}, specialised = {15,40}},
		Epic = {general = {12,30}, specialised = {25,60}},
		Legendary = {general = {15,40}, specialised = {35,90}},
		Mythical = {general = {20,50}, specialised = {50,120}},
		Diamond = {general = {25,60}, specialised = {60,150}},
	},

	-- ---------------------------------------------------------------- Gemkin origins (pass 182)
	-- Where a copy can come from is Shared/GemkinPools. This block holds only the numbers the shop and the
	-- guidebook page need. The written table is docs/GEMKIN-ORIGINS.md.
	guidebook = {
		-- The tutorial gives floors 0 and 1 of the guidebook, and one Gemkin, free.
		freeFloors = { 0, 1 },
		-- Shards one floor page costs in the shop. A floor not in this table is free.
		price = { [0] = 0, [1] = 0, [2] = 75 },
		-- the girl the tutorial hands over
		starterId = "mica",
		-- An ore with no Region tag sits on floor 0 at or above this height, and on floor 1 below it.
		openAirY = 40,
	},

}

-- PASS 187: picks 3 to 6 as equipment, so the shop grants and equips them like the two it had.
local PICK_GEAR = {
	{ "copper_pick", "Copper pick", 3, "Breaks grade III ore seams.", Color3.fromRGB(214, 132, 74) },
	{ "iron_pick", "Iron pick", 4, "Breaks grade IV ore seams.", Color3.fromRGB(138, 206, 120) },
	{ "gold_pick", "Gold pick", 5, "Breaks grade V ore seams.", Color3.fromRGB(246, 206, 96) },
	{ "crystal_pick", "Crystal pick", 6, "Breaks grade V ore seams.", Color3.fromRGB(78, 224, 230) },
}
for _, g in ipairs(PICK_GEAR) do
	Config.equipment.items[g[1]] = { displayName = g[2], kind = "pick", slot = "pick", pick = g[3], blurb = g[4], tint = g[5] }
end

-- PASS 187: the six picks for sale. Prices come from Shared/PickaxeLadder, the one curve: 0, 250, 650,
-- 1600, 3800, 9000 Shards with 0, 20, 45, 100, 220, 500 EXP. Tiers 7 (Obsidian) and 8 (Uranium) stay
-- in that file, unsold until a later pass.
local PICKS_SOLD = {
	{ "starter_pick", 1, "Starter pick", "Breaks grade I and II" },
	{ "guild_pick", 2, "Guild pick", "Breaks grade I and II" },
	{ "copper_pick", 3, "Copper pick", "Breaks grade III" },
	{ "iron_pick", 4, "Iron pick", "Breaks grade IV" },
	{ "gold_pick", 5, "Gold pick", "Breaks grade V" },
	{ "crystal_pick", 6, "Crystal pick", "Breaks grade V" },
}
for _, p in ipairs(PICKS_SOLD) do
	local price = PickaxeLadder.prices()[p[2]]
	table.insert(Config.outfitters.items, {
		id = p[1], name = p[3], short = "PICK", price = price.shards, exp = price.exp,
		pick = p[2], note = p[4], use = "Equip",
	})
end

-- Set to the published Favorite Card display pass ID when available.
Config.favoriteDisplayPassId = 0
return Config

