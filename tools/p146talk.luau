-- Pass 146 proof, client side: a real NPC's own prompt is pressed, and the talk box is measured.
local Players = game:GetService("Players")
local plr = Players.LocalPlayer
local char = plr.Character or plr.CharacterAdded:Wait()
local hrp = char:WaitForChild("HumanoidRootPart")
local out = {}
local function say(s) table.insert(out, s) end

local shop = workspace:FindFirstChild("Person_shopkeeper", true)
local prompt = shop and shop:FindFirstChild("HG_TalkPrompt")
if not prompt then
	return "no prompt on the shopkeeper"
end
local at = shop:GetPivot().Position
hrp.CFrame = CFrame.new(at + Vector3.new(0, 0, 4), at)
task.wait(1.0)
say("distance to shopkeeper: " .. string.format("%.2f", (hrp.Position - at).Magnitude))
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
local line = box:FindFirstChild("Line")
say(string.format("box visible=%s rect=%s clear=%s who='%s' line='%s' lines=%s",
	tostring(box.Visible), tostring(box:GetAttribute("TalkRect")), tostring(box:GetAttribute("TalkClear")),
	tostring(who and who.Text), tostring(line and line.Text), tostring(box:GetAttribute("TalkLines"))))
say(string.format("box pixels: x=%d y=%d w=%d h=%d screen=%dx%d",
	box.AbsolutePosition.X, box.AbsolutePosition.Y, box.AbsoluteSize.X, box.AbsoluteSize.Y,
	workspace.CurrentCamera.ViewportSize.X, workspace.CurrentCamera.ViewportSize.Y))
for _, name in ipairs({ "HG_Bag", "HG_Gems", "HG_Shop" }) do
	local panel = plr.PlayerGui:FindFirstChild(name)
	if panel then
		for _, child in ipairs(panel:GetDescendants()) do
			if child:IsA("GuiObject") and child.Visible and child.AbsoluteSize.Y > 200 then
				say(string.format("%s panel open at %d,%d %dx%d", name, child.AbsolutePosition.X,
					child.AbsolutePosition.Y, child.AbsoluteSize.X, child.AbsoluteSize.Y))
			end
		end
	end
end
say("line letters: " .. #tostring(line and line.Text))
return table.concat(out, "\n")
