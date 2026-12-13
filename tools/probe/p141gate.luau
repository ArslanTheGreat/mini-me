local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local player = Players:GetPlayers()[1]
local out = {}
local zone = workspace:FindFirstChild("LightZone_DeepHall", true)
if zone and zone:IsA("BasePart") then
	local s, p = zone.Size, zone.Position
	table.insert(out, string.format("published DeepHall: y %.1f..%.1f", p.Y - s.Y / 2, p.Y + s.Y / 2))
else
	table.insert(out, "DeepHall box: " .. (zone and zone:GetFullName() or "none"))
end
pcall(function() game.ServerStorage.FallControl:Invoke("Forget", player) end)
local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
root.CFrame = CFrame.new(4000, 4, 640)
root.AssemblyLinearVelocity = Vector3.zero
task.wait(2.0)
table.insert(out, string.format("village street y %.1f: area=%s darkZone=%s clock=%.2f", root.Position.Y,
	tostring(player:GetAttribute("HG_CaveArea")), tostring(workspace:GetAttribute("HG_DarkZone")), Lighting.ClockTime))
return table.concat(out, "\n")
