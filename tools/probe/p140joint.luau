-- pass 140: the right arm joint, and whether a Transform write moves the hand
local Players = game:GetService("Players")
local pl = Players:GetPlayers()[1] or Players.LocalPlayer
local ch = pl and pl.Character
if not ch then
	return "no character"
end
local out = {}
local upper = ch:FindFirstChild("RightUpperArm")
local hand = ch:FindFirstChild("RightHand")
if upper then
	for _, d in ipairs(upper:GetChildren()) do
		table.insert(out, "RightUpperArm child: " .. d.Name .. " " .. d.ClassName)
	end
end
if hand then
	for _, d in ipairs(hand:GetChildren()) do
		table.insert(out, "RightHand child: " .. d.Name .. " " .. d.ClassName)
	end
end
local joint = nil
for _, d in ipairs(ch:GetDescendants()) do
	if d.ClassName == "AnimationConstraint" and (d.Name:find("Shoulder") or d.Name:find("Arm")) then
		joint = d
		break
	end
end
table.insert(out, "joint=" .. tostring(joint and joint:GetFullName()))
if joint then
	local ac = joint :: any
	local props = {}
	for _, key in ipairs({ "Transform", "IsKinematic", "Enabled", "Part0", "Part1", "Attachment0", "Attachment1" }) do
		local ok, value = pcall(function()
			return ac[key]
		end)
		table.insert(props, string.format("%s=%s", key, if ok then tostring(value) else "ERR"))
	end
	table.insert(out, "  " .. table.concat(props, " "))
end
if hand and joint then
	local before = (hand :: BasePart).Position
	local ac = joint :: any
	local ok, err = pcall(function()
		ac.Transform = CFrame.Angles(math.rad(40), 0, 0)
	end)
	task.wait(0.15)
	local after = (hand :: BasePart).Position
	local readback = "?"
	pcall(function()
		readback = tostring(ac.Transform)
	end)
	table.insert(out, string.format("write ok=%s err=%s hand %.3f,%.3f,%.3f -> %.3f,%.3f,%.3f moved %.3f readback=%s",
		tostring(ok), tostring(err), before.X, before.Y, before.Z, after.X, after.Y, after.Z, (after - before).Magnitude, readback))
	pcall(function()
		ac.Transform = CFrame.new()
	end)
end
return table.concat(out, "\n")
