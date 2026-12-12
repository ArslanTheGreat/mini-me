-- pass 140: what the right arm is actually jointed with
local Players = game:GetService("Players")
local pl = Players:GetPlayers()[1]
local ch = pl and pl.Character
if not ch then
	return "no character"
end
local out = {}
local function dump(inst, depth)
	for _, d in ipairs(inst:GetChildren()) do
		if d:IsA("JointInstance") or d.ClassName == "AnimationConstraint" or d:IsA("Motor6D") or d:IsA("Weld") or d:IsA("Motor") then
			table.insert(out, string.format("%s%s (%s) part0=%s part1=%s", string.rep("  ", depth), d:GetFullName(),
				d.ClassName,
				(d :: any).Part0 and (d :: any).Part0.Name or "-",
				(d :: any).Part1 and (d :: any).Part1.Name or "-"))
			if d.ClassName == "AnimationConstraint" then
				local ac = d :: any
				table.insert(out, string.format("%s  Transform=%s IsKinematic=%s", string.rep("  ", depth), tostring(ac.Transform), tostring(ac.IsKinematic)))
			end
		end
	end
end
dump(ch, 0)
local torso = ch:FindFirstChild("UpperTorso") or ch:FindFirstChild("Torso")
local upper = ch:FindFirstChild("RightUpperArm")
local hand = ch:FindFirstChild("RightHand")
table.insert(out, string.format("torso=%s upper=%s hand=%s", tostring(torso and torso.ClassName), tostring(upper and upper.ClassName), tostring(hand and hand.ClassName)))
if torso and upper then
	table.insert(out, "torso children joints: ")
	for _, d in ipairs(torso:GetChildren()) do
		table.insert(out, "  " .. d.Name .. " " .. d.ClassName)
	end
end
-- the humanoid and its animator
local hum = ch:FindFirstChildOfClass("Humanoid")
local anim = hum and hum:FindFirstChildOfClass("Animator")
table.insert(out, "humanoid=" .. tostring(hum ~= nil) .. " animator=" .. tostring(anim ~= nil) .. " rig=" .. tostring(hum and hum.RigType))
-- the animate script
local animate = ch:FindFirstChild("Animate")
table.insert(out, "Animate=" .. tostring(animate and animate.ClassName))
return table.concat(out, "\n")
