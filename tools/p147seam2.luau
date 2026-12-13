-- Pass 147 proof, part 2: put a body on the far side of a seam from its own home, so the straight line home
-- crosses the 4 stud clearance. Then read which way it chose and how close it came.
local out = {}
local function say(s)
	table.insert(out, s)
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

-- a seam with a body that can reach it inside its own range
local body, seam = nil, nil
for _, m in ipairs(herd()) do
	local home = m:GetAttribute("HG_Home")
	local range = m:GetAttribute("HG_Range") or 0
	if home and range >= 6 and not body then
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:GetAttribute("SeamTier") then
				local spot = if d:IsA("BasePart") then d.Position else d:GetPivot().Position
				local flat = Vector2.new(spot.X - home.X, spot.Z - home.Z).Magnitude
				if flat > 1 and flat < range - 1.5 then
					body, seam = m, spot
					break
				end
			end
		end
	end
end
if not body then
	return "no body with a seam inside its own range"
end

local home = body:GetAttribute("HG_Home")
say(string.format("body %s (%s), home %.2f,%.2f, seam %.2f,%.2f",
	body.Name, tostring(body:GetAttribute("HG_Kind")), home.X, home.Z, seam.X, seam.Z))

-- stand it on the far side of the seam, 6 studs past it, so every straight line home is inside the clearance
local awayFromHome = Vector2.new(seam.X - home.X, seam.Z - home.Z).Unit
local at = Vector3.new(seam.X + awayFromHome.X * 4.6, body:GetPivot().Position.Y, seam.Z + awayFromHome.Y * 4.6)
body:PivotTo(CFrame.new(at))
task.wait(0.4)

local closest, floorWho, kinds, held = 999, "", {}, 0
for _ = 1, 100 do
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
say(string.format("closest to the seam over 10 s: %.3f studs (at %s); rule 4.00", closest, floorWho))
say("choices: " .. table.concat(parts, ", "))
say("frames held: " .. held)
return table.concat(out, "\n")
