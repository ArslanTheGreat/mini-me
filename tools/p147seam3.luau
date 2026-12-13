-- Pass 147 proof, part 2: one body on the far side of a seam from its home, so the straight line home is
-- inside the 4 stud clearance. Short and quick: 4 s of samples, no full-place scans.
local out = {}
local function say(s)
	table.insert(out, s)
end
local nodes = workspace:FindFirstChild("BETA_Nodes")
local seamList = {}
if nodes then
	for _, m in ipairs(nodes:GetChildren()) do
		if m:GetAttribute("SeamTier") then
			table.insert(seamList, m:GetPivot().Position)
		end
	end
end
say("seams in BETA_Nodes: " .. #seamList)

local body, seam, best = nil, nil, math.huge
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("Model") and d:GetAttribute("HG_Kind") then
		local home = d:GetAttribute("HG_Home")
		local range = d:GetAttribute("HG_Range") or 0
		-- a body of anchored parts, not a rig: PivotTo holds on those
		if home and range >= 5 and not d:FindFirstChildOfClass("Humanoid") then
			for _, spot in ipairs(seamList) do
				local flat = Vector2.new(spot.X - home.X, spot.Z - home.Z).Magnitude
				if flat > 1 and flat < range - 0.5 and flat < best then
					body, seam, best = d, spot, flat
				end
			end
		end
	end
end
if not body or not seam then
	return "no body with a seam inside its own range"
end
local home = body:GetAttribute("HG_Home")
local range = body:GetAttribute("HG_Range") or 6
if not seam then
	return "no seam inside the body's own range"
end
say(string.format("body %s (%s) range %.0f, home %.1f,%.1f, nearest seam %.1f,%.1f at %.2f studs",
	body.Name, tostring(body:GetAttribute("HG_Kind")), range, home.X, home.Z, seam.X, seam.Z, best))

local away = Vector2.new(seam.X - home.X, seam.Z - home.Z).Unit
local at = Vector3.new(seam.X + away.X * 4.6, body:GetPivot().Position.Y, seam.Z + away.Y * 4.6)
local root = body:FindFirstChild("HumanoidRootPart")
if root then
	root.CFrame = CFrame.new(at)
else
	body:PivotTo(CFrame.new(at))
end
task.wait(0.3)

local closest, floorWho, kinds, held = 999, "", {}, 0
for _ = 1, 40 do
	local gap = body:GetAttribute("HG_Clear")
	local how = tostring(body:GetAttribute("HG_Step"))
	if type(gap) == "number" then
		if gap < closest then
			closest, floorWho = gap, how
		end
		kinds[how] = (kinds[how] or 0) + 1
	end
	held = body:GetAttribute("HG_Held") or 0
	task.wait(0.1)
end
local parts = {}
for kind, count in pairs(kinds) do
	table.insert(parts, kind .. " " .. count)
end
table.sort(parts)
say(string.format("closest to the seam over 4 s: %.3f studs (at %s); rule 4.00", closest, floorWho))
say("choices: " .. table.concat(parts, ", "))
say("frames held: " .. held)
return table.concat(out, "\n")
