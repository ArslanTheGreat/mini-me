--!nonstrict
-- ServerScriptService/BetaServer/TreeDepth
-- Pass 102: same tree function as pass 101, a correct set of trees.
--   roots: 3 to 5 flare out of the trunk and sink a stud into the soil
--   trunk: one lean, a taper, two bark ridges that catch the light
--   branches: three-way splits, two levels, each fork narrower, a few dead stubs
--   canopy: three tones (dark under, mid body, light top), uneven outline, gaps for sky
-- Selection is narrow on purpose: only the old canopy groups, only parts over 5 studs across, one tree
-- per 26-stud cluster, and it stops at 102. Every count is printed, before and after.
-- The old tree parts stay in the place. They are hidden (transparency 1, no shadow), never deleted.

local CollectionService = game:GetService("CollectionService")

local TreeDepth = {}

local M = Enum.Material
local BARK = Color3.fromRGB(96, 70, 48)
local BARK_LIGHT = Color3.fromRGB(136, 104, 72)
local ROOT_C = Color3.fromRGB(82, 60, 44)
local LEAF_DARK = Color3.fromRGB(64, 88, 54)
local LEAF_MID = Color3.fromRGB(88, 112, 60)
local LEAF_LIGHT = Color3.fromRGB(126, 148, 84)
local DEAD = Color3.fromRGB(88, 78, 64)

local LIMIT = 102
local CLUSTER = 26
local MIN_WIDTH = 5
local GROUPS = { "Foliage", "HG_Giant_Trees", "HG_TreeSpots" }

local function part(parent, name, cf, size, colour, material)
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
	return p
end

local function rng(seed)
	local s = seed % 2147483647
	if s <= 0 then
		s += 2147483646
	end
	return function(a, b)
		s = (s * 16807) % 2147483647
		local f = (s - 1) / 2147483646
		return a + (b - a) * f
	end
end

-- one tree, all parameters in, nothing hidden
function TreeDepth.tree(parent, centre: Vector3, scale: number, seed: number, dead: boolean)
	local r = rng(seed)
	local folder = Instance.new("Folder")
	folder.Name = "Tree"
	folder:SetAttribute("HG_Tree", true)
	folder.Parent = parent

	local lean = CFrame.Angles(math.rad(r(-6, 6)), math.rad(r(0, 360)), math.rad(r(-4, 4)))
	local base = CFrame.new(centre) * lean
	local trunkH = (18 + r(-2, 3)) * scale
	local trunkW = (3.2 + r(-0.3, 0.4)) * scale

	-- roots: three to five, swelling out and sinking a stud into the soil
	local roots = math.floor(r(3.4, 5.4))
	for i = 1, roots do
		local a = math.rad((i - 1) * (360 / roots) + r(-12, 12))
		local len = (3.0 + r(0, 2.2)) * scale
		local c = CFrame.new(centre) * CFrame.Angles(0, a, 0)
		part(folder, "Tree root", c * CFrame.new(len * 0.45, -0.9, 0) * CFrame.Angles(0, 0, math.rad(r(10, 20))),
			Vector3.new(len, 1.0 * scale, 1.2 * scale), ROOT_C, M.Wood)
	end

	-- trunk: three segments, each narrower, so the eye reads the taper
	local segs = 3
	local y = 0
	local w = trunkW
	for i = 1, segs do
		local segH = trunkH / segs
		base = base * CFrame.Angles(math.rad(r(-2.5, 2.5)), math.rad(r(-4, 4)), math.rad(r(-2, 2)))
		part(folder, "Tree trunk", base * CFrame.new(0, y + segH * 0.5, 0), Vector3.new(w, segH, w * 0.94), BARK, M.Wood)
		if i == 1 then
			for k = 1, 2 do
				local ang = math.rad(r(0, 360))
				part(folder, "Bark ridge", base * CFrame.Angles(0, ang, 0) * CFrame.new(0, segH * 0.45, w * 0.46),
					Vector3.new(0.5 * scale, segH * 0.7, 0.5 * scale), BARK_LIGHT, M.Wood)
			end
		end
		y += segH
		w *= 0.78
	end
	local crown = base * CFrame.new(0, y, 0)

	-- branches: two levels, each fork three ways and each narrower than its parent
	local function fork(fromCf, len, thick, level)
		for i = 1, 3 do
			local yaw = math.rad(i * 120 + r(-25, 25))
			local pitch = math.rad(r(38, 58) - level * 8)
			local dir = fromCf * CFrame.Angles(0, yaw, 0) * CFrame.Angles(pitch, 0, 0)
			part(folder, "Tree branch", dir * CFrame.new(0, len * 0.5, 0), Vector3.new(thick, len, thick * 0.9), BARK, M.Wood)
			local tip = dir * CFrame.new(0, len, 0)
			if level < 2 then
				fork(tip, len * 0.6, thick * 0.6, level + 1)
			elseif i ~= 2 then
				part(folder, "Dead stub", tip * CFrame.Angles(math.rad(r(60, 110)), 0, 0) * CFrame.new(0, 0.9 * scale, 0),
					Vector3.new(0.3 * scale, 1.8 * scale, 0.3 * scale), DEAD, M.Wood)
			end
		end
	end
	if dead then
		for i = 1, 4 do
			local yaw = math.rad(i * 88 + r(-20, 20))
			part(folder, "Dead branch", crown * CFrame.Angles(0, yaw, 0) * CFrame.Angles(math.rad(r(40, 70)), 0, 0) * CFrame.new(0, 2.4 * scale, 0),
				Vector3.new(0.5 * scale, 5 * scale, 0.5 * scale), DEAD, M.Wood)
		end
		return folder
	end

	fork(crown * CFrame.new(0, -trunkH * 0.18, 0), 4.6 * scale, 1.1 * scale, 1)

	-- canopy: clusters in three tones on an uneven outline, with gaps
	local function cluster(name, tone, count, radius, height, sizeScale)
		for i = 1, count do
			local a = r(0, math.pi * 2)
			local d = r(radius * 0.35, radius)
			local off = Vector3.new(math.cos(a) * d, height + r(-1.4, 1.8) * scale, math.sin(a) * d)
			local p = part(folder, name, crown * CFrame.new(off) * CFrame.Angles(0, r(0, 360), 0),
				Vector3.new(r(4.2, 6.4) * scale * sizeScale, r(2.0, 3.0) * scale, r(4.2, 6.4) * scale * sizeScale),
				tone, M.LeafyGrass)
			p:SetAttribute("HG_Sway", true)
			p:SetAttribute("HG_TreeBase", centre)
			CollectionService:AddTag(p, "TreeCanopy")
		end
	end
	cluster("Canopy dark", LEAF_DARK, 5, 5.4 * scale, 1.2 * scale, 1.05)
	cluster("Canopy mid", LEAF_MID, 6, 4.6 * scale, 3.4 * scale, 0.95)
	cluster("Canopy light", LEAF_LIGHT, 4, 3.2 * scale, 5.6 * scale, 0.8)
	return folder
end

-- a canopy part of the old forest: green, over 5 studs across, not a trunk, branch or root
local function canopyPart(d)
	if not d:IsA("BasePart") then
		return false
	end
	if math.max(d.Size.X, d.Size.Z) <= MIN_WIDTH then
		return false
	end
	local n = string.lower(d.Name)
	if string.find(n, "trunk") or string.find(n, "branch") or string.find(n, "bough") or string.find(n, "root") then
		return false
	end
	local c = d.Color
	if not (c.G > c.R - 0.02 and c.G > c.B + 0.02) then
		return false
	end
	if d:IsA("Part") and d.Shape == Enum.PartType.Ball then
		return true
	end
	return math.abs(d.Size.X - d.Size.Z) < d.Size.X * 0.6
end

local function treeNameCount()
	local n = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and (string.find(string.lower(d.Name), "tree") or d:HasTag("TreeCanopy")) then
			n += 1
		end
	end
	return n
end

local function partCount()
	local n = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") then
			n += 1
		end
	end
	return n
end

function TreeDepth.run()
	local t0 = os.clock()
	local parts0 = partCount()
	local named0 = treeNameCount()

	-- undo pass 101: its trees go by their parent folder, and every bush, hedge or grass part it hid comes back
	local old = workspace:FindFirstChild("HG_TreeDepth")
	local removedTrees = 0
	if old then
		for _, t in ipairs(old:GetChildren()) do
			if t:IsA("Folder") then
				removedTrees += 1
			end
		end
		old:Destroy()
	end
	local groups = {}
	for _, name in ipairs(GROUPS) do
		local g = workspace:FindFirstChild(name, true)
		if g then
			table.insert(groups, g)
		end
	end
	local restored = 0
	for _, g in ipairs(groups) do
		for _, d in ipairs(g:GetDescendants()) do
			if d:IsA("BasePart") and d.Transparency >= 1 and d:GetAttribute("HG_HidBy") == "TreeDepth" then
				d.Transparency = 0
				d.CastShadow = true
				d:SetAttribute("HG_HidBy", nil)
				restored += 1
			end
		end
	end

	-- collect the old canopy parts: only the three canopy groups, only wide parts
	local centres = {}
	for _, g in ipairs(groups) do
		for _, d in ipairs(g:GetDescendants()) do
			if canopyPart(d) and d.Parent ~= old then
				table.insert(centres, d)
			end
		end
	end

	local treeFolder = Instance.new("Folder")
	treeFolder.Name = "HG_TreeDepth"
	treeFolder.Parent = workspace

	-- one tree per 26-stud cluster, first come, stop at 102
	local rebuilt, hidden, used = 0, 0, {}
	for _, d in ipairs(centres) do
		if rebuilt >= LIMIT then
			break
		end
		local far = true
		for _, u in ipairs(used) do
			if (u - d.Position).Magnitude < CLUSTER then
				far = false
				break
			end
		end
		if far then
			table.insert(used, d.Position)
			local seed = math.abs(math.floor(d.Position.X * 31 + d.Position.Z * 17)) + 1
			local r = rng(seed)
			local dead = (seed % 19 == 0)
			TreeDepth.tree(treeFolder, Vector3.new(d.Position.X, d.Position.Y - 4, d.Position.Z), r(0.9, 1.25), seed, dead)
			rebuilt += 1
			-- hide this cluster's canopies, and mark them so a later pass can restore them
			for _, c2 in ipairs(centres) do
				if (c2.Position - d.Position).Magnitude < CLUSTER and c2.Transparency < 1 then
					c2.Transparency = 1
					c2.CastShadow = false
					c2:SetAttribute("HG_HidBy", "TreeDepth")
					hidden += 1
				end
			end
		end
	end

	local parts = 0
	for _, d in ipairs(treeFolder:GetDescendants()) do
		if d:IsA("BasePart") then
			parts += 1
		end
	end
	local parts1 = partCount()
	local named1 = treeNameCount()
	print(string.format("[Trees] pass 102: %d old trees removed, %d old canopies restored, %d trees built, %d old canopies hidden, %d new parts, %.2f s",
		removedTrees, restored, rebuilt, hidden, parts, os.clock() - t0))
	print(string.format("[Trees] count check: parts with Tree in the name or the tag %d -> %d, workspace parts %d -> %d (change %+d)",
		named0, named1, parts0, parts1, parts1 - parts0))
	if rebuilt ~= LIMIT then
		print(string.format("[Trees] STOP: built %d, not %d. Old canopy parts found: %d", rebuilt, LIMIT, #centres))
	end
	return rebuilt, hidden, parts
end

function TreeDepth.start()
	local ok, rebuilt = pcall(TreeDepth.run)
	if not ok then
		print("[Trees] build failed: " .. tostring(rebuilt))
	end
	local control = game:GetService("ServerStorage"):FindFirstChild("TreeControl")
	if not control then
		control = Instance.new("BindableFunction")
		control.Name = "TreeControl"
		control.Parent = game:GetService("ServerStorage")
	end
	control.OnInvoke = function(action)
		if action == "Rebuild" then
			TreeDepth.run()
			return true
		elseif action == "Count" then
			local n = 0
			for _, d in ipairs(workspace:GetDescendants()) do
				if d:IsA("BasePart") and d:HasTag("TreeCanopy") then
					n += 1
				end
			end
			return n
		end
		return nil
	end
end

return TreeDepth
