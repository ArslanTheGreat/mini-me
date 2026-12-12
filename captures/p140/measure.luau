-- p140: measure the 11 NPCs after the recolour. Read only.
local function hex(c)
	return string.format("#%02X%02X%02X", math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5))
end
local names = { "Girl_miner", "Girl_fighter", "Person_shopkeeper", "Person_queue_one", "Person_queue_two",
	"Person_well_keeper", "Person_smith", "Person_walker_one", "Person_walker_two", "Person_sweeper", "Person_sitter" }
local byName = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("Model") and d:FindFirstChildOfClass("Humanoid") and not game.Players:GetPlayerFromCharacter(d) then
		byName[d.Name] = d
	end
end
local out = {}
local sixty, heads, skins = 0, {}, {}
local worst = 100
for _, name in ipairs(names) do
	local m = byName[name]
	if not m then
		out[#out + 1] = name .. " : MISSING"
	else
		local tops, total = {}, 0
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") and d.Name ~= "Head" and d.Name ~= "LeftHand" and d.Name ~= "RightHand"
				and not string.match(d.Name, "^Sig_") then
				local v = d.Size.X * d.Size.Y * d.Size.Z
				local k = hex(d.Color)
				tops[k] = (tops[k] or 0) + v
				total += v
			end
		end
		local ranked = {}
		for k, v in pairs(tops) do ranked[#ranked + 1] = { k, v } end
		table.sort(ranked, function(a, b) return a[2] > b[2] end)
		local share = {}
		for i = 1, math.min(3, #ranked) do share[#share + 1] = string.format("%s %.0f%%", ranked[i][1], 100 * ranked[i][2] / total) end
		local dom = 100 * ranked[1][2] / total
		if dom >= 60 then sixty += 1 end
		if dom < worst then worst = dom end
		local h = m:FindFirstChild("Head")
		local skin = h and hex(h.Color) or "none"
		heads[skin] = true
		local ac, m6d, sig = 0, 0, 0
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("AnimationConstraint") then ac += 1 end
			if d:IsA("Motor6D") then m6d += 1 end
			if string.match(d.Name, "^Sig_") then sig += 1 end
		end
		local p = m:GetPivot().Position
		out[#out + 1] = string.format("%s | %.1f, %.1f, %.1f | %s | AC %d M6D %d sig %d animate %s",
			name, p.X, p.Y, p.Z, table.concat(share, " / "), ac, m6d, sig, tostring(m:FindFirstChild("Animate") ~= nil))
	end
end
local distinct = 0
for _ in pairs(heads) do distinct += 1 end
out[#out + 1] = string.format("TOTAL: %d of 11 reach 60%% dominant (lowest %.0f%%), %d distinct head colours", sixty, worst, distinct)
return table.concat(out, "\n")
