-- p140: NPC look sweep. Recolour to 60/30/10, vary skin, add one signature piece each.
-- Touches no joint, no Animate script, no Humanoid.
local P = {
	Ember = { D = Color3.fromRGB(140, 58, 42), S = Color3.fromRGB(59, 36, 28), A = Color3.fromRGB(242, 160, 60) },
	Verdant = { D = Color3.fromRGB(53, 96, 60), S = Color3.fromRGB(30, 53, 38), A = Color3.fromRGB(201, 217, 107) },
	Tide = { D = Color3.fromRGB(32, 80, 110), S = Color3.fromRGB(18, 48, 64), A = Color3.fromRGB(127, 211, 208) },
	Radiant = { D = Color3.fromRGB(201, 162, 39), S = Color3.fromRGB(74, 58, 22), A = Color3.fromRGB(255, 233, 168) },
	Gale = { D = Color3.fromRGB(110, 127, 140), S = Color3.fromRGB(51, 63, 71), A = Color3.fromRGB(230, 237, 242) },
	Umbra = { D = Color3.fromRGB(59, 51, 72), S = Color3.fromRGB(30, 26, 38), A = Color3.fromRGB(176, 107, 224) },
}
local WOOD = Color3.fromRGB(90, 62, 40)
local METAL = Color3.fromRGB(140, 148, 155)

local plan = {
	{ n = "Girl_miner", fam = "Umbra", skin = Color3.fromRGB(232, 185, 143),
	  sig = { { "Head", "Sig_Lamp", { 0.55, 0.4, 0.4 }, { 0, 0.45, -0.62 }, "A" },
	          { "Head", "Sig_LampBand", { 1.35, 0.16, 1.35 }, { 0, 0.62, 0 }, "S" } } },
	{ n = "Girl_fighter", fam = "Ember", skin = Color3.fromRGB(198, 134, 66),
	  sig = { { "UpperTorso", "Sig_PickHandle", { 0.16, 3.2, 0.16 }, { 0, -0.1, 0.62 }, "W" },
	          { "UpperTorso", "Sig_PickHead", { 1.4, 0.28, 0.28 }, { 0, 1.4, 0.62 }, "A" } } },
	{ n = "Person_shopkeeper", fam = "Radiant", skin = Color3.fromRGB(242, 211, 179),
	  sig = { { "UpperTorso", "Sig_SignPost", { 0.14, 1.4, 0.14 }, { 0.85, 0.9, 0 }, "S" },
	          { "UpperTorso", "Sig_SignLamp", { 0.6, 0.6, 0.6 }, { 0.85, 1.75, 0 }, "A" } } },
	{ n = "Person_queue_one", fam = "Verdant", skin = Color3.fromRGB(169, 113, 75),
	  sig = { { "UpperTorso", "Sig_Crate", { 1.1, 0.9, 0.9 }, { 0, -0.35, -0.95 }, "W" },
	          { "UpperTorso", "Sig_CrateSlat", { 1.15, 0.12, 0.95 }, { 0, -0.35, -0.95 }, "A" } } },
	{ n = "Person_queue_two", fam = "Tide", skin = Color3.fromRGB(141, 85, 36),
	  sig = { { "UpperTorso", "Sig_Satchel", { 1.0, 0.85, 0.45 }, { -0.95, -0.45, 0.15 }, "W" },
	          { "UpperTorso", "Sig_SatchelFlap", { 1.02, 0.3, 0.48 }, { -0.95, -0.15, 0.15 }, "A" } } },
	{ n = "Person_well_keeper", fam = "Tide", skin = Color3.fromRGB(238, 213, 192),
	  sig = { { "RightHand", "Sig_Bucket", { 0.85, 0.85, 0.85 }, { 0, -0.9, 0 }, "M" },
	          { "RightHand", "Sig_BucketRim", { 0.95, 0.1, 0.95 }, { 0, -0.5, 0 }, "A" } } },
	{ n = "Person_smith", fam = "Ember", skin = Color3.fromRGB(107, 63, 34),
	  sig = { { "UpperTorso", "Sig_HammerHandle", { 0.16, 2.4, 0.16 }, { 0.75, 0.5, 0.45 }, "W" },
	          { "UpperTorso", "Sig_HammerHead", { 0.9, 0.45, 0.45 }, { 0.75, 1.65, 0.45 }, "A" } } },
	{ n = "Person_walker_one", fam = "Gale", skin = Color3.fromRGB(217, 160, 102),
	  sig = { { "UpperTorso", "Sig_StaffPole", { 0.15, 4.4, 0.15 }, { 0.95, 0.1, 0.2 }, "W" },
	          { "UpperTorso", "Sig_StaffLantern", { 0.5, 0.6, 0.5 }, { 0.95, 2.35, 0.2 }, "A" } } },
	{ n = "Person_walker_two", fam = "Gale", skin = Color3.fromRGB(184, 123, 91),
	  sig = { { "UpperTorso", "Sig_Pack", { 1.35, 1.3, 0.65 }, { 0, 0.35, 0.75 }, "S" },
	          { "UpperTorso", "Sig_Bedroll", { 1.45, 0.4, 0.4 }, { 0, 1.1, 0.75 }, "A" } } },
	{ n = "Person_sweeper", fam = "Radiant", skin = Color3.fromRGB(74, 44, 23),
	  sig = { { "UpperTorso", "Sig_BroomPole", { 0.13, 3.4, 0.13 }, { -0.9, 0.1, 0.1 }, "W" },
	          { "UpperTorso", "Sig_BroomHead", { 0.9, 0.45, 0.35 }, { -0.9, -1.75, 0.1 }, "A" } } },
	{ n = "Person_sitter", fam = "Verdant", skin = Color3.fromRGB(122, 74, 46),
	  sig = { { "UpperTorso", "Sig_Cane", { 0.13, 2.4, 0.13 }, { 0.85, -0.55, 0.15 }, "W" },
	          { "UpperTorso", "Sig_CaneKnob", { 0.35, 0.25, 0.25 }, { 0.85, 0.68, 0.15 }, "A" } } },
}

local function hex(c)
	return string.format("#%02X%02X%02X", math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5))
end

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
	local m = findModel(spec.n)
	if not m then
		out[#out + 1] = spec.n .. " : MISSING"
	else
		local pal = P[spec.fam]
		local skinNames = { Head = true, LeftHand = true, RightHand = true }
		local body, total = {}, 0
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") and not skinNames[d.Name] and not string.match(d.Name, "^Sig_") then
				local v = d.Size.X * d.Size.Y * d.Size.Z
				body[#body + 1] = { part = d, v = v }
				total += v
			end
		end
		table.sort(body, function(a, b) return a.v > b.v end)
		local bestK, bestErr = 1, math.abs(0.60)
		local cum = 0
		for k = 1, #body do
			cum += body[k].v
			local share = total > 0 and cum / total or 0
			if math.abs(share - 0.60) < bestErr then
				bestErr = math.abs(share - 0.60)
				bestK = k
			end
		end
		local supK, supErr = bestK, math.abs(0.30)
		cum = 0
		for k = 1, bestK do cum += body[k].v end
		for k = bestK + 1, #body do
			cum += body[k].v
			local share = total > 0 and cum / total or 0
			if math.abs(share - 0.90) < supErr then
				supErr = math.abs(share - 0.90)
				supK = k
			end
		end
		for i, e in ipairs(body) do
			if i <= bestK then
				e.part.Color = pal.D
			elseif i <= supK then
				e.part.Color = pal.S
			else
				e.part.Color = pal.A
			end
			if e.part.Material == Enum.Material.Neon then
				e.part.Material = Enum.Material.SmoothPlastic
			end
		end
		local head = m:FindFirstChild("Head")
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") and (d.Name == "LeftHand" or d.Name == "RightHand") then
				d.Color = spec.skin
			end
		end
		if head and head:IsA("BasePart") then head.Color = spec.skin end
		local made = {}
		for _, s in ipairs(spec.sig) do
			local parentName, pieceName, size, off, key = s[1], s[2], s[3], s[4], s[5]
			local parent = m:FindFirstChild(parentName, true) or m:FindFirstChild("UpperTorso", true)
			local old = m:FindFirstChild(pieceName, true)
			if old then old:Destroy() end
			if parent then
				local piece = Instance.new("Part")
				piece.Name = pieceName
				piece.Size = Vector3.new(size[1], size[2], size[3])
				piece.Anchored = false
				piece.CanCollide = false
				piece.CanQuery = false
				piece.CanTouch = false
				piece.Massless = true
				if key == "A" then
					piece.Material = Enum.Material.Neon
					piece.Color = pal.A
				elseif key == "M" then
					piece.Material = Enum.Material.Metal
					piece.Color = METAL
				elseif key == "S" then
					piece.Material = Enum.Material.Wood
					piece.Color = pal.S
				else
					piece.Material = Enum.Material.Wood
					piece.Color = WOOD
				end
				piece.CFrame = parent.CFrame * CFrame.new(off[1], off[2], off[3])
				piece.Parent = m
				local weld = Instance.new("WeldConstraint")
				weld.Part0 = parent
				weld.Part1 = piece
				weld.Parent = piece
				made[#made + 1] = pieceName
			end
		end
		local dShare, sShare = 0, 0
		for i = 1, bestK do dShare += body[i].v end
		for i = bestK + 1, supK do sShare += body[i].v end
		local aShare = total - dShare - sShare
		local ac, m6d = 0, 0
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("AnimationConstraint") then ac += 1 end
			if d:IsA("Motor6D") then m6d += 1 end
		end
		out[#out + 1] = string.format("%s | %s | D %s %.0f%% / S %s %.0f%% / A %s %.0f%% | skin %s | sig %s | AC %d M6D %d animate %s",
			spec.n, spec.fam, hex(pal.D), 100 * dShare / total, hex(pal.S), 100 * sShare / total, hex(pal.A),
			100 * aShare / total, hex(spec.skin), table.concat(made, "+"), ac, m6d, tostring(m:FindFirstChild("Animate") ~= nil))
	end
end
return table.concat(out, "\n")
