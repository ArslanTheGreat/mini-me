local out = {}
local nodes = workspace.BETA_Nodes
for _, name in ipairs({ "Seam_dark_1", "Seam_dark_2", "Seam_dark_3", "Seam_vault_1" }) do
	local m = nodes:FindFirstChild(name)
	if m then
		local p = m:GetPivot().Position
		table.insert(out, string.format("%s at (%.1f,%.1f,%.1f) grade %s", name, p.X, p.Y, p.Z, tostring(m:GetAttribute("GradeName"))))
	end
end
local town = workspace:FindFirstChild("HG_Town_G0")
table.insert(out, "HG_Town_G0 = " .. tostring(town ~= nil))
if town then
	for _, id in ipairs({ "E_DescentStair", "HG_Town_Dressing" }) do
		local it = town:FindFirstChild(id)
		table.insert(out, "  " .. id .. " = " .. tostring(it and it.ClassName))
		if it then
			local lo, hi = math.huge, -math.huge
			for _, p in ipairs(it:GetDescendants()) do
				if p:IsA("BasePart") then
					lo = math.min(lo, p.Position.Y)
					hi = math.max(hi, p.Position.Y)
				end
			end
			table.insert(out, string.format("    parts y %.1f..%.1f", lo, hi))
		end
	end
end
for _, name in ipairs({ "DeepWellPortal", "DeepWell", "HG_DeepTrail", "DeepTrail" }) do
	local it = workspace:FindFirstChild(name)
	if it then
		table.insert(out, "  world " .. name .. " = " .. it.ClassName)
	end
end
return table.concat(out, "\n")
