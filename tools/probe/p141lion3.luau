local lion = workspace:FindFirstChild("Mundane_Lion", true)
if not lion then return "no lion" end
local root = lion:FindFirstChild("HumanoidRootPart")
local hum = lion:FindFirstChildOfClass("Humanoid")
local torso = lion:FindFirstChild("UpperTorso")
local out = {}
local before = lion:GetPivot().Position
-- test 1: an anchored root, moved 3 studs in world X
root.Anchored = true
task.wait(0.2)
root.CFrame = root.CFrame + Vector3.new(3, 0, 0)
task.wait(0.4)
table.insert(out, string.format("anchor+move: root moved %.2f, torso moved %.2f", (root.Position - before).Magnitude,
	(torso.Position - before).Magnitude))
root.Anchored = false
root.CFrame = CFrame.new(before) * lion:GetPivot().Rotation
task.wait(0.3)
-- test 2: the Humanoid walks it
local startPos = lion:GetPivot().Position
hum.WalkSpeed = 6
local goal = startPos + Vector3.new(0, 0, 8)
hum:MoveTo(goal)
task.wait(2.0)
local nowPos = lion:GetPivot().Position
table.insert(out, string.format("MoveTo 8 studs for 2 s: moved %.2f, state=%s, hip=%s", (nowPos - startPos).Magnitude,
	tostring(hum:GetState()), tostring(hum.HipHeight)))
table.insert(out, string.format("torso followed by %.2f", (torso.Position - nowPos).Magnitude))
return table.concat(out, "\n")
