-- p140 pass 2: bring the four NPCs that landed at 57-59% up to a true 60% with one garment part
-- in the dominant colour, sized from the measured volume gap. No joint and no Animate touched.
local P = {
	Ember = Color3.fromRGB(140, 58, 42),
	Verdant = Color3.fromRGB(53, 96, 60),
	Tide = Color3.fromRGB(32, 80, 110),
	Radiant = Color3.fromRGB(201, 162, 39),
	Gale = Color3.fromRGB(110, 127, 140),
	Umbra = Color3.fromRGB(59, 51, 72),
}
local plan = {
	{ "Girl_fighter", "Ember", "Look_ChestBand" },
	{ "Person_shopkeeper", "Radiant", "Look_Apron" },
	{ "Person_queue_one", "Verdant", "Look_ChestBand" },
	{ "Person_well_keeper", "Tide", "Look_Apron" },
}
local function findModel(name)
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Model") and d.Name == name then
			return d
		end
	end
	return nil
end
local out = {}
for _, spec in ipairs(plan) do
	local name, fam, partName = spec[1], spec[2], spec[3]
	local m = findModel(name)
	if not m then
		out[#out + 1] = name .. " : MISSING"
	else
		local tops, total = {}, 0
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") and d.Name ~= "Head" and d.Name ~= "LeftHand" and d.Name ~= "RightHand"
				and not string.match(d.Name, "^Sig_") and not string.match(d.Name, "^Look_") then
				local v = d.Size.X * d.Size.Y * d.Size.Z
				total += v
				local key = tostring(d.Color)
				tops[key] = (tops[key] or 0) + v
			end
		end
		local best, bestV = nil, -1
		for k, v in pairs(tops) do
			if v > bestV then
				best, bestV = k, v
			end
		end
		local old = m:FindFirstChild(partName, true)
		if old then old:Destroy() end
		-- solve (bestV + x) / (total + x) = 0.605
		local x = (0.605 * total - bestV) / 0.40
		if x < 0.05 then
			out[#out + 1] = string.format("%s : already at %.1f%%, no part added", name, 100 * bestV / total)
		else
			local parent = m:FindFirstChild("UpperTorso", true) or m:FindFirstChild("Torso", true)
			local w, d2 = 1.9, 1.0
			local h = math.clamp(x / (w * d2), 0.12, 0.9)
			local piece = Instance.new("Part")
			piece.Name = partName
			piece.Size = Vector3.new(w, h, d2)
			piece.Color = P[fam]
			piece.Material = Enum.Material.SmoothPlastic
			piece.Anchored = false
			piece.CanCollide = false
			piece.CanQuery = false
			piece.CanTouch = false
			piece.Massless = true
			piece.CFrame = parent.CFrame * CFrame.new(0, 0.15, 0)
			piece.Parent = m
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = parent
			weld.Part1 = piece
			weld.Parent = piece
			local xReal = w * h * d2
			out[#out + 1] = string.format("%s : %s %.2f x %.2f x %.2f, +%.2f volume, dominant %.1f%% -> %.1f%%",
				name, partName, w, h, d2, xReal, 100 * bestV / total, 100 * (bestV + xReal) / (total + xReal))
		end
	end
end
return table.concat(out, "\n")
