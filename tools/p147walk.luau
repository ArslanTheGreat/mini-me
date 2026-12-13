-- Pass 147: talking stops the walk, and the speed comes back.
local plr = game:GetService("Players").LocalPlayer
local char = plr.Character or plr.CharacterAdded:Wait()
local hrp = char:WaitForChild("HumanoidRootPart")
local hum = char:WaitForChild("Humanoid")
local shop = workspace:FindFirstChild("Person_shopkeeper", true)
local prompt = shop and shop:FindFirstChild("HG_TalkPrompt")
if not prompt then return "no prompt" end
local at = shop:GetPivot().Position
hrp.CFrame = CFrame.new(at + Vector3.new(0, 0, 4), at)
task.wait(1.0)
local gui = plr.PlayerGui:FindFirstChild("HG_TalkScreen")
local box = gui and gui:FindFirstChild("HG_TalkBox")
local function press()
	prompt:InputHoldBegin()
	task.wait(0.2)
	prompt:InputHoldEnd()
	task.wait(0.7)
end
if box and box.Visible then press() end -- close anything left open, so the first read is a fresh walk
task.wait(0.3)
local before = hum.WalkSpeed
press()
local talking, opened = hum.WalkSpeed, box and box.Visible
press()
task.wait(0.4)
return string.format("walk before %d, while talking %d (box open %s), after closing %d (box open %s)",
	before, talking, tostring(opened), hum.WalkSpeed, tostring(box and box.Visible))
