local provider = game:GetService("KeyframeSequenceProvider")
local seq = Instance.new("KeyframeSequence")
seq.Name = "HG_TestLift"
seq.Loop = true
seq.Priority = Enum.AnimationPriority.Action
local function key(t, deg)
	local kf = Instance.new("Keyframe")
	kf.Time = t
	local pose = Instance.new("Pose")
	pose.Name = "RightUpperArm"
	pose.CFrame = CFrame.Angles(math.rad(deg), 0, 0)
	pose.Weight = 1
	pose.Parent = kf
	kf.Parent = seq
end
key(0, 0)
key(0.2, -70)
key(3.0, -70)
key(3.2, 0)
local ok, id = pcall(function() return provider:RegisterKeyframeSequence(seq) end)
if not ok then return "register failed: " .. tostring(id) end
local holder = game:GetService("ReplicatedStorage"):FindFirstChild("HG_TestLift")
if not holder then
	holder = Instance.new("StringValue")
	holder.Name = "HG_TestLift"
	holder.Parent = game:GetService("ReplicatedStorage")
end
holder.Value = id
return "registered " .. tostring(id)
