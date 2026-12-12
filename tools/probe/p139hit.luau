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

local seam = workspace.BETA_Nodes:FindFirstChild("Seam_dark_1")
if not seam then
	return "no seam"
end
local air = workspace:FindFirstChild("MineAir")
local function counters()
	return string.format("emits=%s played=%s", tostring(air and air:GetAttribute("Emits")), tostring(air and air:GetAttribute("Played")))
end
local before = counters()
local hitsBefore = seam:GetAttribute("MineStr") or 0
local PhysicalMining = require(game:GetService("ServerScriptService").BetaServer.PhysicalMining)
local ok, why = PhysicalMining.strike(pl, Vector3.new(-1, 0, 0))
local hitsAfter = seam:GetAttribute("MineStr") or 0
local swing = pl:GetAttribute("Mine_SwingAt")
local hit = pl:GetAttribute("Mine_HitWall")
return string.format("strike ok=%s (%s)\nMineStr %s -> %s\nMineAir before %s, after %s\nMine_SwingAt=%s Mine_HitWall=%s same=%s",
	tostring(ok), tostring(why), tostring(hitsBefore), tostring(hitsAfter), before, counters(),
	tostring(swing), tostring(hit), tostring(swing ~= nil and hit ~= nil and math.abs(swing - hit) < 0.05))
