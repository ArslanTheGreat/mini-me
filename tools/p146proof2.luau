-- Pass 146 proof, second run: the area numbers under a flee, and a cut on a node graded III and one graded V.
local Players = game:GetService("Players")
local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
local char = plr.Character or plr.CharacterAdded:Wait()
local hrp = char:WaitForChild("HumanoidRootPart")
local out = {}
local function say(s)
	table.insert(out, s)
end
local function flat(a, b)
	return Vector2.new(a.X - b.X, a.Z - b.Z).Magnitude
end

-- who is where, against its own home
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("Model") and d:GetAttribute("HG_Kind") then
		local pivot = d:GetPivot().Position
		local home = d:GetAttribute("HG_Home") or pivot
		say(string.format("%s kind=%s home=%.2f,%.2f pivot=%.2f,%.2f |pivot-home|=%.2f area=%.2f range=%s",
			d.Name, tostring(d:GetAttribute("HG_Kind")), home.X, home.Z, pivot.X, pivot.Z,
			flat(home, pivot), d:GetAttribute("HG_Area") or -1, tostring(d:GetAttribute("HG_Range"))))
	end
end

-- one flee, sampled every 0.1 s, on the grub
local grub = nil
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("Model") and d:GetAttribute("HG_Kind") == "GeodeGrub" then
		grub = d
		break
	end
end
if grub then
	local at = grub:GetPivot().Position
	hrp.CFrame = CFrame.new(at + Vector3.new(6.5, 0, 0))
	local samples = {}
	for i = 1, 15 do
		task.wait(0.1)
		table.insert(samples, string.format("%.2f", grub:GetAttribute("HG_Area") or -1))
	end
	say("grub area every 0.1 s after a 6.5 stud player: " .. table.concat(samples, " "))
	say(string.format("grub fled=%s range=%s", tostring(grub:GetAttribute("HG_Fled")), tostring(grub:GetAttribute("HG_Range"))))
end

-- the rigs again: six nodes each, and the cut lands on the letter the node wears
local OreNodes = require(game:GetService("ServerScriptService").BetaServer.OreNodes)
local PhysicalMining = require(game:GetService("ServerScriptService").BetaServer.PhysicalMining)
local LETTERS = { "I", "II", "III", "IV", "V", "III" }
local function rig(mapName, x)
	local folder = Instance.new("Folder")
	folder.Name = "HG_Ore_" .. mapName
	folder.Parent = workspace
	for index, letter in ipairs(LETTERS) do
		local model = Instance.new("Model")
		model.Name = string.format("HG_Ore_%s_%02d", mapName, index)
		model.Parent = folder
		local part = Instance.new("Part")
		part.Name = "Ore"
		part.Size = Vector3.new(2, 2, 2)
		part.Anchored = true
		part.CanCollide = false
		part.Transparency = 0.2
		part.CFrame = CFrame.new(x, 4, 860 + index * 3)
		part.Parent = model
		model.PrimaryPart = part
		model:SetAttribute("Grade", letter)
		model:SetAttribute("DamageStage", 0)
	end
	return folder
end
local w02 = rig("W02", 4090)
local w03 = rig("W03", 4106)
for _, row in ipairs(OreNodes.start()) do
	say(string.format("rig %s: %d nodes, grades %s, six=%s", row.map, row.count,
		table.concat(row.letters, ", "), tostring(row.six)))
end

local tool = Instance.new("Tool")
tool.Name = "HG_Pickaxe"
tool.CanBeDropped = false
tool:SetAttribute("ToolId", "pickaxe")
tool.Parent = char
task.wait(0.5)

local function cut(folder, which)
	local nodes = folder:GetChildren()
	local node = nodes[which]
	local at = node.PrimaryPart.Position
	hrp.CFrame = CFrame.new(at + Vector3.new(0, 1, -8), at)
	task.wait(0.3)
	for _ = 1, 10 do
		PhysicalMining.strike(plr, (at - hrp.Position).Unit)
		task.wait(0.6)
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d.Name == "GemCore" and d:GetAttribute("GradeName") then
				local line = string.format("cut %s node %d grade %s -> core GradeName %s (Grade %s)",
					folder.Name, which, tostring(node:GetAttribute("Grade")),
					tostring(d:GetAttribute("GradeName")), tostring(d:GetAttribute("Grade")))
				d:Destroy()
				return line
			end
		end
	end
	return "cut " .. folder.Name .. " node " .. which .. ": no core"
end
say(cut(w02, 3))
say(cut(w03, 5))

for _, folder in ipairs({ w02, w03 }) do
	folder:Destroy()
end
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") and d.Name == "GemCore" then
		d:Destroy()
	end
end
say("rigs removed; HG_Ore_ folders left: " .. tostring(#OreNodes.folders()))
return table.concat(out, "\n")
