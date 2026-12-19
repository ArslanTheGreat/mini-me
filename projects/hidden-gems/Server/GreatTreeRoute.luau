--!nonstrict
-- ServerScriptService/BetaServer/GreatTreeRoute
-- Pass 62: the climb. Timber stairs, a first deck, a rope bridge, a second deck, a long stair into the
-- bough landing, a hollow in the trunk, a second bridge and a lookout. Everything a player walks on is
-- collidable, every edge has a hand rail at 3.6 studs, and the six waiting girls stand at six stops.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local okTree, TreeRouteModule = pcall(function()
	return require(ReplicatedStorage:WaitForChild("Shared", 5):WaitForChild("TreeRoute", 5))
end)
local TreeRoute = if okTree and type(TreeRouteModule) == "table" then TreeRouteModule else { stops = {} }

local Route = {}

local M = Enum.Material
local P = {
	plank = Color3.fromRGB(122, 90, 60),
	plankDark = Color3.fromRGB(96, 70, 48),
	beam = Color3.fromRGB(84, 62, 44),
	rope = Color3.fromRGB(120, 104, 78),
	trunk = Color3.fromRGB(78, 60, 44),
	stone = Color3.fromRGB(132, 126, 116),
	brass = Color3.fromRGB(160, 126, 68),
}

local folder = nil
local count = 0
local started = false

local function finiteNumber(v)
	return type(v) == "number" and v == v and math.abs(v) ~= math.huge
end

local function part(name, cf, size, colour, material, collide)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(folder) ~= "Instance" or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = collide and true or false
	-- Pass 51: solid walk surfaces answer camera and interaction rays in the same way as the rest of
	-- the map; invisible edge guards reset CanQuery to false right after they are made.
	p.CanQuery = collide and true or false
	p.CanTouch = false
	p.CastShadow = true
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material or M.WoodPlanks
	p.Parent = folder
	count += 1
	return p
end

-- a deck with a beam skirt and a rail at 3.6 studs
-- Pass 45: each deck leaves an open doorway in the rail where a flight, bridge, hollow or stair meets it.
-- Pass 47: each opening records the lane width of the flight, bridge or hollow it serves, so the
-- clear side guards cover the rest of the edge and nothing can step off beside the lane.
local deckOpen = {
	["4124:22.8:786"] = { left = 3.2, right = 2.6 },
	["4141:22.8:786"] = { left = 2.6, right = 3.2 },
	["4160:33.6:786"] = { left = 3.2, back = 7 },
	["4160:40.2:762"] = { front = 3.2 },
}
local function deck(cx, cy, cz, w, d)
	if not (finiteNumber(cx) and finiteNumber(cy) and finiteNumber(cz) and finiteNumber(w) and finiteNumber(d)) then
		return
	end
	part("Route deck", CFrame.new(cx, cy, cz), Vector3.new(w, 0.4, d), P.plank, M.WoodPlanks, true)
	for _, ox in ipairs({ -w / 2 + 0.3, w / 2 - 0.3 }) do
		part("Route beam", CFrame.new(cx + ox, cy - 0.35, cz), Vector3.new(0.5, 0.5, d), P.beam, M.Wood, true)
	end
	local edges = {
		{ cx, cz - d / 2, w, 0.3, "x" }, { cx, cz + d / 2, w, 0.3, "x" },
		{ cx - w / 2, cz, d, 0.3, "z" }, { cx + w / 2, cz, d, 0.3, "z" },
	}
	local gap = deckOpen[string.format("%g:%g:%g", cx, cy, cz)]
	local function edgeGuard(ex, ez, sx, sz)
		local g = part("Route edge guard", CFrame.new(ex, cy + 5, ez), Vector3.new(sx, 10, sz), P.beam, M.Wood, true)
		if g then
			g.Transparency = 1
			g.CastShadow = false
			g.CanCollide = true
			g.CanQuery = false
			g.CanTouch = false
		end
	end
	for idx, e in ipairs(edges) do
		local open = gap and ((idx == 1 and gap.back) or (idx == 2 and gap.front) or (idx == 3 and gap.left) or (idx == 4 and gap.right))
		if not open then
			local len = e[3]
			local railSize = if e[5] == "x" then Vector3.new(len, 0.22, 0.22) else Vector3.new(0.22, 0.22, len)
			part("Handrail", CFrame.new(e[1], cy + 3.6, e[2]), railSize, P.plankDark, M.Wood, true)
			part("Rail post", CFrame.new(e[1], cy + 1.8, e[2]), Vector3.new(0.24, 3.6, 0.24), P.beam, M.Wood, true)
			-- Pass 47: the 3.6 handrail is low enough to jump, so a clear 10-tall guard stands on the edge.
			if e[5] == "x" then
				edgeGuard(e[1], e[2], e[3], 0.3)
			else
				edgeGuard(e[1], e[2], 0.3, e[3])
			end
		else
			-- Pass 47: guards on the two sides of the lane, never across the stair, bridge or hollow mouth.
			local lane = if type(open) == "number" and open == open and open > 0 then open else 0
			local side = (e[3] - lane) / 2
			if side > 0.2 then
				for _, s in ipairs({ -1, 1 }) do
					if e[5] == "x" then
						edgeGuard(e[1] + s * (lane / 2 + side / 2), e[2], side - 0.1, 0.3)
					else
						edgeGuard(e[1], e[2] + s * (lane / 2 + side / 2), 0.3, side - 0.1)
					end
				end
			end
		end
	end
end

-- a flight of steps from (x0,y0) to (x1,y1) along +X, at depth z
local function flight(x0, y0, x1, y1, z, width)
	if not (finiteNumber(x0) and finiteNumber(y0) and finiteNumber(x1) and finiteNumber(y1) and finiteNumber(z) and finiteNumber(width)) then
		return
	end
	local dy = y1 - y0
	local dx = x1 - x0
	local steps = math.max(2, math.ceil(math.abs(dy) / 0.6))
	local rise = dy / steps
	local run = dx / steps
	for i = 1, steps do
		local x = x0 + run * (i - 0.5)
		local y = y0 + rise * i
		part("Route step", CFrame.new(x, y - 0.2, z), Vector3.new(math.abs(run) + 0.2, 0.4, width), P.plank, M.WoodPlanks, true)
		-- Pass 47: clear high guards down both sides, so the low 3.6 rail cannot be jumped.
		for _, side in ipairs({ -1, 1 }) do
			local g = part("Route side guard", CFrame.new(x, y + 4, z + side * (width / 2 + 0.15)), Vector3.new(math.abs(run) + 0.4, 8, 0.3), P.beam, M.Wood, true)
			if g then
				g.Transparency = 1
				g.CastShadow = false
				g.CanCollide = true
				g.CanQuery = false
				g.CanTouch = false
			end
		end
		if i % 3 == 0 then
			for _, side in ipairs({ -width / 2, width / 2 }) do
				part("Rail post", CFrame.new(x, y + 1.8, z + side), Vector3.new(0.22, 3.6, 0.22), P.beam, M.Wood, true)
				part("Handrail", CFrame.new(x, y + 3.6, z + side), Vector3.new(math.abs(run) * 3 + 0.4, 0.2, 0.2), P.plankDark, M.Wood, true)
			end
		end
	end
end

-- a flight of steps from (x0,y0) to (x1,y1) along -Z or +Z, at fixed x
local function stairZ(x, y0, z0, y1, z1, width)
	if not (finiteNumber(x) and finiteNumber(y0) and finiteNumber(z0) and finiteNumber(y1) and finiteNumber(z1) and finiteNumber(width)) then
		return
	end
	local dy = y1 - y0
	local dz = z1 - z0
	local steps = math.max(2, math.ceil(math.abs(dy) / 0.6))
	local rise = dy / steps
	local run = dz / steps
	for i = 1, steps do
		local z = z0 + run * (i - 0.5)
		local y = y0 + rise * i
		part("Route step", CFrame.new(x, y - 0.2, z), Vector3.new(width, 0.4, math.abs(run) + 0.2), P.plank, M.WoodPlanks, true)
		-- Pass 47: clear high guards down both sides, so the low 3.6 rail cannot be jumped.
		for _, side in ipairs({ -1, 1 }) do
			local g = part("Route side guard", CFrame.new(x + side * (width / 2 + 0.15), y + 4, z), Vector3.new(0.3, 8, math.abs(run) + 0.4), P.beam, M.Wood, true)
			if g then
				g.Transparency = 1
				g.CastShadow = false
				g.CanCollide = true
				g.CanQuery = false
				g.CanTouch = false
			end
		end
		if i % 3 == 0 then
			for _, side in ipairs({ -width / 2, width / 2 }) do
				part("Rail post", CFrame.new(x + side, y + 1.8, z), Vector3.new(0.22, 3.6, 0.22), P.beam, M.Wood, true)
				part("Handrail", CFrame.new(x + side, y + 3.6, z), Vector3.new(0.2, 0.2, math.abs(run) * 3 + 0.4), P.plankDark, M.Wood, true)
			end
		end
	end
end

-- a rope bridge along +X or -Z, with gaps between the planks
local function bridge(ax, ay, az, bx, by, bz, width)
	if not (finiteNumber(ax) and finiteNumber(ay) and finiteNumber(az) and finiteNumber(bx) and finiteNumber(by) and finiteNumber(bz) and finiteNumber(width)) then
		return
	end
	local from = Vector3.new(ax, ay, az)
	local to = Vector3.new(bx, by, bz)
	local span = (to - from).Magnitude
	if span <= 0.001 then
		return
	end
	local dir = (to - from).Unit
	local planks = math.max(1, math.floor(span / 1.1))
	for i = 1, planks do
		local at = from + dir * (span * (i - 0.5) / planks)
		local cf = CFrame.lookAt(at, at + dir)
		part("Bridge plank", cf, Vector3.new(width, 0.22, 0.62), (i % 3 == 0) and P.plankDark or P.plank, M.WoodPlanks, true)
	end
	-- Pass 45: a collidable backing just under the plank tops closes the gaps between planks and at both ends.
	local mid = (from + to) / 2
	part("Bridge backing", CFrame.lookAt(mid, mid + dir) * CFrame.new(0, 0.01, 0), Vector3.new(width, 0.16, span), P.plankDark, M.WoodPlanks, true)
	-- rails and ropes down both sides
	for _, side in ipairs({ -1, 1 }) do
		local off = Vector3.new(dir.Z, 0, -dir.X) * (width / 2) * side
		local mid = (from + to) / 2 + Vector3.new(0, 3.6, 0) + off
		-- Pass 47: the side rail sits 3.6 above the planks and can be jumped; a clear high guard runs
		-- the full span under each visible rail.
		local sideBase = (from + to) / 2 + off
		local sideGuard = part("Bridge side guard", CFrame.lookAt(sideBase + Vector3.new(0, 4, 0), sideBase + Vector3.new(0, 4, 0) + dir), Vector3.new(0.3, 8, span), P.beam, M.Wood, true)
		if sideGuard then
			sideGuard.Transparency = 1
			sideGuard.CastShadow = false
			sideGuard.CanCollide = true
			sideGuard.CanQuery = false
			sideGuard.CanTouch = false
		end
		part("Handrail", CFrame.lookAt(mid, mid + dir), Vector3.new(span, 0.2, 0.2), P.plankDark, M.Wood, true)
		for i = 1, 3 do
			local at = from + dir * (span * i / 4) + off
			part("Rail post", CFrame.new(at + Vector3.new(0, 1.8, 0)), Vector3.new(0.22, 3.6, 0.22), P.beam, M.Wood, true)
		end
		-- slack rope under the handrail, one bay between each post pair and the ends
		local bay = span / 4
		local ropeY = Vector3.new(0, 3.2, 0)
		for i = 0, 3 do
			local midBay = from + dir * (span * (i + 0.5) / 4) + off + ropeY
			part("Rope", CFrame.lookAt(midBay, midBay + dir), Vector3.new(0.16, 0.16, bay + 0.1), P.rope, M.Fabric, false)
		end
	end
end

local function buildStops()
	local placed, lines = 0, {}
	local stops = if type(TreeRoute.stops) == "table" then TreeRoute.stops else {}
	for _, s in ipairs(stops) do
		if type(s) == "table" and typeof(s.pos) == "Vector3"
			and s.pos.X == s.pos.X and s.pos.Y == s.pos.Y and s.pos.Z == s.pos.Z
			and math.abs(s.pos.X) ~= math.huge and math.abs(s.pos.Y) ~= math.huge and math.abs(s.pos.Z) ~= math.huge then
			placed += 1
			table.insert(lines, string.format("%s at the %s (%.0f, %.0f, %.0f)",
				tostring(s.id or "stop"), tostring(s.name or "stop"), s.pos.X, s.pos.Y, s.pos.Z))
		end
	end
	if #lines == 0 then
		table.insert(lines, "none found")
	end
	print("[Route] stops: " .. table.concat(lines, " | "))
	return placed
end

function Route.start()
	if started then
		return count
	end
	local old = workspace:FindFirstChild("HG_TreeRoute")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_TreeRoute"
	folder.Parent = workspace

	local baseY = 12
	local zLine = 786

	-- Walk-around pass: the landing step sat at y 12.2 with no way up from the street (y 0), so the
	-- climb was unreachable. A timber stair now climbs from the street south of the step to it.
	stairZ(4104, 0, 800, baseY, zLine + 1.6, 3.2)
	-- the climb starts where the plaza already ends
	part("Route landing step", CFrame.new(4104, baseY - 0.2, zLine), Vector3.new(4, 0.4, 4), P.plank, M.WoodPlanks, true)
	flight(4104, baseY, 4121, 22.8, zLine, 3.2)
	deck(4124, 22.8, zLine, 6, 6)
	bridge(4127, 22.8, zLine, 4138.5, 22.8, zLine, 2.6)
	deck(4141, 22.8, zLine, 5, 5)
	flight(4142, 22.8, 4156, 33.6, zLine, 3.2)
	-- the bough landing
	deck(4160, 33.6, zLine, 9, 9)
	-- the hollow in the trunk: two jambs and a lintel leave a 2.6 wide, 6.0 tall doorway for the bridge
	part("Hollow trunk", CFrame.new(4157.225, 36, 776), Vector3.new(2.95, 12, 1.2), P.trunk, M.Wood, true)
	part("Hollow trunk", CFrame.new(4162.775, 36, 776), Vector3.new(2.95, 12, 1.2), P.trunk, M.Wood, true)
	-- Pass 47: the lintel left 6.0 studs over the hollow floor, under the 7.3 walk-route head clearance.
	-- Same trunk look, no collision, so a walking or jumping player never bumps it.
	part("Hollow trunk", CFrame.new(4160, 40.8, 776), Vector3.new(2.6, 2.4, 1.2), P.trunk, M.Wood, false)
	part("Hollow trunk", CFrame.new(4156.2, 36, 779), Vector3.new(1.2, 12, 6), P.trunk, M.Wood, true)
	part("Hollow trunk", CFrame.new(4163.8, 36, 779), Vector3.new(1.2, 12, 6), P.trunk, M.Wood, true)
	part("Hollow floor", CFrame.new(4160, 33.4, 779), Vector3.new(7, 0.4, 6), P.plankDark, M.WoodPlanks, true)
	-- the bridge out to the lookout and the stair to the top
	bridge(4160, 33.6, 782, 4160, 33.6, 770, 2.4)
	-- Z-axis stair from the bridge end (z=770) up to the lookout deck edge (z=765.5)
	stairZ(4160, 33.6, 770.4, 40.2, 765.2, 3.2)
	deck(4160, 40.2, 762, 7, 7)

	-- the moment at the top: a lantern and a mark
	part("Lookout lantern post", CFrame.new(4157.2, 41.55, 759.4), Vector3.new(0.4, 2.3, 0.4), P.beam, M.Wood, true)
	local lantern = part("Lookout lantern", CFrame.new(4157.2, 43.2, 759.4), Vector3.new(0.7, 1.0, 0.7), P.brass, M.Metal, false)
	local light = Instance.new("PointLight")
	light.Name = "LookoutGlow"
	light.Color = Color3.fromRGB(240, 196, 120)
	light.Brightness = 1.15
	light.Range = 18
	light.Shadows = false
	light.Enabled = true
	light.Parent = lantern
	local markCF = CFrame.new(4162.4, 41.0, 759.6) * CFrame.Angles(0, math.rad(-20), 0)
	local mark = part("Climb mark", markCF, Vector3.new(1.6, 1.6, 0.3), P.stone, M.Slate, false)
	-- Pass 50: the ring is placed in the tilted mark's own CFrame, not a copied world CFrame, so it stays
	-- on the mark face and never slides off or floats in front of it.
	local ring = part("Climb mark ring", markCF * CFrame.new(0, 0, -0.17) * CFrame.Angles(0, math.pi / 2, 0),
		Vector3.new(0.34, 1.0, 1.0), P.brass, M.Metal, false)
	ring.Shape = Enum.PartType.Cylinder
	local board = Instance.new("BillboardGui")
	board.Size = UDim2.fromScale(6, 1.6)
	board.StudsOffset = Vector3.new(0, 2.2, 0)
	board.MaxDistance = 80
	board.Adornee = mark
	board.LightInfluence = 0
	board.Parent = mark
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	-- Pass 50: inset the label so the climb line is not clipped by the billboard edge.
	label.Size = UDim2.fromScale(0.92, 0.8)
	label.Position = UDim2.fromScale(0.04, 0.1)
	label.TextWrapped = false
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Color3.fromRGB(242, 232, 212)
	label.TextStrokeTransparency = 0.35
	label.Text = "the climb is done"
	label.Parent = board

	-- supports down to the ground, so nothing reads as floating
	for _, spot in ipairs({ { 4124, 22.8, 786 }, { 4141, 22.8, 786 }, { 4160, 33.6, 786 }, { 4160, 40.2, 762 } }) do
		for _, off in ipairs({ { -2, -2 }, { 2, 2 } }) do
			local x = spot[1] + off[1]
			local z = spot[3] + off[2]
			local h = spot[2]
			part("Route support", CFrame.new(x, h / 2, z), Vector3.new(0.7, h, 0.7), P.beam, M.Wood, true)
		end
	end

	local placed = buildStops()
	started = true
	print(string.format("[Route] great tree climb: %d parts, %d stops, hand rail at 3.6 studs, all walked surfaces collidable", count, placed))
	return count
end

return Route
