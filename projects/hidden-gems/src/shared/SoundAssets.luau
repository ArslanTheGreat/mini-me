--!strict
-- Roblox client-shipped sounds. These are part of the Roblox distribution, not
-- Creator Store uploads, so they need no asset ID, moderation wait or upload quota.
-- The mining loop uses them directly; see docs/free-assets.md for the research.
local SoundAssets = {
	-- A short sword whoosh re-pitched down makes a readable pickaxe swing.
	PickaxeSwing = "rbxasset://sounds/swordslash.wav",
	-- The classic client impact pop, layered under the swing.
	PickaxeImpact = "rbxasset://sounds/hit.wav",
	-- Glass shatter marks the three-hit vein depleting.
	VeinBreak = "rbxasset://sounds/glassbreak.wav",
	-- A clean electronic ping for the first-discovery reveal.
	Discovery = "rbxasset://sounds/electronicpingshort.wav",
	-- A short click confirms the pickaxe-pad purchase.
	PadPurchase = "rbxasset://sounds/clickfast.wav",
}

return table.freeze(SoundAssets)
