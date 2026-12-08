--!strict
-- The one place that knows every sound cue: asset path plus mix tuning.
--
-- These are Roblox client-shipped sounds (part of the Roblox distribution), not Creator
-- Store uploads, so they need no asset ID, upload quota, moderation wait or attribution.
-- They are NOT CC0/public domain; see docs/free-assets.md for the licence distinction.
--
-- Consume this through Sfx.luau, which builds the Sound instances, so the server, the client
-- and the headless inspector all read the same table. `loop = true` is only for sustained
-- beds and engines; one-shot creature calls deliberately stay unlooped so their timing is
-- owned by the caller.

type Cue = {
	id: string,
	volume: number,
	speed: number,
	-- Positional cues need one; the client-local discovery cue is always 2D.
	maxDistance: number?,
	-- Sustained engine/ambience cues set this; one-shots leave it nil.
	loop: boolean?,
}

local Cues: { [string]: Cue } = {
	-- A short sword whoosh re-pitched down reads as a pickaxe swing.
	PickaxeSwing = { id = "rbxasset://sounds/swordslash.wav", volume = 0.42, speed = 0.82, maxDistance = 52 },
	-- The classic client impact pop, layered under the swing.
	PickaxeImpact = { id = "rbxasset://sounds/hit.wav", volume = 0.5, speed = 1.05, maxDistance = 48 },
	-- Glass shatter marks the fourth-hit vein breaking.
	VeinBreak = { id = "rbxasset://sounds/glassbreak.wav", volume = 0.62, speed = 0.9, maxDistance = 58 },
	-- A clean electronic ping for the first-discovery reveal (client-local).
	Discovery = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.55, speed = 1.0 },
	-- A short click confirms the pickaxe-pad purchase.
	PadPurchase = { id = "rbxasset://sounds/clickfast.wav", volume = 0.55, speed = 1.0, maxDistance = 34 },

	-- Creatures. These are deliberately quiet and short: several can be playing around a
	-- player, and a wall of loud pings would read as a bug, not as wildlife.
	CreatureChirp = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.42, speed = 1.55, maxDistance = 55 },
	CreatureLow = { id = "rbxasset://sounds/hit.wav", volume = 0.46, speed = 0.55, maxDistance = 58 },
	Wingbeat = { id = "rbxasset://sounds/swordslash.wav", volume = 0.38, speed = 0.6, maxDistance = 48 },
	ReefPulse = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.38, speed = 0.7, maxDistance = 60 },

	-- Water and sky beds. WaterLap and SkyWind are looping and quiet; the caller can fade
	-- them without resetting playback.
	WaterLap = { id = "rbxasset://sounds/hit.wav", volume = 0.3, speed = 0.45, maxDistance = 52, loop = true },
	SkyWind = { id = "rbxasset://sounds/swordslash.wav", volume = 0.22, speed = 0.35, maxDistance = 140, loop = true },
	CinderBreath = { id = "rbxasset://sounds/glassbreak.wav", volume = 0.2, speed = 0.35, maxDistance = 85, loop = true },
	ForestBirds = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.16, speed = 0.9, maxDistance = 80, loop = true },
	CanyonWind = { id = "rbxasset://sounds/swordslash.wav", volume = 0.18, speed = 0.28, maxDistance = 120, loop = true },
	FrostWind = { id = "rbxasset://sounds/swordslash.wav", volume = 0.2, speed = 0.22, maxDistance = 120, loop = true },

	-- Vehicle engines. Each machine gets a different pitch so the player can identify it
	-- from the garage without looking; all are looping server-owned sounds.
	EngineBuggy = { id = "rbxasset://sounds/bass.wav", volume = 0.26, speed = 0.85, maxDistance = 90, loop = true },
	EngineSkiff = { id = "rbxasset://sounds/bass.wav", volume = 0.22, speed = 1.25, maxDistance = 90, loop = true },
	EngineRig = { id = "rbxasset://sounds/bass.wav", volume = 0.32, speed = 0.5, maxDistance = 110, loop = true },
	EngineSub = { id = "rbxasset://sounds/bass.wav", volume = 0.28, speed = 0.62, maxDistance = 85, loop = true },
	EngineSky = { id = "rbxasset://sounds/bass.wav", volume = 0.24, speed = 1.05, maxDistance = 120, loop = true },

	-- One-shot horizon cues.
	SkyLift = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.5, speed = 0.8, maxDistance = 70 },
}

local SoundAssets = {
	-- Every cue name, sorted, so tests and diagnostics never hard-code the list twice.
	names = function(): { string }
		local list = {}
		for name in Cues do
			table.insert(list, name)
		end
		table.sort(list)
		return list
	end,

	cue = function(name: string): Cue
		local found = Cues[name]
		assert(found, string.format("unknown sound cue '%s'", name))
		return found
	end,
}

return SoundAssets
