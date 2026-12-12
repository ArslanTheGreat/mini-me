local out = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") and d.Name == "LanternPost" then
		table.insert(out, string.format("%s (%.1f,%.1f,%.1f) size (%.1f,%.1f,%.1f) trans %.2f children %d",
			d:GetFullName(), d.Position.X, d.Position.Y, d.Position.Z, d.Size.X, d.Size.Y, d.Size.Z, d.Transparency, #d:GetChildren()))
	end
end
local holder = workspace:FindFirstChild("VillageCavern")
if holder then
	for _, id in ipairs({ "timber", "dark", "vault" }) do
		local tier = holder:FindFirstChild("Tier_" .. id)
		local n = 0
		for _, p in ipairs(tier:GetChildren()) do
			if p.Name == "Ceiling" then
				n += 1
				table.insert(out, string.format("%s ceiling %d: x %.1f..%.1f y %.1f..%.1f", id, n,
					p.Position.X - p.Size.X / 2, p.Position.X + p.Size.X / 2,
					p.Position.Y - p.Size.Y / 2, p.Position.Y + p.Size.Y / 2))
			end
		end
	end
end
return table.concat(out, "\n")
