-- Pass 146 proof, third run: the four loops with the new body guard, and the talk prompts in place.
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

-- the stand-in for the sand skitter, before the 20 s re-collect
if not workspace:FindFirstChild("SandSkitter_stand_in") then
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") == "CaveCrab" then
			local clone = d:Clone()
			clone.Name = "SandSkitter_stand_in"
			clone:SetAttribute("Kind", "sand skitter")
			local _, size = clone:GetBoundingBox()
			clone:PivotTo(CFrame.new(4038, 3 + size.Y / 2, 828))
			clone.Parent = workspace
			say("sand skitter stand-in placed from " .. d.Name)
			break
		end
	end
end

for _ = 1, 40 do
	local found = false
	for _, m in ipairs(herd()) do
		if m:GetAttribute("HG_Kind") == "SandSkitter" then
			found = true
		end
	end
	if found then
		break
	end
	task.wait(1)
end

local list = herd()
say("herd: " .. #list)
for _, m in ipairs(list) do
	say(string.format("  %s kind=%s range=%s area=%.2f walk=%.2f", m.Name, tostring(m:GetAttribute("HG_Kind")),
		tostring(m:GetAttribute("HG_Range")), m:GetAttribute("HG_Area") or -1, m:GetAttribute("HG_Walk") or 0))
end

-- a walk of 2 s for one body of each kind
local before = {}
for _, m in ipairs(list) do
	before[m] = m:GetAttribute("HG_Walk") or 0
end
task.wait(2)
local walked = {}
for _, m in ipairs(list) do
	local kind = m:GetAttribute("HG_Kind")
	if kind and not walked[kind] then
		walked[kind] = string.format("%s +%.2f studs in 2 s", kind, (m:GetAttribute("HG_Walk") or 0) - before[m])
	end
end
for _, kind in ipairs({ "LanternMoth", "CaveCrab", "SandSkitter", "GeodeGrub", "CaveBat" }) do
	if walked[kind] then
		say("walk " .. walked[kind])
	end
end

-- a flee at 6.5 studs, for one body of each kind, with the area sampled
for _, m in ipairs(list) do
	local kind = m:GetAttribute("HG_Kind")
	if kind and not walked["fled_" .. kind] then
		walked["fled_" .. kind] = true
		local at = m:GetPivot().Position
		hrp.CFrame = CFrame.new(at + Vector3.new(6.5, 0, 0))
		local fled0 = m:GetAttribute("HG_Fled") or 0
		local worst = 0
		for _ = 1, 13 do
			task.wait(0.1)
			local area = m:GetAttribute("HG_Area") or 0
			if area > worst then
				worst = area
			end
		end
		say(string.format("flee %s kind=%s: fled +%d, worst area %.2f of range %s",
			m.Name, tostring(kind), (m:GetAttribute("HG_Fled") or 0) - fled0, worst,
			tostring(m:GetAttribute("HG_Range"))))
	end
end

-- 4 s of every body, against its own area and the nearest seam
local worstArea, worstName = 0, ""
local closest, closestName = 999, ""
for _ = 1, 20 do
	for _, m in ipairs(herd()) do
		local range = m:GetAttribute("HG_Range") or 1
		local area = m:GetAttribute("HG_Area") or 0
		local due = if range > 0 then area - range else 0
		if due > worstArea then
			worstArea, worstName = due, m.Name .. " (" .. string.format("%.2f of %.0f", area, range) .. ")"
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
say(string.format("area over 4 s: worst body over its range by %.2f (%s)", worstArea, worstName))
say(string.format("seam over 4 s: closest body %.2f studs (%s), clearance 4", closest, closestName))
say(string.format("player: HG_Kind=%s walkSpeed=%s", tostring(char:GetAttribute("HG_Kind")),
	tostring(char:FindFirstChildOfClass("Humanoid").WalkSpeed)))
say("talk prompts on people: " .. tostring(workspace:GetAttribute("HG_TalkPrompts")))
return table.concat(out, "\n")
