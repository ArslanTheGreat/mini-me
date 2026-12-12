local out = {}
local sp = game:GetService("Players").LocalPlayer:FindFirstChild("PlayerScripts")
local bc = sp and sp:FindFirstChild("BetaClient")
local ul = bc and bc:FindFirstChild("UndergroundLight")
table.insert(out, "UndergroundLight: " .. tostring(ul and ul.ClassName) .. " enabled=" .. tostring(ul and (ul :: any).Enabled))
if ul then
	local src = (ul :: any).Source
	table.insert(out, "source lines " .. tostring(#src:split("\n")) .. " has CaveLight=" .. tostring(src:find("CaveLight") ~= nil))
	table.insert(out, "first line: " .. (src:split("\n")[1] or ""))
end
local ok, CaveLight = pcall(function()
	return require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("CaveLight"))
end)
table.insert(out, "require ok=" .. tostring(ok))
if ok then
	local okm, areas = pcall(CaveLight.measure)
	table.insert(out, "measure ok=" .. tostring(okm))
	if okm then
		for _, a in ipairs(areas) do
			if a.box then
				table.insert(out, string.format("%s (%.0f,%.0f,%.0f)-(%.0f,%.0f,%.0f) vol %.0f", a.name,
					a.box.minX, a.box.minY, a.box.minZ, a.box.maxX, a.box.maxY, a.box.maxZ, CaveLight.volume(a.box)))
			else
				table.insert(out, a.name .. " NO BOX")
			end
		end
		local ch = game:GetService("Players").LocalPlayer.Character
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		local at = root and (root :: any).Position
		table.insert(out, "player at " .. tostring(at))
		if at then
			table.insert(out, "pick=" .. tostring(CaveLight.pick(at, areas)))
		end
	end
end
return table.concat(out, "\n")
