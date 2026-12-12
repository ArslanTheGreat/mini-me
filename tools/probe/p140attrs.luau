local ch = game.Players.LocalPlayer.Character
local out = {}
for _, a in ipairs(ch:GetAttributes()) do
	if a:find("HG_") then table.insert(out, string.format("%s=%s", a, tostring(ch:GetAttribute(a)))) end
end
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper and upper:FindFirstChild("RightShoulder")
table.insert(out, "joint=" .. tostring(joint and joint.ClassName))
table.insert(out, "transform=" .. tostring(joint and joint.Transform))
local hand = ch:FindFirstChild("RightHand")
table.insert(out, "hand=" .. tostring(hand and hand.Position))
return table.concat(out, "\n")
