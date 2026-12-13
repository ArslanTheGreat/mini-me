local lion = workspace:FindFirstChild("Mundane_Lion", true)
local root = lion:FindFirstChild("HumanoidRootPart")
local torso = lion:FindFirstChild("LowerTorso")
local head = lion:FindFirstChild("Head")
local foot = lion:FindFirstChild("LeftFoot")
local hum = lion:FindFirstChildOfClass("Humanoid")
local out = {}
local start = { root = root.Position, torso = torso.Position, head = head.Position, foot = foot.Position }
-- the humanoid is a prop's passenger here: stop it moving the rig
hum.EvaluateStateMachine = false
hum.WalkSpeed = 0
local ac = lion:FindFirstChild("Root", true)
local c0, c1 = ac.Attachment0.CFrame, ac.Attachment1.CFrame
ac.Enabled = false
local motor = Instance.new("Motor6D")
motor.Name = "RootDrive"
motor.Part0 = root
motor.Part1 = torso
motor.C0 = c0
motor.C1 = c1
motor.Parent = root
root.Anchored = true
task.wait(0.2)
root.CFrame = root.CFrame + Vector3.new(3, 0, 0)
task.wait(0.6)
table.insert(out, string.format("motor root drive +3: root %.2f torso %.2f head %.2f foot %.2f",
	(root.Position - start.root).Magnitude, (torso.Position - start.torso).Magnitude,
	(head.Position - start.head).Magnitude, (foot.Position - start.foot).Magnitude))
root.CFrame = root.CFrame + Vector3.new(-3, 0, 0)
task.wait(0.3)
table.insert(out, string.format("back: root error %.2f torso error %.2f", (root.Position - start.root).Magnitude,
	(torso.Position - start.torso).Magnitude))
return table.concat(out, "\n")
