--!nonstrict
-- ServerScriptService/BetaServer/RusticShapes
-- Pass 62: the last default balls go. Crowns become ragged plates, shrubs a thrown cluster, flowers a
-- petal fan on a stem, ivy a broken strip, clouds and mist wide soft slabs. Every old ball is hidden,
-- never deleted, and the counts are printed per group.

local Shapes = {}

local M = Enum.Material
local P = {
	olive = Color3.fromRGB(88, 96, 58),
	moss = Color3.fromRGB(96, 124, 78),
	mossDeep = Color3.fromRGB(72, 94, 60),
	umber = Color3.fromRGB(78, 60, 44),
	timber = Color3.fromRGB(104, 78, 54),
	petalA = Color3.fromRGB(178, 146, 116),
	petalB = Color3.fromRGB(150, 130, 138),
	petalC = Color3.fromRGB(186, 168, 128),
	petalD = Color3.fromRGB(132, 146, 116),
	cloud = Color3.fromRGB(120, 122, 128),
	mist = Color3.fromRGB(132, 134, 138),
}

local folder = nil
local added = 0
local trunks = {}

-- The ground under a point, or nil. Collidable only, so a leaf is not a floor, and never a part this
-- pass built, so a crown cannot stand on the crown next to it. Same cast as RusticForms.groundUnder.
local SKY = 300
local _TRUNK_RADIUS = 8

local function groundUnder(x, z)
	if type(x) ~= "number" or type(z) ~= "number"
		or x ~= x or z ~= z
		or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return nil
	end
	local params = RaycastParams.new()
	params.RespectCanCollide = true
	params.IgnoreWater = true
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { folder }
	local hit = workspace:Raycast(Vector3.new(x, SKY, z), Vector3.new(0, -SKY * 2, 0), params)
	return hit and hit.Position.Y or nil
end

-- Every trunk that is in the picture now. A crown is only built on one of these.
local function collectTrunks()
	trunks = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.Transparency < 1 and string.find(string.lower(d.Name), "trunk", 1, true) then
			table.insert(trunks, d)
		end
	end
end

-- The trunk that stands on a spot, or nil. Two ways to be that trunk, in this order:
--   1. it carries the spot's own name in `HG_SpotId` - the trunk this spot built;
--   2. it is the nearest visible trunk within 10 studs of the spot - a tree whose trunk was planted before the
--      spot id was written, or by another builder, is still that spot's tree.
-- Pass 161: rule 1 alone left a bare tree wherever the id did not match, which is why trees stood bare after a
-- partial deploy. Nothing here invents a trunk: a spot with no trunk within 10 studs stays bare and is named.
local function spotTrunk(spotName, spotPosition)
	if type(spotName) ~= "string" then
		return nil
	end
	local best, lowBase = nil, nil
	for _, t in ipairs(trunks) do
		if t.Parent and t.Transparency < 1 and t:GetAttribute("HG_SpotId") == spotName then
			-- Pass R6: the spot's own ground-standing trunk, not the higher split section.
			local base = t.Position.Y - t.Size.Y / 2
			if lowBase == nil or base < lowBase then
				best, lowBase = t, base
			end
		end
	end
	if best or not spotPosition then
		return best
	end
	if typeof(spotPosition) ~= "Vector3" then
		return best
	end
	if spotPosition.X ~= spotPosition.X or spotPosition.Y ~= spotPosition.Y or spotPosition.Z ~= spotPosition.Z
		or math.abs(spotPosition.X) == math.huge or math.abs(spotPosition.Z) == math.huge then
		return best
	end
	local near, nearDist = nil, 10
	for _, t in ipairs(trunks) do
		if t.Parent and t.Transparency < 1 and string.find(string.lower(t.Name), "trunk", 1, true) then
			local dx, dz = t.Position.X - spotPosition.X, t.Position.Z - spotPosition.Z
			local d = math.sqrt(dx * dx + dz * dz)
			if d <= nearDist then
				near, nearDist = t, d
			end
		end
	end
	return near
end

-- The cliff gardens keep old moss crowns that no trunk holds and that hang clear of the ground. They
-- are hidden, never deleted, in the same step the guard fails, so no crown is left in the air.
local function guardCliffGardens()
	local garden = workspace:FindFirstChild("HG_SwitchbackMistGarden", true)
	if not garden then
		return 0
	end
	local hidden = 0
	for _, d in ipairs(garden:GetDescendants()) do
		if d:IsA("BasePart") and d.Name == "Moss crown" and d.Transparency < 1 then
			-- the same two numbers the canopy check uses: a trunk top 8 studs below, 12 studs sideways
			local base = d.Position.Y - d.Size.Y / 2
			local held = false
			for _, t in ipairs(trunks) do
				local dx, dz = t.Position.X - d.Position.X, t.Position.Z - d.Position.Z
				local tip = t.Position.Y + t.Size.Y / 2
				if dx * dx + dz * dz <= 144 and tip <= base + 0.5 and base - tip <= 8 then
					held = true
					break
				end
			end
			if not held then
				d.Transparency = 1
				d.CastShadow = false
				-- Pass 51: a hidden cliff crown must not keep an invisible collider, query hit or touch handler.
				d.CanCollide = false
				d.CanQuery = false
				d.CanTouch = false
				d:SetAttribute("HG_HidBy", "RusticShapes")
				hidden += 1
			end
		end
	end
	return hidden
end

local function part(name, cf, size, colour, material, transparency)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or (transparency ~= nil and type(transparency) ~= "number") or typeof(folder) ~= "Instance" then
		return nil
	end
	if cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = (transparency == nil)
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material or M.LeafyGrass
	p.Transparency = transparency or 0
	p.Parent = folder
	added += 1
	return p
end

local function seed(pos)
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return 0
	end
	return math.abs(math.floor(pos.X * 3.7 + pos.Z * 9.1 + pos.Y * 5.3))
end

-- a crown of ragged, tilted, notched plates, wide enough to read from the plaza
local function crown(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local w = math.max(size.X, size.Z)
	local layers = 5
	for i = 1, layers do
		local wid = w * (1.45 - i * 0.13)
		local dep = w * (1.2 - i * 0.11)
		-- close over the trunk tip: every plate stays inside the 8 studs a trunk may sit below a
		-- crown, so a plate can never read as a crown with no trunk under it
		local y = pos.Y + math.min(i * 1.3, 6.0) - 0.85
		local cf = CFrame.new(pos.X + (((s + i * 3) % 5) - 2) * 0.9, y, pos.Z + (((s + i * 7) % 5) - 2) * 0.9)
			* CFrame.Angles(math.rad(((s + i * 5) % 9) - 4), math.rad((s + i * 41) % 360), math.rad(((s + i * 3) % 7) - 3))
		part("Crown plate", cf, Vector3.new(wid, 0.9, dep), (i % 3 == 0) and P.umber or ((i % 3 == 1) and P.olive or P.mossDeep), M.LeafyGrass)
		-- a notched outer plate, thrown off the edge so the silhouette is ragged
		if i <= 3 then
			local ex = CFrame.new(pos.X + (((s + i * 11) % 7) - 3) * 1.6, y - 0.5, pos.Z + (((s + i * 13) % 7) - 3) * 1.6)
				* CFrame.Angles(math.rad(((s + i) % 11) - 5), math.rad((s * 7 + i * 29) % 360), math.rad(((s + i * 2) % 13) - 6))
			part("Crown notch", ex, Vector3.new(wid * 0.55, 0.7, dep * 0.5), P.olive, M.LeafyGrass)
		end
	end
end

-- Nothing beside a part of this pass, so a part that has no neighbour is a leftover.
local function isolated(t)
	if typeof(t) ~= "Instance" or not t:IsA("BasePart") then
		return false
	end
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { folder, t }
	for _, q in ipairs(workspace:GetPartBoundsInBox(t.CFrame, t.Size + Vector3.new(3, 3, 3), params)) do
		if q:IsA("BasePart") and q.Transparency < 1 then
			return false
		end
	end
	return true
end

-- A trunk that already carries a crown keeps it, so a juniper is not crowned twice.
local function crownAlreadyThere(tip, trunk)
	if typeof(tip) ~= "Vector3" or tip.X ~= tip.X or tip.Y ~= tip.Y or tip.Z ~= tip.Z
		or math.abs(tip.X) == math.huge or math.abs(tip.Y) == math.huge or math.abs(tip.Z) == math.huge then
		return false
	end
	if typeof(trunk) ~= "Instance" or not trunk:IsA("BasePart") then
		trunk = nil
	end
	local function nearby(d)
		if d and d:IsA("BasePart") and d.Transparency < 1 and d ~= trunk then
			local n = string.lower(d.Name)
			if string.find(n, "crown", 1, true) or string.find(n, "canopy", 1, true) then
				local dx, dz = d.Position.X - tip.X, d.Position.Z - tip.Z
				local dy = d.Position.Y - tip.Y
				if dx * dx + dz * dz <= 196 and dy >= -6 and dy <= 14 then
					return true
				end
			end
		end
		return false
	end
	-- Pass R6: RusticForms builds its Canopy layer with CanQuery off, so a bounds query skips it.
	-- Read the trunk's own tree folder directly: that is the tree this spot owns.
	if trunk and trunk.Parent then
		for _, d in ipairs(trunk.Parent:GetChildren()) do
			if nearby(d) then
				return true
			end
		end
	end
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { folder }
	for _, d in ipairs(workspace:GetPartBoundsInBox(CFrame.new(tip + Vector3.new(0, 3, 0)), Vector3.new(14, 12, 14), params)) do
		if nearby(d) then
			return true
		end
	end
	return false
end

-- One crown per spot, over the trunk that spot built. A spot whose trunk is missing, or whose trunk
-- does not stand on the ground, gets no crown: no crown is ever hung on a trunk that is not its own.
local function crownSpots()
	local spots = workspace:FindFirstChild("HG_TreeSpots")
	if not spots then
		return 0, 0, {}, {}
	end
	local crowned, bare = 0, 0
	local bareNames, crownedNames = {}, {}
	for _, spot in ipairs(spots:GetChildren()) do
		if spot:IsA("BasePart") and spot:GetAttribute("HG_TreeSpot") == true then
			local trunk = spotTrunk(spot.Name, spot.Position)
			local ground = trunk and groundUnder(trunk.Position.X, trunk.Position.Z) or nil
			local base = trunk and (trunk.Position.Y - trunk.Size.Y / 2) or nil
			local tip = trunk and Vector3.new(trunk.Position.X, trunk.Position.Y + trunk.Size.Y / 2, trunk.Position.Z) or nil
			if trunk and tip and ground and base >= ground - 1 and base - ground <= 2 then
				-- RusticForms already puts a Canopy layer on its trees. That is a crown, not a bare
				-- spot: count it and do not build a second crown over it.
				if not crownAlreadyThere(tip, trunk) then
					-- the crown is sized to its own trunk: a thin pole gets a small crown, a wide trunk a wide one
					local w = math.clamp(math.max(trunk.Size.X, trunk.Size.Z) * 4, 3, 16)
					local h = math.min(trunk.Size.Y * 0.5, 6)
					crown(tip, Vector3.new(w, h, w), seed(trunk.Position))
				end
				crowned += 1
				table.insert(crownedNames, spot.Name)
			else
				bare += 1
				table.insert(bareNames, spot.Name)
			end
		end
	end
	return crowned, bare, crownedNames, bareNames
end

-- A trunk in the air with nothing beside it is a leftover from an old build and nothing can hang on
-- it: it comes out. A leaning trunk that holds limbs is still a tree, so it stays.
local function removeAirTrunks()
	local removed, names = 0, {}
	for _, t in ipairs(trunks) do
		if t.Parent and t.Transparency < 1 then
			local base = t.Position.Y - t.Size.Y / 2
			local ground = groundUnder(t.Position.X, t.Position.Z)
			-- Pass R6: a split section that carries a spot id is part of that spot's tree, not a leftover.
			if not t:GetAttribute("HG_SpotId") and (not ground or base - ground > 2) and isolated(t) then
				t:Destroy()
				removed += 1
				names[t.Name] = (names[t.Name] or 0) + 1
			end
		end
	end
	local listed = {}
	for name, count in pairs(names) do
		table.insert(listed, name .. "=" .. count)
	end
	table.sort(listed)
	return removed, table.concat(listed, " ")
end

-- low thrown cluster, never a ball
local function shrub(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local n = 3 + (s % 4)
	for i = 1, n do
		local cf = CFrame.new(pos.X + (((s + i * 3) % 5) - 2) * 0.7, pos.Y - size.Y * 0.2 + (i % 2) * 0.35, pos.Z + (((s + i * 7) % 5) - 2) * 0.7)
			* CFrame.Angles(math.rad(((s + i * 13) % 50) - 25), math.rad((s * 5 + i * 47) % 360), math.rad(((s + i * 7) % 40) - 20))
		part("Shrub plate", cf, Vector3.new(size.X * (0.9 - i * 0.08), 0.35, size.Z * (0.8 - i * 0.06)), (i % 2 == 0) and P.mossDeep or P.olive, M.LeafyGrass)
	end
end

-- a small petal fan on a thin stem
local function flower(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	part("Stem", CFrame.new(pos.X, pos.Y + 0.55, pos.Z), Vector3.new(0.12, 1.1, 0.12), P.mossDeep, M.LeafyGrass)
	local petals = 4 + (s % 2)
	local colour = ({ P.petalA, P.petalB, P.petalC, P.petalD })[(s % 4) + 1]
	for i = 1, petals do
		local a = math.rad(i * (360 / petals) + (s % 40))
		local cf = CFrame.new(pos.X + math.cos(a) * 0.34, pos.Y + 1.0, pos.Z + math.sin(a) * 0.34)
			* CFrame.Angles(math.rad(18), -a, 0)
		part("Petal", cf, Vector3.new(0.5, 0.08, 0.3), colour, M.SmoothPlastic)
	end
end

-- a broken strip down the wall, with a gap and a hanging end
local function ivy(pos, size, s)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local h = math.max(size.Y, 2)
	local strips = 2 + (s % 2)
	for i = 1, strips do
		local len = h * (0.3 + ((s + i) % 4) * 0.1)
		local top = pos.Y + h * 0.4 - (i - 1) * h * 0.28
		local cf = CFrame.new(pos.X, top - len / 2, pos.Z) * CFrame.Angles(0, math.rad(((s + i) % 30) - 15), math.rad(((s + i * 3) % 8) - 4))
		part("Ivy strip", cf, Vector3.new(size.X * 0.5, len, 0.16), (i % 2 == 0) and P.moss or P.mossDeep, M.LeafyGrass)
	end
	-- a few hanging ends, each one at the bottom of a strip
	for i = 1, strips do
		local len = h * (0.3 + ((s + i) % 4) * 0.1)
		local top = pos.Y + h * 0.4 - (i - 1) * h * 0.28
		local stripBottom = top - len
		local cf = CFrame.new(pos.X, stripBottom - 0.55, pos.Z) * CFrame.Angles(0, math.rad(((s + i) % 30) - 15), math.rad(((s + i * 3) % 8) - 4))
		part("Ivy end", cf, Vector3.new(0.3, 1.1, 0.14), P.moss, M.LeafyGrass)
	end
end

-- soft wide slabs with cut corners, a little transparent
local function cloud(pos, size, s, mist)
	if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge
		or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z
		or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	local w = math.max(size.X, size.Z) * 1.25
	local col = mist and P.mist or P.cloud
	for i = 1, 2 do
		part("Cloud slab", CFrame.new(pos.X, pos.Y + (i - 1) * 1.1, pos.Z) * CFrame.Angles(0, math.rad((s + i * 23) % 30), math.rad(((s + i * 7) % 6) - 3)),
			Vector3.new(w * (1 - i * 0.12), 1.2, size.Z * 1.15), col, M.SmoothPlastic, mist and 0.8 or 0.55)
	end
	-- the cut corners: two smaller slabs, offset, so no edge is round
	part("Cloud edge", CFrame.new(pos.X - w * 0.28, pos.Y + 0.5, pos.Z + size.Z * 0.2) * CFrame.Angles(0, math.rad((s % 40) - 20), 0),
		Vector3.new(w * 0.4, 0.9, size.Z * 0.7), col, M.SmoothPlastic, mist and 0.8 or 0.55)
	part("Cloud edge", CFrame.new(pos.X + w * 0.28, pos.Y + 0.5, pos.Z - size.Z * 0.2) * CFrame.Angles(0, math.rad(-((s % 40) - 20)), 0),
		Vector3.new(w * 0.4, 0.9, size.Z * 0.7), col, M.SmoothPlastic, mist and 0.8 or 0.55)
end

local GROUPS = {
	{
		name = "crowns",
		names = { "GiantCrown", "Layered green crown", "RimLeaf" },
		cap = 600,
		build = crown,
	},
	{ name = "shrubs", names = { "Shrub", "Leaf tuft" }, cap = 200, build = shrub },
	{ name = "flowers", names = { "Flower", "Balcony flower", "Berry flower", "Lawn flower", "Blossom" }, cap = 420, build = flower },
	{ name = "ivy", names = { "Ivy", "Wall ivy", "Vine leaf" }, cap = 240, build = ivy },
	{ name = "clouds", names = { "Cloud", "Soft cloud shoulder", "MistBank" }, cap = 240, build = cloud },
}

function Shapes.start()
	local old = workspace:FindFirstChild("HG_RusticShapes")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_RusticShapes"
	folder.Parent = workspace
	collectTrunks()

	local buckets = {}
	for _, g in ipairs(GROUPS) do
		buckets[g.name] = {}
	end
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("Part") and d.Shape == Enum.PartType.Ball and d.Parent ~= folder then
			for _, g in ipairs(GROUPS) do
				local hit = false
				for _, n in ipairs(g.names) do
					if d.Name == n then
						hit = true
						break
					end
				end
				if hit then
					table.insert(buckets[g.name], d)
					break
				end
			end
		end
	end

	local _crowned, _uncrowned = 0, 0
	for _, g in ipairs(GROUPS) do
		local list = buckets[g.name]
		local built, hidden = 0, 0
		for i, d in ipairs(list) do
			if i <= g.cap then
				local s = seed(d.Position)
				local before = added
				local mist = (d.Name == "MistBank")
				if g.name == "crowns" then
					-- The old crown balls are hidden and nothing is built here: a crown comes from its own
					-- spot below, never from the height of an old ball.
					_uncrowned += 1
				elseif g.name == "clouds" then
					cloud(d.Position, d.Size, s, mist)
				else
					g.build(d.Position, d.Size, s)
				end
				built += added - before
			end
			d.Transparency = 1
			d.CastShadow = false
			-- Pass 51: every hidden old ball loses its collider, query hit and touch handler, so no
			-- invisible crown, shrub, flower, ivy or cloud is left in the player's way.
			d.CanCollide = false
			d.CanTouch = false
			d.CanQuery = false
			d:SetAttribute("HG_HidBy", "RusticShapes")
			hidden += 1
		end
		print(string.format("[Shapes] %s: %d balls hidden, %d new parts (%d of %d)", g.name, hidden, built, math.min(#list, g.cap), #list))
	end
	local cliff = guardCliffGardens()
	local treed, bare, _treedNames, bareNames = crownSpots()
	local lifted, airTrunks = removeAirTrunks()
	print(string.format("[Shapes] crowns: %d old balls hidden, %d cliff-garden moss crowns hidden", _uncrowned, cliff))
	local spotCount = 0
	local spotFolder = workspace:FindFirstChild("HG_TreeSpots")
	if spotFolder then
		for _, spot in ipairs(spotFolder:GetChildren()) do
			if spot:IsA("BasePart") and spot:GetAttribute("HG_TreeSpot") == true then
				spotCount += 1
			end
		end
	end
	print(string.format("[Shapes] spots: %d spots, %d trunks in the picture, %d crowned, %d bare", spotCount, #trunks, treed, bare))
	if bare > 0 then
		print(string.format("[Shapes] bare spots (no trunk within 10 studs, or its trunk stands off the ground): %s", table.concat(bareNames, ", ")))
	end
	workspace:SetAttribute("HG_SpotCount", spotCount)
	workspace:SetAttribute("HG_TrunkCount", #trunks)
	workspace:SetAttribute("HG_CrownCount", treed)
	workspace:SetAttribute("HG_BareSpotCount", bare)
	print(string.format("[Shapes] trunks: %d air trunks removed (%s)", lifted, airTrunks))
	print(string.format("[Shapes] done: %d new parts this pass", added))
end

return Shapes
