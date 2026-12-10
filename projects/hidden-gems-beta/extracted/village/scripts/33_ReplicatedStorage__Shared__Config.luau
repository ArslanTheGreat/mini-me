-- ReplicatedStorage/Shared/Config  [ModuleScript]  enabled=True
--!strict
-- BETA config. EVERY number here is provisional.
-- The vision leaves weights, level curves, Lumen values and depth gates open.
-- Change a value here; no other file should hold a magic number.

local Config = {}

Config.version = 'beta-0.1'

-- Rarity is a tier 1..5 and a grade I..V. No band names.
Config.tierWeights = { 50, 27, 14, 7, 2 }
Config.gradeWeights = { 40, 30, 18, 9, 3 }
Config.gradeNames = { 'I', 'II', 'III', 'IV', 'V' }

-- One core in three carries a gem once it is cut.
Config.coreChance = 1 / 3

-- hits = swings to break one node for one player.
Config.nodes = {
	tutorial = { hits = 3, regrow = 5, guaranteedCore = true, pick = 1 },
	tier1 = { hits = 2, regrow = 45, pick = 1 },
	tier2 = { hits = 4, regrow = 60, pick = 2 },
	seam = { hits = 3, regrow = 75, pick = 1, linked = 3 },
}

-- Walk speed is the base every other speed is measured against.
Config.walkSpeed = 16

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
		holdRotation = CFrame.Angles(math.rad(-10), math.rad(90), 0),
		gripLift = 1.2,
	},
	items = {
		starter_pick = {
			displayName = 'Starter pick',
			kind = 'pick',
			slot = 'pick',
			pick = 1,
			blurb = 'Breaks tier 1 seams.',
			tint = Color3.fromRGB(186, 150, 92),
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
			speed = 25.6, -- 1.6 x Config.walkSpeed
			blurb = 'Ride it to cross the map.',
			tint = Color3.fromRGB(214, 168, 96),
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

return Config
