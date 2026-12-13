-- Pass 146 proof, final run: the four owner kinds, one loop, one Play session. The stand-in for the sand
-- skitter is already in the herd from `p146standin.luau`.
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
		-- a walk of 2 s
		local walk0 = body:GetAttribute("HG_Walk") or 0
		task.wait(2)
		local walked = (body:GetAttribute("HG_Walk") or 0) - walk0
		-- a flee at 6.5 studs, tried up to 3 times: the character can land off the ledge it is put on
		local fled, worst, near = 0, 0, 99
		for _ = 1, 3 do
			local at = body:GetPivot().Position
			hrp.CFrame = CFrame.new(at + Vector3.new(6.5, 1, 0))
			task.wait(0.4)
			local d0 = (hrp.Position - body:GetPivot().Position).Magnitude
			if d0 < 8 then
				near = d0
				local fled0 = body:GetAttribute("HG_Fled") or 0
				for _ = 1, 10 do
					task.wait(0.1)
					local area = body:GetAttribute("HG_Area") or 0
					if area > worst then
						worst = area
					end
				end
				fled = (body:GetAttribute("HG_Fled") or 0) - fled0
				if fled > 0 then
					break
				end
			end
		end
		say(string.format("%s (%s): walk +%.2f studs in 2 s, fled +%d at %.2f studs, worst area %.2f of range %s",
			kind, body.Name, walked, fled, near, worst, tostring(body:GetAttribute("HG_Range"))))
	end
end

-- 3 s of every body, against its own area and the nearest seam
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
