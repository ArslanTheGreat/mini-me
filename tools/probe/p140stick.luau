local ch = game.Players.LocalPlayer.Character
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper:FindFirstChild("RightShoulder")
local animator = ch.Humanoid:FindFirstChildOfClass("Animator")
local out = {}
local base = joint.Transform
local target = base * CFrame.Angles(math.rad(-70), 0, 0)
local function trial(label, cf)
	joint.Transform = cf
	table.insert(out, label .. " immediate=" .. tostring((joint.Transform.Position - cf.Position).Magnitude < 1e-6 and (joint.Transform.LookVector - cf.LookVector).Magnitude < 1e-6))
	task.wait(0.12)
	table.insert(out, label .. " after120ms=" .. tostring((joint.Transform.LookVector - cf.LookVector).Magnitude < 1e-6))
end
trial("A", target)
local tracks = animator and animator:GetPlayingAnimationTracks() or {}
local names = {}
for _, t in ipairs(tracks) do
	table.insert(names, t.Name .. "/" .. tostring(t.Priority) .. "/w" .. string.format("%.2f", t.WeightCurrent))
	t:Stop()
end
table.insert(out, "tracks=" .. table.concat(names, ","))
task.wait(0.25)
trial("B", target)
joint.IsKinematic = false
trial("C", target)
joint.IsKinematic = true
joint.Transform = base
return table.concat(out, "\n")
