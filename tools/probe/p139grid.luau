local g = workspace:FindFirstChild("HG_HoleGrid")
local out = {}
if not g then
	out = { "no HG_HoleGrid" }
else
	local n = 0
	for _, d in ipairs(g:GetDescendants()) do
		if d:IsA("BasePart") then
			n += 1
			if d.Position.X > 4320 and d.Position.X < 4400 and d.Position.Z > 990 and d.Position.Z < 1200 then
				table.insert(out, string.format("%s (%.1f,%.1f,%.1f) size (%.1f,%.1f,%.1f) trans %.2f collide %s",
					d:GetFullName():sub(#("Workspace.HG_HoleGrid.") + 1), d.Position.X, d.Position.Y, d.Position.Z,
					d.Size.X, d.Size.Y, d.Size.Z, d.Transparency, tostring(d.CanCollide)))
			end
		end
	end
	table.insert(out, 1, "HG_HoleGrid parts near the tiers: " .. tostring(#out - 1) .. " of " .. tostring(n))
end
return table.concat(out, "\n")
