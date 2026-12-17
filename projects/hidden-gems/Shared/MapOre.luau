local Config = require(script.Parent.Config)
local MapOre = {}
local adopted
function MapOre.nodes(root)
	if not root and adopted then return adopted end
	local nodes = {}
	for _, node in (root or workspace):GetDescendants() do
		if node:IsA("Model") and node:GetAttribute("OreType") == Config.mapOre.oreType then
			local trigger = node:FindFirstChild("Trigger")
			if trigger and trigger:IsA("BasePart") then table.insert(nodes, node) end
		end
	end
	if not root and game:GetService("RunService"):IsServer() then adopted = nodes end
	return nodes
end
return MapOre