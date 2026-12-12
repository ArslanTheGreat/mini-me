local Players = game:GetService("Players")
local ch = Players.LocalPlayer.Character
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper:FindFirstChild("RightShoulder")
local hand = ch:FindFirstChild("RightHand")
local out = {}
local base = joint.Transform
local p0 = hand.Position
local Swing = require(game:GetService("ReplicatedStorage").Shared.PickaxeSwing)
Swing.play(ch, "swing", function() end)
for i = 1, 10 do
	task.wait(0.1)
	local t = joint.Transform
	table.insert(out, string.format("pitch=%5.1f hand=%.2f lookDelta=%.3f", tonumber(ch:GetAttribute("HG_ArmPitch")) or 0,
		(hand.Position - p0).Magnitude, (t.LookVector - base.LookVector).Magnitude))
end
table.insert(out, "same instance=" .. tostring(joint == upper:FindFirstChild("RightShoulder")))
table.insert(out, "transform now=" .. tostring(joint.Transform))
return table.concat(out, "\n")
