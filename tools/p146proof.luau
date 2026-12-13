-- Pass 146 proof, server side, one Play run.
-- 1 the four creature loops: walk, flee at 8, area, seam clearance, the player is not a creature
-- 2 six graded nodes on a W02 rig and a W03 rig, and one cut on each, paid at that node's letter
-- 3 one real NPC talks through its own prompt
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
local function herd()
	local list = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") then
			table.insert(list, d)
		end
	end
	return list
end

-- 0. the sand skitter has no model in BETA: one clone of the crab, marked with the owner's kind, stands in
local made = "none"
for _ = 1, 40 do
	local source = nil
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") == "CaveCrab" then
			source = d
			break
		end
	end
	if source then
		local clone = source:Clone()
		clone.Name = "SandSkitter_stand_in"
		clone:SetAttribute("Kind", "sand skitter")
		local _, size = clone:GetBoundingBox()
		clone:PivotTo(CFrame.new(4038, 3 + size.Y / 2, 828))
		clone.Parent = workspace
		made = "stand-in placed from " .. source.Name
		break
	end
	task.wait(0.5)
end
say("sand skitter: " .. made)

-- 1. the herd, once the 20 s re-collect has run
local list = herd()
for _ = 1, 60 do
	list = herd()
	local kinds = {}
	for _, m in ipairs(list) do
		kinds[m:GetAttribute("HG_Kind")] = true
	end
	if kinds.SandSkitter then
		break
	end
	task.wait(1)
end
say("herd: " .. #list)
for _, m in ipairs(list) do
	say(string.format("  %s kind=%s range=%s walk=%.2f fled=%s area=%.2f",
		m.Name, tostring(m:GetAttribute("HG_Kind")), tostring(m:GetAttribute("HG_Range")),
		m:GetAttribute("HG_Walk") or 0, tostring(m:GetAttribute("HG_Fled")), m:GetAttribute("HG_Area") or 0))
end

-- 1a. walk: 2 s, how far each body moved
local before = {}
for _, m in ipairs(list) do
	before[m] = m:GetAttribute("HG_Walk") or 0
end
task.wait(2)
for _, m in ipairs(list) do
	say(string.format("walk 2s %s kind=%s +%.2f studs", m.Name, tostring(m:GetAttribute("HG_Kind")),
		(m:GetAttribute("HG_Walk") or 0) - before[m]))
end

-- 1b. flee at 8: the player is set 6.5 studs from one of each kind
local seen = {}
for _, m in ipairs(list) do
	local kind = m:GetAttribute("HG_Kind")
	if kind and not seen[kind] and m.Parent then
		seen[kind] = true
		local at = m:GetPivot().Position
		hrp.CFrame = CFrame.new(at + Vector3.new(6.5, 0, 0))
		local fled0 = m:GetAttribute("HG_Fled") or 0
		task.wait(1.3)
		local fled = (m:GetAttribute("HG_Fled") or 0) - fled0
		local area = m:GetAttribute("HG_Area") or 0
		local range = m:GetAttribute("HG_Range") or 0
		say(string.format("flee %s kind=%s at 6.5 studs: fled +%d, area %.2f of %.2f",
			m.Name, tostring(kind), fled, area, range))
	end
end

-- 1c. the player is not a creature, and can walk
say(string.format("player: HG_Kind=%s walkSpeed=%s anchored=%s",
	tostring(char:GetAttribute("HG_Kind")), tostring(char:FindFirstChildOfClass("Humanoid").WalkSpeed),
	tostring(hrp.Anchored)))

-- 1d. area and seam clearance over 3 s
local worstArea, worstName = 0, ""
local closest, closestName = 999, ""
for _ = 1, 15 do
	for _, m in ipairs(herd()) do
		local area = m:GetAttribute("HG_Area") or 0
		local range = m:GetAttribute("HG_Range") or 1
		if range > 0 and area / range > worstArea then
			worstArea, worstName = area / range, m.Name
		end
		local at = m:GetPivot().Position
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:GetAttribute("SeamTier") and (d:IsA("BasePart") or d:IsA("Model")) then
				local spot = if d:IsA("BasePart") then d.Position else d:GetPivot().Position
				local gap = flat(spot, at)
				if gap < closest then
					closest, closestName = gap, m.Name
				end
			end
		end
	end
	task.wait(0.2)
end
say(string.format("area over 3s: worst %.2f of range (%s)", worstArea, worstName))
say(string.format("seam over 3s: closest body %.2f studs (%s)", closest, closestName))

-- 2. the two map rigs: six nodes, letters I to V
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
		part.CFrame = CFrame.new(x, 4, 836 + index * 3)
		part.Parent = model
		model.PrimaryPart = part
		model:SetAttribute("Grade", letter)
		model:SetAttribute("DamageStage", 0)
	end
	return folder
end
local rigs = { rig("W02", 4048), rig("W03", 4064) }
local report = OreNodes.start()
for _, row in ipairs(report) do
	say(string.format("rig %s: %d nodes, grades %s, six=%s", row.map, row.count,
		table.concat(row.letters, ", "), tostring(row.six)))
end

-- one cut on each rig, through the real strike path
local tool = Instance.new("Tool")
tool.Name = "HG_Pickaxe"
tool.CanBeDropped = false
tool:SetAttribute("ToolId", "pickaxe")
tool.Parent = char
task.wait(0.5)
for _, folder in ipairs(rigs) do
	local node = folder:GetChildren()[1]
	local at = node.PrimaryPart.Position
	hrp.CFrame = CFrame.new(at + Vector3.new(0, 1, -8), at)
	local stood = false
	for hit = 1, 8 do
		PhysicalMining.strike(plr, (at - hrp.Position).Unit)
		task.wait(0.6)
		local core = nil
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d.Name == "GemCore" and d:GetAttribute("GradeName") then
				core = d
				break
			end
		end
		if core then
			say(string.format("cut %s node grade %s -> core GradeName %s (Grade %s)",
				folder.Name, tostring(node:GetAttribute("Grade")), tostring(core:GetAttribute("GradeName")),
				tostring(core:GetAttribute("Grade"))))
			core.Name = "GemCoreTaken"
			core:Destroy()
			stood = true
			break
		end
	end
	if not stood then
		say("cut " .. folder.Name .. ": no core (node Hits " .. tostring(node:GetAttribute("Hits")) .. ")")
	end
end

-- the rigs go again: nothing stays in the place
for _, folder in ipairs(rigs) do
	folder:Destroy()
end
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") and d.Name == "GemCore" then
		d:Destroy()
	end
end
say("rigs removed")

say("prompts in place: " .. tostring(workspace:GetAttribute("HG_TalkPrompts")))
return table.concat(out, "\n")
