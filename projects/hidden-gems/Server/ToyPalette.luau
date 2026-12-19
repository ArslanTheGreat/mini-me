--!nonstrict
-- ServerScriptService/BetaServer/ToyPalette
-- The toy look pass. It changes only the Material and the Color of Wellmouth parts: nothing is
-- moved, resized or deleted. It works from an allow list of materials and names, so neon, glass,
-- ice, fabric and every part it does not understand are left exactly as they were.

local ToyPalette = {}

local P = {
	mint = Color3.fromRGB(150, 226, 190),
	mintDeep = Color3.fromRGB(120, 200, 168),
	coral = Color3.fromRGB(242, 126, 110),
	coralDeep = Color3.fromRGB(214, 98, 86),
	butter = Color3.fromRGB(252, 214, 118),
	butterDeep = Color3.fromRGB(232, 186, 88),
	sky = Color3.fromRGB(148, 208, 246),
	cream = Color3.fromRGB(250, 244, 230),
	creamDeep = Color3.fromRGB(226, 216, 196),
	honey = Color3.fromRGB(228, 178, 106),
	honeyDeep = Color3.fromRGB(198, 148, 84),
	slate = Color3.fromRGB(206, 212, 214),
	slateDeep = Color3.fromRGB(178, 186, 192),
	leaf = Color3.fromRGB(138, 206, 120),
	leafDeep = Color3.fromRGB(112, 184, 96),
	sea = Color3.fromRGB(78, 224, 230),
	seaDeep = Color3.fromRGB(52, 190, 205),
}
ToyPalette.COLORS = P

local STONE = {
	Slate = true, Rock = true, Limestone = true, Concrete = true, Cobblestone = true,
	Brick = true, Plaster = true, Marble = true, Sandstone = true, Sand = true,
}

local function has(name: string, ...): boolean
	if type(name) ~= "string" then
		return false
	end
	local low = name:lower()
	for _, word in ipairs({ ... }) do
		if type(word) ~= "string" then
			continue
		end
		if low:find(word, 1, true) then
			return true
		end
	end
	return false
end

-- two tones, chosen on a 9-stud grid so two neighbouring surfaces never share a value
local function step(a: Color3, b: Color3, pos: Vector3): Color3
	if typeof(a) ~= "Color3" or typeof(b) ~= "Color3" then
		return Color3.new(1, 1, 1)
	end
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return a
	end
	local key = math.floor(pos.X / 9) + math.floor(pos.Z / 9) + math.floor(pos.Y / 9)
	return if key % 2 == 0 then a else b
end

local function classify(d: BasePart): string
	if typeof(d) ~= "Instance" or not d:IsA("BasePart") then
		return "skip"
	end
	local m = d.Material.Name
	if m == "Neon" then
		return "skip"
	end
	if m == "Water" or has(d.Name, "water", "pond", "falls", "river") then
		return "water"
	end
	if m == "Grass" or m == "LeafyGrass" or m == "Ground" then
		return "ground"
	end
	if has(d.Name, "grass", "fern", "moss", "hedge", "lawn", "turf", "bush", "crop") then
		return "ground"
	end
	if has(d.Name, "roof", "gable", "awning", "canopy", "chimney") then
		return "roof"
	end
	if has(d.Name, "street", "path", "road", "court", "market", "plaza", "paving", "tile", "threshold") then
		return "paving"
	end
	if m == "Wood" or m == "WoodPlanks" then
		return "wood"
	end
	if STONE[m] then
		return "stone"
	end
	return "skip"
end

local function apply()
	local skip = {
		workspace:FindFirstChild("VillageCavern"),
		workspace:FindFirstChild("DeepWellPortal"),
		workspace:FindFirstChild("DeepWellGirls"),
		workspace:FindFirstChild("BETA_Nodes"),
	}
	local function skipped(d: Instance): boolean
		for _, s in ipairs(skip) do
			if s and d:IsDescendantOf(s) then
				return true
			end
		end
		local model = d:FindFirstAncestorOfClass("Model")
		if model and model:FindFirstChildOfClass("Humanoid") then
			return true
		end
		return false
	end

	local before = {}
	local total = 0
	local scanned = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		scanned += 1
		if scanned % 5000 == 0 then
			task.wait()
		end
		if d:IsA("BasePart") and not skipped(d) then
			total += 1
			local key = string.format("%d,%d,%d", d.Color.R * 255, d.Color.G * 255, d.Color.B * 255)
			before[key] = (before[key] or 0) + 1
		end
	end

	local counts, changed = {}, 0
	local applied = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		applied += 1
		if applied % 5000 == 0 then
			task.wait()
		end
		if d:IsA("BasePart") and not skipped(d) then
			local role = classify(d)
			counts[role] = (counts[role] or 0) + 1
			local c = d.Color
			local m = d.Material
			if role == "water" then
				c = step(P.sea, P.seaDeep, d.Position)
			elseif role == "ground" then
				c = step(P.leaf, P.leafDeep, d.Position)
				m = Enum.Material.Grass
			elseif role == "roof" then
				c = step(P.coral, P.coralDeep, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "paving" then
				c = step(P.cream, P.slate, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "wood" then
				c = step(P.honey, P.honeyDeep, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "stone" then
				c = step(P.cream, P.creamDeep, d.Position)
				m = Enum.Material.SmoothPlastic
			end
			if role ~= "skip" and (c ~= d.Color or m ~= d.Material) then
				d.Color = c
				d.Material = m
				changed += 1
			end
		end
	end

	local after, matsAfter = {}, {}
	local checked = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		checked += 1
		if checked % 5000 == 0 then
			task.wait()
		end
		if d:IsA("BasePart") and not skipped(d) then
			local key = string.format("%d,%d,%d", d.Color.R * 255, d.Color.G * 255, d.Color.B * 255)
			after[key] = (after[key] or 0) + 1
			matsAfter[d.Material.Name] = (matsAfter[d.Material.Name] or 0) + 1
		end
	end

	local function top(map, n)
		local list = {}
		for k, v in pairs(map) do
			table.insert(list, { k, v })
		end
		table.sort(list, function(a, b)
			return a[2] > b[2]
		end)
		local out = {}
		for i = 1, math.min(n, #list) do
			table.insert(out, list[i][1] .. " x" .. list[i][2])
		end
		return table.concat(out, ", ")
	end

	print(string.format("[ToyPalette] parts=%d changed=%d", total, changed))
	print("[ToyPalette] before: " .. top(before, 5))
	print("[ToyPalette] after:  " .. top(after, 6))
	print(string.format("[ToyPalette] slate=%d rock=%d smooth=%d grass=%d leafy=%d", matsAfter.Slate or 0, matsAfter.Rock or 0, matsAfter.SmoothPlastic or 0, matsAfter.Grass or 0, matsAfter.LeafyGrass or 0))
	local out = {}
	for k, v in pairs(counts) do
		table.insert(out, k .. "=" .. v)
	end
	table.sort(out)
	print("[ToyPalette] roles: " .. table.concat(out, " "))

	local holder = workspace:FindFirstChild("VillageCavern")
	if holder then
		holder:SetAttribute("ToyChanged", changed)
		holder:SetAttribute("ToySlate", matsAfter.Slate or 0)
		holder:SetAttribute("ToyRock", matsAfter.Rock or 0)
		holder:SetAttribute("ToySmooth", matsAfter.SmoothPlastic or 0)
		holder:SetAttribute("ToyGrass", matsAfter.Grass or 0)
		holder:SetAttribute("ToyTop", top(after, 6))
	end
	return changed
end

-- Interactables get a bright rim and a warm accent so a player knows where to walk.
function ToyPalette.rimInteractables()
	local rims = { "PlazaWellHead", "Shopfront", "Shop_Sign", "WellHead" }
	local made = 0
	local scanned = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		scanned += 1
		if scanned % 5000 == 0 then
			task.wait()
		end
		if d:IsA("BasePart") then
			local wanted = false
			for _, name in ipairs(rims) do
				if d.Name:find(name, 1, true) then
					wanted = true
					break
				end
			end
			if wanted then
				d.Color = P.butter
				d.Material = Enum.Material.SmoothPlastic
				if not d:FindFirstChild("ToyRim") then
					local h = Instance.new("Highlight")
					h.Name = "ToyRim"
					h.FillTransparency = 1
					h.OutlineColor = P.coral
					h.OutlineTransparency = 0.1
					h.DepthMode = Enum.HighlightDepthMode.Occluded
					h.Parent = d
					made += 1
				end
			end
		end
	end
	return made
end

ToyPalette.apply = apply

return ToyPalette
