local Players = game:GetService("Players")
local pl = Players:GetPlayers()[1]
if not pl or not pl.Character then return "no character" end
local ch = pl.Character
local hrp = ch:FindFirstChild("HumanoidRootPart")
pcall(function() game.ServerStorage.FallControl:Invoke("Forget", pl) end)
hrp.CFrame = CFrame.new(4356, -71, 1019)
task.wait(0.4)
local tools = {}
for _, t in ipairs(ch:GetChildren()) do if t:IsA("Tool") then table.insert(tools, t.Name) end end
return string.format("at %.1f,%.1f,%.1f tools=%s", hrp.Position.X, hrp.Position.Y, hrp.Position.Z, table.concat(tools, ","))
