-- pass 139 probe: lights and seams as they stand in the place
local L = game:GetService("Lighting")
local out = {}
local function add(s)
	table.insert(out, s)
end

add(string.format("LIGHTING clock=%.2f bright=%.2f ambient=%d,%d,%d outdoor=%d,%d,%d fogEnd=%.0f",
	L.ClockTime, L.Brightness,
	math.floor(L.Ambient.R * 255), math.floor(L.Ambient.G * 255), math.floor(L.Ambient.B * 255),
	math.floor(L.OutdoorAmbient.R * 255), math.floor(L.OutdoorAmbient.G * 255), math.floor(L.OutdoorAmbient.B * 255),
	L.FogEnd))
local dark = workspace:GetAttribute("HG_DarkZone")
add("darkzone=" .. tostring(dark))

local function lightsUnder(root, tag)
	if not root then
		add(tag .. ": MISSING")
		return
	end
	local n, rows = 0, {}
	for _, d in ipairs(root:GetDescendants()) do
		if d:IsA("PointLight") or d:IsA("SpotLight") or d:IsA("SurfaceLight") then
			n += 1
			local host = d.Parent
			local at = if host and host:IsA("BasePart") then host.Position else Vector3.zero
			table.insert(rows, string.format("%s/%s@(%.1f,%.1f,%.1f) b=%.2f r=%.0f on=%s",
				host and host.Name or "?", d.Name, at.X, at.Y, at.Z, d.Brightness, d.Range, tostring(d.Enabled)))
		end
	end
	add(string.format("%s: %d lights", tag, n))
	table.sort(rows)
	for _, r in ipairs(rows) do
		add("  " .. r)
	end
end

lightsUnder(workspace:FindFirstChild("VillageCavern"), "VillageCavern")
lightsUnder(workspace:FindFirstChild("BETA_Nodes"), "BETA_Nodes")
lightsUnder(workspace:FindFirstChild("HG_AreaLight"), "HG_AreaLight")

local nodes = workspace:FindFirstChild("BETA_Nodes")
if nodes then
	local byTier, total = {}, 0
	for _, m in ipairs(nodes:GetChildren()) do
		if m:GetAttribute("Cavern") then
			total += 1
			local t = tostring(m:GetAttribute("SeamTier"))
			byTier[t] = (byTier[t] or 0) + 1
		end
	end
	add("seams under BETA_Nodes: " .. total)
	for k, v in pairs(byTier) do
		add(string.format("  %s=%d", k, v))
	end
	local sample = nodes:FindFirstChild("Seam_dark_1")
	if sample then
		local core = sample:FindFirstChild("Core")
		local g = core and core:FindFirstChild("Glow")
		add(string.format("Seam_dark_1 LampBright=%s glow=%s", tostring(sample:GetAttribute("LampBright")),
			if g then string.format("%.2f r%.0f", g.Brightness, g.Range) else "none"))
	end
end

-- the buried lantern
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("PointLight") and d.Parent and d.Parent:IsA("BasePart") then
		local at = (d.Parent :: BasePart).Position
		if math.abs(at.X - 3980.5) < 25 and math.abs(at.Z - 613.8) < 25 and at.Y < -60 then
			add(string.format("buried: %s under %s at (%.1f,%.1f,%.1f) b=%.2f on=%s", d:GetFullName(),
				d.Parent.Parent and d.Parent.Parent.Name or "?", at.X, at.Y, at.Z, d.Brightness, tostring(d.Enabled)))
		end
	end
end

return table.concat(out, "\n")
