local Players = game:GetService("Players")
local ch = Players.LocalPlayer.Character
local out = {}
local Swing = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
table.insert(out, "ARM_JOINT=" .. tostring(Swing.ARM_JOINT))
local tool = nil
for _, t in ipairs(ch:GetChildren()) do if t:IsA("Tool") then tool = t; break end end
if not tool then return table.concat(out, "\n") .. "\nno tool" end
local fired = 0
tool.Activated:Connect(function() fired += 1 end)
tool:Activate()
task.wait(0.6)
table.insert(out, "Activated fired=" .. fired)
-- the module itself, called directly
local hit = 0
Swing.play(ch, "swing", function() hit += 1 end)
task.wait(1.2)
table.insert(out, "direct play hit=" .. hit)
for _, a in ipairs(ch:GetAttributes()) do
	if a:find("HG_Arm") then table.insert(out, string.format("  %s=%s", a, tostring(ch:GetAttribute(a)))) end
end
return table.concat(out, "\n")
