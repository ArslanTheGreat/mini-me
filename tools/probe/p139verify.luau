local out = {}
local nodes = workspace:FindFirstChild("BETA_Nodes")
local holder = workspace:FindFirstChild("VillageCavern")

if nodes then
	local total, graded, tagged, lamps = 0, {}, 0, {}
	for _, m in ipairs(nodes:GetChildren()) do
		if m:GetAttribute("Cavern") then
			total += 1
			local g = m:GetAttribute("Grade")
			graded[tostring(g)] = (graded[tostring(g)] or 0) + 1
			local core = m:FindFirstChild("Core")
			local tag = core and core:FindFirstChild("GradeTag")
			if tag and tag:FindFirstChild("Grade") then
				tagged += 1
			end
			local t = tostring(m:GetAttribute("SeamTier"))
			local gl = core and core:FindFirstChild("Glow")
			if gl then
				local key = string.format("%s %.2f/%.0f", t, gl.Brightness, gl.Range)
				lamps[key] = (lamps[key] or 0) + 1
			end
		end
	end
	table.insert(out, "seams=" .. total .. " withGradeTag=" .. tagged)
	local keys = {}
	for k, v in pairs(graded) do
		table.insert(keys, k .. "=" .. v)
	end
	table.sort(keys)
	table.insert(out, "grades: " .. table.concat(keys, " "))
	keys = {}
	for k, v in pairs(lamps) do
		table.insert(keys, k .. " x" .. v)
	end
	table.sort(keys)
	table.insert(out, "lamp rules: " .. table.concat(keys, " | "))
	local sample = nodes:FindFirstChild("Seam_dark_1")
	local core = sample and sample:FindFirstChild("Core")
	local tag = core and core:FindFirstChild("GradeTag")
	local text = tag and tag:FindFirstChild("Grade")
	table.insert(out, string.format("Seam_dark_1 grade %s, label '%s'", tostring(sample and sample:GetAttribute("GradeName")),
		tostring(text and (text :: any).Text)))
end

-- the ceiling over the middle of each tier
for _, row in ipairs({ { "timber", -26, 930 }, { "dark", -68, 1030 }, { "vault", -110, 1140 } }) do
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { nodes }
	local hit = workspace:Raycast(Vector3.new(4360, row[2], row[3]), Vector3.new(0, 40, 0), params)
	table.insert(out, string.format("%s ceiling from y %.0f: %s", row[1], row[2],
		if hit then string.format("%s at y %.1f", hit.Instance:GetFullName(), hit.Position.Y) else "OPEN"))
end

-- the hole grid
local grid = workspace:FindFirstChild("HG_HoleGrid")
local inside = 0
if grid then
	for _, d in ipairs(grid:GetDescendants()) do
		if d:IsA("BasePart") and d.Position.X > 4300 and d.Position.X < 4420 and d.Position.Z > 884 and d.Position.Z < 1200 then
			inside += 1
		end
	end
end
table.insert(out, "HG_HoleGrid parts inside the mine: " .. inside)

-- the buried lantern
local post = nil
for _, d in ipairs(workspace:GetDescendants()) do
	if d.Name == "LanternPost" then
		post = d
	end
end
table.insert(out, "LanternPost alive: " .. tostring(post ~= nil))

local buried = 0
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("PointLight") and d.Parent and d.Parent:IsA("BasePart") then
		local at = (d.Parent :: BasePart).Position
		if at.Y < -80 and at.Y > -150 and math.abs(at.X - 3980.5) < 45 and math.abs(at.Z - 613.8) < 45 then
			buried += 1
		end
	end
end
table.insert(out, "lights left in the old buried box: " .. buried)

if holder then
	table.insert(out, "SeamCount=" .. tostring(holder:GetAttribute("SeamCount")))
end
return table.concat(out, "\n")
