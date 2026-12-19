--!nonstrict
-- ServerScriptService/BetaServer/RusticForms
-- Pass 60, part B: the shapes. Pass 58 gave everything the palette; this pass breaks the default
-- forms. Lollipop canopies on straight trunks become gnarled, leaning, split trees with flat layered
-- canopies, bare tips, hanging moss and roots. Boulder spheres become slabs and ledges. Roofs get a
-- ridge, fences a brace, crates an iron band, the water edge a stone kerb.
--
-- Nothing the game needs is moved or deleted: an old canopy or trunk is hidden (transparency 1,
-- shadow off) and the new form is built around it, collision untouched. Every count is printed.

local okSpots, TreeSpotsModule = pcall(function()
	return require(game:GetService("ReplicatedStorage"):WaitForChild("Shared", 5):WaitForChild("TreeSpots", 5))
end)
local TreeSpots = if okSpots and type(TreeSpotsModule) == "table" then TreeSpotsModule else {}

local Forms = {}

local M = Enum.Material
local P = {
	timberDark = Color3.fromRGB(96, 70, 48),
	timberMid = Color3.fromRGB(126, 94, 64),
	rust = Color3.fromRGB(124, 84, 58),
	stoneGrey = Color3.fromRGB(132, 130, 124),
	stoneWarm = Color3.fromRGB(158, 140, 116),
	moss = Color3.fromRGB(96, 124, 78),
	mossDeep = Color3.fromRGB(74, 98, 62),
	olive = Color3.fromRGB(88, 96, 58),
	umber = Color3.fromRGB(78, 60, 44),
	shadow = Color3.fromRGB(38, 34, 40),
}

local root = nil
local added = 0

local function folder(name, parent)
	if type(name) ~= "string" or (parent ~= nil and typeof(parent) ~= "Instance") then
		return nil
	end
	local base = if typeof(parent) == "Instance" then parent else root
	if typeof(base) ~= "Instance" then
		base = workspace
	end
	local f = base:FindFirstChild(name)
	if f and not f:IsA("Folder") then
		f:Destroy()
		f = nil
	end
	if not f then
		f = Instance.new("Folder")
		f.Name = name
		f.Parent = base
	end
	return f
end

local function part(name, cf, size, colour, material, parent)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(parent) ~= "Instance" or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material
	p.Parent = parent
	added += 1
	return p
end

local function seed(x, z)
	if type(x) ~= "number" or type(z) ~= "number"
		or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return 0
	end
	return math.abs(math.floor(x * 7.3 + z * 11.7))
end

-- ---------------------------------------------------------------- trees
local function isGreen(c)
	if typeof(c) ~= "Color3" then
		return false
	end
	return c.G > c.R + 0.03 and c.G > c.B + 0.03
end

local function isBark(c)
	if typeof(c) ~= "Color3" then
		return false
	end
	return c.R > c.B + 0.04 and c.R > 0.2 and c.G > c.B
end

local function looksLikeCanopy(d)
	if typeof(d) ~= "Instance" then
		return false
	end
	if not d:IsA("BasePart") then
		return false
	end
	local s = d.Size
	-- a `TreeSpot` is a 1-stud marker, not a canopy. A marker made a tree float 40 studs up.
	if math.max(s.X, s.Z) < 5 then
		return false
	end
	if d:IsA("Part") and d.Shape == Enum.PartType.Ball then
		return true
	end
	local round = math.abs(s.X - s.Z) < s.X * 0.45
	return round and s.X > 5 and isGreen(d.Color)
end

local groups = { "Foliage", "HG_Giant_Trees", "HG_TreeSpots" }

-- one gnarled tree per cluster of canopies
local function buildTree(centre, scale, dead, parent, s, spotName)
	if typeof(centre) ~= "Vector3" or type(scale) ~= "number" or scale ~= scale or math.abs(scale) == math.huge or scale <= 0 or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or typeof(parent) ~= "Instance" or (spotName ~= nil and type(spotName) ~= "string") or centre.X ~= centre.X or centre.Y ~= centre.Y or centre.Z ~= centre.Z or math.abs(centre.X) == math.huge or math.abs(centre.Y) == math.huge or math.abs(centre.Z) == math.huge then
		return
	end
	local h = (dead and 14 or 20) * scale
	local lean = CFrame.Angles(math.rad(((s % 9) - 4) * 1.6), math.rad(s % 360), math.rad(((s % 7) - 3) * 1.4))
	local base = CFrame.new(centre) * lean
	local trunkW = 3.4 * scale
	-- roots
	for i = 0, 3 do
		local a = math.rad(i * 90 + (s % 30))
		local r = CFrame.new(centre) * CFrame.Angles(0, a, 0)
		local rootFlare = part("Root flare", r * CFrame.new(1.2 * scale, 0.55, 0) * CFrame.Angles(0, 0, math.rad(-24)),
			Vector3.new(3.2 * scale, 0.55, 1.0 * scale), P.umber, M.Wood, parent)
		-- Pass 51: a thick root flare is solid scenery; players step over its low profile, not through it.
		if rootFlare then
			rootFlare.CanCollide = true
		end
	end
	-- lower trunk, leaning
	-- the trunk carries the name of the spot that built it, so a crown can be bound to its own tree
	local trunk = part("Tree trunk", base * CFrame.new(0, h * 0.3, 0), Vector3.new(trunkW, h * 0.62, trunkW * 0.92), P.timberDark, M.Wood, parent)
	if trunk then
		-- Pass 51: a big trunk is solid; CanQuery and CanTouch stay off so it never blocks a prompt or a touch.
		trunk.CanCollide = true
	end
	if spotName and trunk then
		trunk:SetAttribute("HG_SpotId", spotName)
	end
	-- split: a second trunk off the first at sixty percent
	local splitA = math.rad(((s % 5) - 2) * 9)
	local split = part("Tree trunk split", base * CFrame.new(0, h * 0.62, 0) * CFrame.Angles(0, 0, splitA) * CFrame.new(0, h * 0.22, 0),
		Vector3.new(trunkW * 0.62, h * 0.5, trunkW * 0.62), P.timberMid, M.Wood, parent)
	if split then
		-- Pass 51: the split trunk is solid scenery too, so the player cannot walk through the fork.
		split.CanCollide = true
	end
	if spotName and split then
		split:SetAttribute("HG_SpotId", spotName)
	end
	local top = base * CFrame.new(0, h * 0.95, 0)
	if dead then
		-- bare, broken limbs only
		for i = 1, 5 do
			local a = math.rad(i * 63 + (s % 20))
			local tilt = math.rad(28 + (i * 7) % 26)
			part("Dead branch", top * CFrame.Angles(0, a, 0) * CFrame.Angles(tilt, 0, 0) * CFrame.new(0, 2.2 * scale, 0),
				Vector3.new(0.6 * scale, 4.6 * scale, 0.6 * scale), P.umber, M.Wood, parent)
		end
		return
	end
	-- flat layered canopy: five overlapping slabs, wide and heavy, olive over moss
	local layers = 5
	for i = 1, layers do
		local w = (16 - i * 1.9) * scale
		local y = h * 0.62 + i * 1.55 * scale
		local off = CFrame.new(((s + i) % 5 - 2) * 0.7 * scale, y, ((s + i * 3) % 5 - 2) * 0.7 * scale)
		local tilt = CFrame.Angles(math.rad(((s + i * 11) % 7) - 3), math.rad((s + i * 37) % 360), math.rad(((s + i * 5) % 5) - 2))
		local colour = P.mossDeep
		if i % 3 == 0 then
			colour = P.olive
		elseif i % 3 == 2 then
			colour = P.moss
		end
		part("Canopy layer", base * off * tilt, Vector3.new(w, 2.4 * scale, w * 0.84), colour, M.LeafyGrass, parent)
	end
	-- heavy boughs under the canopy, so the crown has weight
	for i = 1, 3 do
		local a = math.rad(i * 120 + (s % 40))
		part("Tree bough", base * CFrame.Angles(0, a, 0) * CFrame.new(0, h * 0.66, 0) * CFrame.Angles(math.rad(62), 0, 0) * CFrame.new(0, 3.4 * scale, 0),
			Vector3.new(0.9 * scale, 7 * scale, 0.9 * scale), P.timberMid, M.Wood, parent)
	end
	-- bare branch tips above the canopy
	for i = 1, 3 do
		local a = math.rad(i * 120 + (s % 40))
		part("Bare tip", top * CFrame.Angles(0, a, 0) * CFrame.Angles(math.rad(56), 0, 0) * CFrame.new(0, 3.4 * scale, 0),
			Vector3.new(0.35 * scale, 1.4 * scale, 0.35 * scale), P.umber, M.Wood, parent)
	end
	-- hanging moss under the canopy edges
	for i = 1, 4 do
		local a = math.rad(i * 90 + (s % 25))
		local len = (1.6 + (i * 0.7)) * scale
		part("Hanging moss", base * CFrame.Angles(0, a, 0) * CFrame.new(3.4 * scale, h * 0.74 - len / 2, 0),
			Vector3.new(0.5, len, 0.5), P.moss, M.LeafyGrass, parent)
	end
end

local HIDE_RADIUS = 26
local SKY = 300

-- The ground under a spot, or nil. Collidable only, so a leaf is not a floor, and never a part this
-- pass built, so a tree cannot stand on the tree next to it.
local function groundUnder(x, z, treeFolder)
	if type(x) ~= "number" or type(z) ~= "number" or typeof(treeFolder) ~= "Instance" or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return nil
	end
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { treeFolder }
	local hit = workspace:Raycast(Vector3.new(x, SKY, z), Vector3.new(0, -SKY * 2, 0), params)
	if hit then
		return hit.Position.Y
	end
	return nil
end

-- A spot a tree already stands on is not built twice. `TreeDepth` runs from the boot and owns the
-- forest, so this pass fills only the spots no tree has taken.
local function occupied()
	local spots = {}
	local depth = workspace:FindFirstChild("HG_TreeDepth")
	if depth then
		for _, t in ipairs(depth:GetChildren()) do
			local trunk = t:FindFirstChild("Tree trunk", true)
			if trunk and trunk:IsA("BasePart") then
				table.insert(spots, trunk.Position)
			end
		end
	end
	return spots
end

-- hide a part of the old look. Pass 51: a hidden old trunk or canopy must not keep an invisible collider,
-- query hit or touch handler in the player's way.
local function hide(part)
	if typeof(part) ~= "Instance" or not part:IsA("BasePart") then
		return
	end
	part.Transparency = 1
	part.CastShadow = false
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part:SetAttribute("HG_HidBy", "RusticForms")
end

-- the old look, for hiding only. A builder never takes a spot from a crown.
local function oldLook()
	local canopies, trunks = {}, {}
	for _, gname in ipairs(groups) do
		local group = workspace:FindFirstChild(gname, true)
		if group then
			for _, d in ipairs(group:GetDescendants()) do
				if d:IsA("BasePart") and d.Transparency < 1 and not d:GetAttribute("HG_HidBy") then
					if looksLikeCanopy(d) then
						table.insert(canopies, d)
					elseif d.Size.Y > d.Size.X * 2.2 and d.Size.X < 8 and isBark(d.Color) then
						table.insert(trunks, d)
					end
				end
			end
		end
	end
	return canopies, trunks
end

function Forms.trees()
	local rebuilt, hidden, treeParts, noGround, held = 0, 0, 0, 0, 0
	local treeFolder = folder("Trees")
	local taken = occupied()
	local made = if type(TreeSpots.seed) == "function" then TreeSpots.seed() else 0
	local spotList = if type(TreeSpots.spotsFor) == "function" then TreeSpots.spotsFor("RusticForms") else nil
	local spots = if type(spotList) == "table" then spotList else {}
	local canopies, trunks = oldLook()
	for _, spot in ipairs(spots) do
		if typeof(spot) ~= "Instance" or not spot:IsA("BasePart") then
			continue
		end
		local x, z = spot.Position.X, spot.Position.Z
		local busy = false
		for _, s in ipairs(taken) do
			if (s - spot.Position).Magnitude < HIDE_RADIUS then
				busy = true
				break
			end
		end
		local floorY = nil
		if not busy then
			floorY = groundUnder(x, z, treeFolder)
		end
		if busy then
			held += 1
		elseif not floorY then
			noGround += 1
		else
			local s = seed(x, z)
			local before = added
			buildTree(Vector3.new(x, floorY - 0.6, z), (s % 13 == 0) and 1.8 or 1.0, (s % 17 == 0), treeFolder, s, spot.Name)
			treeParts += added - before
			rebuilt += 1
		end
		-- hide the old crowns and trunks around the spot, so the old look is not left beside the tree
		for _, c in ipairs(canopies) do
			if c.Transparency < 1 and (c.Position - spot.Position).Magnitude < HIDE_RADIUS then
				hide(c)
				hidden += 1
			end
		end
		for _, t in ipairs(trunks) do
			if t.Transparency < 1 and (t.Position - spot.Position).Magnitude < HIDE_RADIUS then
				hide(t)
				hidden += 1
			end
		end
	end
	print(string.format("[Forms] trees: %d spots seeded from HG_TreeSpots, %d gnarled built, %d old parts hidden, %d new parts, %d with no ground, %d held by TreeDepth",
		made, rebuilt, hidden, treeParts, noGround, held))
	return rebuilt
end

-- ---------------------------------------------------------------- boulders to slabs
function Forms.rocks()
	local rockFolder = folder("Rocks")
	local hidden, slabs, done = 0, 0, 0
	for _, name in ipairs({ "HG_RimGeology", "HG_HangingGardens", "HG_CliffFoundations", "HG_AbyssVeil" }) do
		local group = workspace:FindFirstChild(name, true)
		if group then
			for _, d in ipairs(group:GetDescendants()) do
				if d:IsA("Part") and d.Shape == Enum.PartType.Ball and d.Size.X > 10 and done < 60 then
					done += 1
					local s = seed(d.Position.X, d.Position.Z)
					local baseY = d.Position.Y - d.Size.Y / 2
					local base = CFrame.new(d.Position.X, baseY, d.Position.Z) * CFrame.Angles(0, math.rad(s % 360), 0)
					for i = 1, 3 do
						local slab = part("Rock slab", base * CFrame.new(((s + i) % 5) - 2, (i - 0.5) * 0.9, ((s + i * 3) % 5) - 2)
							* CFrame.Angles(math.rad(((s + i) % 9) - 4), 0, math.rad(((s + i * 2) % 7) - 3)),
							Vector3.new(d.Size.X * (1.1 - i * 0.14), 0.9, d.Size.Z * (0.9 - i * 0.1)),
							(i % 2 == 0) and P.stoneWarm or P.stoneGrey, M.Slate, rockFolder)
						if slab then
							-- Pass 51: the boulder slabs are the visible rock, so they are solid; no query or touch.
							slab.CanCollide = true
						end
						slabs += 1
					end
					d.Transparency = 1
					d.CastShadow = false
					-- Pass 51: the hidden old sphere used to keep an invisible collider inside the new slabs.
					d.CanCollide = false
					d.CanQuery = false
					d.CanTouch = false
					hidden += 1
				end
			end
		end
	end
	print(string.format("[Forms] rocks: %d spheres broken into %d slabs and ledges, %d spheres hidden", hidden, slabs, hidden))
end

-- ---------------------------------------------------------------- silhouettes
function Forms.details()
	local detail = folder("Details")
	local ridges, braces, bands, kerbs = 0, 0, 0, 0
	-- roof ridges: one board along the top edge of every roof
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and ridges < 70 then
			local n = string.lower(d.Name)
			if string.find(n, "roof") and d.Size.Y < 2 and (d.Size.X > 6 or d.Size.Z > 6) then
				local long = if d.Size.X > d.Size.Z then Vector3.new(d.Size.X, 0.5, 0.7) else Vector3.new(0.7, 0.5, d.Size.Z)
				part("Roof ridge", d.CFrame * CFrame.new(0, d.Size.Y / 2 + 0.25, 0), long, P.timberDark, M.WoodPlanks, detail)
				ridges += 1
			end
		end
	end
	-- fence braces: one diagonal per fence panel
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and braces < 90 then
			local n = string.lower(d.Name)
			if (string.find(n, "fence") or string.find(n, "picket") or string.find(n, "paling")) and d.Size.Y > 1.5 and d.Size.Y < 8 then
				local alongZ = d.Size.Z > d.Size.X
				local braceLength = (if alongZ then d.Size.Z else d.Size.X) * 0.9
				local braceCf = if alongZ then d.CFrame * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles(0, 0, math.rad(28)) else d.CFrame * CFrame.Angles(0, 0, math.rad(28))
				part("Fence brace", braceCf, Vector3.new(braceLength, 0.28, 0.28), P.timberMid, M.WoodPlanks, detail)
				braces += 1
			end
		end
	end
	-- crate bands
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and bands < 50 then
			if string.lower(d.Name) == "crate" then
				part("Crate band", d.CFrame * CFrame.new(0, d.Size.Y * 0.28, 0), Vector3.new(d.Size.X * 1.02, 0.16, d.Size.Z * 1.02),
					P.rust, M.CorrodedMetal, detail)
				bands += 1
			end
		end
	end
	-- water edge: a stone kerb on the near side of every water part
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and kerbs < 40 then
			local n = string.lower(d.Name)
			if (string.find(n, "water") or string.find(n, "pool") or string.find(n, "stream")) and (d.Size.X > 8 or d.Size.Z > 8) then
				if d.Size.X >= d.Size.Z then
					part("Water kerb", d.CFrame * CFrame.new(0, d.Size.Y / 2 + 0.3, d.Size.Z / 2),
						Vector3.new(d.Size.X, 0.9, 1.2), P.stoneWarm, M.Slate, detail)
				else
					part("Water kerb", d.CFrame * CFrame.new(d.Size.X / 2, d.Size.Y / 2 + 0.3, 0) * CFrame.Angles(0, math.pi / 2, 0),
						Vector3.new(d.Size.Z, 0.9, 1.2), P.stoneWarm, M.Slate, detail)
				end
				kerbs += 1
			end
		end
	end
	print(string.format("[Forms] silhouettes: %d roof ridges, %d fence braces, %d crate bands, %d water kerbs", ridges, braces, bands, kerbs))
end

-- ---------------------------------------------------------------- audit: default forms left
function Forms.audit()
	local rows = {}
	local function add(name, n)
		if n > 0 then
			table.insert(rows, string.format("%s|%d", name, n))
		end
	end
	for _, g in ipairs(workspace:GetChildren()) do
		local spheres, cubes = 0, 0
		if g:IsA("Model") or g:IsA("Folder") then
			for _, d in ipairs(g:GetDescendants()) do
				if d:IsA("BasePart") then
					if d:IsA("Part") and d.Shape == Enum.PartType.Ball then
						spheres += 1
					elseif d:IsA("Part") and d.Shape == Enum.PartType.Block and math.abs(d.Size.X - d.Size.Y) < 0.05
						and math.abs(d.Size.Y - d.Size.Z) < 0.05 and d.Size.X > 4 then
						cubes += 1
					end
				end
			end
		end
		add(g.Name, spheres + cubes)
	end
	table.sort(rows, function(a, b)
		return tonumber(a:match("|(%d+)")) > tonumber(b:match("|(%d+)"))
	end)
	local shown = {}
	for i = 1, math.min(#rows, 12) do
		table.insert(shown, rows[i])
	end
	print("[Forms] audit, default forms left (spheres and big cubes): " .. table.concat(shown, ", "))
	return rows
end

function Forms.start()
	root = workspace:FindFirstChild("HG_RusticLook")
	if root and not root:IsA("Folder") then
		root = workspace
	end
	if not root then
		root = workspace
	end
	print("[Forms] pass 60: shapes")
	Forms.trees()
	Forms.rocks()
	Forms.details()
	Forms.audit()
	print(string.format("[Forms] done: %d new parts this pass", added))
end

return Forms
