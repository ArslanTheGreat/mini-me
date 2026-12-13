local lion = workspace:FindFirstChild("Mundane_Lion", true)
local out = {}
for _, n in ipairs({ "HG_Goal", "HG_Walk", "HG_Calls", "HG_Fled" }) do
	table.insert(out, n .. "=" .. tostring(lion:GetAttribute(n)))
end
local root = lion:FindFirstChild("HumanoidRootPart")
table.insert(out, string.format("root anchored=%s drive=%s pos=%.2f,%.2f,%.2f", tostring(root.Anchored),
	tostring(root:FindFirstChild("RootDrive")), root.Position.X, root.Position.Y, root.Position.Z))
return table.concat(out, "\n")
