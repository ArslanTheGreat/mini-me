--!nonstrict
-- ReplicatedStorage/Shared/PickaxeJuice
-- Pass 160: the pickaxe's look and its hit juice, in one table so the whole thing can be switched off.
--
-- WHAT THIS OWNS
--   The tier profile (glow colour, trail width, trail lifespan, aura brightness), the strike window the trail
--   is allowed in, the sound and its pitch spread, the two shake sizes, the rare grade, and the numbers the
--   floating text uses. Nothing here touches damage, Shards, hits or any other gameplay value: the server
--   owns those and this file only reads them.
--
-- WHY THE WINDOW COMES FROM THE CLIP
--   The swing is `Shared/PickaxeClip`: 20 frames at 30 fps (0.667 s), contact on frame 7 (0.2333 s), the
--   follow-through starting on frame 12 (0.4000 s). The trail runs from frame 0 to the last follow-through
--   frame and is off after that, so it never draws while the pickaxe is idle, walking or down. The clip was
--   retimed once and put back, and a hard-coded second went stale the moment it moved, so every time is read here.
--
-- THE LADDER
--   Pass 165: the eight rungs from the owner's guide clip - wood, stone, copper, iron, gold, crystal, obsidian,
--   uranium - live in `Shared/PickaxeLadder`, and this file builds its profiles from them. It holds no tier name,
--   price or glow colour of its own, so the trail and the forge cannot drift apart.

local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))
local PickaxeLadder = require(script.Parent:WaitForChild("PickaxeLadder"))

local PickaxeJuice = {}

PickaxeJuice.FEEL_PASS = 8
PickaxeJuice.FEEL_PASS_54 = 54
PickaxeJuice.FEEL_PASS_55 = 55
PickaxeJuice.FEEL_PASS_56 = 56
PickaxeJuice.FEEL_PASS_57 = 57
PickaxeJuice.FEEL_PASS_58 = 58
PickaxeJuice.FEEL_PASS_59 = 59
PickaxeJuice.FEEL_PASS_60 = 60
PickaxeJuice.FEEL_PASS_61 = 61

PickaxeJuice.CONFIG = {
	-- one switch for the whole pass: false and every effect below stops, with no other edit
	enabled = true,
	-- Master rule: no trail and no aura. These two legacy switches stay off and no client reads them.
	trail = false,
	aura = false,
	-- PASS 337: the hit flash was a 1.6-stud (tween 3.04) Neon ball at the seam at contact; under the
	-- GemGrade BloomEffect it washed out the pick head, torso and seam in the Play still. Off.
	flash = false,
	chips = true,
	sound = true,
	shake = true,
	numbers = true,
	banner = true,

	-- the strike window is the clip's own: frame 0 to the last follow-through frame, read in `windowFrames`

	-- one id for every hit, already in the repo; the pitch is the variation, so nothing is uploaded
	soundId = "rbxassetid://6895079853",
	soundVolume = 0.18,
	soundPitchLow = 0.92,
	soundPitchHigh = 1.12,

	-- a light sweep is small, the heavy slam is bigger
	shakeLight = { amplitude = 0.06, seconds = 0.12 },
	shakeHeavy = { amplitude = 0.16, seconds = 0.20 },

	-- a core at this grade or above is a rare ore
	rareGrade = 4,

	-- the floating number: how far it rises, how long it lives, and the critical callout
	numberRise = 2.4,
	numberSeconds = 0.7,
	numberSize = 26,
	criticalSize = 34,
	criticalColour = Color3.fromRGB(255, 214, 120),

	-- the rare banner
	bannerSeconds = 2.2,

	-- the flash and the chips
	flashSeconds = 0.18,
	flashSize = 1.6,
	chipCount = 12,
	chipSeconds = 0.5,

	-- Pickaxe feel pass 1: hit feel. Slash lingers about one second; sparks and impact frames are brief.
	sparks = true,
	impactFrames = true,
	slash = true,
	sparkCount = 12,
	sparkSeconds = 0.38,
	sparkReach = 2.4,
	impactFrameSeconds = 0.06,
	impactFrameMaxPerSecond = 3,
	impactFrameBrightness = 0.08,
	impactFrameContrast = 0.25,
	impactFrameSaturation = -0.25,
	impactBar = true,
	impactBarSeconds = 0.14,
	impactBarHeight = 0.012,
	impactBarWidth = 0.72,
	impactBarColour = Color3.fromRGB(255, 238, 196),
	slashSeconds = 1.0,
	slashSegments = 7,
	slashRadius = 2.0,
	slashSpanDeg = 120,
	slashLength = 0.74,
	slashThickness = 0.16,
	slashDepth = 0.12,
	-- Pickaxe feel pass 72: vertical white downward slash plus stronger impact pop, flash and short hold.
	slashVertical = 1,
	slashVerticalSpan = 0.92,
	slashWhite = 0.82,
	slashWhiteCore = 0.55,
	slashWhiteRim = 0.12,
	impactPopBoost = 0.15,
	impactFirstPop = 0.20,
	impactFollowPop = 0.10,
	impactStarWhite = 0.25,
	impactStarHold = 0.045,
	impactBarWhite = 0.50,
	-- Pickaxe feel pass 73: cleaner right-side vertical white slash and a stronger impact pop, frame, bar and hold.
	slashVerticalRight = 0.10,
	slashVerticalLift = 0.06,
	slashVerticalEdge = 0.22,
	impactStarPunch = 0.08,
	impactFramePop = 0.18,
	impactBarPop = 0.15,
	impactHoldAdd = 0.015,
	slashSlots = 2,
	slashTaper = 0.55,
	slashHotMix = 0.45,
	slashStagger = 0.012,
	slashTailAlpha = 0.38,
	slashScaleFrom = 1.12,
	sparkHotMix = 0.55,
	sparkSpinDeg = 95,
	sparkWave = 0.10,
	sparkSizeJitter = 0.35,
	sparkStagger = 0.012,
	hitStreakWindow = 0.9,
	hitStreakStep = 0.08,
	hitStreakMax = 0.24,

	-- Pickaxe feel pass 54: slash core and lead glint, stage-side swing slash, impact star/dust and layered sound.
	slashCoreGlow = 0.22,
	slashLeadGlow = 0.18,
	swingSlashSide = 0.28,
	impactStar = true,
	impactStarSeconds = 0.14,
	impactStarSize = 0.9,
	impactStarWidth = 0.12,
	impactStarColour = Color3.fromRGB(255, 246, 228),
	dust = true,
	dustCount = 4,
	dustSeconds = 0.36,
	dustSize = 0.22,
	dustColour = Color3.fromRGB(150, 138, 122),
	oreImpactStarScale = 1.2,
	oreImpactStarWarm = 0.35,
	soundLayer = true,
	soundLayerDelay = 0.035,
	soundLayerVolume = 0.55,
	soundLayerPitch = 1.35,

	-- Pickaxe feel pass 55: slash rim/start placement, shockwave ring, dust lift and low sound tail.
	slashRimGlow = 0.14,
	swingSlashLift = 0.10,
	swingSlashForward = 0.18,
	impactRing = true,
	impactRingSeconds = 0.20,
	impactRingSize = 1.5,
	impactRingDelay = 0.03,
	impactRingColour = Color3.fromRGB(255, 238, 196),
	oreImpactRingScale = 1.15,
	oreImpactRingWarm = 0.25,
	dustLift = 0.08,
	soundTail = true,
	soundTailDelay = 0.075,
	soundTailVolume = 0.28,
	soundTailPitch = 0.78,

	-- Pickaxe feel pass 56: slash tip/clearance/lift/tail hold, fresh-crack glint and spark fall.
	slashTipGrow = 0.16,
	slashClearance = 0.08,
	slashHitLift = 0.08,
	slashTailDelay = 0.020,
	impactCrack = true,
	impactCrackSeconds = 0.18,
	impactCrackLength = 0.7,
	impactCrackWidth = 0.06,
	impactCrackDelay = 0.02,
	impactCrackGrowFrom = 0.35,
	impactCrackColour = Color3.fromRGB(255, 244, 220),
	oreImpactCrackScale = 1.15,
	oreImpactCrackWarm = 0.30,
	sparkFall = 0.22,

	-- Pickaxe feel pass 57: slash tip flare/tilt/heat, crack fork and white core, chip fall and break pop.
	slashTipFlare = 0.12,
	slashTiltJitter = 5,
	slashLeadHeat = 0.14,
	impactCrackBranch = true,
	impactCrackBranchScale = 0.55,
	impactCrackWhite = 0.18,
	chipFall = 0.24,
	breakImpactScale = 1.25,

	-- Pickaxe feel pass 58: slash core heat/tail lift/tail taper, star tilt, dust drift, chip spin, break sound.
	slashCoreHeat = 0.10,
	slashTailLift = 0.07,
	slashTailThin = 0.10,
	impactStarTilt = 12,
	dustDrift = 0.18,
	chipSpin = 40,
	soundBreak = true,
	soundBreakDelay = 0.115,
	soundBreakVolume = 0.22,
	soundBreakPitch = 0.62,

	-- Pickaxe feel pass 59: slash rim heat/bend/center width, star core, ring white, spark lift, frame warm.
	slashRimHeat = 0.08,
	slashBend = 0.04,
	slashCenterWidth = 0.06,
	impactStarCore = 0.16,
	impactRingWhite = 0.10,
	sparkLift = 0.08,
	impactFrameWarm = 0.08,

	-- Pickaxe feel pass 60: slash crest/rise/tail heat, weak spot shine, break dust and shade collapse.
	slashCrestGlint = 0.06,
	slashRise = 0.03,
	slashTailHeat = 0.07,
	weakSpot = true,
	weakSpotHits = 2,
	weakSpotSeconds = 0.55,
	weakSpotSize = 0.34,
	weakSpotMove = 0.42,
	weakSpotColour = Color3.fromRGB(255, 250, 224),
	breakDust = true,
	breakDustCount = 4,
	breakDustSeconds = 0.42,
	breakDustSize = 0.30,
	breakDustDrift = 0.22,
	breakDustLift = 0.10,
	breakDustColour = Color3.fromRGB(150, 138, 122),
	breakShade = true,
	breakShadeSeconds = 0.20,
	breakShadeWidth = 0.9,
	breakShadeHeight = 1.1,
	breakShadeColour = Color3.fromRGB(26, 22, 18),
	breakShadeTransparency = 0.35,

	-- Pickaxe feel pass 61: slash core white/center lift/tail glow, weak spot grow/tint, break dust lift, shade drop.
	slashCoreWhite = 0.05,
	slashCenterLift = 0.02,
	slashTailGlow = 0.05,
	weakSpotGrow = 0.05,
	weakSpotTint = 0.12,
	breakShadeDrop = 0.06,

	-- Pickaxe feel pass 62: separate break dust pool, break/weak-spot contrast, slash rim/lead white.
	breakDustTint = 0.18,
	oreBreakDustWarm = 0.12,
	breakDustWhite = 0.06,
	breakShadeEdge = 0.12,
	breakShadeTier = 0.10,
	weakSpotWhite = 0.22,
	weakSpotTierTint = 0.08,
	weakSpotHold = 0.18,
	slashRimWhite = 0.04,
	slashLeadWhite = 0.05,

	-- Pickaxe feel pass 63: stronger tier hints on dark tiers, full-flash ore flag, impact dust white, slash tail white, break holds.
	weakSpotTierBoost = 0.06,
	weakSpotEdgeWhite = 0.04,
	breakShadeTierBoost = 0.04,
	breakDustTierTint = 0.05,
	oreBreakShadeWarm = 0.10,
	oreImpactFrameWarm = 0.06,
	oreImpactDustWarm = 0.08,
	impactDustWhite = 0.05,
	slashTailWhite = 0.04,
	breakShadeHold = 0.15,
	breakDustHold = 0.08,

	-- Pickaxe feel pass 64: calm dark tier mixes, shorten holds for fast swings, guard ore flag on seam hits and tool swaps.
	weakSpotTierCalm = 0.06,
	breakShadeTierCalm = 0.08,
	breakDustTierCalm = 0.04,
	breakShadeHoldMax = 0.02,
	breakDustHoldMax = 0.05,
	weakSpotHoldMax = 0.15,
	weakSpotMaxLife = 0.62,
	seamBreakDustCalm = 0.04,
	impactDustCalm = 0.03,
	oreBreakDustCalm = 0.03,
	-- Pickaxe feel pass 65: keep dark tier hints readable, hold beats short, and sunlit impact cues tiered.
	weakSpotDarkHint = 0.06,
	breakShadeDarkHint = 0.05,
	breakDustDarkHint = 0.03,
	breakShadeBeat = 0.02,
	breakDustBeat = 0.03,
	weakSpotGapMargin = 0.03,
	weakSpotBeatMin = 0.03,
	impactStarTierTint = 0.04,
	impactRingTierTint = 0.04,
	impactCrackTierTint = 0.03,
	impactDustTierTint = 0.03,
	-- Pickaxe feel pass 66: first seam hit chip and a curved crescent slash bow.
	firstSeamChipSeconds = 0.18,
	firstSeamChipSize = 0.19,
	firstSeamChipTint = 0.12,
	firstSeamChipWhite = 0.30,
	firstSeamChipGrow = 1.55,
	firstSeamChipLift = 0.06,
	firstSeamChipAlpha = 0.06,
	firstSeamChipPad = 0.05,
	firstSeamChipMaxLife = 0.55,
	firstSeamChipDarkHint = 0.05,
	slashCrescentBow = 0.05,
	slashCrescentBelly = 0.06,
	slashBowWhite = 0.03,
	slashBowHeat = 0.04,
	-- Pickaxe feel pass 67: first-hit chip reads as a flake, crescent follows its curve, lead reaches, tail draws, bow stays subtle.
	firstSeamChipWide = 1.25,
	firstSeamChipFlat = 0.55,
	firstSeamChipTilt = 20,
	firstSeamChipEdge = 0.04,
	firstSeamChipSpin = 45,
	slashCrescentTurn = 8,
	slashBowSoft = 0.03,
	slashLeadReach = 0.06,
	slashTailDraw = 0.04,
	slashBowGlint = 0.02,
	slashBowStage = 0.15,
	-- Pickaxe feel pass 68: chip angles off plane and dark hint is capped, crescent joins stay connected, bow light stays subtle, breaking blow swing reads stronger.
	firstSeamChipPitch = 12,
	slashLeadFollow = 0.03,
	slashTailFollow = 0.02,
	slashBowGlintCap = 0.03,
	slashBowWhiteMax = 0.045,
	firstSeamChipDarkCap = 0.06,
	slashBreakSpan = 0.08,
	slashBreakBow = 0.03,
	slashBreakLead = 0.03,
	slashBreakWhite = 0.03,
	slashBreakTail = 0.02,
	slashBreakRim = 0.03,
	-- Pickaxe feel pass 69: cap the follow joins and breaking row boosts, then fill out the breaking blow arc body.
	slashFollowMax = 0.04,
	slashTailFollowMax = 0.03,
	firstSeamChipGrowCap = 1.7,
	slashBreakWhiteMax = 0.035,
	slashBreakRimMax = 0.18,
	slashBreakSpanMax = 0.10,
	slashBreakThick = 0.10,
	slashBreakCenterWidth = 0.08,
	slashBreakLeadFlare = 0.08,
	slashBreakTailThin = 0.06,
	slashBreakCrest = 0.04,
	slashBreakStagger = 0.004,
	-- Pickaxe feel pass 70: caps for break joins, span floor, thick/centre/stagger, and breaking blow spark shower.
	slashBreakFollow = 0.015,
	slashBreakTailFollow = 0.01,
	slashSpanFloor = 0.94,
	slashBreakThickMax = 0.14,
	slashBreakCenterMax = 0.10,
	slashBreakStaggerMax = 0.005,
	breakSparkUp = 0.12,
	breakSparkReach = 0.30,
	breakSparkSize = 0.12,
	breakSparkHot = 0.10,
	breakSparkWhite = 0.08,
	breakSparkLife = 0.12,
	-- Pickaxe feel pass 71: caps for spark reach/white/hot/life, stagger ceil, span floor stage and stage 3 arc caps; stage 2/3 swing-start slash shift.
	slashSpanFloorStage = 2,
	slashBreakStaggerCeil = 0.016,
	breakSparkReachMax = 0.35,
	breakSparkWhiteMax = 0.12,
	breakSparkHotMax = 0.12,
	breakSparkLifeMax = 0.45,
	swingSlashSideStage = 0.04,
	swingSlashLiftStage = 0.03,
	swingSlashForwardStage = 0.04,
	swingSlashSideCap = 0.38,
	slashBreakCenterStage = 0.09,
	slashBreakThickStage = 0.12,

	-- Pickaxe feel pass 75: keep the white vertical slash linger about one second and let every segment finish its fade.
	slashLingerCap = 1.10,
	slashCleanupPad = 0.05,
	impactBarCleanupPad = 0.03,
}

-- One row per tier we have. `glow` is the trail and aura colour, `trailWidth` scales the ribbon across the
-- head, `trailLife` is how long the ribbon stays behind the head, `aura` is the PointLight brightness in hand.
-- Pass 165: one row per rung of the ladder, built from `PickaxeLadder`, so a glow colour or a name is written in
-- one file. The trail numbers climb across the ladder from the first rung to the last: width 1.00 to 1.50, life
-- 0.18 to 0.30 s, aura 0.25 to 0.60 - the same numbers the old void row carried at the top.
PickaxeJuice.PROFILES = {}
-- Pass 52 round 01: a non-table Ladder.rows list must not error module load.
if type(PickaxeLadder.rows) ~= "table" then
	PickaxeLadder.rows = {}
end
for i, row in ipairs(PickaxeLadder.rows) do
	-- Pass 52 round 02: a non-table ladder row must not be indexed for its profile.
	if type(row) ~= "table" then
		continue
	end
	-- Pass 54 round 02: a non-string ladder key must not index PROFILES at module load.
	if type(row.key) ~= "string" then
		row.key = ""
	end
	local k = if #PickaxeLadder.rows > 1 then (i - 1) / (#PickaxeLadder.rows - 1) else 1
	-- Pass 52 round 03: malformed glow channels must not error Color3.fromRGB.
	local glow = row.glow
	if type(glow) ~= "table" or type(glow[1]) ~= "number" or type(glow[2]) ~= "number" or type(glow[3]) ~= "number"
		or glow[1] ~= glow[1] or glow[2] ~= glow[2] or glow[3] ~= glow[3]
		or math.abs(glow[1]) == math.huge or math.abs(glow[2]) == math.huge or math.abs(glow[3]) == math.huge then
		glow = { 228, 178, 106 }
		row.glow = glow
	end
	PickaxeJuice.PROFILES[row.key] = {
		key = row.key,
		name = row.name,
		glow = Color3.fromRGB(row.glow[1], row.glow[2], row.glow[3]),
		trailWidth = 1.00 + 0.50 * k,
		trailLife = 0.18 + 0.12 * k,
		aura = 0.25 + 0.35 * k,
	}
end

-- the order `BETA_Pick` counts in: 1 wood, 8 uranium, read from the ladder
PickaxeJuice.ORDER = PickaxeLadder.order()

function PickaxeJuice.on(name: string): boolean
	-- Pass 25 round 2: a non-string name must not index CONFIG with a NaN or table key.
	if type(name) ~= "string" then
		return false
	end
	-- Pass 43 round 17: a non-table CONFIG must not be indexed.
	if type(PickaxeJuice.CONFIG) ~= "table" then
		return false
	end
	if not PickaxeJuice.CONFIG.enabled then
		return false
	end
	return PickaxeJuice.CONFIG[name] == true
end

-- Pickaxe feel pass 1: a finite positive timer from CONFIG, or the fallback when the value is bad.
function PickaxeJuice.linger(name: string, fallback: number): number
	-- Pass 25 round 1: a non-string name must not index CONFIG with a NaN or table key.
	if type(name) ~= "string" then
		return fallback
	end
	-- Pass 45 round 1: a non-table CONFIG must not be indexed for a timer.
	if type(PickaxeJuice.CONFIG) ~= "table" then
		return fallback
	end
	-- Pass 31 round 01: a non-number, non-string CONFIG value must not be passed to tonumber.
	local raw = PickaxeJuice.CONFIG[name]
	if type(raw) ~= "number" and type(raw) ~= "string" then
		return fallback
	end
	local value = tonumber(PickaxeJuice.CONFIG[name])
	if not value or value ~= value or value <= 0 or math.abs(value) == math.huge then
		return fallback
	end
	return value
end

-- Pass 21 round 7: a corrupted sparkCount must not reach the %d summary format.
local function sparkCount(): number
	-- Pass 47 round 03: a non-table CONFIG must not be indexed for spark count.
	if type(PickaxeJuice.CONFIG) ~= "table" then
		return math.max(0, 0)
	end
	-- Pass 31 round 02: a non-number, non-string CONFIG.sparkCount must not be passed to tonumber.
	if type(PickaxeJuice.CONFIG.sparkCount) ~= "number" and type(PickaxeJuice.CONFIG.sparkCount) ~= "string" then
		PickaxeJuice.CONFIG.sparkCount = nil
	end
	local n = tonumber(PickaxeJuice.CONFIG.sparkCount)
	if not n or n ~= n or math.abs(n) == math.huge then
		return 0
	end
	return math.max(0, math.floor(n))
end

function PickaxeJuice.fxSummary(): string
	return string.format("sparks %s (%d), impact frame %s (%.3f s), slash %.2f s",
		if PickaxeJuice.on("sparks") then "on" else "off",
		sparkCount(),
		if PickaxeJuice.on("impactFrames") then "on" else "off",
		PickaxeJuice.linger("impactFrameSeconds", 0.06),
		PickaxeJuice.linger("slashSeconds", 1.0))
end

-- Pickaxe feel pass 2: one shared feel row for each of the three swings.
-- Straight down opens, left diagonal sweeps harder, right diagonal finishes with the widest and brightest hit.
PickaxeJuice.STAGE_FEEL = {
	{ key = "down", extraTilt = 0, spanScale = 1.08, radiusScale = 1.02, lengthScale = 1.05, thicknessScale = 1.08, hotMix = 0.34, sparkBias = 0.0, sparkUp = 1.05, impactScale = 1.0, barWidth = 0.62 },
	{ key = "left", extraTilt = -3, spanScale = 0.94, radiusScale = 1.0, lengthScale = 0.98, thicknessScale = 1.0, hotMix = 0.46, sparkBias = -0.34, sparkUp = 1.0, impactScale = 1.18, barWidth = 0.72 },
	{ key = "right", extraTilt = 3, spanScale = 0.94, radiusScale = 1.08, lengthScale = 1.12, thicknessScale = 1.12, hotMix = 0.58, sparkBias = 0.34, sparkUp = 0.92, impactScale = 1.34, barWidth = 0.82 },
}

function PickaxeJuice.stageFeel(stage): any
	-- Pass 29 round 11: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not n or n ~= n or n == math.huge or n == -math.huge then
		n = 1
	end
	-- Pass 47 round 06: a non-table or empty STAGE_FEEL must not be counted.
	if type(PickaxeJuice.STAGE_FEEL) ~= "table" or #PickaxeJuice.STAGE_FEEL < 1 then
		return nil
	end
	n = math.clamp(math.floor(n), 1, #PickaxeJuice.STAGE_FEEL)
	-- Pass 50 round 19: a missing or malformed feel row must read as no row.
	if type(PickaxeJuice.STAGE_FEEL[n]) ~= "table" then
		return nil
	end
	return PickaxeJuice.STAGE_FEEL[n]
end

-- Pickaxe feel pass 3: one shared swing read row for each of the three swings.
-- Down is the neutral opener; left sweeps opposite to right and lands quicker; right holds longest with the warmest core.
PickaxeJuice.STAGE_SWING = {
	{ key = "down", sweep = 0, afterglow = 1.0, pop = 1.0, core = 0.42, frameHold = 1.0, barWarm = 0.10, hot = { 255, 246, 228 } },
	{ key = "left", sweep = -1, afterglow = 0.94, pop = 0.86, core = 0.52, frameHold = 0.90, barWarm = 0.18, hot = { 236, 246, 250 } },
	{ key = "right", sweep = 1, afterglow = 1.06, pop = 1.14, core = 0.64, frameHold = 1.12, barWarm = 0.32, hot = { 255, 232, 190 } },
}

function PickaxeJuice.swingFeel(stage): any
	-- Pass 29 round 12: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not n or n ~= n or n == math.huge or n == -math.huge then
		n = 1
	end
	-- Pass 47 round 07: a non-table or empty STAGE_SWING must not be counted.
	if type(PickaxeJuice.STAGE_SWING) ~= "table" or #PickaxeJuice.STAGE_SWING < 1 then
		return nil
	end
	n = math.clamp(math.floor(n), 1, #PickaxeJuice.STAGE_SWING)
	-- Pass 50 round 20: a missing or malformed swing row must read as no row.
	if type(PickaxeJuice.STAGE_SWING[n]) ~= "table" then
		return nil
	end
	return PickaxeJuice.STAGE_SWING[n]
end

-- Pickaxe feel pass 9: the slash arc follows the swing direction. Down is a level chop;
-- left and right diagonals tilt the arc and move it a little to the swing side so the arc
-- reads as the same motion as the arm. The arc still lingers about one second.
PickaxeJuice.ARC_DIRECTION = {
	{ key = "down", tilt = 0, side = 0, lift = 0, span = 1.0 },
	{ key = "left", tilt = -14, side = -0.28, lift = 0.06, span = 1.0 },
	{ key = "right", tilt = 14, side = 0.28, lift = 0.06, span = 1.0 },
}

function PickaxeJuice.arcDirection(stage): any
	-- Pass 29 round 11: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not n or n ~= n or n == math.huge or n == -math.huge then
		n = 1
	end
	-- Pass 47 round 06: a non-table or empty ARC_DIRECTION must not be counted.
	if type(PickaxeJuice.ARC_DIRECTION) ~= "table" or #PickaxeJuice.ARC_DIRECTION < 1 then
		return nil
	end
	n = math.clamp(math.floor(n), 1, #PickaxeJuice.ARC_DIRECTION)
	if type(PickaxeJuice.ARC_DIRECTION[n]) ~= "table" then
		return nil
	end
	return PickaxeJuice.ARC_DIRECTION[n]
end

function PickaxeJuice.hitHot(stage): Color3
	local row = PickaxeJuice.swingFeel(stage)
	local c = if type(row) == "table" then row.hot else nil
	local function channel(v, fallback)
		-- Pass 30 round 15: a non-number, non-string channel must not be passed to tonumber.
		if type(v) ~= "number" and type(v) ~= "string" then
			return fallback
		end
		local n = tonumber(v)
		if not n or n ~= n or n == math.huge or n == -math.huge then
			return fallback
		end
		return math.clamp(math.floor(n), 0, 255)
	end
	if type(c) ~= "table" then
		return Color3.fromRGB(255, 246, 228)
	end
	return Color3.fromRGB(channel(c[1], 255), channel(c[2], 246), channel(c[3], 228))
end

function PickaxeJuice.hitStreakReach(streak, base): number
	-- Pass 29 round 9: a non-number, non-string streak or base must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	if type(base) ~= "number" and type(base) ~= "string" then
		base = 2.4
	end
	local b = tonumber(base)
	if not b or b ~= b or math.abs(b) == math.huge then
		b = 2.4
	end
	return math.clamp(b * (1 + s * 0.8), 1.2, 3.4)
end

function PickaxeJuice.hitStreakBar(streak, width): number
	-- Pass 30 round 10: non-number, non-string streak or width must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	if type(width) ~= "number" and type(width) ~= "string" then
		width = 0.72
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	local w = tonumber(width)
	if not w or w ~= w or math.abs(w) == math.huge then
		w = 0.72
	end
	return math.clamp(w * (1 + s * 1.1), 0.2, 0.95)
end

function PickaxeJuice.hitStreakPitch(streak): number
	-- Pass 30 round 11: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + s * 0.35, 1.0, 1.12)
end

function PickaxeJuice.hitStreakAfterglow(streak): number
	-- Pass 30 round 12: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + s * 0.5, 1.0, 1.14)
end

function PickaxeJuice.hitStreakWarm(streak): number
	-- Pass 30 round 13: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(s * 1.6, 0, 0.42)
end

function PickaxeJuice.hitStreakStagger(streak): number
	-- Pass 31 round 03: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 - s * 1.5, 0.6, 1.0)
end

function PickaxeJuice.hitStreakGlow(streak): number
	-- Pass 31 round 04: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(s / 0.24, 0, 1)
end

function PickaxeJuice.hitStreakHot(streak): number
	-- Pass 30 round 05: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.25, 1.0, 1.25)
end

function PickaxeJuice.hitStreakSparkUp(streak): number
	-- Pass 31 round 05: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.3, 1.0, 1.3)
end

function PickaxeJuice.hitStreakVolume(streak): number
	-- Pass 31 round 06: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.2, 1.0, 1.2)
end

function PickaxeJuice.hitStreakSpan(streak): number
	-- Pass 30 round 19: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.08, 1.0, 1.08)
end

function PickaxeJuice.hitStreakTint(streak): number
	-- Pass 31 round 07: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(0.5 + (s / 0.24) * 0.2, 0.5, 0.7)
end

function PickaxeJuice.hitStreakSize(streak): number
	-- Pass 31 round 08: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.18, 1.0, 1.18)
end

function PickaxeJuice.hitStreakHold(streak): number
	-- Pass 31 round 09: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.12, 1.0, 1.12)
end

function PickaxeJuice.hitStreakTail(streak): number
	-- Pass 31 round 10: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 - (s / 0.24) * 0.15, 0.85, 1.0)
end

function PickaxeJuice.hitStreakSlash(streak): number
	-- Pass 31 round 11: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.15, 1.0, 1.15)
end

function PickaxeJuice.hitStreakFlash(streak): number
	-- Pass 33 round 19: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 - (s / 0.24) * 0.12, 0.88, 1.0)
end

function PickaxeJuice.hitStreakHeat(streak): number
	-- Pass 37 round 13: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.25, 1.0, 1.25)
end

function PickaxeJuice.hitStreakSlashStagger(streak): number
	-- Pass 37 round 14: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 - (s / 0.24) * 0.2, 0.8, 1.0)
end

function PickaxeJuice.hitStreakBarHold(streak): number
	-- Pass 37 round 15: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.25, 1.0, 1.25)
end

function PickaxeJuice.hitStreakCore(streak): number
	-- Pass 37 round 16: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.12, 1.0, 1.12)
end

function PickaxeJuice.hitStreakScale(streak): number
	-- Pass 37 round 17: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.1, 1.0, 1.1)
end

function PickaxeJuice.hitStreakWave(streak): number
	-- Pass 37 round 18: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.3, 1.0, 1.3)
end

function PickaxeJuice.hitStreakTilt(streak): number
	-- Pass 37 round 19: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.2, 1.0, 1.2)
end

function PickaxeJuice.hitStreakBarHeight(streak): number
	-- Pass 37 round 20: a non-number, non-string streak must not be passed to tonumber.
	if type(streak) ~= "number" and type(streak) ~= "string" then
		streak = 0
	end
	local s = tonumber(streak)
	if not s or s ~= s or math.abs(s) == math.huge then
		s = 0
	end
	s = math.clamp(s, 0, 0.24)
	return math.clamp(1 + (s / 0.24) * 0.2, 1.0, 1.2)
end

function PickaxeJuice.feelSummary(): string
	-- Pass 52 round 04: a non-number FEEL_PASS must not reach the %d format.
	local feelPass = PickaxeJuice.FEEL_PASS
	if type(feelPass) ~= "number" or feelPass ~= feelPass or math.abs(feelPass) == math.huge then
		feelPass = 8
		PickaxeJuice.FEEL_PASS = feelPass
	end
	return string.format("pass %d: landing/accel/idle/speed carry, pass 5 transition/shift/lean/lift, pass 6 transition/shift/lean/lift/settle, pass 7 push/settle/lean/stagger/flash/heat/hold, pass 8 core/scale/wave/tilt/barheight, streak reach/bar/pitch/afterglow/warm/stagger/glow/hot/up/volume/span/tint/size/hold/tail, sparks %d, slash %.2f s, impact joined on hit",
		PickaxeJuice.FEEL_PASS,
		sparkCount(),
		PickaxeJuice.linger("slashSeconds", 1.0))
end

function PickaxeJuice.profile(pick): any
	-- Pass 47 round 04: a non-table or empty ORDER must not be counted or indexed.
	if type(PickaxeJuice.ORDER) ~= "table" or #PickaxeJuice.ORDER < 1 then
		if type(PickaxeJuice.PROFILES) == "table" then
			return PickaxeJuice.PROFILES.wood
		end
		return nil
	end
	-- Pass 47 round 05: a non-table PROFILES must not be indexed.
	if type(PickaxeJuice.PROFILES) ~= "table" then
		return nil
	end
	-- Pass 29 round 10: a non-number, non-string pick must not be passed to tonumber.
	if type(pick) ~= "number" and type(pick) ~= "string" then
		pick = 1
	end
	local n = tonumber(pick)
	-- Pass 10 round 3: NaN or infinite pick ids fall back to the first profile.
	if not n or not (n >= 1) or n == math.huge then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, #PickaxeJuice.ORDER)
	local first = PickaxeJuice.ORDER[1]
	-- Pass 53 round 06: a malformed chosen profile must not escape as a profile row.
	local key = PickaxeJuice.ORDER[n]
	if type(key) ~= "string" then
		return nil
	end
	if type(first) ~= "string" then
		first = nil
	end
	local chosen = PickaxeJuice.PROFILES[key]
		or (first and PickaxeJuice.PROFILES[first])
		or PickaxeJuice.PROFILES.wood
	if type(chosen) ~= "table" then
		return nil
	end
	return PickaxeJuice.PROFILES[PickaxeJuice.ORDER[n]]
		or (first and PickaxeJuice.PROFILES[first])
		or PickaxeJuice.PROFILES.wood
end

-- The trail window in seconds, read from the clip. It starts on frame 0 and ends on the clip's last
-- follow-through frame, so a retimed clip moves the window with it and nothing here goes stale.
function PickaxeJuice.windowFrames(): (number, number)
	-- Pass 31 round 12: a non-number, non-string FOLLOW_FRAME must not be passed to tonumber.
	if type(PickaxeClip.FOLLOW_FRAME) ~= "number" and type(PickaxeClip.FOLLOW_FRAME) ~= "string" then
		PickaxeClip.FOLLOW_FRAME = nil
	end
	-- Pass 20 round 9: a NaN, infinite or non-number FOLLOW_FRAME must fall back before the trail window.
	local endFrame = tonumber(PickaxeClip.FOLLOW_FRAME)
	if not endFrame or endFrame ~= endFrame or endFrame < 0 or math.abs(endFrame) == math.huge then
		-- Pass 39 round 15: a non-number, non-string CONTACT_FRAME must not be passed to tonumber in the fallback.
		if type(PickaxeClip.CONTACT_FRAME) ~= "number" and type(PickaxeClip.CONTACT_FRAME) ~= "string" then
			PickaxeClip.CONTACT_FRAME = nil
		end
		-- Pass 39 round 16: a non-number, non-string FOLLOW_FRAMES must not be passed to tonumber in the fallback.
		if type(PickaxeClip.FOLLOW_FRAMES) ~= "number" and type(PickaxeClip.FOLLOW_FRAMES) ~= "string" then
			PickaxeClip.FOLLOW_FRAMES = nil
		end
		endFrame = (tonumber(PickaxeClip.CONTACT_FRAME) or 0) + (tonumber(PickaxeClip.FOLLOW_FRAMES) or 0)
	end
	-- Pass 50 round 18: a zero fallback total must not leave the trail window empty.
	if endFrame == 0 then
		endFrame = 12
	end
	if endFrame ~= endFrame or endFrame < 0 or math.abs(endFrame) == math.huge then
		endFrame = 12
	end
	return 0, endFrame
end

-- The trail runs the clip's own strike window: frame 0 through the last follow-through frame, so a
-- retimed clip moves this window with it and no hard-coded offset goes stale.
function PickaxeJuice.trailWindow(): (number, number)
	-- Pass 30 round 16: a non-number, non-string clip FPS must not be passed to tonumber.
	if type(PickaxeClip.FPS) ~= "number" and type(PickaxeClip.FPS) ~= "string" then
		PickaxeClip.FPS = 30
	end
	-- Pass 19 round 9: a non-finite or non-positive clip FPS must not poison the trail window.
	local fps = tonumber(PickaxeClip.FPS) or 30
	if fps ~= fps or fps <= 0 or math.abs(fps) == math.huge then
		fps = 30
	end
	local first, last = PickaxeJuice.windowFrames()
	return first / fps, last / fps
end

-- the pitch of one hit, a small spread around 1
function PickaxeJuice.pitch(): number
	-- Pass 47 round 01: a non-table CONFIG must not be indexed for pitch bounds.
	if type(PickaxeJuice.CONFIG) ~= "table" then
		return 0.92
	end
	local c = PickaxeJuice.CONFIG
	-- Pass 30 round 14: non-number, non-string pitch bounds must not be passed to tonumber.
	local rawLow, rawHigh = c.soundPitchLow, c.soundPitchHigh
	if type(rawLow) ~= "number" and type(rawLow) ~= "string" then
		rawLow = nil
	end
	if type(rawHigh) ~= "number" and type(rawHigh) ~= "string" then
		rawHigh = nil
	end
	c = { soundPitchLow = rawLow, soundPitchHigh = rawHigh }
	-- Pass 19 round 7: a non-finite or inverted pitch spread must fall back before the roll.
	local low = tonumber(c.soundPitchLow)
	local high = tonumber(c.soundPitchHigh)
	if not low or low ~= low or math.abs(low) == math.huge then
		low = 0.92
	end
	if not high or high ~= high or math.abs(high) == math.huge then
		high = 1.12
	end
	if high < low then
		high = low
	end
	return low + math.random() * (high - low)
end

-- The hit points one blow takes off a seam, read from the rule the server already runs: one hit, plus one
-- more on a heavy blow from tier 2 up, and every tier pair above Stone takes more per blow. This is a read of
-- the server's own rule, not a second roll, and it is why the floating number is 1 or 2 and never random.
function PickaxeJuice.hitPoints(pick, hits): number
	-- Pass 29 round 3: a non-number, non-string pick or hit count must not be passed to tonumber.
	if type(pick) ~= "number" and type(pick) ~= "string" then
		pick = 1
	end
	if type(hits) ~= "number" and type(hits) ~= "string" then
		hits = 0
	end
	local p = tonumber(pick) or 1
	local h = tonumber(hits) or 0
	-- Pass 29 round 3: a NaN or infinite pick or hit count must fall back before the rules.
	if p ~= p or math.abs(p) == math.huge then
		p = 1
	end
	if h ~= h or math.abs(h) == math.huge then
		h = 0
	end
	-- Pass 19 round 8: fractional pick and hit counts floor before the tier and third-hit rules.
	p = math.floor(p)
	h = math.floor(h)
	if p >= 2 and h > 0 and h % 3 == 0 then
		return 2
	end
	-- Pickaxe progression: tier 3+ hits heavier on every blow; Stone lands its heavy blow after the first hit.
	if p >= 3 and h > 0 then
		return 2
	end
	if p >= 2 and h > 0 and h ~= 1 then
		return 2
	end
	return 1
end

function PickaxeJuice.isRare(grade): boolean
	-- Pass 47 round 02: a non-table CONFIG must not be read for rareGrade.
	if type(PickaxeJuice.CONFIG) ~= "table" then
		return false
	end
	-- Pass 29 round 2: a non-number, non-string grade must not be passed to tonumber.
	if type(grade) ~= "number" and type(grade) ~= "string" then
		return false
	end
	local g = tonumber(grade)
	-- Pass 29 round 2: a NaN or infinite grade is not a rare ore.
	if not g or g ~= g or math.abs(g) == math.huge then
		return false
	end
	-- Pass 32 round 12: a non-number, non-string CONFIG.rareGrade must not be passed to tonumber.
	if type(PickaxeJuice.CONFIG.rareGrade) ~= "number" and type(PickaxeJuice.CONFIG.rareGrade) ~= "string" then
		PickaxeJuice.CONFIG.rareGrade = nil
	end
	local rare = tonumber(PickaxeJuice.CONFIG.rareGrade)
	if not rare or rare ~= rare or math.abs(rare) == math.huge then
		rare = 4
	end
	return g >= rare
end

return PickaxeJuice
