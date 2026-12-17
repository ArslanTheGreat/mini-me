--!nonstrict
-- ServerScriptService/BetaServer/UltimateBoot  [Script]
-- Pass 148: the one line that starts the ultimates on the server. It is a Script, so it runs on its own
-- once the place starts, and it waits for the contract and the carrier to arrive. `GirlUltimate.start`
-- holds a guard, so a second caller (VillageCavern, on the next studio push) does nothing.

local folder = script.Parent
-- R6-only avatar first: hook PlayerAdded/CharacterAdded before any player can auto-spawn.
pcall(function()
	local BlockyBody = require(folder:WaitForChild("BlockyBody", 30))
	if type(BlockyBody) == "table" and type(BlockyBody.start) == "function" then
		BlockyBody.start()
	end
end)
-- Spawn readiness before the first character: fix the spawns, level the invisible spawn floor and
-- start the rig repair now, not after VillageCavern's long chain of waits has finished.
pcall(function()
	local ServerGuard = require(folder:WaitForChild("ServerGuard", 30))
	if type(ServerGuard) == "table" and type(ServerGuard.start) == "function" then
		ServerGuard.start()
	end
end)
local ok, GirlUltimate = pcall(function()
	return require(folder:WaitForChild("GirlUltimate", 60))
end)
if not ok or type(GirlUltimate) ~= "table" or type(GirlUltimate.start) ~= "function" then
	warn("[Ultimate] boot could not load GirlUltimate: " .. tostring(GirlUltimate))
	return
end
local okStart, started = pcall(GirlUltimate.start)
if not okStart then
	warn("[Ultimate] boot could not start GirlUltimate: " .. tostring(started))
	return
end
if started then
	print("[Ultimate] boot started the contract")
end
