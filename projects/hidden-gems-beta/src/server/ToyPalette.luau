--!nonstrict
-- ServerScriptService/BetaServer/ToyPalette
-- The toy look pass. It changes only the Material and the Color of village parts: nothing is
-- moved, resized or deleted. Most parts become SmoothPlastic so the colours stay flat, grass
-- stays grass, water stays water and glass stays glass. Neighbouring surfaces take a value step
-- from a two-tone pair picked on a 9-stud grid, so shapes read from far away.

local ToyPalette = {}

local P = {
	mint = Color3.fromRGB(150, 226, 190),
	mintDeep = Color3.fromRGB(120, 200, 168),
	coral = Color3.fromRGB(242, 126, 110),
	coralDeep = Color3.fromRGB(214, 98, 86),
	butter = Color3.fromRGB(252, 214, 118),
	butterDeep = Color3.fromRGB(232, 186, 88),
	sky = Color3.fromRGB(148, 208, 246),
	skyDeep = Color3.fromRGB(112, 172, 220),
	cream = Color3.fromRGB(250, 244, 230),
	creamDeep = Color3.fromRGB(228, 218, 198),
	honey = Color3.fromRGB(228, 178, 106),
	honeyDeep = Color3.fromRGB(194, 142, 80),
	slate = Color3.fromRGB(190, 200, 212),
	slateDeep = Color3.fromRGB(158, 170, 186),
	leaf = Color3.fromRGB(138, 206, 120),
	leafDeep = Color3.fromRGB(112, 184, 96),
	sea = Color3.fromRGB(78, 224, 230),
	seaDeep = Color3.fromRGB(52, 190, 205),
}
ToyPalette.COLORS = P

local function has(name: string, ...): boolean
	local low = name:lower()
	for _, word in ipairs({ ... }) do
		if low:find(word, 1, true) then
			return true
		end
	end
	return false
end

-- two tones, chosen so a 9-stud grid never puts the same value side by side
local function step(a: Color3, b: Color3, pos: Vector3): Color3
	local key = math.floor(pos.X / 9) + math.floor(pos.Z / 9) + math.floor(pos.Y / 9)
	return if key % 2 == 0 then a else b
end

local function classify(d: BasePart): string
	local m = d.Material.Name
	if m == "Water" or has(d.Name, "water", "pond", "falls", "river") then
		return "water"
	end
	if m == "Grass" or m == "LeafyGrass" or m == "Ground" then
		return "ground"
	end
	if has(d.Name, "grass", "fern", "moss", "hedge", "lawn", "turf", "leaves", "bush", "tree", "crop") then
		return "ground"
	end
	if m == "Neon" then
		return "neon"
	end
	if m == "Glass" or (d.Transparency and d.Transparency < 0.5 and m ~= "Neon") then
		return "glass"
	end
	if has(d.Name, "window") then
		return "glass"
	end
	if has(d.Name, "roof", "gable", "awning", "canopy", "chimney") then
		return "roof"
	end
	if has(d.Name, "street", "path", "road", "court", "market", "plaza", "floor", "step", "threshold", "tile", "sill", "streetfloor") then
		return "paving"
	end
	if m == "Wood" or m == "WoodPlanks" or has(d.Name, "post", "beam", "plank", "deck", "door", "frame", "fence", "rail", "gate", "cart", "barrel", "crate") then
		return "wood"
	end
	if m == "Metal" or m == "CorrodedMetal" or m == "DiamondPlate" or has(d.Name, "chain", "iron", "lamp", "lantern") then
		return "metal"
	end
	return "stone"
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

	local before, matsBefore = {}, {}
	local total = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and not skipped(d) then
			total += 1
			local key = string.format("%d,%d,%d", d.Color.R * 255, d.Color.G * 255, d.Color.B * 255)
			before[key] = (before[key] or 0) + 1
			matsBefore[d.Material.Name] = (matsBefore[d.Material.Name] or 0) + 1
		end
	end

	local counts = {}
	local changed = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and not skipped(d) then
			local role = classify(d)
			counts[role] = (counts[role] or 0) + 1
			local c = d.Color
			local m = d.Material
			if role == "water" then
				c = step(P.sea, P.seaDeep, d.Position)
			elseif role == "ground" then
				c = step(P.leaf, P.leafDeep, d.Position)
				m = if d.Material == Enum.Material.Ground then Enum.Material.LeafyGrass else Enum.Material.Grass
			elseif role == "neon" then
				-- keep the glow, warm it toward the palette
				c = step(P.butter, P.butterDeep, d.Position)
				m = Enum.Material.Neon
			elseif role == "glass" then
				c = P.sky
				m = Enum.Material.Glass
			elseif role == "roof" then
				c = step(P.coral, P.coralDeep, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "paving" then
				c = step(P.cream, P.slate, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "wood" then
				c = step(P.honey, P.honeyDeep, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "metal" then
				c = step(P.skyDeep, P.slateDeep, d.Position)
				m = Enum.Material.SmoothPlastic
			elseif role == "stone" then
				c = step(P.cream, P.slate, d.Position)
				m = Enum.Material.SmoothPlastic
			end
			if c ~= d.Color or m ~= d.Material then
				d.Color = c
				d.Material = m
				changed += 1
			end
		end
	end

	local after, matsAfter = {}, {}
	for _, d in ipairs(workspace:GetDescendants()) do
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
	print("[ToyPalette] after:  " .. top(after, 5))
	print(string.format("[ToyPalette] slate=%d rock=%d smooth=%d grass=%d", matsAfter.Slate or 0, matsAfter.Rock or 0, matsAfter.SmoothPlastic or 0, matsAfter.Grass or 0))
	print("[ToyPalette] roles: " .. (function()
		local out = {}
		for k, v in pairs(counts) do
			table.insert(out, k .. "=" .. v)
		end
		table.sort(out)
		return table.concat(out, " ")
	end)())

	local holder = workspace:FindFirstChild("VillageCavern")
	if holder then
		holder:SetAttribute("ToySlate", matsAfter.Slate or 0)
		holder:SetAttribute("ToyRock", matsAfter.Rock or 0)
		holder:SetAttribute("ToySmooth", matsAfter.SmoothPlastic or 0)
		holder:SetAttribute("ToyChanged", changed)
	end
	return changed
end

-- Interactables get a bright rim and a warm accent so a player knows where to walk.
function ToyPalette.rimInteractables()
	local rims = { "PlazaWellHead", "Shopfront", "Bank", "WellHead", "Shop_Sign", "AuctionHall" }
	local made = 0
	for _, d in ipairs(workspace:GetDescendants()) do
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
