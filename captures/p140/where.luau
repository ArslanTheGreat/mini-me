local out = {}
local roots = { workspace, game:GetService("ServerStorage"), game:GetService("ReplicatedStorage"), game:GetService("Lighting"), game:GetService("ServerScriptService") }
local n = 0
for _, root in ipairs(roots) do
	for _, d in ipairs(root:GetDescendants()) do
		if d:IsA("Model") and (string.match(d.Name, "^Person_") or string.match(d.Name, "^Girl_")) then
			n += 1
			if n <= 20 then out[#out + 1] = d.Name .. " <- " .. d.Parent:GetFullName() .. " | humanoid " .. tostring(d:FindFirstChildOfClass("Humanoid") ~= nil) end
		end
	end
end
out[#out + 1] = "total person/girl models: " .. n
return table.concat(out, "\n")
