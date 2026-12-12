local RunService = game:GetService("RunService")
local ch = game.Players.LocalPlayer.Character
local upper = ch:FindFirstChild("RightUpperArm")
local joint = upper and upper:FindFirstChild("RightShoulder")
local hand = ch:FindFirstChild("RightHand")
if not joint or not hand then return "no joint/hand" end
local out = {}
local base = joint.Transform
table.insert(out, string.format("base=%s kine=%s enabled=%s", tostring(base), tostring(joint.IsKinematic), tostring(joint.Enabled)))
local animator = ch.Humanoid:FindFirstChildOfClass("Animator")
if animator then
	local names = {}
	for _, t in ipairs(animator:GetPlayingAnimationTracks()) do
		table.insert(names, string.format("%s w=%.2f p=%s", t.Name, t.WeightCurrent, tostring(t.Priority)))
	end
	table.insert(out, "tracks: " .. table.concat(names, " | "))
end
local target = base * CFrame.Angles(math.rad(-70), 0, 0)
local function trial(label, signal)
	local p0 = hand.Position
	local writes, maxMove, diff = 0, 0, 0
	local conn
	conn = signal:Connect(function()
		pcall(function() joint.Transform = target end)
		local rb = joint.Transform
		diff = math.max(diff, (rb.LookVector - target.LookVector).Magnitude)
		maxMove = math.max(maxMove, (hand.Position - p0).Magnitude)
		writes += 1
	end)
	task.wait(1.0)
	conn:Disconnect()
	task.wait(0.15)
	local back = (hand.Position - p0).Magnitude
	table.insert(out, string.format("%s writes=%d handMove=%.3f readbackDiff=%.3f handAfter=%.3f", label, writes, maxMove, diff, back))
	pcall(function() joint.Transform = base end)
	task.wait(0.2)
end
trial("RenderStepped", RunService.RenderStepped)
trial("PreSimulation", RunService.PreSimulation)
trial("PostSimulation", RunService.PostSimulation)
trial("Heartbeat", RunService.Heartbeat)
-- the part itself: can a client turn the limb and does the joint pull it back
local p1 = hand.Position
pcall(function() upper.CFrame = upper.CFrame * CFrame.Angles(0, 0, math.rad(-60)) end)
task.wait(0.1)
table.insert(out, string.format("part CFrame write: hand moved %.3f", (hand.Position - p1).Magnitude))
return table.concat(out, "\n")
