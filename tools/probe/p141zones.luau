local out = {}
for _, name in ipairs({ "LightZone_Mine", "LightZone_Vault", "LightZone_DeepHall" }) do
	local lo = workspace:GetAttribute("HG_" .. name .. "_Min")
	local hi = workspace:GetAttribute("HG_" .. name .. "_Max")
	if typeof(lo) == "Vector3" and typeof(hi) == "Vector3" then
		table.insert(out, string.format("%s: x %.0f..%.0f y %.1f..%.1f z %.0f..%.0f", name, lo.X, hi.X, lo.Y, hi.Y, lo.Z, hi.Z))
	else
		table.insert(out, name .. ": not published")
	end
end
table.insert(out, "HG_DarkZone=" .. tostring(workspace:GetAttribute("HG_DarkZone")) .. " HG_Hour=" .. tostring(workspace:GetAttribute("HG_Hour")))
local town = workspace:FindFirstChild("HG_Town_G0")
local stair = town and town:FindFirstChild("E_DescentStair")
if stair then
	local minY, maxY = 99, -99
	for _, p in ipairs(stair:GetDescendants()) do
		if p:IsA("BasePart") then
			minY = math.min(minY, p.Position.Y)
			maxY = math.max(maxY, p.Position.Y)
		end
	end
	table.insert(out, string.format("stair parts y %.1f .. %.1f, top part %.1f", minY, maxY, maxY))
end
return table.concat(out, "\n")
