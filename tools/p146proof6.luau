-- Pass 146: the flee, measured with the player pinned 6.5 studs away for 3.5 s.
local Players = game:GetService("Players")
local plr = Players:GetPlayers()[1] or Players.PlayerAdded:Wait()
local char = plr.Character or plr.CharacterAdded:Wait()
local hrp = char:WaitForChild("HumanoidRootPart")
local out = {}
local function say(s) table.insert(out, s) end
local function herd()
	local list = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d:GetAttribute("HG_Kind") then table.insert(list, d) end
	end
	return list
end

for _, kind in ipairs({ "LanternMoth", "CaveCrab", "SandSkitter", "GeodeGrub" }) do
	local body = nil
	for _, m in ipairs(herd()) do
		if m:GetAttribute("HG_Kind") == kind then body = m; break end
	end
	if not body then
		say(kind .. ": no body")
	else
		local at = body:GetPivot().Position
		local anchor = CFrame.new(at + Vector3.new(6.5, 1.5, 0))
		local fled0 = body:GetAttribute("HG_Fled") or 0
		local startArea = body:GetAttribute("HG_Area") or 0
		local worst, nearest = 0, 99
		for _ = 1, 35 do
			hrp.CFrame = anchor
			task.wait(0.1)
			nearest = math.min(nearest, (hrp.Position - body:GetPivot().Position).Magnitude)
			local area = body:GetAttribute("HG_Area") or 0
			if area > worst then worst = area end
		end
		say(string.format("%s (%s): player held at %.2f studs for 3.5 s, fled +%d, area %.2f -> %.2f of range %s",
			kind, body.Name, nearest, (body:GetAttribute("HG_Fled") or 0) - fled0, startArea, worst,
			tostring(body:GetAttribute("HG_Range"))))
	end
end
return table.concat(out, "\n")
