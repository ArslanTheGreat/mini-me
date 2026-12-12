local out = {}
local spots = {
	{ "timber", 4360, -65, 930 },
	{ "dark", 4360, -65, 1030 },
	{ "dark-side", 4350, -65, 1030 },
	{ "vault", 4360, -100, 1140 },
}
for _, row in ipairs(spots) do
	local from = Vector3.new(row[2], row[3], row[4])
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { workspace:FindFirstChild("BETA_Nodes") }
	local hit = workspace:Raycast(from, Vector3.new(0, 60, 0), params)
	local line = "NO CEILING"
	if hit then
		line = string.format("hit %s at y %.1f", hit.Instance:GetFullName(), hit.Position.Y)
	end
	table.insert(out, string.format("%s up from (%.0f,%.0f,%.0f): %s", row[1], from.X, from.Y, from.Z, line))
end
local tier = workspace.VillageCavern:FindFirstChild("Tier_dark")
for _, p in ipairs(tier:GetChildren()) do
	if p.Name == "Ceiling" then
		table.insert(out, string.format("Ceiling x %.1f..%.1f y %.1f..%.1f z %.1f..%.1f",
			p.Position.X - p.Size.X / 2, p.Position.X + p.Size.X / 2,
			p.Position.Y - p.Size.Y / 2, p.Position.Y + p.Size.Y / 2,
			p.Position.Z - p.Size.Z / 2, p.Position.Z + p.Size.Z / 2))
	end
end
return table.concat(out, "\n")
