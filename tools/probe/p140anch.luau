local ch = game.Players.LocalPlayer.Character
local out = {}
for _, name in ipairs({"HumanoidRootPart", "UpperTorso", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperArm"}) do
	local p = ch:FindFirstChild(name)
	if p then
		local joints = {}
		for _, j in ipairs(p:GetJoints()) do
			table.insert(joints, j.Name .. ":" .. j.ClassName .. (j:IsA("BaseConstraint") and (":en" .. tostring(j.Enabled)) or ""))
		end
		table.insert(out, string.format("%s anchored=%s massless=%s canCollide=%s root=%s joints=%s", name,
			tostring(p.Anchored), tostring(p.Massless), tostring(p.CanCollide), tostring(p:GetRootPart() and p:GetRootPart().Name),
			table.concat(joints, ",")))
	end
end
local hum = ch.Humanoid
table.insert(out, "humanoid state=" .. tostring(hum:GetState()) .. " health=" .. tostring(hum.Health) .. " platformStand=" .. tostring(hum.PlatformStand))
local animator = hum:FindFirstChildOfClass("Animator")
table.insert(out, "animator=" .. tostring(animator) .. " throttled=" .. tostring(animator and animator.EvaluationThrottled))
local animate = ch:FindFirstChild("Animate")
table.insert(out, "Animate=" .. tostring(animate and animate.ClassName) .. " enabled=" .. tostring(animate and animate.Enabled))
return table.concat(out, "\n")
