local lion = workspace:FindFirstChild("Mundane_Lion", true)
if not lion then return "no lion" end
local root = lion:FindFirstChild("HumanoidRootPart")
local hum = lion:FindFirstChildOfClass("Humanoid")
local out = {}
local before = lion:GetPivot()
root.Anchored = true
task.wait(0.2)
root.CFrame = root.CFrame * CFrame.new(0, 0, 3)
task.wait(0.4)
local after = lion:GetPivot()
table.insert(out, string.format("anchored root, +3 studs: pivot moved %.2f, root moved %.2f, humanoid state=%s",
	(after.Position - before.Position).Magnitude, (root.Position - (before.Position + before.LookVector * 3)).Magnitude, tostring(hum and hum:GetState())))
root.CFrame = before
task.wait(0.2)
root.Anchored = false
table.insert(out, string.format("restored, pivot error %.2f", (lion:GetPivot().Position - before.Position).Magnitude))
return table.concat(out, "\n")
