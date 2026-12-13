local lion = workspace:FindFirstChild("Mundane_Lion", true)
local root = lion:FindFirstChild("HumanoidRootPart")
local torso = lion:FindFirstChild("LowerTorso")
local out = {}
root.Anchored = false
task.wait(0.1)
local ok, err = pcall(function() root:SetNetworkOwner(nil) end)
table.insert(out, "SetNetworkOwner(nil) ok=" .. tostring(ok) .. " err=" .. tostring(err) .. " owner=" .. tostring(root:GetNetworkOwner()))
root.Anchored = true
task.wait(0.2)
local before = root.Position
root.CFrame = root.CFrame + Vector3.new(4, 0, 0)
task.wait(0.5)
table.insert(out, string.format("write +4: root moved %.2f, torso moved %.2f", (root.Position - before).Magnitude,
	(torso.Position - (before + Vector3.new(0, -0.77, 0))).Magnitude))
return table.concat(out, "\n")
