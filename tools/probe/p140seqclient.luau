local rs = game:GetService("ReplicatedStorage")
local holder = rs:WaitForChild("HG_TestLift", 10)
if not holder then return "no id" end
local ch = game.Players.LocalPlayer.Character
local animator = ch.Humanoid:FindFirstChildOfClass("Animator")
local anim = Instance.new("Animation")
anim.AnimationId = holder.Value
local ok, track = pcall(function() return animator:LoadAnimation(anim) end)
if not ok then return "load failed: " .. tostring(track) end
track.Priority = Enum.AnimationPriority.Action
track.Looped = false
track:Play(0.05)
task.wait(0.6)
local joint = ch.RightUpperArm.RightShoulder
return string.format("play ok len=%.2f transform=%s", track.Length, tostring(joint.Transform))
