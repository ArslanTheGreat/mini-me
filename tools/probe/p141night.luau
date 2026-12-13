local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local player = Players:GetPlayers()[1]
local out = {}
local zone = workspace:FindFirstChild("LightZone_DeepHall", true)
if zone then
	local size, pos = zone.Size, zone.Position
	table.insert(out, string.format("DeepHall box: x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f", pos.X - size.X / 2,
		pos.X + size.X / 2, pos.Y - size.Y / 2, pos.Y + size.Y / 2, pos.Z - size.Z / 2, pos.Z + size.Z / 2))
else
	table.insert(out, "no DeepHall box")
end
local hub = workspace:FindFirstChild("E_DescentStair", true)
local top
if hub then
	top = nil
	local count = 0
	local lowest = math.huge
	for _, d in ipairs(hub:GetDescendants()) do
		if d:IsA("BasePart") then
			count += 1
			if d.Position.Y < lowest then lowest = d.Position.Y end
			if not top or d.Position.Y > top.Position.Y then top = d end
		end
	end
	table.insert(out, string.format("stair: %d parts, top y %.1f at %.0f,%.0f, bottom y %.1f", count,
		top.Position.Y, top.Position.X, top.Position.Z, lowest))
end
local function sample(name, at)
	if not at then return end
	pcall(function() game.ServerStorage.FallControl:Invoke("Forget", player) end)
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root then return end
	root.CFrame = CFrame.new(at)
	root.AssemblyLinearVelocity = Vector3.zero
	task.wait(1.2)
	table.insert(out, string.format("%s (y %.1f): area=%s darkZone=%s clock=%.2f", name, at.Y,
		tostring(player:GetAttribute("HG_CaveArea")), tostring(workspace:GetAttribute("HG_DarkZone")),
		Lighting.ClockTime))
end
if top then
	local p = top.Position
	sample("gate step", Vector3.new(p.X, p.Y + 4, p.Z + 12))
	sample("stair top", Vector3.new(p.X, p.Y + 3, p.Z))
	sample("mid stair", Vector3.new(p.X, p.Y - 18, p.Z))
	sample("stair bottom", Vector3.new(p.X, p.Y - 38, p.Z))
end
table.insert(out, "server clock=" .. tostring(Lighting.ClockTime))
return table.concat(out, "\n")
