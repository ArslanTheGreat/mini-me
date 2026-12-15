local Players = game:GetService("Players")
local ch = Players.LocalPlayer.Character or Players.LocalPlayer.CharacterAdded:Wait()
local tool = nil
for _, t in ipairs(ch:GetChildren()) do if t:IsA("Tool") then tool = t; break end end
if not tool then return "no tool" end
tool:Activate()
task.wait(1.3)
local out = {}
for _, a in ipairs(ch:GetAttributes()) do
	if a:find("HG_Arm") or a:find("HG_Swing") or a:find("HG_ToolLag") then
		table.insert(out, string.format("%s=%s", a, tostring(ch:GetAttribute(a))))
	end
end
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper and upper:FindFirstChild("RightShoulder")
task.wait(0.4)
table.insert(out, "restAngleNow=" .. tostring(joint and joint.Transform))
return table.concat(out, "\n")
