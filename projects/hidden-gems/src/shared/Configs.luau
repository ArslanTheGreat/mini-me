--!strict
-- Cross-system runtime constants. Pure feature maths stay in their owning modules
-- (Cards, Mining, Deepworks); this table owns the small tuning values that the server,
-- garage and client must agree on.

local Configs = {
	buildVersion = 60,
	saveInterval = 90,
	depositHits = 4,
	swingCooldown = 0.42,
	mineRange = 13,
	respawnMin = 5,
	respawnMax = 9,
	garageAt = { x = -120, y = 0, z = 90 },
	vehicleCleanupSeconds = 180,
	cutsceneReturnSeconds = 0.6,
	-- The modal is authored at 920 x 590; this is the smallest scale the client will use
	-- before the viewport itself is simply too small for the game.
	cardModalMinScale = 0.3,
}

return Configs
