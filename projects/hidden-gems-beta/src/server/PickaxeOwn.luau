--!nonstrict
-- ServerScriptService/BetaServer/PickaxeOwn
-- Pass 111: this module is now a thin forwarder. ToolOwn owns every player tool, including the pickaxe, so
-- there is one place that can put two of the same tool on a player. The file stays because other passes and
-- logs name it; nothing else should add ownership code here.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ToolOwn = require(script.Parent:WaitForChild("ToolOwn"))

local PickaxeOwn = {}

function PickaxeOwn.start()
	return ToolOwn.start()
end

function PickaxeOwn.sync(player): string
	return ToolOwn.sync(player)
end

function PickaxeOwn.equipped(player, id)
	return ToolOwn.equipped(player, id or "pickaxe")
end

print("[PickaxeOwn] forwarding to ToolOwn")
return PickaxeOwn
