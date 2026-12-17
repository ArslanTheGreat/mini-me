--!nonstrict
-- ServerScriptService/BetaServer/CastRigs
-- NPC pass 1: retired. The old pass 68 worker props looked for R15 hands and welded fake tool
-- parts with WorkShoulder joints onto the town models. Stock R6 folk now carry no welded tools;
-- they stand and walk through their own R6 joint C0 in People.luau.
--
-- This module stays as a boot hook and builds nothing. It prints the count and returns 0.

local CastRigs = {}

local started = false

function CastRigs.start(): number
	if started then
		return 0
	end
	started = true
	print("[Cast] 0 rigs built: stock R6 folk carry no welded tools")
	return 0
end

return CastRigs
