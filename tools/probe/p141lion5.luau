local lion = workspace:FindFirstChild("Mundane_Lion", true)
local root = lion:FindFirstChild("HumanoidRootPart")
local torso = lion:FindFirstChild("LowerTorso")
local hum = lion:FindFirstChildOfClass("Humanoid")
local out = {}
table.insert(out, string.format("root anchored=%s drive=%s evalsm=%s walk=%s quiet=%s HG_Walk=%s",
	tostring(root.Anchored), tostring(root:FindFirstChild("RootDrive")), tostring(hum.EvaluateStateMachine),
	tostring(hum.WalkSpeed), tostring(lion:GetAttribute("HG_Quiet")), tostring(lion:GetAttribute("HG_Walk"))))
table.insert(out, string.format("pos=%.2f,%.2f,%.2f torso=%.2f,%.2f,%.2f", root.Position.X, root.Position.Y, root.Position.Z,
	torso.Position.X, torso.Position.Y, torso.Position.Z))
local before = root.Position
local ok, err = pcall(function()
	root.CFrame = root.CFrame + Vector3.new(4, 0, 0)
end)
task.wait(0.5)
table.insert(out, string.format("server write ok=%s err=%s moved %.2f pads=%s", tostring(ok), tostring(err),
	(root.Position - before).Magnitude, tostring(root.CFrame.Position)))
-- what does the client see?
return table.concat(out, "\n")
