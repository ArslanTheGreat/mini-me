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
-- WHY THE WINDOW IS FRAMES
--   The swing is `Shared/PickaxeClip`: 20 frames at 30 fps, contact at frame 7. The trail is on for frames 0
--   to 12 (0 to 0.4000 s) and off after that, so it never draws while the pickaxe is idle, walking or down.
--
-- THE FIVE TIERS WE HAVE
--   starter, steel, titanium, obsidian, void. The guide clip sells a longer ladder (wood up to uranium); this
--   place has five, and a sixth row is one line in PROFILES plus one row in PickaxeTiers.tiers. The glow
--   colours are the same five the trail already used in MineLifeClient, so nothing shifts under the player.

local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))

local PickaxeJuice = {}

PickaxeJuice.CONFIG = {
	-- one switch for the whole pass: false and every effect below stops, with no other edit
	enabled = true,
	trail = true,
	aura = true,
	flash = true,
	chips = true,
	sound = true,
	shake = true,
	numbers = true,
	banner = true,

	-- the strike window, in frames of the 20-frame clip: contact is frame 7
	trailFromFrame = 0,
	trailToFrame = 12,

	-- one id for every hit, already in the repo; the pitch is the variation, so nothing is uploaded
	soundId = "rbxassetid://6895079853",
	soundVolume = 0.18,
	soundPitchLow = 0.92,
	soundPitchHigh = 1.12,

	-- a light sweep is small, the heavy slam is bigger
	shakeLight = { amplitude = 0.06, seconds = 0.10 },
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
	chipCount = 5,
	chipSeconds = 0.35,
}

-- One row per tier we have. `glow` is the trail and aura colour, `trailWidth` scales the ribbon across the
-- head, `trailLife` is how long the ribbon stays behind the head, `aura` is the PointLight brightness in hand.
PickaxeJuice.PROFILES = {
	starter = { key = "starter", name = "Starter Pickaxe", glow = Color3.fromRGB(228, 178, 106), trailWidth = 1.00, trailLife = 0.18, aura = 0.25 },
	steel = { key = "steel", name = "Steel Pickaxe", glow = Color3.fromRGB(138, 206, 120), trailWidth = 1.10, trailLife = 0.20, aura = 0.32 },
	titanium = { key = "titanium", name = "Titanium Pickaxe", glow = Color3.fromRGB(78, 224, 230), trailWidth = 1.20, trailLife = 0.22, aura = 0.40 },
	obsidian = { key = "obsidian", name = "Obsidian Pickaxe", glow = Color3.fromRGB(176, 132, 242), trailWidth = 1.35, trailLife = 0.26, aura = 0.50 },
	void = { key = "void", name = "Void-Forged Pickaxe", glow = Color3.fromRGB(255, 255, 255), trailWidth = 1.50, trailLife = 0.30, aura = 0.60 },
}

-- the order `BETA_Pick` counts in: 1 starter, 5 void
PickaxeJuice.ORDER = { "starter", "steel", "titanium", "obsidian", "void" }

function PickaxeJuice.on(name: string): boolean
	if not PickaxeJuice.CONFIG.enabled then
		return false
	end
	return PickaxeJuice.CONFIG[name] == true
end

function PickaxeJuice.profile(pick): any
	local n = tonumber(pick) or 1
	n = math.clamp(math.floor(n), 1, #PickaxeJuice.ORDER)
	return PickaxeJuice.PROFILES[PickaxeJuice.ORDER[n]] or PickaxeJuice.PROFILES.starter
end

-- the trail window in seconds, read from the clip's own frame rate
function PickaxeJuice.trailWindow(): (number, number)
	local fps = PickaxeClip.FPS or 30
	return PickaxeJuice.CONFIG.trailFromFrame / fps, PickaxeJuice.CONFIG.trailToFrame / fps
end

-- the pitch of one hit, a small spread around 1
function PickaxeJuice.pitch(): number
	local c = PickaxeJuice.CONFIG
	return c.soundPitchLow + math.random() * (c.soundPitchHigh - c.soundPitchLow)
end

-- The hit points one blow takes off a seam, read from the rule the server already runs: one hit, plus one
-- more when the pick is tier 2 or better and the third hit lands. This is a read of the server's own rule,
-- not a second roll, and it is why the floating number is 1 or 2 and never a random value.
function PickaxeJuice.hitPoints(pick, hits): number
	local p = tonumber(pick) or 1
	local h = tonumber(hits) or 0
	if p >= 2 and h > 0 and h % 3 == 0 then
		return 2
	end
	return 1
end

function PickaxeJuice.isRare(grade): boolean
	local g = tonumber(grade)
	return g ~= nil and g >= PickaxeJuice.CONFIG.rareGrade
end

return PickaxeJuice
