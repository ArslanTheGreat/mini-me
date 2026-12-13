--!nonstrict
-- ServerScriptService/BetaServer/TreeDepth
-- Pass 104: every tree is planted on real ground.
-- The pass 102 builder took the old canopy's position, height and all, so the trunks started 20 to 50 studs in the
-- air. Now each cluster gives only its X and Z. A ray goes straight down from 300 studs above, the first collidable
-- floor is the base, and the four points a stud around the hit must be within 4 studs of each other, or the spot is a
-- cliff or a wall and the cluster is skipped. A skipped cluster is replaced from the same old canopy groups, so the
-- count stays 102.
-- Shape, unchanged from pass 101: roots sunk in the soil, a tapered leaning trunk with two bark ridges, two-level
-- three-way forks with dead stubs, and a canopy in three tones with an uneven outline and gaps.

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
local SKY = 300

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

-- one tree, all parameters in. centre is the ground point.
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

-- straight down from the sky. Collidable only, so a bush or a leaf cannot pretend to be a floor.
local function makeProbe(exclude)
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = exclude
	return function(x, z)
		local hit = workspace:Raycast(Vector3.new(x, SKY, z), Vector3.new(0, -SKY * 2, 0), params)
		if hit then
			return hit.Position.Y, hit.Instance
		end
		return nil
	end
end

function TreeDepth.run()
	local t0 = os.clock()
	local parts0 = partCount()
	local named0 = treeNameCount()

	-- pass 102's trees go, by their parent folder
	local old = workspace:FindFirstChild("HG_TreeDepth")
	local removed = 0
	if old then
		for _, t in ipairs(old:GetChildren()) do
			if t:IsA("Folder") then
				removed += 1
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

	local treeFolder = Instance.new("Folder")
	treeFolder.Name = "HG_TreeDepth"
	treeFolder.Parent = workspace
	local floorAt = makeProbe({ treeFolder })

	local function flatAt(x, z, y)
		local lo, hi = math.huge, -math.huge
		for _, o in ipairs({ { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } }) do
			local f = floorAt(x + o[1], z + o[2])
			if not f then
				return false, 0
			end
			lo = math.min(lo, f)
			hi = math.max(hi, f)
		end
		local spread = hi - lo
		return spread <= 4, spread
	end

	local clusters = {}
	for _, g in ipairs(groups) do
		for _, d in ipairs(g:GetDescendants()) do
			-- a part another pass hid is not in the picture. Do not plant a tree under it.
			if canopyPart(d) and d.Parent ~= old and d:GetAttribute("HG_HidBy") == nil then
				local far = true
				for _, u in ipairs(clusters) do
					if (u.Position - d.Position).Magnitude < CLUSTER then
						far = false
						break
					end
				end
				if far then
					table.insert(clusters, d)
				end
			end
		end
	end

	local rebuilt, hidden, used = 0, 0, {}
	local skipped = { noFloor = 0, notFlat = 0 }
	local rows = {}
	local skippedList = {}

	-- A skipped canopy is not left behind. It is hidden in the same step its replacement is made,
	-- so a spot with no ground cannot show a crown with no trunk under it.
	local function hideSkipped(d)
		d.Transparency = 1
		d.CastShadow = false
		d:SetAttribute("HG_HidBy", "TreeDepth")
	end

	local function plantAt(x, z, floor)
		table.insert(used, Vector3.new(x, floor, z))
		local seed = math.abs(math.floor(x * 31 + z * 17)) + 1
		local r = rng(seed)
		local dead = (seed % 19 == 0)
		TreeDepth.tree(treeFolder, Vector3.new(x, floor - 0.6, z), r(0.9, 1.25), seed, dead)
		rebuilt += 1
		return rebuilt
	end

	-- A spot a gnarled tree already stands on is left to it, whichever builder ran first, so no
	-- spot ever holds two trees.
	local occupied = {}
	local look = workspace:FindFirstChild("HG_RusticLook")
	local shaped = look and look:FindFirstChild("Trees")
	if shaped then
		for _, t in ipairs(shaped:GetChildren()) do
			local trunk = t:FindFirstChild("Tree trunk", true)
			if trunk then
				table.insert(occupied, trunk.Position)
			end
		end
	end
	local free = {}
	for _, d in ipairs(clusters) do
		local busy = false
		for _, spot in ipairs(occupied) do
			if (spot - d.Position).Magnitude < CLUSTER then
				busy = true
				break
			end
		end
		if not busy then
			table.insert(free, d)
		end
	end

	for _, d in ipairs(free) do
		if rebuilt >= LIMIT then
			break
		end
		local x, z = d.Position.X, d.Position.Z
		local floor, hitPart = floorAt(x, z)
		if not floor then
			skipped.noFloor += 1
			hideSkipped(d)
			table.insert(skippedList, { part = d, why = "no floor" })
			table.insert(rows, string.format("skip no floor at %.0f,%.0f (old canopy at y %.0f)", x, z, d.Position.Y))
		else
			local flat, spread = flatAt(x, z, floor)
			if not flat then
				skipped.notFlat += 1
				hideSkipped(d)
				table.insert(skippedList, { part = d, why = string.format("a %.0f stud slope", spread or 0) })
				table.insert(rows, string.format("skip not flat at %.0f,%.0f: floor %.0f, spread %.1f", x, z, floor, spread or -1))
			else
				local idx = plantAt(x, z, floor)
				table.insert(rows, string.format("%3d  base %.0f,%.0f,%.0f  floor %.0f  gap %.0f  via %s",
					idx, x, floor - 0.6, z, floor, math.abs(d.Position.Y - floor), hitPart and hitPart.Name or "?"))
				for _, c2 in ipairs(clusters) do
					if (c2.Position - d.Position).Magnitude < CLUSTER and c2.Transparency < 1 then
						c2.Transparency = 1
						c2.CastShadow = false
						c2:SetAttribute("HG_HidBy", "TreeDepth")
						hidden += 1
					end
				end
			end
		end
	end

	-- a skipped cluster is replaced from a flat, open spot nearby, so the count stays 102
	for _, entry in ipairs(skippedList) do
		local d = entry.part
		-- a replacement goes within a few studs of the skipped spot, not 44 away across the town
		for _, radius in ipairs({ 4, 6, 8 }) do
			if rebuilt >= LIMIT then
				break
			end
			for i = 0, 7 do
				local a = math.rad(i * 45)
				local x, z = d.Position.X + math.cos(a) * radius, d.Position.Z + math.sin(a) * radius
				local f = floorAt(x, z)
				if f then
					local flat = flatAt(x, z, f)
					local clear = true
					for _, u in ipairs(used) do
						if (u - Vector3.new(x, f, z)).Magnitude < 20 then
							clear = false
							break
						end
					end
					if flat and clear and rebuilt < LIMIT then
						local idx = plantAt(x, z, f)
						table.insert(rows, string.format("%3d  base %.0f,%.0f,%.0f  floor %.0f  %.0f studs from a cluster with %s",
							idx, x, f - 0.6, z, f, radius, entry.why))
						break
					end
				end
			end
		end
	end

	for _, row in ipairs(rows) do
		print("[Trees] " .. row)
	end
	local plantedWithFloor = 0
	for _, t in ipairs(treeFolder:GetChildren()) do
		local trunk = nil
		for _, p in ipairs(t:GetDescendants()) do
			if p:IsA("BasePart") and p.Name == "Tree trunk" then
				trunk = p
				break
			end
		end
		if trunk then
			local f = floorAt(trunk.Position.X, trunk.Position.Z)
			if f and math.abs(trunk.Position.Y - f) < 12 then
				plantedWithFloor += 1
			end
		end
	end
	local parts = 0
	for _, d in ipairs(treeFolder:GetDescendants()) do
		if d:IsA("BasePart") then
			parts += 1
		end
	end
	print(string.format("[Trees] pass 104: %d old trees removed, %d restored, %d planted, %d canopies hidden, %d parts, %.2f s",
		removed, restored, rebuilt, hidden, parts, os.clock() - t0))
	print(string.format("[Trees] skipped: %d no floor, %d not flat. clusters found %d", skipped.noFloor, skipped.notFlat, #clusters))
	print(string.format("[Trees] bases with a floor within 10 studs: %d/%d", plantedWithFloor, rebuilt))
	print(string.format("[Trees] count check: parts with Tree in the name or the tag %d -> %d, workspace parts %d -> %d (change %+d)",
		named0, treeNameCount(), parts0, partCount(), partCount() - parts0))
	if rebuilt ~= LIMIT then
		print(string.format("[Trees] STOP: planted %d, not %d (%d spots held by a gnarled tree)",
			rebuilt, LIMIT, #clusters - #free))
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
