--!nonstrict
-- ServerScriptService/BetaServer/TownDresser
-- NPC pass 1: the classic R6 look is owned by People.luau (stock R6 body, flat classic catalog
-- clothing, R6 joint C0 idle). The old pass 57 R15 welded sash, held props, paint and facing loop
-- are gone: they added welded fake parts and fought the R6 body.
--
-- This module stays as the boot hook so VillageCavern's start order does not change. It adds no
-- part, no weld, no paint and no Heartbeat loop, and it never writes a Motor6D Transform.

local Dresser = {}

local started = false

function Dresser.start()
	if started then
		return
	end
	local folder = workspace:FindFirstChild("TownFolk")
	if not folder then
		print("[Folk] no TownFolk folder, nothing dressed")
		return
	end
	started = true
	local people = 0
	for _, model in ipairs(folder:GetChildren()) do
		if model:IsA("Model") and model:FindFirstChildOfClass("Humanoid") then
			people += 1
		end
	end
	print(string.format("[Folk] %d people keep the classic R6 look from People; no welded parts added", people))
end

return Dresser
