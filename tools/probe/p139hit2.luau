local Players = game:GetService("Players")
local pl = Players:GetPlayers()[1]
local ch = pl and pl.Character
local root = ch and ch:FindFirstChild("HumanoidRootPart")
if not root then
	return "no character"
end
local fc = game:GetService("ServerStorage"):FindFirstChild("FallControl")
if fc then
	fc:Invoke("Forget", pl)
end
root.CFrame = CFrame.new(4356, -73, 1019)
root.AssemblyLinearVelocity = Vector3.zero
task.wait(1.2)

local out = {}
local nodes = workspace.BETA_Nodes
for _, m in ipairs(nodes:GetChildren()) do
	local s = m:GetAttribute("MineStr")
	if s and s > 0 then
		local p = m:GetPivot().Position
		table.insert(out, string.format("%s MineStr=%s at (%.1f,%.1f,%.1f)", m.Name, tostring(s), p.X, p.Y, p.Z))
	end
end
local air = workspace:FindFirstChild("MineAir")
local PhysicalMining = require(game:GetService("ServerScriptService").BetaServer.PhysicalMining)
local ok, why = PhysicalMining.strike(pl, Vector3.new(-1, 0, 0))
table.insert(out, string.format("strike ok=%s %s", tostring(ok), tostring(why)))
for _, m in ipairs(nodes:GetChildren()) do
	local s = m:GetAttribute("MineStr")
	if s and s > 0 then
		local p = m:GetPivot().Position
		table.insert(out, string.format("after: %s MineStr=%s stage=%s at (%.1f,%.1f,%.1f)", m.Name, tostring(s), tostring(m:GetAttribute("Stage")), p.X, p.Y, p.Z))
	end
end
table.insert(out, "report: " .. PhysicalMining.report())
table.insert(out, string.format("air emits=%s played=%s", tostring(air and air:GetAttribute("Emits")), tostring(air and air:GetAttribute("Played"))))

local town = workspace:FindFirstChild("HG_Town_G0")
local stair = town and town:FindFirstChild("E_DescentStair")
if stair then
	local lo = Vector3.new(math.huge, math.huge, math.huge)
	local hi = Vector3.new(-math.huge, -math.huge, -math.huge)
	for _, p in ipairs(stair:GetDescendants()) do
		if p:IsA("BasePart") then
			lo = Vector3.new(math.min(lo.X, p.Position.X), math.min(lo.Y, p.Position.Y), math.min(lo.Z, p.Position.Z))
			hi = Vector3.new(math.max(hi.X, p.Position.X), math.max(hi.Y, p.Position.Y), math.max(hi.Z, p.Position.Z))
		end
	end
	table.insert(out, string.format("E_DescentStair parts (%.0f,%.0f,%.0f) to (%.0f,%.0f,%.0f)", lo.X, lo.Y, lo.Z, hi.X, hi.Y, hi.Z))
end
local well = workspace:FindFirstChild("DeepWellPortal")
if well then
	local c, e = well:GetBoundingBox()
	table.insert(out, string.format("DeepWellPortal (%.0f,%.0f,%.0f) size (%.0f,%.0f,%.0f)", c.X, c.Y, c.Z, e.X, e.Y, e.Z))
end
return table.concat(out, "\n")
