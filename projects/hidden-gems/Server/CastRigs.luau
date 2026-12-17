--!nonstrict
-- ServerScriptService/BetaServer/CastRigs
-- NPC pass 2: the pass 68 worker props builder welded tools to R15 hands and fake parts onto the
-- folk. Every person is now a stock blocky R6 model with no R15 hands and no welded part. This
-- boot hook is retired: it prints once and adds no part, weld, joint or folder. Hands stay empty;
-- idle and walk are C0 only in People.luau.

local CastRigs = {}
local started = false

function CastRigs.start()
	if started then
		return 0
	end
	started = true
	print("[Cast] 0 rigs built: stock R6 folk carry no welded tools")
	return 0
end

return CastRigs
