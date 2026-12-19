--!nonstrict
-- ServerScriptService/BetaServer/Clutter
-- Pass 64: the edges get busy and the walking line stays clear. Every cluster sits against a wall, in a
-- corner or beside a post, never in the middle of a path, a bridge mouth or a find spot. Wear is
-- added as chips, leans and loose offcuts, never as a new texture.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
-- Pass 52: Roster may be created later in boot; wait no longer than 5 s and fall back to an empty table.
local okRoster, RosterModule = pcall(function()
	return require(ReplicatedStorage:WaitForChild("Shared", 5):WaitForChild("Roster", 5))
end)
local Roster = if okRoster and type(RosterModule) == "table" then RosterModule else {}

local Clutter = {}

local M = Enum.Material
local C = {
	timber = Color3.fromRGB(122, 90, 60),
	timberDark = Color3.fromRGB(96, 70, 48),
	timberPale = Color3.fromRGB(150, 118, 84),
	beam = Color3.fromRGB(84, 62, 44),
	iron = Color3.fromRGB(96, 90, 86),
	rust = Color3.fromRGB(124, 84, 58),
	stone = Color3.fromRGB(132, 126, 116),
	stonePale = Color3.fromRGB(158, 146, 128),
	sack = Color3.fromRGB(146, 128, 96),
	oil = Color3.fromRGB(70, 62, 48),
	slate = Color3.fromRGB(78, 80, 86),
	cloth = Color3.fromRGB(120, 104, 78),
	core = Color3.fromRGB(150, 200, 190),
	leaf = Color3.fromRGB(88, 96, 58),
}

local folder = nil
local added = 0
local batch = nil

-- keep the middle of every path and every find spot clear
local corridors = {
	{ Vector3.new(3700, 12, 902), Vector3.new(4300, 12, 902), 4.2 }, -- the street
	{ Vector3.new(4030, 12, 820), Vector3.new(4090, 12, 800), 3.6 }, -- the plaza walk
	{ Vector3.new(4104, 12, 786), Vector3.new(4160, 34, 786), 2.8 }, -- the climb line
	{ Vector3.new(3988, 12, 792), Vector3.new(4004, 12, 750), 3.4 }, -- the way to the mine mouth
	{ Vector3.new(4046, -18, 778), Vector3.new(4046, -18, 762), 3.0 }, -- the bottom walk
	-- Pass 46: the gap between the plaza walk and the climb line is the junction itself, and it
	-- had no corridor, so the carved sign could stand in it and block the turn.
	{ Vector3.new(4090, 12, 800), Vector3.new(4104, 12, 786), 3.2 }, -- plaza to climb junction
}

local function distToSegment(p, a, b)
	local function finite(v)
		return v.X == v.X and v.Y == v.Y and v.Z == v.Z
			and math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge
	end
	if typeof(p) ~= "Vector3" or typeof(a) ~= "Vector3" or typeof(b) ~= "Vector3" or not finite(p) or not finite(a) or not finite(b) then
		return math.huge
	end
	local ab = b - a
	local t = math.clamp((p - a):Dot(ab) / math.max(ab:Dot(ab), 0.001), 0, 1)
	return (p - (a + ab * t)).Magnitude
end

local function blocked(pos)
	if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return true
	end
	for _, c in ipairs(corridors) do
		if type(c) == "table" and typeof(c[1]) == "Vector3" and typeof(c[2]) == "Vector3" and type(c[3]) == "number" and distToSegment(pos, c[1], c[2]) < c[3] then
			return true
		end
	end
	local placed = if type(Roster.placed) == "function" then Roster.placed() else nil
	if type(placed) == "table" then
		for _, g in ipairs(placed) do
			local spot = if type(Roster.spot) == "function" then Roster.spot(g) else nil
			if typeof(spot) == "Vector3" and (pos - spot).Magnitude < 4.5 then
				return true
			end
		end
	end
	return false
end

local function bx(name, cf, size, colour, material, collide)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem") or typeof(folder) ~= "Instance" then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = collide and true or false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.CFrame = cf
	p.Size = size
	p.Color = colour
	p.Material = material or M.Wood
	p.Parent = folder
	added += 1
	if batch then
		table.insert(batch, p)
	end
	return p
end

local function cyl(name, cf, radius, height, colour, material, collide)
	if type(radius) ~= "number" or type(height) ~= "number" or radius ~= radius or height ~= height or math.abs(radius) == math.huge or math.abs(height) == math.huge then
		return nil
	end
	local p = bx(name, cf, Vector3.new(height, radius * 2, radius * 2), colour, material, collide)
	if not p then
		return nil
	end
	p.Shape = Enum.PartType.Cylinder
	return p
end

local function seeded(x, z)
	if type(x) ~= "number" or type(z) ~= "number"
		or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return 0
	end
	return math.abs(math.floor(x * 3.1 + z * 5.7))
end

-- ---------------------------------------------------------------- street pieces
local function crates(cf, s, n)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge or type(n) ~= "number" or n ~= n or math.abs(n) == math.huge then
		return
	end
	for i = 1, n do
		local off = CFrame.new(((i - 1) % 2) * 1.5 - 0.7, math.floor((i - 1) / 2) * 1.3, ((i - 1) % 2) * 0.3 - 0.15)
		local yaw = CFrame.Angles(0, math.rad(((s + i * 17) % 24) - 12), 0)
		bx("Clutter crate", cf * off * yaw,
			Vector3.new(1.4, 1.3, 1.4), (i % 2 == 0) and C.timber or C.timberDark, M.WoodPlanks, true)
		bx("Clutter band", cf * off * yaw * CFrame.new(0, 0.4, 0), Vector3.new(1.45, 0.14, 1.45), C.rust, M.CorrodedMetal, false)
	end
end

local function boards(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	for i = 1, 3 do
		local a = math.rad(16 + i * 3)
		local y = 1.7 * math.cos(a) + 0.1 * math.sin(a)
		bx("Leaning board", cf * CFrame.new(i * 0.5 - 0.5, y, 0) * CFrame.Angles(0, 0, a),
			Vector3.new(0.2, 3.4, 1.1), (i % 2 == 0) and C.timberPale or C.timber, M.WoodPlanks, true)
	end
	bx("Board stack", cf * CFrame.new(0, 0.15, 1.0), Vector3.new(1.6, 0.3, 1.2), C.timber, M.WoodPlanks, false)
end

local function barrels(cf, s, n)
	if typeof(cf) ~= "CFrame" or type(n) ~= "number" or n ~= n or math.abs(n) == math.huge then
		return
	end
	for i = 1, n do
		cyl("Barrel", cf * CFrame.new(i * 1.1 - 0.6, 0.65, (i % 2) * 0.5) * CFrame.Angles(0, 0, math.rad(90)),
			0.55, 1.3, C.timber, M.WoodPlanks, true)
		cyl("Barrel band", cf * CFrame.new(i * 1.1 - 0.6, 0.9, (i % 2) * 0.5) * CFrame.Angles(0, 0, math.rad(90)), 0.58, 0.12, C.iron, M.CorrodedMetal, false)
	end
end

local function sack(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	bx("Clutter sack", cf * CFrame.new(0, 0.5, 0) * CFrame.Angles(math.rad(6), math.rad(s % 40), math.rad(-4)),
		Vector3.new(1.1, 1.0, 0.9), C.sack, M.Fabric, true)
	bx("Sack tie", cf * CFrame.new(0, 1.0, 0), Vector3.new(0.2, 0.2, 0.2), C.cloth, M.Fabric, false)
end

local function cart(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	bx("Hand cart bed", cf * CFrame.new(0, 1.0, 0), Vector3.new(2.6, 0.22, 1.6), C.timberPale, M.WoodPlanks, true)
	bx("Hand cart side", cf * CFrame.new(0, 1.4, -0.75), Vector3.new(2.6, 0.6, 0.16), C.timber, M.WoodPlanks, true)
	bx("Hand cart side", cf * CFrame.new(0, 1.4, 0.75), Vector3.new(2.6, 0.6, 0.16), C.timber, M.WoodPlanks, true)
	for _, oz in ipairs({ -1, 1 }) do
		cyl("Cart wheel", cf * CFrame.new(-0.55, 0.55, oz * 0.9) * CFrame.Angles(0, math.rad(90), 0), 0.55, 0.16, C.timberDark, M.Wood, true)
	end
	bx("Cart handle", cf * CFrame.new(1.6, 1.0, 0) * CFrame.Angles(0, 0, math.rad(20)), Vector3.new(0.16, 1.8, 0.16), C.beam, M.Wood, false)
	bx("Cart load", cf * CFrame.new(-0.3, 1.35, 0), Vector3.new(1.6, 0.5, 1.2), C.stone, M.Slate, false)
end

local function ropeHook(cf, s)
	bx("Rope hook", cf * CFrame.new(0, 1.72, 0), Vector3.new(0.12, 0.3, 0.12), C.iron, M.Metal, false)
	for i = 1, 3 do
		local p = bx("Coiled rope", cf * CFrame.new(0, 1.48 - (i - 1) * 0.18, 0) * CFrame.Angles(0, 0, math.rad(90)),
			Vector3.new(0.18, 1.0 - i * 0.12, 1.0 - i * 0.12), C.cloth, M.Fabric, false)
		if p then
			p.Shape = Enum.PartType.Cylinder
		end
	end
end

local function bucket(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	cyl("Bucket", cf * CFrame.new(0, 0.35, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.4, 0.7, C.timber, M.WoodPlanks, false)
	bx("Bucket handle", cf * CFrame.new(0, 0.71, 0), Vector3.new(0.7, 0.06, 0.06), C.iron, M.Metal, false)
end

local function broom(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Broom stick", cf * CFrame.new(0, 0.9, 0) * CFrame.Angles(0, 0, math.rad(8)), Vector3.new(0.1, 1.9, 0.1), C.timber, M.Wood, false)
	bx("Broom head", cf * CFrame.new(0.15, 0.25, 0), Vector3.new(0.4, 0.6, 0.7), C.cloth, M.Fabric, false)
end

local function stump(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	cyl("Stump", cf * CFrame.new(0, 0.4, 0), 0.7, 0.8, C.beam, M.Wood, true)
	bx("Axe handle", cf * CFrame.new(0.1, 0.95, 0) * CFrame.Angles(math.rad(18), 0, math.rad(14)), Vector3.new(0.1, 1.2, 0.1), C.timberPale, M.Wood, false)
	bx("Axe head", cf * CFrame.new(0.22, 1.5, 0) * CFrame.Angles(0, 0, math.rad(14)), Vector3.new(0.3, 0.35, 0.12), C.iron, M.Metal, false)
	bx("Chop chips", cf * CFrame.new(0.8, 0.06, 0.4), Vector3.new(0.3, 0.06, 0.12), C.timberPale, M.Wood, false)
end

local function slateStack(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for i = 1, 4 do
		bx("Slate stack", cf * CFrame.new((i % 2) * 0.12, 0.05 + (i - 1) * 0.1, 0) * CFrame.Angles(0, math.rad((s + i * 9) % 14 - 7), 0),
			Vector3.new(1.8 - i * 0.1, 0.1, 1.2), C.slate, M.Slate, false)
	end
end

local function lanternStand(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	-- Pass 51: the 0.16 thin lantern stand post snagged players on the street; the stand is decoration only.
	bx("Lantern stand post", cf * CFrame.new(0, 1.6, 0), Vector3.new(0.16, 3.2, 0.16), C.beam, M.Wood, false)
	bx("Lantern stand arm", cf * CFrame.new(0.5, 3.1, 0), Vector3.new(1.1, 0.14, 0.14), C.beam, M.Wood, false)
	local housing = bx("Lantern housing", cf * CFrame.new(0.95, 2.77, 0), Vector3.new(0.4, 0.6, 0.4), C.slate, M.Metal, false)
	if not housing then
		return
	end
	local light = Instance.new("PointLight")
	light.Brightness = 0.8
	light.Range = 9
	light.Color = Color3.fromRGB(246, 190, 120)
	light.Parent = housing
end

-- ---------------------------------------------------------------- plaza pieces
local function cuttingMat(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	bx("Cutting mat", cf * CFrame.new(0, 0.06, 0), Vector3.new(2.4, 0.1, 1.6), C.cloth, M.Fabric, false)
	for i = 1, 4 do
		bx("Mat offcut", cf * CFrame.new((i % 2) * 0.8 - 0.4, 0.14, (i % 3) * 0.4 - 0.4) * CFrame.Angles(0, math.rad(s + i * 31), 0),
			Vector3.new(0.5, 0.08, 0.3), C.stone, M.Slate, false)
	end
end

local function whetstone(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	bx("Whetstone block", cf * CFrame.new(0, 0.18, 0), Vector3.new(0.9, 0.36, 0.5), C.stonePale, M.Slate, true)
	cyl("Oil pot", cf * CFrame.new(0.8, 0.2, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.22, 0.4, C.oil, M.SmoothPlastic, false)
	bx("Oil rag", cf * CFrame.new(0.8, 0.42, 0.1), Vector3.new(0.3, 0.05, 0.25), C.cloth, M.Fabric, false)
end

local function scaleBeam(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	bx("Scale post", cf * CFrame.new(0, 1.0, 0), Vector3.new(0.16, 2.0, 0.16), C.beam, M.Wood, true)
	bx("Scale beam", cf * CFrame.new(0, 2.0, 0), Vector3.new(2.0, 0.14, 0.14), C.beam, M.Wood, false)
	for _, ox in ipairs({ -0.9, 0.9 }) do
		bx("Scale pan", cf * CFrame.new(ox, 1.4, 0), Vector3.new(0.7, 0.1, 0.7), C.iron, M.CorrodedMetal, false)
		bx("Scale chain", cf * CFrame.new(ox, 1.72, 0), Vector3.new(0.05, 0.6, 0.05), C.iron, M.Metal, false)
	end
	bx("Weights", cf * CFrame.new(-0.9, 1.55, 0), Vector3.new(0.3, 0.3, 0.3), C.stone, M.Slate, false)
	_ = s
end

local function ledger(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Ledger stand", cf * CFrame.new(0, 0.7, 0), Vector3.new(0.16, 1.4, 0.16), C.beam, M.Wood, true)
	bx("Ledger board", cf * CFrame.new(0, 1.45, 0) * CFrame.Angles(math.rad(-18), 0, 0), Vector3.new(1.0, 0.08, 0.7), C.timberPale, M.WoodPlanks, false)
	bx("Ledger page", cf * CFrame.new(0, 1.5, 0) * CFrame.Angles(math.rad(-18), 0, 0), Vector3.new(0.85, 0.03, 0.6), Color3.fromRGB(226, 216, 196), M.SmoothPlastic, false)
	_ = s
end

local function coreCrate(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	bx("Core crate", cf * CFrame.new(0, 0.6, 0), Vector3.new(1.6, 1.2, 1.2), C.timberDark, M.WoodPlanks, true)
	for i = 1, 4 do
		bx("Cut core", cf * CFrame.new((i % 2) * 0.6 - 0.3, 1.2 + math.floor((i - 1) / 2) * 0.3, (i % 3) * 0.2 - 0.2)
			* CFrame.Angles(math.rad(20), math.rad(s + i * 40), 0), Vector3.new(0.4, 0.4, 0.4), C.core, M.Neon, false)
	end
end

local function queueRail(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for i = 0, 3 do
		bx("Queue rail post", cf * CFrame.new(0, 0.9, i * 2.2), Vector3.new(0.18, 1.8, 0.18), C.beam, M.Wood, true)
	end
	-- Pass 51: the 0.16 thin queue rail snagged players at the Cutting House line; the posts stay solid.
	bx("Queue rail", cf * CFrame.new(0, 1.7, 3.3), Vector3.new(0.16, 0.16, 6.8), C.timberDark, M.Wood, false)
	_ = s
end

-- ---------------------------------------------------------------- mine pieces
local function mineCart(cf, s)
	bx("Mine cart bed", cf * CFrame.new(0, 0.9, 0), Vector3.new(2.0, 0.9, 1.3), C.iron, M.CorrodedMetal, true)
	bx("Mine cart load", cf * CFrame.new(0, 1.4, 0), Vector3.new(1.7, 0.4, 1.0), C.stone, M.Slate, false)
	for _, ox in ipairs({ -0.7, 0.7 }) do
		cyl("Cart wheel", cf * CFrame.new(ox, 0.4, 0) * CFrame.Angles(0, 0, math.rad(90)), 0.4, 0.16, C.iron, M.Metal, true)
	end
	_ = s
end

local function mineRail(cf, s)
	for i = 0, 5 do
		bx("Mine rail", cf * CFrame.new(0, 0.1, i * 2.4 - 6), Vector3.new(0.14, 0.14, 2.4), C.rust, M.CorrodedMetal, false)
	end
	for i = 0, 2 do
		bx("Rail sleeper", cf * CFrame.new(0, 0.02, i * 4.0 - 4), Vector3.new(2.0, 0.1, 0.4), C.beam, M.Wood, false)
	end
	_ = s
end

local function timberProp(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Timber prop", cf * CFrame.new(0, 1.6, 0), Vector3.new(0.5, 3.2, 0.5), C.beam, M.Wood, true)
	bx("Timber cap", cf * CFrame.new(0, 3.3, 0), Vector3.new(0.8, 0.3, 0.8), C.timberDark, M.Wood, false)
	bx("Prop wedge", cf * CFrame.new(0.3, 0.2, 0) * CFrame.Angles(0, 0, math.rad(12)), Vector3.new(0.4, 0.4, 0.4), C.timberPale, M.Wood, false)
	_ = s
end

local function packWall(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for i = 1, 5 do
		bx("Pack stone", cf * CFrame.new((i % 3) * 1.2 - 1.2, math.floor((i - 1) / 3) * 1.0 + 0.5, 0) * CFrame.Angles(0, math.rad((s + i * 23) % 30 - 15), 0),
			Vector3.new(1.3, 1.0, 1.6), (i % 2 == 0) and C.stone or C.stonePale, M.Slate, true)
	end
end

local function ladder(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for _, ox in ipairs({ -0.4, 0.4 }) do
		bx("Ladder rail", cf * CFrame.new(ox, 2.0, 0), Vector3.new(0.12, 4.0, 0.12), C.timberPale, M.Wood, false)
	end
	for i = 1, 6 do
		bx("Ladder rung", cf * CFrame.new(0, i * 0.6, 0), Vector3.new(0.9, 0.1, 0.1), C.timber, M.Wood, false)
	end
	_ = s
end

local function winch(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Winch frame", cf * CFrame.new(0, 1.2, 0), Vector3.new(1.6, 0.2, 1.0), C.beam, M.Wood, true)
	cyl("Winch drum", cf * CFrame.new(0, 1.5, 0), 0.35, 1.4, C.timberDark, M.Wood, true)
	bx("Winch handle", cf * CFrame.new(0.75, 1.5, 0.3) * CFrame.Angles(0, math.rad(20), 0), Vector3.new(0.1, 1.0, 0.1), C.iron, M.Metal, false)
	bx("Winch rope", cf * CFrame.new(0, 2.6, 0), Vector3.new(0.06, 2.4, 0.06), C.cloth, M.Fabric, false)
	_ = s
end

local function stoneGrades(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for i = 1, 6 do
		bx("Graded stone", cf * CFrame.new((i % 3) * 0.7 - 0.7, 0.2 + math.floor((i - 1) / 3) * 0.35, (i % 2) * 0.6 - 0.3)
			* CFrame.Angles(0, math.rad(s + i * 37), math.rad((i % 5) - 2)), Vector3.new(0.6, 0.35, 0.5),
			(i % 2 == 0) and C.stone or C.stonePale, M.Slate, false)
	end
	bx("Grade marker", cf * CFrame.new(0, 0.85, 0), Vector3.new(0.5, 0.1, 0.35), C.timberPale, M.WoodPlanks, false)
end

local function bootTrack(cf, s)
	if typeof(cf) ~= "CFrame" or type(s) ~= "number" or s ~= s or math.abs(s) == math.huge then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for i = 1, 6 do
		bx("Boot print", cf * CFrame.new((i % 2) * 0.4 - 0.2, 0.03, i * 0.9) * CFrame.Angles(0, math.rad((s + i * 11) % 20 - 10), 0),
			Vector3.new(0.3, 0.03, 0.55), Color3.fromRGB(70, 62, 54), M.SmoothPlastic, false)
	end
end

local function canaryLamp(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Lamp hook", cf * CFrame.new(0, 2.1, 0), Vector3.new(0.1, 0.4, 0.1), C.iron, M.Metal, false)
	bx("Canary cage", cf * CFrame.new(0, 1.6, 0), Vector3.new(0.45, 0.6, 0.45), C.iron, M.CorrodedMetal, false)
	bx("Cage lamp", cf * CFrame.new(0, 1.6, 0), Vector3.new(0.25, 0.35, 0.25), C.core, M.Neon, false)
	_ = s
end

-- ---------------------------------------------------------------- climb pieces
local function ropeCoil(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	for i = 1, 3 do
		local p = bx("Coil", cf * CFrame.new(0, 0.07 + (i - 1) * 0.14, 0) * CFrame.Angles(0, 0, math.rad(90)), Vector3.new(0.14, 1.0 - i * 0.18, 1.0 - i * 0.18), C.cloth, M.Fabric, false)
		if p then
			p.Shape = Enum.PartType.Cylinder
		end
	end
	_ = s
end

local function pulleyBasket(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	-- Pass 51: the thin pulley post stood at the first deck landing mouth and snagged the climb path.
	bx("Pulley post", cf * CFrame.new(-0.6, 1.5, 0), Vector3.new(0.2, 3.0, 0.2), C.beam, M.Wood, false)
	bx("Pulley arm", cf * CFrame.new(0, 3.0, 0), Vector3.new(1.4, 0.16, 0.16), C.beam, M.Wood, false)
	cyl("Pulley wheel", cf * CFrame.new(0.6, 2.67, 0) * CFrame.Angles(0, math.rad(90), 0), 0.25, 0.12, C.timberDark, M.Wood, false)
	bx("Pulley rope", cf * CFrame.new(0.6, 1.81, 0), Vector3.new(0.05, 1.22, 0.05), C.cloth, M.Fabric, false)
	bx("Basket", cf * CFrame.new(0.6, 0.8, 0), Vector3.new(0.9, 0.7, 0.9), C.timberPale, M.WoodPlanks, false)
	bx("Basket rim", cf * CFrame.new(0.6, 1.15, 0), Vector3.new(1.0, 0.1, 1.0), C.timber, M.Wood, false)
	_ = s
end

local function shrine(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Shrine base", cf * CFrame.new(0, 0.2, 0), Vector3.new(1.2, 0.4, 0.9), C.stone, M.Slate, true)
	bx("Shrine stone", cf * CFrame.new(0, 0.75, 0), Vector3.new(0.5, 0.7, 0.3), C.stonePale, M.Slate, false)
	bx("Shrine crest", cf * CFrame.new(0, 0.8, 0.2) * CFrame.Angles(0, 0, math.rad(45)), Vector3.new(0.3, 0.3, 0.08), C.core, M.Neon, false)
	cyl("Shrine candle", cf * CFrame.new(0.4, 0.525, 0.1) * CFrame.Angles(0, 0, math.rad(90)), 0.06, 0.25, Color3.fromRGB(226, 216, 196), M.SmoothPlastic, false)
	_ = s
end

local function lookoutSeat(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	bx("Seat plank", cf * CFrame.new(0, 0.5, 0), Vector3.new(1.8, 0.16, 0.7), C.timberPale, M.WoodPlanks, true)
	bx("Seat leg", cf * CFrame.new(-0.7, 0.25, 0), Vector3.new(0.18, 0.5, 0.6), C.beam, M.Wood, true)
	bx("Seat leg", cf * CFrame.new(0.7, 0.25, 0), Vector3.new(0.18, 0.5, 0.6), C.beam, M.Wood, true)
	_ = s
end

local function carvedSign(cf, s)
	if typeof(cf) ~= "CFrame" then
		return
	end
	local px, py, pz = cf.X, cf.Y, cf.Z
	if px ~= px or py ~= py or pz ~= pz or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge then
		return
	end
	-- Pass 46: the post and board collided at a path junction. Same look, no collision, so the
	-- sign never blocks the turn.
	bx("Sign post", cf * CFrame.new(0, 1.5, 0), Vector3.new(0.22, 3.0, 0.22), C.beam, M.Wood, false)
	-- Pass 50: one shared board CFrame keeps the mark locked to the tilted board; it used to repeat the
	-- tilt and could slide off. The mark back sat 0.005 inside the board face; flush is 0.07 + 0.025.
	local boardCF = cf * CFrame.new(0, 2.6, 0.1) * CFrame.Angles(0, math.rad(-12), math.rad(3))
	local signBoard = bx("Sign board", boardCF, Vector3.new(2.2, 0.9, 0.14), C.timberPale, M.WoodPlanks, false)
	bx("Sign mark", boardCF * CFrame.new(0, 0, 0.095), Vector3.new(0.5, 0.5, 0.05), C.core, M.Neon, false)
	-- Pass 48: the carved sign looked interactable but had no read prompt. Add a front-side read
	-- prompt at a sensible distance; the board stays non-colliding and the look does not change.
	if signBoard then
		signBoard.CanQuery = true
		local prompt = Instance.new("ProximityPrompt")
		prompt.Name = "SignPrompt"
		prompt.ActionText = "Read"
		prompt.ObjectText = "Carved sign"
		prompt.HoldDuration = 0
		prompt.MaxActivationDistance = 7
		prompt.RequiresLineOfSight = true
		prompt.Parent = signBoard
		local signReadAt = {}
		prompt.Triggered:Connect(function(player)
			if typeof(player) == "Instance" and player:IsA("Player") then
				local now = os.clock()
				if signReadAt[player] and now - signReadAt[player] < 0.5 then
					return
				end
				signReadAt[player] = now
				player:SetAttribute("HG_SignRead", "climb")
				local saveMod = script.Parent and script.Parent:FindFirstChild("Save")
				if saveMod then
					local okSave, Save = pcall(function()
						return require(saveMod)
					end)
					if okSave and Save and type(Save.toast) == "function" then
						pcall(Save.toast, player, "The carved mark points up the Great Tree climb.")
					end
				end
			end
		end)
	end
	_ = s
end

-- ---------------------------------------------------------------- placement
local function groundTop(x, z, fromY)
	if type(x) ~= "number" or x ~= x or x == math.huge or x == -math.huge
		or type(z) ~= "number" or z ~= z or z == math.huge or z == -math.huge
		or type(fromY) ~= "number" or fromY ~= fromY or fromY == math.huge or fromY == -math.huge then
		return nil
	end
	local exclude = { folder }
	for _ = 1, 24 do
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = exclude
		local hit = workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -400, 0), params)
		if not hit then
			return nil
		end
		local inst = hit.Instance
		local n = string.lower(inst.Name)
		-- Pass R6: ground clutter sits on real ground, not on a find plinth or a trigger volume.
		if inst.CanCollide and inst.Transparency < 0.85
			and not string.find(n, "trigger", 1, true)
			and not string.find(n, "mist", 1, true)
			and not string.find(n, "cloud", 1, true)
			and not string.match(n, "^find ") then
			return hit.Position.Y
		end
		table.insert(exclude, inst)
	end
	return nil
end

local function clusterOn(fn, pos, face, s, seat, ...)
	if type(fn) ~= "function" or typeof(pos) ~= "Vector3" or type(face) ~= "number" or face ~= face or math.abs(face) == math.huge then
		return 0
	end
	if blocked(pos) then
		return 0
	end
	local before = added
	local cf = CFrame.new(pos) * CFrame.Angles(0, math.rad(face), 0)
	batch = {}
	fn(cf, s, ...)
	if seat then
		local top = groundTop(pos.X, pos.Z, pos.Y + 2)
		if top then
			local low = math.huge
			for _, p in ipairs(batch) do
				local r = p.CFrame
				local half = math.abs(r.RightVector.Y) * p.Size.X * 0.5
					+ math.abs(r.UpVector.Y) * p.Size.Y * 0.5
					+ math.abs(r.LookVector.Y) * p.Size.Z * 0.5
				low = math.min(low, p.Position.Y - half)
			end
			local dy = top + 0.01 - low
			for _, p in ipairs(batch) do
				p.CFrame = p.CFrame + Vector3.new(0, dy, 0)
			end
		end
	end
	batch = nil
	return added - before
end

local function cluster(fn, pos, face, s, ...)
	return clusterOn(fn, pos, face, s, false, ...)
end

local function clusterGround(fn, pos, face, s, ...)
	return clusterOn(fn, pos, face, s, true, ...)
end

function Clutter.start()
	local old = workspace:FindFirstChild("HG_Clutter")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_Clutter"
	folder.Parent = workspace

	local streetParts = 0
	local streetPlan = {
		{ crates, Vector3.new(3748, 12, 889), 96, 3 },
		{ boards, Vector3.new(3796, 12, 916), 8, 4 },
		{ cart, Vector3.new(3842, 12, 888), 92, 4 },
		{ barrels, Vector3.new(3894, 12, 916), 12, 3 },
		{ sack, Vector3.new(3932, 12, 889), 88, 3 },
		{ ropeHook, Vector3.new(3988, 12, 916), 14, 3 },
		{ stump, Vector3.new(4012, 12, 888), 94, 3 },
		{ slateStack, Vector3.new(4056, 12, 916), 10, 3 },
		{ bucket, Vector3.new(4104, 12, 889), 90, 3 },
		{ broom, Vector3.new(4148, 12, 916), 16, 3 },
		{ lanternStand, Vector3.new(4192, 12, 888), 86, 3 },
		{ crates, Vector3.new(4236, 12, 916), 4, 2 },
	}
	for _, p in ipairs(streetPlan) do
		streetParts += clusterGround(p[1], p[2], p[3], seeded(p[2].X, p[2].Z), p[4])
	end
	print(string.format("[Clutter] street: %d parts in %d clusters", streetParts, #streetPlan))

	local plazaParts = 0
	local plazaPlan = {
		{ cuttingMat, Vector3.new(4132, 12, 758), 88, 2 },
		{ whetstone, Vector3.new(4158, 12, 757), 92, 2 },
		{ scaleBeam, Vector3.new(4178, 12, 792), 96, 2 },
		{ ledger, Vector3.new(4106, 12, 812), 100, 2 },
		{ coreCrate, Vector3.new(4082, 12, 786), 96, 2 },
		{ queueRail, Vector3.new(4122, 12, 800), 90, 2 },
	}
	for _, p in ipairs(plazaPlan) do
		plazaParts += clusterGround(p[1], p[2], p[3], seeded(p[2].X, p[2].Z), p[4])
	end
	print(string.format("[Clutter] plaza and Cutting House: %d parts in %d clusters", plazaParts, #plazaPlan))

	local mineParts = 0
	local minePlan = {
		{ mineRail, Vector3.new(4012, 12, 758), 0, 2 },
		{ mineCart, Vector3.new(4012, 12, 754), 0, 2 },
		{ timberProp, Vector3.new(3996, 12, 758), 0, 2 },
		{ packWall, Vector3.new(3982, 12, 750), 90, 2 },
		{ ladder, Vector3.new(3994, 12, 744), 20, 2 },
		{ winch, Vector3.new(3986, 12, 752), 70, 2 },
		{ stoneGrades, Vector3.new(4004, 12, 742), 0, 2 },
		{ bootTrack, Vector3.new(4000, 12, 760), 0, 2 },
		{ canaryLamp, Vector3.new(4018, 12, 742), 0, 2 },
		-- tier one
		{ mineCart, Vector3.new(4032, 6, 770), 90, 2 },
		{ packWall, Vector3.new(4058, 6, 762), 20, 2 },
		{ stoneGrades, Vector3.new(4038, 6, 756), 0, 2 },
	}
	for _, p in ipairs(minePlan) do
		mineParts += clusterGround(p[1], p[2], p[3], seeded(p[2].X, p[2].Z), p[4])
	end
	print(string.format("[Clutter] mine mouth and tier one: %d parts in %d clusters", mineParts, #minePlan))

	local climbParts = 0
	local climbPlan = {
		-- Pass 46: moved off the junction to the path side and turned so its mark faces the turn.
		{ carvedSign, Vector3.new(4090, 12, 794), 112, 2 },
		{ ropeCoil, Vector3.new(4125.8, 23.1, 788.2), 0, 2 },
		{ pulleyBasket, Vector3.new(4139.4, 23.1, 787.7), 0, 2 },
		{ shrine, Vector3.new(4162.8, 33.8, 788.6), 0, 2 },
		{ lookoutSeat, Vector3.new(4162.3, 40.4, 763.8), 0, 2 },
		{ ropeCoil, Vector3.new(4156.6, 33.8, 782), 0, 2 },
	}
	for _, p in ipairs(climbPlan) do
		climbParts += clusterGround(p[1], p[2], p[3], seeded(p[2].X, p[2].Z), p[4])
	end
	print(string.format("[Clutter] climb: %d parts in %d clusters", climbParts, #climbPlan))
	print(string.format("[Clutter] done: %d parts, walking line clear on the street, plaza, mine mouth and bridge", added))
end

return Clutter

