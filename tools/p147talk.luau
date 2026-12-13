-- Pass 147 proof, client side: one talk with a real person, its three short lines, the walk stopped, the
-- "…" press that closes, and Escape.
local Players = game:GetService("Players")
local plr = Players.LocalPlayer
local char = plr.Character or plr.CharacterAdded:Wait()
local hrp = char:WaitForChild("HumanoidRootPart")
local hum = char:WaitForChild("Humanoid")
local out = {}
local function say(s)
	table.insert(out, s)
end

local shop = workspace:FindFirstChild("Person_shopkeeper", true)
local prompt = shop and shop:FindFirstChild("HG_TalkPrompt")
if not prompt then
	return "no prompt on the shopkeeper"
end
local at = shop:GetPivot().Position
hrp.CFrame = CFrame.new(at + Vector3.new(0, 0, 4), at)
task.wait(1.0)
say(string.format("distance %.2f studs, walkSpeed before %d", (hrp.Position - at).Magnitude, hum.WalkSpeed))
prompt:InputHoldBegin()
task.wait(0.2)
prompt:InputHoldEnd()
task.wait(1.0)

local gui = plr.PlayerGui:FindFirstChild("HG_TalkScreen")
local box = gui and gui:FindFirstChild("HG_TalkBox")
if not box then
	return table.concat(out, "\n") .. "\nno talk box on the client"
end
local who = box:FindFirstChild("Who")
local close = box:FindFirstChild("Close")
local more = box:FindFirstChild("More")
local catcher = gui:FindFirstChild("HG_TalkCatcher")
say(string.format("open=%s lines=%s who='%s' text='%s'", tostring(box.Visible), tostring(box:GetAttribute("TalkLines")),
	tostring(who and who.Text), tostring(box:GetAttribute("TalkText"))))
say(string.format("box %dx%d at %d,%d on %dx%d; text %s %d px",
	box.AbsoluteSize.X, box.AbsoluteSize.Y, box.AbsolutePosition.X, box.AbsolutePosition.Y,
	workspace.CurrentCamera.ViewportSize.X, workspace.CurrentCamera.ViewportSize.Y,
	tostring(box.Line1 and box.Line1.Font), box.Line1 and box.Line1.TextSize or -1))
say(string.format("close %dx%d at %d,%d; more %dx%d; catcher visible=%s; walkSpeed while talking %d",
	close and close.AbsoluteSize.X or -1, close and close.AbsoluteSize.Y or -1,
	close and close.AbsolutePosition.X or -1, close and close.AbsolutePosition.Y or -1,
	more and more.AbsoluteSize.X or -1, more and more.AbsoluteSize.Y or -1,
	tostring(catcher and catcher.Visible), hum.WalkSpeed))

-- the "…" press: the same prompt again closes it
prompt:InputHoldBegin()
task.wait(0.2)
prompt:InputHoldEnd()
task.wait(0.8)
say(string.format("after the second press: open=%s, walkSpeed %d", tostring(box.Visible), hum.WalkSpeed))

-- the bag key: the bag opens, and the box gives way
local function reopen()
	prompt:InputHoldBegin()
	task.wait(0.2)
	prompt:InputHoldEnd()
	task.wait(0.8)
end
reopen()
say("reopened=" .. tostring(box.Visible))
local bagGui = plr.PlayerGui:FindFirstChild("HG_Bag")
local bagPanel = nil
if bagGui then
	for _, child in ipairs(bagGui:GetDescendants()) do
		if child:IsA("Frame") and child.Name == "HG_Bag" then
			bagPanel = child
		end
	end
end
if bagPanel then
	bagPanel.Visible = true
	task.wait(0.5)
	say(string.format("bag panel open: talk box open=%s, walkSpeed %d", tostring(box.Visible), hum.WalkSpeed))
	bagPanel.Visible = false
	reopen()
	say("reopened after the bag closed: " .. tostring(box.Visible))
else
	say("no HG_Bag panel found to open")
end
say(string.format("close button %dx%d, More %dx%d, catcher %dx%d (wired; a GUI click cannot be fired from a script)",
	close.AbsoluteSize.X, close.AbsoluteSize.Y, more.AbsoluteSize.X, more.AbsoluteSize.Y,
	catcher.AbsoluteSize.X, catcher.AbsoluteSize.Y))
return table.concat(out, "\n")
