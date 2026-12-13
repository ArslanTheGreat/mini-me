--!nonstrict
-- ServerScriptService/BetaServer/RusticForms
-- Pass 60, part B: the shapes. Pass 58 gave everything the palette; this pass breaks the default
-- forms. Lollipop canopies on straight trunks become gnarled, leaning, split trees with flat layered
-- canopies, bare tips, hanging moss and roots. Boulder spheres become slabs and ledges. Roofs get a
-- ridge, fences a brace, crates an iron band, the water edge a stone kerb.
--
-- Nothing the game needs is moved or deleted: an old canopy or trunk is hidden (transparency 1,
-- shadow off) and the new form is built around it, collision untouched. Every count is printed.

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
	local f = (parent or root):FindFirstChild(name)
	if not f then
		f = Instance.new("Folder")
		f.Name = name
		f.Parent = parent or root
	end
	return f
end

local function part(name, cf, size, colour, material, parent)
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
	return math.abs(math.floor(x * 7.3 + z * 11.7))
end

-- ---------------------------------------------------------------- trees
local function isGreen(c)
	return c.G > c.R + 0.03 and c.G > c.B + 0.03
end

local function isBark(c)
	return c.R > c.B + 0.04 and c.R > 0.2 and c.G > c.B
end

local function looksLikeCanopy(d)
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

local function collect(group)
	local canopies, trunks, others = {}, {}, {}
	for _, d in ipairs(group:GetDescendants()) do
		-- a part TreeDepth or an earlier pass already hid is gone from the picture. Rebuilding on it
		-- puts a second tree exactly where nothing can be seen.
		if d:IsA("BasePart") and d.Transparency < 1 and not d:GetAttribute("HG_HidBy") then
			if looksLikeCanopy(d) then
				table.insert(canopies, d)
			elseif d.Size.Y > d.Size.X * 2.2 and d.Size.X < 8 and isBark(d.Color) then
				table.insert(trunks, d)
			else
				table.insert(others, d)
			end
		end
	end
	return canopies, trunks, others
end

-- one gnarled tree per cluster of canopies
local function buildTree(centre, scale, dead, parent, s)
	local h = (dead and 14 or 20) * scale
	local lean = CFrame.Angles(math.rad(((s % 9) - 4) * 1.6), math.rad(s % 360), math.rad(((s % 7) - 3) * 1.4))
	local base = CFrame.new(centre) * lean
	local trunkW = 3.4 * scale
	-- roots
	for i = 0, 3 do
		local a = math.rad(i * 90 + (s % 30))
		local r = CFrame.new(centre) * CFrame.Angles(0, a, 0)
		part("Root flare", r * CFrame.new(1.2 * scale, 0.25, 0) * CFrame.Angles(0, 0, math.rad(24)),
			Vector3.new(3.2 * scale, 0.55, 1.0 * scale), P.umber, M.Wood, parent)
	end
	-- lower trunk, leaning
	part("Tree trunk", base * CFrame.new(0, h * 0.3, 0), Vector3.new(trunkW, h * 0.62, trunkW * 0.92), P.timberDark, M.Wood, parent)
	-- split: a second trunk off the first at sixty percent
	local splitA = math.rad(((s % 5) - 2) * 9)
	part("Tree trunk split", base * CFrame.new(0, h * 0.62, 0) * CFrame.Angles(0, 0, splitA) * CFrame.new(0, h * 0.22, 0),
		Vector3.new(trunkW * 0.62, h * 0.5, trunkW * 0.62), P.timberMid, M.Wood, parent)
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
			if trunk then
				table.insert(spots, trunk.Position)
			end
		end
	end
	return spots
end

-- hide a part of the old look. Collision untouched, as every pass since 60 has done it.
local function hide(part)
	part.Transparency = 1
	part.CastShadow = false
	part:SetAttribute("HG_HidBy", "RusticForms")
end

function Forms.trees()
	local rebuilt, hidden, treeParts, noGround = 0, 0, 0, 0
	local treeFolder = folder("Trees")
	local handled = {}
	local taken = occupied()
	for _, gname in ipairs(groups) do
		local group = workspace:FindFirstChild(gname, true)
		if group then
			local canopies, trunks = collect(group)
			for _, canopy in ipairs(canopies) do
				local done = false
				for _, c in ipairs(handled) do
					if (c - canopy.Position).Magnitude < HIDE_RADIUS then
						done = true
						break
					end
				end
				if not done then
					for _, spot in ipairs(taken) do
						if (spot - canopy.Position).Magnitude < HIDE_RADIUS then
							done = true
							break
						end
					end
				end
				if not done then
					table.insert(handled, canopy.Position)
					local s = seed(canopy.Position.X, canopy.Position.Z)
					local big = (s % 13 == 0)
					local dead = (s % 17 == 0)
					-- the base is the ground under this spot, never a height taken from the old canopy
					local floorY = groundUnder(canopy.Position.X, canopy.Position.Z, treeFolder)
					if floorY then
						local before = added
						buildTree(Vector3.new(canopy.Position.X, floorY - 0.6, canopy.Position.Z), big and 1.8 or 1.0, dead, treeFolder, s)
						treeParts += added - before
						rebuilt += 1
					else
						noGround += 1
					end
					-- hide the lollipop and its straight trunk together, at one radius, so a crown can
					-- never lose its trunk and stay in the picture
					for _, c2 in ipairs(canopies) do
						if (c2.Position - canopy.Position).Magnitude < HIDE_RADIUS then
							hide(c2)
							hidden += 1
						end
					end
					for _, t in ipairs(trunks) do
						if (t.Position - canopy.Position).Magnitude < HIDE_RADIUS then
							hide(t)
							hidden += 1
						end
					end
				end
			end
		end
	end
	print(string.format("[Forms] trees: %d rebuilt gnarled, %d old canopy or trunk parts hidden, %d new parts, %d spots with no ground (hidden, no tree)", rebuilt, hidden, treeParts, noGround))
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
					local base = CFrame.new(d.Position) * CFrame.Angles(0, math.rad(s % 360), 0)
					for i = 1, 3 do
						part("Rock slab", base * CFrame.new(((s + i) % 5) - 2, i * 1.1 - 2, ((s + i * 3) % 5) - 2)
							* CFrame.Angles(math.rad(((s + i) % 9) - 4), 0, math.rad(((s + i * 2) % 7) - 3)),
							Vector3.new(d.Size.X * (1.1 - i * 0.14), 0.9, d.Size.Z * (0.9 - i * 0.1)),
							(i % 2 == 0) and P.stoneWarm or P.stoneGrey, M.Slate, rockFolder)
						slabs += 1
					end
					d.Transparency = 1
					d.CastShadow = false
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
			if string.find(n, "roof") and d.Size.Y < 2 and d.Size.X > 6 then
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
				part("Fence brace", d.CFrame * CFrame.Angles(0, 0, math.rad(28)), Vector3.new(d.Size.X * 0.9, 0.28, 0.28),
					P.timberMid, M.WoodPlanks, detail)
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
			if (string.find(n, "water") or string.find(n, "pool") or string.find(n, "stream")) and d.Size.X > 8 then
				part("Water kerb", d.CFrame * CFrame.new(0, d.Size.Y / 2 + 0.3, d.Size.Z / 2),
					Vector3.new(d.Size.X, 0.9, 1.2), P.stoneWarm, M.Slate, detail)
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
