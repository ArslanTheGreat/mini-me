-- Pass 146 proof, fourth run: the four owner kinds, one loop each, in one Play session.
local Players = game:GetService("Players")
local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
local char = plr.Character or plr.CharacterAdded:Wait()
local hrp = char:WaitForChild("HumanoidRootPart")
local CreatureLife = require(game:GetService("ServerScriptService").BetaServer.CreatureLife)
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

-- the sand skitter has no model in BETA: one clone of the crab, marked with the owner's kind, before the
-- 20 s re-collect so the loop adopts it
if not workspace:FindFirstChild("SandSkitter_stand_in") then
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") == "CaveCrab" and d.Name ~= "SandSkitter_stand_in" then
			local clone = d:Clone()
			clone.Name = "SandSkitter_stand_in"
			clone:SetAttribute("Kind", "sand skitter")
			clone:SetAttribute("HG_Kind", nil)
			local _, size = clone:GetBoundingBox()
			clone:PivotTo(CFrame.new(4038, 3 + size.Y / 2, 828))
			clone.Parent = workspace
			local _, rowName = CreatureLife.kindOf(clone)
			say("stand-in from " .. d.Name .. ", kindOf says " .. tostring(rowName))
			break
		end
	end
end

for _ = 1, 45 do
	local found = nil
	for _, m in ipairs(herd()) do
		if m:GetAttribute("HG_Kind") == "SandSkitter" then
			found = m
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
	say(string.format("  %s kind=%s range=%s area=%.2f", m.Name, tostring(m:GetAttribute("HG_Kind")),
		tostring(m:GetAttribute("HG_Range")), m:GetAttribute("HG_Area") or -1))
end

-- one body of each owner kind: a walk, then a flee at 6.5 studs, then the body's own area
for _, kind in ipairs({ "LanternMoth", "CaveCrab", "SandSkitter", "GeodeGrub" }) do
	local body = nil
	for _, m in ipairs(herd()) do
		if m:GetAttribute("HG_Kind") == kind then
			body = m
			break
		end
	end
	if not body then
		say(kind .. ": no body")
	else
		local walk0 = body:GetAttribute("HG_Walk") or 0
		task.wait(2)
		local walk = (body:GetAttribute("HG_Walk") or 0) - walk0
		local at = body:GetPivot().Position
		hrp.CFrame = CFrame.new(at + Vector3.new(6.5, 0, 0))
		local fled0 = body:GetAttribute("HG_Fled") or 0
		local worst = 0
		for _ = 1, 14 do
			task.wait(0.1)
			local area = body:GetAttribute("HG_Area") or 0
			if area > worst then
				worst = area
			end
		end
		say(string.format("%s (%s): walk +%.2f studs in 2 s, fled +%d at 6.5 studs, area %.2f of range %s",
			kind, body.Name, walk, (body:GetAttribute("HG_Fled") or 0) - fled0, worst,
			tostring(body:GetAttribute("HG_Range"))))
	end
end

-- every body for 3 s against its own area and the nearest seam
local worstArea, worstName = 0, ""
local closest, closestName = 999, ""
for _ = 1, 15 do
	for _, m in ipairs(herd()) do
		local range = m:GetAttribute("HG_Range") or 1
		local area = m:GetAttribute("HG_Area") or 0
		local due = if range > 0 then area - range else 0
		if due > worstArea then
			worstArea, worstName = due, string.format("%s %.2f of %.0f", m:GetAttribute("HG_Kind"), area, range)
		end
		local at = m:GetPivot().Position
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:GetAttribute("SeamTier") and (d:IsA("BasePart") or d:IsA("Model")) then
				local spot = if d:IsA("BasePart") then d.Position else d:GetPivot().Position
				local gap = flat(spot, at)
				if gap < closest then
					closest, closestName = gap, tostring(m:GetAttribute("HG_Kind"))
				end
			end
		end
	end
	task.wait(0.2)
end
say(string.format("area over 3 s: worst body over its range by %.2f (%s)", worstArea, worstName))
say(string.format("seam over 3 s: closest body %.2f studs (%s), clearance 4", closest, closestName))
say(string.format("player: HG_Kind=%s walkSpeed=%s", tostring(char:GetAttribute("HG_Kind")),
	tostring(char:FindFirstChildOfClass("Humanoid").WalkSpeed)))
return table.concat(out, "\n")
