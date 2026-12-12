local rs = game:GetService("ReplicatedStorage")
local holder = rs:FindFirstChild("HG_TestLift")
if not holder then return "no id" end
local ch = game.Players.LocalPlayer.Character
local animator = ch.Humanoid:FindFirstChildOfClass("Animator")
local upper = ch.RightUpperArm
local hand = ch.RightHand
local function rel()
	local p = upper.CFrame:PointToObjectSpace(hand.Position)
	return string.format("%.2f,%.2f,%.2f", p.X, p.Y, p.Z)
end
local out = { "before=" .. rel() }
local anim = Instance.new("Animation")
anim.AnimationId = holder.Value
local track = animator:LoadAnimation(anim)
track.Priority = Enum.AnimationPriority.Action
track.Looped = true
track:Play(0.05)
task.wait(1.3)
table.insert(out, string.format("playing=%s weight=%.2f time=%.2f len=%.2f", tostring(track.IsPlaying), track.WeightCurrent, track.TimePosition, track.Length))
table.insert(out, "during=" .. rel())
track:Stop(0.1)
task.wait(0.6)
table.insert(out, "after=" .. rel())
return table.concat(out, "\n")
