local Players = game:GetService("Players")
local pl = Players.LocalPlayer
local ch = pl.Character or pl.CharacterAdded:Wait()
local tool = nil
for _, t in ipairs(ch:GetChildren()) do if t:IsA("Tool") then tool = t; break end end
if not tool then return "no tool in hand" end
local out = { "tool=" .. tool.Name }
local _before = nil
for _, n in ipairs({"HG_ArmSwings","HG_ArmDrift"}) do ch:SetAttribute(n, nil) end
for i = 1, 10 do
	tool:Activate()
	task.wait(1.05)
end
task.wait(0.6)
for _, n in ipairs({"HG_ArmWindup","HG_ArmContact","HG_ArmPeak","HG_ArmRest","HG_ArmDrift","HG_ArmSwings","HG_ToolLag"}) do
	table.insert(out, string.format("%s=%s", n, tostring(ch:GetAttribute(n))))
end
return table.concat(out, "\n")
