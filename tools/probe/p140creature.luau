local wanted = { CaveBat = true, GlowMoth = true, RockBeetle = true, Mundane_Lion = true }
local first = {}
for _, m in ipairs(workspace:GetDescendants()) do
	if m:IsA("Model") and wanted[m.Name] then
		table.insert(first, { name = m.Name, p = m:GetPivot().Position })
	end
end
task.wait(3.0)
local out = { string.format("creatures=%d", #first) }
local moved = 0
for _, e in ipairs(first) do
	local m = workspace:FindFirstChild(e.name, true)
	if m then
		local d = (m:GetPivot().Position - e.p).Magnitude
		if d > 0.05 then moved += 1 end
		table.insert(out, string.format("%s moved %.2f studs walked=%s calls=%s fled=%s", e.name, d,
			tostring(m:GetAttribute("HG_Walk")), tostring(m:GetAttribute("HG_Calls")), tostring(m:GetAttribute("HG_Fled"))))
	end
end
table.insert(out, "moved=" .. moved)
return table.concat(out, "\n")
