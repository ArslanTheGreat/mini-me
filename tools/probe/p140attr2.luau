local Players = game:GetService("Players")
local ch = Players.LocalPlayer.Character
local out = {}
ch:SetAttribute("HG_Test", 7)
table.insert(out, "self test=" .. tostring(ch:GetAttribute("HG_Test")))
local tool = nil
for _, t in ipairs(ch:GetChildren()) do if t:IsA("Tool") then tool = t; break end end
table.insert(out, "tool=" .. tostring(tool and tool.Name) .. " ToolId=" .. tostring(tool and tool:GetAttribute("ToolId")))
local handle = tool and tool:FindFirstChild("Handle")
table.insert(out, "handle=" .. tostring(handle and handle.ClassName))
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper and upper:FindFirstChild("RightShoulder")
table.insert(out, "joint=" .. tostring(joint and joint.ClassName))
local Swing = require(game:GetService("ReplicatedStorage").Shared.PickaxeSwing)
Swing.play(ch, "swing", function() end)
for i = 1, 8 do
	task.wait(0.15)
	table.insert(out, string.format("t=%.2f arm=%s swingArm=%s pitch=%s", i * 0.15,
		tostring(ch:GetAttribute("HG_ArmPeak")), tostring(ch:GetAttribute("HG_SwingArm")), tostring(ch:GetAttribute("HG_ArmPitch"))))
end
return table.concat(out, "\n")
