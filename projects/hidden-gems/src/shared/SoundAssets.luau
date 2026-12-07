--!strict
-- The one place that knows every sound cue: asset path plus mix tuning.
--
-- These are Roblox client-shipped sounds (part of the Roblox distribution), not Creator
-- Store uploads, so they need no asset ID, upload quota, moderation wait or attribution.
-- They are NOT CC0/public domain; see docs/free-assets.md for the licence distinction.
--
-- Consume this through Sfx.luau, which builds the Sound instances, so the server, the client
-- and the headless inspector all read the same table.

type Cue = {
	id: string,
	volume: number,
	speed: number,
	-- Positional cues need one; the client-local discovery cue is always 2D.
	maxDistance: number?,
}

local Cues: { [string]: Cue } = {
	-- A short sword whoosh re-pitched down reads as a pickaxe swing.
	PickaxeSwing = { id = "rbxasset://sounds/swordslash.wav", volume = 0.42, speed = 0.82, maxDistance = 52 },
	-- The classic client impact pop, layered under the swing.
	PickaxeImpact = { id = "rbxasset://sounds/hit.wav", volume = 0.5, speed = 1.05, maxDistance = 48 },
	-- Glass shatter marks the three-hit vein depleting.
	VeinBreak = { id = "rbxasset://sounds/glassbreak.wav", volume = 0.62, speed = 0.9, maxDistance = 58 },
	-- A clean electronic ping for the first-discovery reveal (client-local).
	Discovery = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.55, speed = 1.0 },
	-- A short click confirms the pickaxe-pad purchase.
	PadPurchase = { id = "rbxasset://sounds/clickfast.wav", volume = 0.55, speed = 1.0, maxDistance = 34 },
}

local SoundAssets = {
	Cues = Cues,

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
