-- pass 139: the built mine, as Play has it
local L = game:GetService("Lighting")
local out = {}
local function add(s) table.insert(out, s) end

add(string.format("LIGHTING clock=%.2f bright=%.2f fogEnd=%.0f darkzone=%s", L.ClockTime, L.Brightness, L.FogEnd,
	tostring(workspace:GetAttribute("HG_DarkZone"))))

local holder = workspace:FindFirstChild("VillageCavern")
add("VillageCavern=" .. tostring(holder ~= nil))
local nodes = workspace:FindFirstChild("BETA_Nodes")
add("BETA_Nodes=" .. tostring(nodes ~= nil))

local function lightsIn(root, tag)
	if not root then add(tag .. " MISSING"); return end
	local n = 0
	local rows = {}
	for _, d in ipairs(root:GetDescendants()) do
		if d:IsA("PointLight") or d:IsA("SpotLight") then
			n += 1
			local host = d.Parent
			local at = if host and host:IsA("BasePart") then host.Position else Vector3.zero
			table.insert(rows, string.format("%s (%.0f,%.0f,%.0f) b=%.2f r=%.0f on=%s", d:GetFullName():sub(#tag + 1), at.X, at.Y, at.Z, d.Brightness, d.Range, tostring(d.Enabled)))
		end
	end
	add(string.format("%s: %d lights", tag, n))
	table.sort(rows)
	for i, r in ipairs(rows) do
		if i <= 40 then add("  " .. r) end
	end
end

if holder then
	for _, id in ipairs({ "timber", "dark", "vault" }) do
		lightsIn(holder:FindFirstChild("Tier_" .. id), "Tier_" .. id)
	end
end
lightsIn(workspace:FindFirstChild("HG_AreaLight"), "HG_AreaLight")

if nodes then
	local byTier, total, grades, bright = {}, 0, {}, {}
	for _, m in ipairs(nodes:GetChildren()) do
		if m:GetAttribute("Cavern") then
			total += 1
			local t = tostring(m:GetAttribute("SeamTier"))
			byTier[t] = (byTier[t] or 0) + 1
			local g = m:GetAttribute("Grade")
			grades[tostring(g)] = (grades[tostring(g)] or 0) + 1
			local lb = m:GetAttribute("LampBright")
			bright[tostring(lb)] = (bright[tostring(lb)] or 0) + 1
			local core = m:FindFirstChild("Core")
			local gl = core and core:FindFirstChild("Glow")
			if gl then
				local key = string.format("%s|%.2f", t, gl.Brightness)
				bright[key] = (bright[key] or 0) + 1
			end
		end
	end
	add("seams=" .. total)
	local keys = {}
	for k, v in pairs(byTier) do table.insert(keys, string.format("%s=%d", k, v)) end
	table.sort(keys)
	add("  tier: " .. table.concat(keys, " "))
	keys = {}
	for k, v in pairs(grades) do table.insert(keys, string.format("%s=%d", k, v)) end
	table.sort(keys)
	add("  Grade attr: " .. table.concat(keys, " "))
	keys = {}
	for k, v in pairs(bright) do table.insert(keys, string.format("%s=%d", k, v)) end
	table.sort(keys)
	add("  LampBright|glow: " .. table.concat(keys, " "))
end

-- the descent stair and its lantern
local town = workspace:FindFirstChild("HG_Town_G0")
local stair = town and town:FindFirstChild("E_DescentStair")
if stair then
	local lo = Vector3.new(math.huge, math.huge, math.huge)
	local hi = Vector3.new(-math.huge, -math.huge, -math.huge)
	for _, p in ipairs(stair:GetDescendants()) do
		if p:IsA("BasePart") then
			lo = Vector3.new(math.min(lo.X, p.Position.X - p.Size.X / 2), math.min(lo.Y, p.Position.Y - p.Size.Y / 2), math.min(lo.Z, p.Position.Z - p.Size.Z / 2))
			hi = Vector3.new(math.max(hi.X, p.Position.X + p.Size.X / 2), math.max(hi.Y, p.Position.Y + p.Size.Y / 2), math.max(hi.Z, p.Position.Z + p.Size.Z / 2))
		end
	end
	add(string.format("E_DescentStair box (%.1f,%.1f,%.1f) to (%.1f,%.1f,%.1f)", lo.X, lo.Y, lo.Z, hi.X, hi.Y, hi.Z))
	local post = stair:FindFirstChild("LanternPost", true)
	if post then
		add(string.format("LanternPost %s at (%.1f,%.1f,%.1f) size (%.1f,%.1f,%.1f) trans=%.2f",
			post.ClassName, post.Position.X, post.Position.Y, post.Position.Z, post.Size.X, post.Size.Y, post.Size.Z, (post :: any).Transparency or -1))
		for _, d in ipairs(post:GetDescendants()) do
			if d:IsA("PointLight") then
				add(string.format("  light %s b=%.2f r=%.0f on=%s", d.Name, d.Brightness, d.Range, tostring(d.Enabled)))
			end
		end
		-- what is beside the post at stair level: the nearest parts within 14 studs
		local near = {}
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d ~= post and (d.Position - post.Position).Magnitude < 16 then
				table.insert(near, string.format("%s (%.1f,%.1f,%.1f) size (%.1f,%.1f,%.1f)", d:GetFullName():sub(-40), d.Position.X, d.Position.Y, d.Position.Z, d.Size.X, d.Size.Y, d.Size.Z))
			end
		end
		table.sort(near)
		for i, r in ipairs(near) do if i <= 12 then add("  near " .. r) end end
	end
end

return table.concat(out, "\n")
