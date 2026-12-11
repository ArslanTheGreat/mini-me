--!nonstrict
-- ServerScriptService/BetaServer/TreeDepth
-- Pass 101: one code path for every tree, so depth reads close and far.
--   roots: 3 to 5 flare out of the trunk and sink a stud into the soil
--   trunk: one lean, a taper from base to crown, two bark ridges that catch the light
--   branches: three-way splits, two levels, each fork narrower, a few dead stubs
--   canopy: three tones (dark under, mid body, light top), uneven outline, gaps for sky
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

local added = 0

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
	added += 1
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

	local leanDeg = r(-6, 6)
	local leanDir = r(0, 360)
	local lean = CFrame.Angles(math.rad(leanDeg), math.rad(leanDir), math.rad(r(-4, 4)))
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
		local bend = CFrame.Angles(math.rad(r(-2.5, 2.5)), math.rad(r(-4, 4)), math.rad(r(-2, 2)))
		base = base * bend
		part(folder, "Tree trunk", base * CFrame.new(0, y + segH * 0.5, 0), Vector3.new(w, segH, w * 0.94), BARK, M.Wood)
		-- two bark ridges on the lower trunk, catching the light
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
			local mid = dir * CFrame.new(0, len * 0.5, 0)
			part(folder, "Tree branch", mid, Vector3.new(thick, len, thick * 0.9), BARK, M.Wood)
			local tip = dir * CFrame.new(0, len, 0)
			if level < 2 then
				fork(tip, len * 0.6, thick * 0.6, level + 1)
			else
				-- a few dead stubs at the ends
				if i ~= 2 then
					part(folder, "Dead stub", tip * CFrame.Angles(math.rad(r(60, 110)), 0, 0) * CFrame.new(0, 0.9 * scale, 0),
						Vector3.new(0.3 * scale, 1.8 * scale, 0.3 * scale), DEAD, M.Wood)
				end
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
			local cf = crown * CFrame.new(off) * CFrame.Angles(0, r(0, 360), 0)
			local p = part(folder, name, cf,
				Vector3.new(r(4.2, 6.4) * scale * sizeScale, r(2.0, 3.0) * scale, r(4.2, 6.4) * scale * sizeScale),
				tone, M.LeafyGrass)
			p:SetAttribute("HG_Sway", true)
			CollectionService:AddTag(p, "TreeCanopy")
		end
	end
	cluster("Canopy dark", LEAF_DARK, 5, 5.4 * scale, 1.2 * scale, 1.05)
	cluster("Canopy mid", LEAF_MID, 6, 4.6 * scale, 3.4 * scale, 0.95)
	cluster("Canopy light", LEAF_LIGHT, 4, 3.2 * scale, 5.6 * scale, 0.8)
	return folder
end

local function isLeafPart(d)
	if not d:IsA("BasePart") then
		return false
	end
	local c = d.Color
	local green = c.G > c.R + 0.03 and c.G > c.B + 0.03
	local n = string.lower(d.Name)
	if string.find(n, "canopy") or string.find(n, "crown") or string.find(n, "leaf") or string.find(n, "moss") then
		return true
	end
	if not green then
		return false
	end
	return (d:IsA("Part") and d.Shape == Enum.PartType.Ball and d.Size.X > 5) or (d.Size.X > 5 and math.abs(d.Size.X - d.Size.Z) < d.Size.X * 0.5)
end

function TreeDepth.run()
	local t0 = os.clock()
	local old = workspace:FindFirstChild("HG_TreeDepth")
	if old then
		old:Destroy()
	end
	local treeFolder = Instance.new("Folder")
	treeFolder.Name = "HG_TreeDepth"
	treeFolder.Parent = workspace

	-- every old canopy or leaf part in the world is hidden, never deleted
	local hidden, centres = 0, {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if isLeafPart(d) and d.Parent ~= treeFolder and not d:HasTag("TreeCanopy") then
			d.Transparency = 1
			d.CastShadow = false
			hidden += 1
			if d.Size.X > 5 then
				table.insert(centres, d.Position)
			end
		end
	end

	-- one tree per cluster of hidden canopies, so the forest keeps its places
	local rebuilt = 0
	local used = {}
	for _, c in ipairs(centres) do
		local far = true
		for _, u in ipairs(used) do
			if (u - c).Magnitude < 24 then
				far = false
				break
			end
		end
		if far then
			table.insert(used, c)
			local seed = math.abs(math.floor(c.X * 31 + c.Z * 17)) + 1
			local scale = 1.0
			local r = rng(seed)
			scale = r(0.9, 1.25)
			local dead = (seed % 19 == 0)
			TreeDepth.tree(treeFolder, Vector3.new(c.X, c.Y - 4, c.Z), scale, seed, dead)
			rebuilt += 1
		end
	end
	local parts = 0
	for _, d in ipairs(treeFolder:GetDescendants()) do
		if d:IsA("BasePart") then
			parts += 1
		end
	end
	print(string.format("[Trees] %d trees rebuilt from one path, %d old canopy or leaf parts hidden, %d new parts, %.2f s",
		rebuilt, hidden, parts, os.clock() - t0))
	return rebuilt, hidden, parts
end

function TreeDepth.start()
	local ok, rebuilt, hidden, parts = pcall(TreeDepth.run)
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
			local f = workspace:FindFirstChild("HG_TreeDepth")
			local n = 0
			if f then
				for _, d in ipairs(f:GetDescendants()) do
					if d:IsA("BasePart") then
						n += 1
					end
				end
			end
			return n
		end
		return nil
	end
end

return TreeDepth
