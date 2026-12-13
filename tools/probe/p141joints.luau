local lion = workspace:FindFirstChild("Mundane_Lion", true)
if not lion then return "no lion" end
local out = {}
for _, d in ipairs(lion:GetDescendants()) do
	if d.ClassName == "AnimationConstraint" then
		local ac = d :: any
		table.insert(out, string.format("%s: Part0=%s Part1=%s A0=%s A1=%s kine=%s", d.Name,
			tostring(ac.Part0 and ac.Part0.Name), tostring(ac.Part1 and ac.Part1.Name),
			tostring(ac.Attachment0 and ac.Attachment0.Name), tostring(ac.Attachment1 and ac.Attachment1.Name),
			tostring(ac.IsKinematic)))
	end
end
local hum = lion:FindFirstChildOfClass("Humanoid")
if hum then
	table.insert(out, string.format("humanoid: state=%s walk=%s jump=%s rootPart=%s seated=%s", tostring(hum:GetState()),
		tostring(hum.WalkSpeed), tostring(hum.JumpPower), tostring(hum.RootPart and hum.RootPart.Name), tostring(hum.SeatPart)))
	table.insert(out, "humanoid.EvaluateStateMachine=" .. tostring(hum.EvaluateStateMachine))
end
local welds = 0
for _, d in ipairs(lion:GetDescendants()) do
	if d:IsA("WeldConstraint") or d:IsA("Weld") then welds += 1 end
end
table.insert(out, "welds=" .. welds)
local root = lion:FindFirstChild("HumanoidRootPart")
local torso = lion:FindFirstChild("LowerTorso")
table.insert(out, string.format("root anchored=%s massless=%s, torso anchored=%s massless=%s",
	tostring(root.Anchored), tostring(root.Massless), tostring(torso.Anchored), tostring(torso.Massless)))
local ok, err = pcall(function()
	root.Anchored = true
	root.CFrame = root.CFrame + Vector3.new(3, 0, 0)
end)
task.wait(0.5)
table.insert(out, string.format("root move ok=%s err=%s root->torso %.2f", tostring(ok), tostring(err),
	(root.Position - torso.Position).Magnitude))
return table.concat(out, "\n")
