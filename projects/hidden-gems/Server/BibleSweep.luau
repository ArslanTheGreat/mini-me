--!nonstrict
-- ServerScriptService/BetaServer/BibleSweep
-- The look-and-behaviour standard, checked against the whole place and then fixed.
-- It runs last, after the palette, the mine and the critters exist. It can change Material and
-- Color only: nothing is moved, resized or deleted.

local BibleSweep = {}

local function setValue(v, name)
	v.Value = name
end

local CREAM = Color3.fromRGB(250, 244, 230)
local SLATE = Color3.fromRGB(206, 212, 214)
local STONE = Color3.fromRGB(226, 216, 196)
local CORAL = Color3.fromRGB(242, 126, 110)
local HONEY = Color3.fromRGB(228, 178, 106)
local LEAF = Color3.fromRGB(138, 206, 120)
local DEEPLEAF = Color3.fromRGB(112, 184, 96)
local TURQUOISE = Color3.fromRGB(78, 224, 230)
local VIOLET = Color3.fromRGB(176, 132, 242)
local WHITE = Color3.fromRGB(255, 255, 255)

BibleSweep.RANK = {
	C = SLATE,
	B = LEAF,
	A = TURQUOISE,
	S = VIOLET,
	SS = WHITE,
}

BibleSweep.TIER_RANK = { timber = "C", dark = "B", vault = "S" }

local ALLOWED = {
	{ name = "cream", color = CREAM },
	{ name = "light slate", color = SLATE },
	{ name = "warm stone", color = STONE },
	{ name = "coral", color = CORAL },
	{ name = "honey", color = HONEY },
	{ name = "leaf green", color = LEAF },
	{ name = "deep green", color = DEEPLEAF },
	{ name = "turquoise", color = TURQUOISE },
	{ name = "violet S", color = VIOLET },
	{ name = "white SS", color = WHITE },
}

local ALLOWED_MATERIALS = {
	SmoothPlastic = true,
	Grass = true,
	Wood = true,
	WoodPlanks = true,
	Slate = true,
	Neon = true,
	Glass = true,
}

local function nearestAllowed(c: Color3): (Color3, string)
	if typeof(c) ~= "Color3" or c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then
		return CREAM, "cream"
	end
	local best, bestName, bestDist = CREAM, "cream", math.huge
	for _, entry in ipairs(ALLOWED) do
		local d = (entry.color.R - c.R) ^ 2 + (entry.color.G - c.G) ^ 2 + (entry.color.B - c.B) ^ 2
		if d < bestDist then
			best, bestName, bestDist = entry.color, entry.name, d
		end
	end
	return best, bestName
end

local function insideSeam(part: BasePart): string?
	if typeof(part) ~= "Instance" or not part:IsA("BasePart") then
		return nil
	end
	local node = part:FindFirstAncestorOfClass("Model")
	while node do
		local tier = node:GetAttribute("SeamTier")
		if type(tier) == "string" then
			return tier
		end
		node = node:FindFirstAncestorOfClass("Model")
	end
	return nil
end

local function roleOf(d: BasePart): string
	if typeof(d) ~= "Instance" or not d:IsA("BasePart") then
		return "stone"
	end
	local m = d.Material.Name
	local low = d.Name:lower()
	if insideSeam(d) then
		return "seam"
	end
	if m == "Neon" then
		return "glow"
	end
	if m == "Glass" then
		return "glass"
	end
	if m == "Grass" or m == "LeafyGrass" or m == "Ground" then
		return "ground"
	end
	if low:find("grass") or low:find("fern") or low:find("moss") or low:find("hedge") or low:find("leaf") then
		return "ground"
	end
	if m == "Wood" or m == "WoodPlanks" or low:find("post") or low:find("beam") or low:find("plank") or low:find("door") or low:find("fence") then
		return "wood"
	end
	if low:find("roof") or low:find("gable") or low:find("awning") or low:find("canopy") then
		return "roof"
	end
	if low:find("water") or low:find("pond") or low:find("falls") then
		return "water"
	end
	return "stone"
end

local function targetColour(d: BasePart, role: string): Color3
	if typeof(d) ~= "Instance" or not d:IsA("BasePart") then
		return CREAM
	end
	if type(role) ~= "string" then
		role = "stone"
	end
	if role == "seam" then
		local tier = insideSeam(d) or "timber"
		local rank = BibleSweep.TIER_RANK[tier] or "C"
		return BibleSweep.RANK[rank]
	elseif role == "ground" then
		local key = math.floor(d.Position.X / 9) + math.floor(d.Position.Z / 9)
		return if key % 2 == 0 then LEAF else DEEPLEAF
	elseif role == "wood" then
		return HONEY
	elseif role == "roof" then
		return CORAL
	elseif role == "water" then
		return TURQUOISE
	elseif role == "glow" then
		return HONEY
	elseif role == "glass" then
		return TURQUOISE
	end
	-- the mine is a mine: its rock reads as light slate, never as Wellmouth cream
	local inMine = d:FindFirstAncestor("VillageCavern") ~= nil
	if inMine then
		return SLATE
	end
	local key = math.floor(d.Position.X / 9) + math.floor(d.Position.Z / 9) + math.floor(d.Position.Y / 9)
	if key % 3 == 0 then
		return STONE
	elseif key % 3 == 1 then
		return CREAM
	end
	return SLATE
end

local function targetMaterial(d: BasePart, role: string): Enum.Material
	if typeof(d) ~= "Instance" or not d:IsA("BasePart") then
		return Enum.Material.SmoothPlastic
	end
	if type(role) ~= "string" then
		return Enum.Material.SmoothPlastic
	end
	if role == "seam" then
		return if d.Name == "Core" then Enum.Material.Neon else Enum.Material.Glass
	elseif role == "ground" then
		return Enum.Material.Grass
	elseif role == "wood" then
		return Enum.Material.WoodPlanks
	elseif role == "glow" then
		return Enum.Material.Neon
	elseif role == "glass" then
		return Enum.Material.Glass
	end
	return Enum.Material.SmoothPlastic
end

local function isCharacter(d: Instance): boolean
	if typeof(d) ~= "Instance" then
		return false
	end
	local model = d:FindFirstAncestorOfClass("Model")
	return model ~= nil and model:FindFirstChildOfClass("Humanoid") ~= nil
end

local function skipped(d: Instance): boolean
	if typeof(d) ~= "Instance" then
		return true
	end
	if isCharacter(d) then
		return true
	end
	local folder = d:FindFirstAncestorOfClass("Folder")
	local name = d:FindFirstAncestorOfClass("Model")
	local function inside(node: Instance?): boolean
		while node do
			if node.Name == "MineAssist" or node.Name == "DeepWellGirls" then
				return true
			end
			node = node.Parent
		end
		return false
	end
	_ = folder
	_ = name
	return inside(d)
end

local function keyOf(c: Color3): string
	if typeof(c) ~= "Color3" or c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then
		return "0,0,0"
	end
	return string.format("%d,%d,%d", math.floor(c.R * 255 + 0.5), math.floor(c.G * 255 + 0.5), math.floor(c.B * 255 + 0.5))
end

-- ---------------------------------------------------------------- 1. audit and fix
function BibleSweep.audit(fix: boolean)
	if type(fix) ~= "boolean" then
		fix = false
	end
	local badMaterial, badColour = {}, {}
	local matCount, colCount = 0, 0
	local fixedMat, fixedCol = 0, 0
	local total = 0
	local scanned = 0
	-- Round 7: yield through the whole-place scan so a Studio boot cannot hit its execution-time limit.
	for _, d in ipairs(workspace:GetDescendants()) do
		scanned += 1
		if scanned % 5000 == 0 then
			task.wait()
		end
		if d:IsA("BasePart") and not skipped(d) then
			total += 1
			local matName = d.Material.Name
			local colourKey = keyOf(d.Color)
			local matOk = ALLOWED_MATERIALS[matName] == true
			local _, colourName = nearestAllowed(d.Color)
			local colOk = colourName ~= nil and (function()
				for _, entry in ipairs(ALLOWED) do
					if entry.name == colourName then
						return entry.color == d.Color
					end
				end
				return false
			end)()
			if not matOk then
				matCount += 1
				badMaterial[matName] = (badMaterial[matName] or 0) + 1
			end
			if not colOk then
				colCount += 1
				badColour[colourKey] = (badColour[colourKey] or 0) + 1
			end
			if fix then
				local role = roleOf(d)
				local wantColour = targetColour(d, role)
				local wantMaterial = targetMaterial(d, role)
				if wantMaterial ~= d.Material then
					d.Material = wantMaterial
					fixedMat += 1
				end
				if wantColour ~= d.Color then
					d.Color = wantColour
					fixedCol += 1
				end
			end
		end
	end

	local function top(map, n)
		local list = {}
		for key, v in pairs(map) do
			table.insert(list, { key, v })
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

	local result = {
		total = total,
		badMaterialCount = matCount,
		badColourCount = colCount,
		badMaterials = top(badMaterial, 8),
		badColours = top(badColour, 8),
		fixedMaterial = fixedMat,
		fixedColour = fixedCol,
	}
	return result
end

-- ---------------------------------------------------------------- 2. value steps
-- Two parts that touch and share exactly the same value get one step apart. Small parts move
-- their colour, never their position.
function BibleSweep.valueSteps(fix: boolean): (number, number)
	if type(fix) ~= "boolean" then
		fix = false
	end
	local grid = {}
	local cell = 4
	local function cellKey(p: Vector3): string
		return string.format("%d|%d|%d", math.floor(p.X / cell), math.floor(p.Y / cell), math.floor(p.Z / cell))
	end
	local parts = {}
	local scanned = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		scanned += 1
		if scanned % 5000 == 0 then
			task.wait()
		end
		if d:IsA("BasePart") and not skipped(d) and d.Transparency < 0.95 then
			table.insert(parts, d)
			local cellId = cellKey(d.Position)
			grid[cellId] = grid[cellId] or {}
			table.insert(grid[cellId], d)
		end
	end
	local function touching(a: BasePart, b: BasePart): boolean
		local ae, be = a.CFrame, b.CFrame
		local as, bs = a.Size, b.Size
		local gap = 0.06
		local ax, ay, az = ae.Position.X, ae.Position.Y, ae.Position.Z
		local bx, by, bz = be.Position.X, be.Position.Y, be.Position.Z
		return math.abs(ax - bx) <= (as.X + bs.X) / 2 + gap
			and math.abs(ay - by) <= (as.Y + bs.Y) / 2 + gap
			and math.abs(az - bz) <= (as.Z + bs.Z) / 2 + gap
	end
	local pairsFound, stepped = 0, 0
	local seen = {}
	local cells = 0
	for k, list in pairs(grid) do
		cells += 1
		if cells % 2000 == 0 then
			task.wait()
		end
		for i = 1, #list do
			for j = i + 1, #list do
				local a, b = list[i], list[j]
				if a.Color == b.Color and not seen[a] and touching(a, b) then
					pairsFound += 1
					seen[b] = true
					if fix and b.Transparency < 0.95 then
						local role = roleOf(b)
						if role ~= "seam" and role ~= "glow" then
							-- one clear step inside the same family
							local c = b.Color
							if c == CREAM then
								b.Color = STONE
							elseif c == STONE then
								b.Color = CREAM
							elseif c == LEAF then
								b.Color = DEEPLEAF
							elseif c == DEEPLEAF then
								b.Color = LEAF
							elseif c == SLATE then
								b.Color = CREAM
							end
							if b.Color ~= c then
								stepped += 1
							end
						end
					end
				end
			end
		end
	end
	return pairsFound, stepped
end

-- ---------------------------------------------------------------- 3. rims
local RIM_STYLE = { fill = 1, outline = 0.1 }

local function addRim(instance: Instance, colour: Color3): boolean
	if typeof(instance) ~= "Instance" then
		return false
	end
	if instance:FindFirstChild("Rim") or instance:FindFirstChild("BibleRim") then
		return false
	end
	local h = Instance.new("Highlight")
	h.Name = "BibleRim"
	h.FillTransparency = RIM_STYLE.fill
	h.OutlineColor = colour
	h.OutlineTransparency = RIM_STYLE.outline
	h.Parent = instance
	return true
end

function BibleSweep.rims()
	local added, checked = 0, 0
	-- seams and creatures carry their rank colour
	local scanned = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		scanned += 1
		if scanned % 5000 == 0 then
			task.wait()
		end
		if d:IsA("Model") then
			local tier = d:GetAttribute("SeamTier")
			local kind = d:GetAttribute("Kind")
			if type(tier) == "string" then
				checked += 1
				local rank = BibleSweep.TIER_RANK[tier] or "C"
				if addRim(d, BibleSweep.RANK[rank]) then
					added += 1
				end
			elseif type(kind) == "string" then
				checked += 1
				local tierName = if d:FindFirstAncestor("VillageCavern") then "vault" else "vault"
				local rank = BibleSweep.TIER_RANK[tierName] or "S"
				if addRim(d, BibleSweep.RANK[rank]) then
					added += 1
				end
			end
		end
	end
	-- the places a player walks to, and the girls
	local holders = {
		{ "MineMouth", CORAL },
		{ "DeepWellPortal", VIOLET },
		{ "PlazaWellHead", HONEY },
		{ "Shopfront", HONEY },
		{ "Girl_miner", HONEY },
		{ "Girl_fighter", TURQUOISE },
	}
	for _, entry in ipairs(holders) do
		local found = 0
		local nextYield = 0
		for _, d in ipairs(workspace:GetDescendants()) do
			nextYield += 1
			if nextYield % 5000 == 0 then
				task.wait()
			end
			if d:IsA("Model") and d.Name:find(entry[1], 1, true) then
				found += 1
				checked += 1
				if addRim(d, entry[2]) then
					added += 1
				end
			end
		end
		if found == 0 then
			print("[BibleSweep] rim target missing: " .. entry[1])
		end
	end
	return checked, added
end

-- ---------------------------------------------------------------- run
function BibleSweep.start()
	local before = BibleSweep.audit(false)
	print(string.format("[Bible] before: parts=%d badMaterial=%d [%s] badColour=%d [%s]",
		before.total, before.badMaterialCount, before.badMaterials, before.badColourCount, before.badColours))
	local after = BibleSweep.audit(true)
	local pairsFound, stepped = BibleSweep.valueSteps(true)
	local rimChecked, rimAdded = BibleSweep.rims()
	local check = BibleSweep.audit(false)
	print(string.format("[Bible] fixed material=%d colour=%d", after.fixedMaterial, after.fixedColour))
	print(string.format("[Bible] value steps: touchingSameValue=%d stepped=%d", pairsFound, stepped))
	print(string.format("[Bible] rims: targets=%d added=%d", rimChecked, rimAdded))
	print(string.format("[Bible] after: badMaterial=%d badColour=%d", check.badMaterialCount, check.badColourCount))

	local holder = workspace:FindFirstChild("VillageCavern")
	if holder then
		holder:SetAttribute("BibleBadMaterial", check.badMaterialCount)
		holder:SetAttribute("BibleBadColour", check.badColourCount)
		holder:SetAttribute("BibleFixedMaterial", after.fixedMaterial)
		holder:SetAttribute("BibleFixedColour", after.fixedColour)
		holder:SetAttribute("BibleValuePairs", pairsFound)
		holder:SetAttribute("BibleValueStepped", stepped)
		holder:SetAttribute("BibleRims", rimAdded)
	end
	return check
end

return BibleSweep
