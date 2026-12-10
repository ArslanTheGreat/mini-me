--!strict
-- Crown Isle: a floating terraced crater west of Skyreach.
--
-- The shape follows the reference silhouette: one wide disc, stepped grass rings,
-- a stone outer wall hung with banners, a market shelf with huts and a crane on the
-- west, a tree belt, and a cloud-filled crater in the middle. A long bridge joins the
-- east rim to Skyreach. The Endless Descent headframe stands on a stone platform in
-- the crater; a cloud bridge and four stairs connect it to the rim.
--
-- The builder uses primitives and the existing CC0 tree templates only. It owns no
-- reward logic: Boot turns the returned seam positions into normal deposits, so the
-- mining authority and every save stay on the existing path.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local CrownPlan = require(Shared:WaitForChild("CrownPlan"))
local MapKit = require(script.Parent:WaitForChild("MapKit"))
local FloorDress = require(script.Parent:WaitForChild("FloorDress"))

export type Options = {
	notify: ((Player, string) -> ())?,
}

export type Build = {
	folder: Folder,
	veins: { Vector3 },
	blocks: number,
	rays: number,
}

type Vec = { x: number, y: number, z: number }

local GRASS = Color3.fromRGB(94, 148, 96)
local GRASS_LIGHT = Color3.fromRGB(118, 172, 108)
local GRASS_DARK = Color3.fromRGB(66, 112, 78)
local STONE = Color3.fromRGB(176, 170, 152)
local STONE_LIGHT = Color3.fromRGB(206, 198, 176)
local STONE_DARK = Color3.fromRGB(112, 110, 100)
local ROCK = Color3.fromRGB(86, 84, 82)
local ROCK_DARK = Color3.fromRGB(52, 54, 58)
local WOOD = Color3.fromRGB(104, 76, 48)
local WOOD_DARK = Color3.fromRGB(68, 50, 34)
local CREAM = Color3.fromRGB(232, 218, 184)
local CREAM_DARK = Color3.fromRGB(196, 178, 140)
local RED = Color3.fromRGB(176, 78, 62)
local GOLD = Color3.fromRGB(246, 202, 106)
local CYAN = Color3.fromRGB(122, 236, 226)
local WHITE = Color3.fromRGB(246, 250, 255)
local LEAF = Color3.fromRGB(66, 128, 74)
local LEAF_LIGHT = Color3.fromRGB(96, 160, 88)
local LEAF_DARK = Color3.fromRGB(46, 96, 58)

local TAU = math.pi * 2

local function folder(parent: Instance, name: string): Folder
	local item = Instance.new("Folder")
	item.Name = name
	item.Parent = parent
	return item
end

local function part(
	name: string,
	size: Vector3,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance,
	collide: boolean?
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = at
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = if collide == nil then true else collide
	item.CanQuery = item.CanCollide
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function disc(
	name: string,
	radius: number,
	height: number,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance,
	collide: boolean?
): Part
	local item = part(name, Vector3.new(height, radius * 2, radius * 2), at, color, material, parent, collide)
	item.Shape = Enum.PartType.Cylinder
	item.CFrame = CFrame.new(at) * CFrame.Angles(0, 0, math.rad(90))
	return item
end

-- A ring of boxes with no centre. `top` is the walking surface, not the part centre.
local function ring_band(
	parent: Instance,
	name: string,
	center: Vec,
	inner: number,
	outer: number,
	top: number,
	height: number,
	color: Color3,
	material: Enum.Material,
	segments: number,
	skipAngle: number?,
	skipWidth: number?,
	altColor: Color3?
): (number, number)
	local mid = (inner + outer) / 2
	local depth = outer - inner + 0.5
	-- Size every segment from the outer edge. Sizing from the middle leaves pie-slice
	-- gaps at the rim of a deep ring, which read as spokes of sky in the crater floor.
	local width = 2 * outer * math.tan(math.pi / segments) + 0.8
	local count = 0
	for index = 1, segments do
		local angle = (index - 1) * TAU / segments
		local blocked = false
		if skipAngle then
			local delta = math.atan2(math.sin(angle - skipAngle), math.cos(angle - skipAngle))
			if math.abs(delta) < (skipWidth or math.rad(6)) then
				blocked = true
			end
		end
		if not blocked then
			-- The ring angle is the same convention as CrownPlan and stairs(): X = cos,
			-- Z = sin, angle 0 = east = the bridge. Using sin for X here rotated every
			-- gap a quarter turn, so the wall's bridge opening landed at the north rim
			-- and one segment stood across the deck at the east edge (X ~ -812.5).
			-- An alternating tone breaks a long wall or skirt into layered rock instead of one
			-- flat band of colour.
			local tint = if altColor and index % 2 == 0 then altColor else color
			local item = part(
				string.format("%s_%02d", name, index),
				Vector3.new(width, height, depth),
				Vector3.new(center.x + math.cos(angle) * mid, top - height / 2, center.z + math.sin(angle) * mid),
				tint,
				material,
				parent,
				true
			)
			item.CFrame = CFrame.new(item.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
			count += 1
		end
	end
	return count, 0
end

local function wall_ring(
	parent: Instance,
	name: string,
	center: Vec,
	inner: number,
	outer: number,
	top: number,
	height: number,
	segments: number,
	skipAngle: number?,
	skipWidth: number?
): ()
	ring_band(parent, name, center, inner, outer, top + height, height, STONE, Enum.Material.Slate, segments, skipAngle, skipWidth)
	-- A pale cap makes the top of the retaining wall read from across the crater.
	ring_band(parent, name .. "Cap", center, inner - 1, outer + 1, top + height + 0.6, 0.6, STONE_LIGHT, Enum.Material.Slate, segments, skipAngle, skipWidth)
end

-- Four straight flights of stone steps cut one gap in each retaining wall. The
-- processional line runs east from the bridge to the crater.
local function stairs(
	parent: Instance,
	name: string,
	center: Vec,
	angle: number,
	outer: number,
	inner: number,
	top: number,
	bottom: number,
	width: number
): ()
	local steps = 9
	local run = (outer - inner) / steps
	local drop = (top - bottom) / steps
	local dirX = math.cos(angle)
	local dirZ = math.sin(angle)
	for index = 0, steps - 1 do
		local radius = outer - (index + 0.5) * run
		local stepTop = top - (index + 1) * drop
		local slab = part(
			string.format("%s_%02d", name, index + 1),
			Vector3.new(width, 1.2, run + 0.4),
			Vector3.new(center.x + dirX * radius, stepTop - 0.6, center.z + dirZ * radius),
			STONE_LIGHT,
			Enum.Material.Slate,
			parent,
			true
		)
		slab.CFrame = CFrame.new(slab.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
		if index % 3 == 0 then
			part(
				string.format("%s_Rail_%02d", name, index + 1),
				Vector3.new(0.5, 3, 0.5),
				Vector3.new(center.x + dirX * radius + math.cos(angle + math.pi / 2) * (width / 2 - 1), stepTop + 1.5, center.z + dirZ * radius + math.sin(angle + math.pi / 2) * (width / 2 - 1)),
				CREAM_DARK,
				Enum.Material.Wood,
				parent,
				false
			)
		end
	end
end

local function lantern(parent: Instance, at: Vector3, accent: Color3): BasePart
	part("LanternPost", Vector3.new(0.7, 7, 0.7), at + Vector3.new(0, 3.5, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
	part("LanternCap", Vector3.new(2.1, 0.5, 2.1), at + Vector3.new(0, 7.2, 0), WOOD_DARK, Enum.Material.Wood, parent, false)
	local bulb = part("LanternGlass", Vector3.new(1.7, 2.1, 1.7), at + Vector3.new(0, 6.1, 0), accent, Enum.Material.Neon, parent, false)
	local light = Instance.new("PointLight")
	light.Range = 34
	light.Brightness = 2.3
	light.Color = accent
	light.Parent = bulb
	return bulb
end

local function billboard(parent: BasePart, title: string, subtitle: string, color: Color3, offset: number?): ()
	local gui = Instance.new("BillboardGui")
	gui.Name = "CrownLabel"
	gui.Size = UDim2.fromOffset(360, 96)
	gui.StudsOffset = Vector3.new(0, offset or 6, 0)
	gui.MaxDistance = 340
	gui.LightInfluence = 0.1
	gui.Parent = parent
	local main = Instance.new("TextLabel")
	main.BackgroundTransparency = 1
	main.Size = UDim2.fromScale(1, 0.62)
	main.Font = Enum.Font.GothamBlack
	main.Text = title
	main.TextColor3 = color
	main.TextScaled = true
	main.TextStrokeTransparency = 0.3
	main.Parent = gui
	local sub = Instance.new("TextLabel")
	sub.BackgroundTransparency = 1
	sub.Position = UDim2.fromScale(0, 0.62)
	sub.Size = UDim2.fromScale(1, 0.34)
	sub.Font = Enum.Font.GothamBold
	sub.Text = subtitle
	sub.TextColor3 = CREAM
	sub.TextScaled = true
	sub.Parent = gui
end

local function sign(parent: Instance, at: Vector3, title: string, subtitle: string, yaw: number, color: Color3): BasePart
	local post = part("SignPost", Vector3.new(1.2, 7, 1.2), at + Vector3.new(0, 3.5, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
	local board = part("SignBoard", Vector3.new(20, 5, 0.6), at + Vector3.new(0, 7.5, 0), WOOD_DARK, Enum.Material.Wood, parent, false)
	board.CFrame = CFrame.new(board.Position) * CFrame.Angles(0, yaw, 0)
	billboard(board, title, subtitle, color, 2)
	return board
end

local function round_tree(parent: Instance, at: Vector3, size: number, index: number): ()
	local trunk = part("RoundTreeTrunk", Vector3.new(1.5, size * 0.62, 1.5), at + Vector3.new(0, size * 0.31, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
	trunk.Shape = Enum.PartType.Cylinder
	trunk.CFrame = CFrame.new(trunk.Position) * CFrame.Angles(0, 0, math.rad(90))
	local leaf = if index % 3 == 0 then LEAF_DARK elseif index % 3 == 1 then LEAF else LEAF_LIGHT
	local offsets = {
		{ 0, 0.78, 0, 5.2 },
		{ 2.6, 0.62, 1.2, 4.0 },
		{ -2.4, 0.66, -1.4, 4.2 },
		{ 0.4, 0.94, -2.2, 3.6 },
	}
	for _, row in offsets do
		local canopy = part(
			string.format("RoundTreeCanopy_%d", index),
			Vector3.new(row[4] * (size / 18), row[4] * 0.9 * (size / 18), row[4] * (size / 18)),
			at + Vector3.new(row[1] * (size / 18), size * row[2], row[3] * (size / 18)),
			leaf,
			Enum.Material.LeafyGrass,
			parent,
			false
		)
		canopy.Shape = Enum.PartType.Ball
	end
end

local function hut(parent: Instance, at: Vector3, yaw: number, color: Color3): ()
	local base = CFrame.new(at) * CFrame.Angles(0, yaw, 0)
	-- A dark footprint slab under the hut seats it on the ground. It does not collide and
	-- does not answer raycasts, so it is dress only.
	FloorDress.contact("HutShadow", parent, at + Vector3.new(0, 0.06, 0), 27, 21, Color3.fromRGB(48, 60, 46))
	local plinth = part("HutPlinth", Vector3.new(23.4, 0.7, 17.4), base.Position, CREAM_DARK, Enum.Material.Slate, parent, true)
	plinth.CFrame = base * CFrame.new(0, 0.35, 0)
	local wall = part("HutWall", Vector3.new(22, 9, 16), base.Position + Vector3.new(0, 4.5, 0), color, Enum.Material.WoodPlanks, parent, true)
	wall.CFrame = base * CFrame.new(0, 4.5, 0)
	-- Corner posts and an eave band in cream, so the walls read as a built box with trim
	-- instead of a painted slab.
	for index, off in { Vector3.new(-10.6, 0, -7.6), Vector3.new(10.6, 0, -7.6), Vector3.new(-10.6, 0, 7.6), Vector3.new(10.6, 0, 7.6) } do
		local post = part(string.format("HutPost_%d", index), Vector3.new(1.1, 9.4, 1.1), base.Position, CREAM_DARK, Enum.Material.WoodPlanks, parent, true)
		post.CFrame = base * CFrame.new(off.X, 4.6, off.Z)
	end
	local frontEave = part("HutEaveFront", Vector3.new(22.8, 0.9, 0.9), base.Position, CREAM, Enum.Material.WoodPlanks, parent, false)
	frontEave.CFrame = base * CFrame.new(0, 8.9, -8.1)
	local sideEave = part("HutEaveBack", Vector3.new(22.8, 0.9, 0.9), base.Position, CREAM_DARK, Enum.Material.WoodPlanks, parent, false)
	sideEave.CFrame = base * CFrame.new(0, 8.9, 8.1)
	local roofA = part("HutRoofA", Vector3.new(13, 0.9, 18), base.Position + Vector3.new(-5.5, 11, 0), CREAM_DARK, Enum.Material.WoodPlanks, parent, true)
	roofA.CFrame = base * CFrame.new(-5.6, 11.4, 0) * CFrame.Angles(0, 0, math.rad(28))
	local roofB = part("HutRoofB", Vector3.new(13, 0.9, 18), base.Position + Vector3.new(5.5, 11, 0), CREAM_DARK, Enum.Material.WoodPlanks, parent, true)
	roofB.CFrame = base * CFrame.new(5.6, 11.4, 0) * CFrame.Angles(0, 0, math.rad(-28))
	local ridge = part("HutRidge", Vector3.new(2.4, 0.8, 18.6), base.Position, CREAM, Enum.Material.WoodPlanks, parent, false)
	ridge.CFrame = base * CFrame.new(0, 12.5, 0)
	local door = part("HutDoor", Vector3.new(4.4, 6.6, 0.4), base.Position + Vector3.new(0, 3.3, -8.1), WOOD_DARK, Enum.Material.Wood, parent, false)
	door.CFrame = base * CFrame.new(0, 3.3, -8.1)
	-- Two lit windows with a cream frame each, at eye height on the front wall.
	for index, offX in { 6.4, -6.4 } do
		local frame = part(string.format("HutWindowFrame_%d", index), Vector3.new(4.2, 4.2, 0.3), base.Position, CREAM, Enum.Material.WoodPlanks, parent, false)
		frame.CFrame = base * CFrame.new(offX, 5.6, -8.05)
		local window = part(string.format("HutWindow_%d", index), Vector3.new(3, 3, 0.5), base.Position, GOLD, Enum.Material.Neon, parent, false)
		window.CFrame = base * CFrame.new(offX, 5.6, -8.15)
	end
end

local function stall(parent: Instance, at: Vector3, yaw: number, accent: Color3): ()
	local base = CFrame.new(at) * CFrame.Angles(0, yaw, 0)
	local counter = part("StallCounter", Vector3.new(11, 3, 4), base.Position + Vector3.new(0, 1.5, 0), WOOD, Enum.Material.Wood, parent, true)
	counter.CFrame = base * CFrame.new(0, 1.5, 0)
	local top = part("StallCounterTop", Vector3.new(11.6, 0.35, 4.6), base.Position, CREAM, Enum.Material.WoodPlanks, parent, false)
	top.CFrame = base * CFrame.new(0, 3.16, 0)
	FloorDress.contact("StallShadow", parent, at + Vector3.new(0, 0.06, 0), 13, 6, Color3.fromRGB(52, 62, 48))
	for index, off in { Vector3.new(-5, 0, -1.4), Vector3.new(5, 0, -1.4), Vector3.new(-5, 0, 1.4), Vector3.new(5, 0, 1.4) } do
		local post = part(string.format("StallPost_%d", index), Vector3.new(0.5, 8, 0.5), base.Position + off + Vector3.new(0, 4, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
		post.CFrame = base * CFrame.new(off.X, 4, off.Z)
	end
	for index = 0, 3 do
		local awning = part(
			string.format("StallAwning_%d", index),
			Vector3.new(2.7, 0.3, 8),
			base.Position + Vector3.new(-4.2 + index * 2.8, 7.8, 0),
			if index % 2 == 0 then accent else CREAM,
			Enum.Material.Fabric,
			parent,
			false
		)
		awning.CFrame = base * CFrame.new(-4.2 + index * 2.8, 7.8, 0)
	end
	for index = 0, 2 do
		part(
			string.format("StallCrate_%d", index),
			Vector3.new(2.2, 2.2, 2.2),
			base.Position + Vector3.new(-3.4 + index * 3.2, 1.1, 2.7),
			WOOD_DARK,
			Enum.Material.WoodPlanks,
			parent,
			true
		)
	end
end

local function crane(parent: Instance, at: Vector3): ()
	for index, off in { Vector3.new(-7, 0, -7), Vector3.new(7, 0, -7), Vector3.new(-7, 0, 7), Vector3.new(7, 0, 7) } do
		local leg = part(string.format("CraneLeg_%d", index), Vector3.new(1.6, 24, 1.6), at + off + Vector3.new(0, 12, 0), WOOD, Enum.Material.Wood, parent, true)
		leg.CFrame = CFrame.new(leg.Position) * CFrame.Angles(math.rad(if off.X > 0 then -8 else 8), 0, math.rad(if off.Z > 0 then 8 else -8))
	end
	part("CraneBeam", Vector3.new(34, 1.6, 1.6), at + Vector3.new(8, 24, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
	part("CraneTie", Vector3.new(18, 0.8, 0.8), at + Vector3.new(0, 20, 0), WOOD, Enum.Material.Wood, parent, false).CFrame = CFrame.new(at + Vector3.new(0, 20, 0)) * CFrame.Angles(0, 0, math.rad(-40))
	part("CraneRope", Vector3.new(0.25, 16, 0.25), at + Vector3.new(22, 15, 0), CREAM_DARK, Enum.Material.Fabric, parent, false)
	part("CraneHook", Vector3.new(1.6, 2.4, 1.6), at + Vector3.new(22, 6.4, 0), STONE_DARK, Enum.Material.Metal, parent, false)
end

local function portal(
	parent: Instance,
	at: Vector3,
	yaw: number,
	label: string,
	action: string,
	on_trigger: (Player) -> ()
): ()
	local base = CFrame.new(at) * CFrame.Angles(0, yaw, 0)
	part("PortalBase", Vector3.new(24, 1.2, 16), at + Vector3.new(0, 0.6, 0), STONE, Enum.Material.Slate, parent, true)
	for _, x in { -10, 10 } do
		local post = part("PortalPost", Vector3.new(2.4, 18, 2.4), at + Vector3.new(x, 9, 0), STONE_LIGHT, Enum.Material.Slate, parent, true)
		post.CFrame = base * CFrame.new(x, 9, 0)
	end
	local lintel = part("PortalLintel", Vector3.new(24, 2.4, 3), at + Vector3.new(0, 18.4, 0), STONE_LIGHT, Enum.Material.Slate, parent, true)
	lintel.CFrame = base * CFrame.new(0, 18.4, 0)
	local veil = part("PortalVeil", Vector3.new(18, 14, 0.4), at + Vector3.new(0, 10, 0), CYAN, Enum.Material.Neon, parent, false)
	veil.CFrame = base * CFrame.new(0, 10, 0)
	veil.Transparency = 0.45
	local light = Instance.new("PointLight")
	light.Range = 36
	light.Brightness = 2.6
	light.Color = CYAN
	light.Parent = veil
	local board = part("PortalSign", Vector3.new(18, 4, 0.6), at + Vector3.new(0, 21.5, 0), WOOD_DARK, Enum.Material.Wood, parent, false)
	board.CFrame = base * CFrame.new(0, 21.5, 0)
	billboard(board, label, action, GOLD, 2)
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = action
	prompt.ObjectText = label
	prompt.MaxActivationDistance = 16
	prompt.HoldDuration = 0.35
	prompt.RequiresLineOfSight = false
	prompt.Parent = veil
	prompt.Triggered:Connect(on_trigger)
end

local function teleport(player: Player, target: Vector3): ()
	local now = os.clock()
	local last = player:GetAttribute("CrownTravelAt")
	if typeof(last) == "number" and now - last < 1.2 then
		return
	end
	player:SetAttribute("CrownTravelAt", now)
	local character = player.Character
	if not character then
		return
	end
	character:PivotTo(CFrame.new(target + Vector3.new(0, 4, 0)))
end

-- Deterministic scatter. A point is rejected near the processional line, the market
-- shelf and a seam; the rest of the terrace gets a tree or a rock.
local function line_distance(x: number, z: number, centerX: number, centerZ: number, angle: number): number
	local dx = x - centerX
	local dz = z - centerZ
	return math.abs(dx * math.sin(angle) - dz * math.cos(angle))
end

function build(parent: Instance, templates: MapKit.TemplateMap, opts: Options?): Build
	local options: Options = opts or {}
	local center = CrownPlan.center()
	local centerX, centerZ = center.x, center.z
	local radius = CrownPlan.radius()
	local crater = CrownPlan.crater_radius()
	local mouth = CrownPlan.mouth()
	local bridge = CrownPlan.bridge()
	local plaza = CrownPlan.plaza()
	local process = math.rad(CrownPlan.process_angle())

	local isle = folder(parent, "CrownIsle")
	isle:SetAttribute("CrownIsle", true)
	isle:SetAttribute("CenterX", centerX)
	isle:SetAttribute("CenterZ", centerZ)
	isle:SetAttribute("Radius", radius)
	isle:SetAttribute("Top", center.y)

	-- ------------------------------------------------------------- floating base
	-- Boulders only. A flat cylinder as wide as the island reads as a solid lid from
	-- above and hides the terraces, so the underside is a hanging rock cluster instead.
	local baseGroup = folder(isle, "Base")
	for index = 1, 20 do
		local angle = index / 20 * TAU + 0.4
		local size = radius * (0.16 + (index % 4) * 0.035)
		local boulder = part(
			string.format("KeelBoulder_%02d", index),
			Vector3.new(size, size * (1.05 + (index % 3) * 0.2), size * 0.9),
			Vector3.new(centerX + math.cos(angle) * radius * 0.5, center.y - 120 - (index % 5) * 12, centerZ + math.sin(angle) * radius * 0.5),
			if index % 2 == 0 then ROCK else ROCK_DARK,
			Enum.Material.Rock,
			baseGroup,
			false
		)
		boulder.Shape = Enum.PartType.Ball
		boulder.CFrame = boulder.CFrame * CFrame.Angles(math.rad(index * 17), math.rad(index * 29), math.rad(index * 11))
	end
	for index = 1, 3 do
		local angle = index / 3 * TAU
		local core = part(
			string.format("KeelSpur_%02d", index),
			Vector3.new(120, 150, 120),
			Vector3.new(centerX + math.cos(angle) * 55, center.y - 150 - index * 18, centerZ + math.sin(angle) * 55),
			ROCK_DARK,
			Enum.Material.Rock,
			baseGroup,
			false
		)
		core.Shape = Enum.PartType.Ball
	end

	-- --------------------------------------------------------------- grass rings
	local groundGroup = folder(isle, "Terraces")
	local terraces = CrownPlan.terraces()
	for index, terrace in terraces do
		local color = if terrace.id == "lip" then STONE elseif index % 2 == 0 then GRASS else GRASS_LIGHT
		local material = if terrace.id == "lip" then Enum.Material.Slate else Enum.Material.Grass
		ring_band(groundGroup, "Terrace_" .. terrace.id, center, terrace.inner, terrace.outer, terrace.top, 5, color, material, 48)
	end

	-- Ground dress: tone patches and a soft edge on every lawn ring, so the terraces
	-- read as grass in sunlight instead of four flat green bands. The market shelf and
	-- the processional line are kept clear, and nothing here collides.
	local dressGroup = folder(isle, "GroundDress")
	local dressAvoid: { Vector3 } = { Vector3.new(plaza.x, plaza.y, plaza.z) }
	for _, spot in CrownPlan.veins() do
		local at = CrownPlan.vein_position(spot)
		table.insert(dressAvoid, Vector3.new(at.x, at.y, at.z))
	end
	for index, terrace in terraces do
		if terrace.id ~= "lip" then
			FloorDress.skin({
				id = "crown_" .. terrace.id,
				parent = dressGroup,
				center = Vector3.new(centerX, terrace.top, centerZ),
				inner = terrace.inner + 2,
				outer = terrace.outer - 2,
				tones = { GRASS_LIGHT, GRASS_DARK, GRASS, STONE_LIGHT },
				material = Enum.Material.Grass,
				seed = 730 + index * 37,
				count = 14,
				avoid = dressAvoid,
				avoidRadius = 26,
				rects = { { x = plaza.x, z = plaza.z, w = plaza.w + 8, d = plaza.d + 8 } },
				rim = index == 1,
				rimTone = STONE_LIGHT,
			})
		end
	end
	ring_band(groundGroup, "CraterFloor", center, 12, crater, CrownPlan.crater_floor(), 5, STONE, Enum.Material.Slate, 64)
	for index, terrace in terraces do
		local lower = if index < #terraces then terraces[index + 1].top else CrownPlan.crater_floor()
		local height = terrace.top - lower
		wall_ring(groundGroup, "Retaining_" .. terrace.id, center, terrace.inner - 1.2, terrace.inner + 1.2, lower, height + 1.2, 48, process, math.rad(6))
		if terrace.id ~= "lip" then
			-- A thin stone lip at every grass edge catches the sun like the reference.
			ring_band(groundGroup, "Trim_" .. terrace.id, center, terrace.inner, terrace.inner + 1.6, terrace.top + 0.08, 0.35, STONE_LIGHT, Enum.Material.Slate, 48, process, math.rad(6))
		end
	end

	-- Outer battlement wall, opened at the bridge. Banners hang between the posts.
	local wallGroup = folder(isle, "CrownWall")
	local wallTop = center.y + 15
	ring_band(wallGroup, "OuterWall", center, radius - 5, radius, wallTop, 15, STONE_DARK, Enum.Material.Slate, 56, process, math.rad(3.6), STONE)
	ring_band(wallGroup, "OuterWallCap", center, radius - 6, radius + 1, wallTop + 0.7, 0.7, STONE_LIGHT, Enum.Material.Slate, 56, process, math.rad(3.6))
	-- Close the rim between the lawn and the first keel shelf so the island reads as
	-- one rock from outside instead of a thin disc over an open gap.
	ring_band(wallGroup, "RimSkirt", center, radius - 9, radius + 1, center.y, 46, ROCK_DARK, Enum.Material.Rock, 56, process, math.rad(3.6), ROCK)
	for index = 0, 11 do
		local angle = index / 12 * TAU + 0.16
		local delta = math.atan2(math.sin(angle - process), math.cos(angle - process))
		if math.abs(delta) > math.rad(12) then
			local x = centerX + math.cos(angle) * (radius - 3)
			local z = centerZ + math.sin(angle) * (radius - 3)
			local post = part("BannerPost", Vector3.new(0.6, 14, 0.6), Vector3.new(x, center.y + 22, z), WOOD_DARK, Enum.Material.Wood, wallGroup, false)
			local banner = part("Banner", Vector3.new(6.5, 11, 0.35), Vector3.new(x, center.y + 20.5, z), CREAM, Enum.Material.Fabric, wallGroup, false)
			banner.CFrame = CFrame.new(banner.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
			local emblem = part("BannerEmblem", Vector3.new(2.2, 2.2, 0.4), Vector3.new(x, center.y + 21.5, z), GOLD, Enum.Material.Neon, wallGroup, false)
			emblem.CFrame = banner.CFrame * CFrame.new(0, 0, -0.4) * CFrame.Angles(0, 0, math.rad(45))
		end
	end

	-- ------------------------------------------------------------ processional way
	local pathGroup = folder(isle, "Processional")
	for index, terrace in terraces do
		if index < #terraces then
			local lower = terraces[index + 1].top
			-- A long flight crosses the retaining wall instead of stopping on the four-stud
			-- overlap between two rings, which would have made a two-to-one cliff step.
			stairs(
				pathGroup,
				"Steps_" .. terrace.id,
				center,
				process,
				terrace.inner + 20,
				terraces[index + 1].outer - 20,
				terrace.top,
				lower,
				14
			)
		end
	end
	-- Cloud bridge from the lip to the descent platform, with rope rails.
	local platformY = CrownPlan.crater_floor()
	local bridgeCount = 9
	for index = 0, bridgeCount - 1 do
		local t0 = index / bridgeCount
		local t1 = (index + 1) / bridgeCount
		local r0 = crater - t0 * (crater - 24)
		local r1 = crater - t1 * (crater - 24)
		local top = 306 + (platformY - 306) * ((t0 + t1) / 2)
		local slab = part(
			string.format("CloudBridge_%02d", index + 1),
			Vector3.new(10, 1, r0 - r1 + 1),
			Vector3.new(centerX + (r0 + r1) / 2, top - 0.5, centerZ),
			STONE_LIGHT,
			Enum.Material.Slate,
			pathGroup,
			true
		)
		slab.CFrame = CFrame.new(slab.Position) * CFrame.Angles(0, math.pi / 2, 0)
		if index % 2 == 0 then
			for side = -1, 1, 2 do
				part(
					string.format("BridgePost_%02d_%d", index + 1, side),
					Vector3.new(0.4, 4.6, 0.4),
					Vector3.new(centerX + (r0 + r1) / 2, top + 2.3, centerZ + side * 5),
					WOOD_DARK,
					Enum.Material.Wood,
					pathGroup,
					false
				)
			end
		end
	end
	local platform = disc("DescentPlatform", 27, 1.4, Vector3.new(mouth.x, platformY - 0.7, mouth.z), STONE, Enum.Material.Slate, pathGroup, true)
	platform:SetAttribute("CrownDescentPlatform", true)
	for index = 1, 4 do
		local angle = index / 4 * TAU
		lantern(pathGroup, Vector3.new(mouth.x + math.cos(angle) * 22, platformY, mouth.z + math.sin(angle) * 22), GOLD)
	end

	-- ------------------------------------------------------------------- clouds
	local cloudGroup = folder(isle, "CloudSea")
	-- One flat white sheet closes the crater into a cloud sea. It leaves the descent
	-- landing clear and lets puffs sit on top like billows.
	local sheets = folder(cloudGroup, "CloudSheet")
	ring_band(sheets, "CloudSheet", center, 31, crater - 2, platformY + 1.6, 1.2, WHITE, Enum.Material.SmoothPlastic, 64)
	for _, item in sheets:GetChildren() do
		if item:IsA("BasePart") then
			item.Transparency = 0.16
			item.CanCollide = false
			item.CanQuery = false
			item.CanTouch = false
		end
	end
	for index = 1, 42 do
		local angle = index * 2.399
		local distance = 58 + (index % 11) * 6.4
		local cloud = part(
			string.format("Cloud_%02d", index),
			Vector3.new(14 + (index % 4) * 5, 6 + (index % 3) * 3, 12 + (index % 5) * 4),
			Vector3.new(centerX + math.cos(angle) * distance, platformY + 1.6 + (index % 4) * 1.6, centerZ + math.sin(angle) * distance),
			WHITE,
			Enum.Material.SmoothPlastic,
			cloudGroup,
			false
		)
		cloud.Shape = Enum.PartType.Ball
		cloud.Transparency = 0.42 + (index % 3) * 0.08
		cloud.CanQuery = false
	end
	for index = 1, 5 do
		local angle = index / 5 * TAU + 0.5
		local mist = part(
			string.format("CraterMist_%d", index),
			Vector3.new(1, 1, 1),
			Vector3.new(centerX + math.cos(angle) * 80, platformY + 5, centerZ + math.sin(angle) * 80),
			WHITE,
			Enum.Material.SmoothPlastic,
			cloudGroup,
			false
		)
		mist.Transparency = 1
		local emitter = Instance.new("ParticleEmitter")
		emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		emitter.Rate = 8
		emitter.Lifetime = NumberRange.new(1.2, 2.8)
		emitter.Speed = NumberRange.new(0.4, 1.4)
		emitter.Size = NumberSequence.new(1.6)
		emitter.Color = ColorSequence.new(WHITE)
		emitter.Transparency = NumberSequence.new(0.4)
		emitter.Parent = mist
	end

	-- ------------------------------------------------------------ bridge to Skyreach
	local bridgeGroup = folder(isle, "SkyBridge")
	local span = bridge.startX - bridge.endX
	local segments = 16
	for index = 0, segments - 1 do
		local x0 = bridge.startX - span * (index / segments)
		local x1 = bridge.startX - span * ((index + 1) / segments)
		local deck = part(
			string.format("BridgeDeck_%02d", index + 1),
			Vector3.new(x0 - x1 + 1, 1.2, bridge.width),
			Vector3.new((x0 + x1) / 2, bridge.top - 0.6, bridge.z),
			STONE,
			Enum.Material.Slate,
			bridgeGroup,
			true
		)
		deck:SetAttribute("SkyBridge", true)
		if index % 2 == 0 then
			for side = -1, 1, 2 do
				part(
					string.format("BridgePost_%02d_%d", index, side),
					Vector3.new(0.7, 7, 0.7),
					Vector3.new(x0, bridge.top + 3.5, bridge.z + side * (bridge.width / 2 - 1)),
					WOOD_DARK,
					Enum.Material.Wood,
					bridgeGroup,
					false
				)
			end
		end
		part(
			string.format("BridgeRail_%02d", index + 1),
			Vector3.new(x0 - x1 + 1, 0.5, 0.5),
			Vector3.new((x0 + x1) / 2, bridge.top + 3, bridge.z - bridge.width / 2 + 1),
			CREAM_DARK,
			Enum.Material.Wood,
			bridgeGroup,
			false
		)
		part(
			string.format("BridgeRailRear_%02d", index + 1),
			Vector3.new(x0 - x1 + 1, 0.5, 0.5),
			Vector3.new((x0 + x1) / 2, bridge.top + 3, bridge.z + bridge.width / 2 - 1),
			CREAM_DARK,
			Enum.Material.Wood,
			bridgeGroup,
			false
		)
	end
	for index = 1, 6 do
		local x = bridge.endX + span * (index / 7)
		local pier = part(
			string.format("BridgePier_%02d", index),
			Vector3.new(5, 34, 9),
			Vector3.new(x, bridge.top - 18, bridge.z),
			STONE_DARK,
			Enum.Material.Slate,
			bridgeGroup,
			false
		)
		pier.CFrame = pier.CFrame * CFrame.Angles(0, 0, math.rad(2))
	end
	-- Landings at both ends.
	disc("BridgeLandingSky", 24, 1.2, Vector3.new(bridge.startX + 10, bridge.top - 0.6, bridge.z), STONE_LIGHT, Enum.Material.Slate, bridgeGroup, true)
	disc("BridgeLandingCrown", 26, 1.2, Vector3.new(bridge.endX + 8, bridge.top - 0.6, bridge.z), STONE_LIGHT, Enum.Material.Slate, bridgeGroup, true)
	local gateZ = bridge.z
	for _, x in { bridge.endX + 2, bridge.endX + 22 } do
		for side = -1, 1, 2 do
			part(
				"GateTower",
				Vector3.new(3.2, 20, 3.2),
				Vector3.new(x, bridge.top + 10, gateZ + side * 10),
				STONE_LIGHT,
				Enum.Material.Slate,
				bridgeGroup,
				true
			)
		end
	end
	for _, x in { bridge.endX + 2, bridge.endX + 22 } do
		for side = -1, 1, 2 do
			local band = part("GateTowerBand", Vector3.new(4.2, 1.4, 4.2), Vector3.new(x, bridge.top + 15, gateZ + side * 10), CREAM, Enum.Material.Slate, bridgeGroup, false)
			band.CFrame = band.CFrame * CFrame.Angles(0, math.rad(45), 0)
			part("GateTowerCap", Vector3.new(5, 1, 5), Vector3.new(x, bridge.top + 20.6, gateZ + side * 10), CREAM_DARK, Enum.Material.Slate, bridgeGroup, false)
		end
	end
	part("GateLintel", Vector3.new(24, 3, 24), Vector3.new(bridge.endX + 12, bridge.top + 20, gateZ), STONE_DARK, Enum.Material.Slate, bridgeGroup, false)
	-- A flat cream threshold across the gateway. It does not collide, so the deck stays
	-- walkable end to end.
	FloorDress.contact("GateThreshold", bridgeGroup, Vector3.new(bridge.endX + 12, bridge.top + 0.08, gateZ), 20, 8, CREAM_DARK)
	local gateSign = part("GateSign", Vector3.new(20, 4.5, 0.6), Vector3.new(bridge.endX + 12, bridge.top + 25, gateZ), WOOD_DARK, Enum.Material.Wood, bridgeGroup, false)
	billboard(gateSign, "CROWN ISLE", "MARKET · TERRACES · ENDLESS DESCENT", GOLD, 2)
	lantern(bridgeGroup, Vector3.new(bridge.endX + 10, bridge.top, gateZ - 12), GOLD)
	lantern(bridgeGroup, Vector3.new(bridge.endX + 10, bridge.top, gateZ + 12), GOLD)

	-- Return portal on the crown landing.
	portal(
		bridgeGroup,
		Vector3.new(bridge.endX - 34, bridge.top, gateZ + 18),
		0,
		"QUARRY",
		"RETURN",
		function(player: Player)
			teleport(player, Vector3.new(0, 0, 18))
			if options.notify then
				options.notify(player, "Back at the quarry.")
			end
		end
	)

	-- ---------------------------------------------------------------- market shelf
	local market = folder(isle, "CloudMarket")
	local deck = part("MarketDeck", Vector3.new(plaza.w, 1.6, plaza.d), Vector3.new(plaza.x, plaza.y + 0.4, plaza.z), STONE_LIGHT, Enum.Material.Slate, market, true)
	deck:SetAttribute("MarketDeck", true)
	-- Paving: an inset dark border and a cream medallion. Both sit 0.1 studs above the
	-- deck, are non-colliding and never answer a raycast, so the shelf walks the same.
	for side = -1, 1, 2 do
		part("MarketPavingLong", Vector3.new(plaza.w - 12, 0.14, 3), Vector3.new(plaza.x, plaza.y + 1.28, plaza.z + side * (plaza.d / 2 - 6)), STONE_DARK, Enum.Material.Slate, market, false)
		part("MarketPavingSide", Vector3.new(3, 0.14, plaza.d - 12), Vector3.new(plaza.x + side * (plaza.w / 2 - 6), plaza.y + 1.28, plaza.z), STONE_DARK, Enum.Material.Slate, market, false)
	end
	FloorDress.contact("MarketMedallion", market, Vector3.new(plaza.x, plaza.y + 1.26, plaza.z), 46, 46, STONE)
	for _, edge in {
		{ plaza.w + 3, 2, -plaza.d / 2 },
		{ plaza.w + 3, 2, plaza.d / 2 },
	} do
		part("MarketEdge", Vector3.new(edge[1], 1.2, edge[2]), Vector3.new(plaza.x, plaza.y + 1.1, plaza.z + edge[3]), STONE, Enum.Material.Slate, market, true)
	end
	for _, edge in {
		{ 2, plaza.d + 3, -plaza.w / 2 },
		{ 2, plaza.d + 3, plaza.w / 2 },
	} do
		part("MarketEdge", Vector3.new(edge[1], 1.2, edge[2]), Vector3.new(plaza.x + edge[3], plaza.y + 1.1, plaza.z), STONE, Enum.Material.Slate, market, true)
	end
	-- A short stair from the crown lawn onto the raised shelf.
	for index = 0, 3 do
		part(
			string.format("MarketStep_%d", index),
			Vector3.new(2.4, 0.5, 26),
			Vector3.new(plaza.x + plaza.w / 2 + 1.2 + index * 2.2, plaza.y + 0.9 - index * 0.3, plaza.z),
			STONE,
			Enum.Material.Slate,
			market,
			true
		)
	end
	hut(market, Vector3.new(plaza.x - 58, plaza.y + 1.2, plaza.z - 42), math.rad(18), WOOD)
	hut(market, Vector3.new(plaza.x - 58, plaza.y + 1.2, plaza.z + 42), math.rad(-18), WOOD)
	hut(market, Vector3.new(plaza.x - 4, plaza.y + 1.2, plaza.z - 52), math.rad(90), WOOD_DARK)
	hut(market, Vector3.new(plaza.x - 4, plaza.y + 1.2, plaza.z + 52), math.rad(-90), WOOD_DARK)
	hut(market, Vector3.new(plaza.x + 62, plaza.y + 1.2, plaza.z - 44), math.rad(-28), WOOD)
	hut(market, Vector3.new(plaza.x + 34, plaza.y + 1.2, plaza.z - 52), math.rad(64), WOOD_DARK)
	hut(market, Vector3.new(plaza.x + 62, plaza.y + 1.2, plaza.z + 44), math.rad(24), WOOD_DARK)
	hut(market, Vector3.new(plaza.x - 82, plaza.y + 1.2, plaza.z - 30), math.rad(-8), WOOD)
	hut(market, Vector3.new(plaza.x - 82, plaza.y + 1.2, plaza.z + 30), math.rad(8), WOOD_DARK)
	stall(market, Vector3.new(plaza.x - 42, plaza.y + 1.2, plaza.z - 10), 0, RED)
	stall(market, Vector3.new(plaza.x - 42, plaza.y + 1.2, plaza.z + 16), 0, CYAN)
	stall(market, Vector3.new(plaza.x + 28, plaza.y + 1.2, plaza.z - 20), math.rad(180), RED)
	stall(market, Vector3.new(plaza.x + 28, plaza.y + 1.2, plaza.z + 22), math.rad(180), GOLD)
	crane(market, Vector3.new(plaza.x - 76, plaza.y + 1.2, plaza.z + 6))
	-- Camp fire and a spiral paving medallion.
	local fireAt = Vector3.new(plaza.x, plaza.y + 1.4, plaza.z)
	part("FireRing", Vector3.new(10, 0.4, 10), fireAt, STONE_DARK, Enum.Material.Slate, market, false).Shape = Enum.PartType.Cylinder
	for index = 0, 7 do
		local angle = index / 8 * TAU
		part("FireStone", Vector3.new(1.4, 1.2, 1.4), fireAt + Vector3.new(math.cos(angle) * 4.4, 0.6, math.sin(angle) * 4.4), STONE, Enum.Material.Rock, market, false)
	end
	local flame = part("CampFlame", Vector3.new(3, 4.4, 3), fireAt + Vector3.new(0, 2.2, 0), Color3.fromRGB(255, 142, 62), Enum.Material.Neon, market, false)
	local fireLight = Instance.new("PointLight")
	fireLight.Range = 38
	fireLight.Brightness = 3
	fireLight.Color = Color3.fromRGB(255, 168, 96)
	fireLight.Parent = flame
	for index = 0, 11 do
		local angle = index / 3.2
		local r = 12 + index * 1.4
		part(
			string.format("SpiralStone_%02d", index),
			Vector3.new(3.2, 0.25, 2.2),
			Vector3.new(plaza.x + math.cos(angle) * r, plaza.y + 1.35, plaza.z + math.sin(angle) * r),
			if index % 2 == 0 then CREAM_DARK else STONE,
			Enum.Material.Slate,
			market,
			false
		).CFrame = CFrame.new(plaza.x + math.cos(angle) * r, plaza.y + 1.35, plaza.z + math.sin(angle) * r) * CFrame.Angles(0, -angle, 0)
	end
	sign(market, Vector3.new(plaza.x + plaza.w / 2 - 8, plaza.y + 1.2, plaza.z - 4), "CLOUD MARKET", "the terraces are open", math.rad(90), GOLD)
	for index = 0, 3 do
		local angle = index / 4 * TAU + 0.4
		lantern(market, Vector3.new(plaza.x + math.cos(angle) * 74, plaza.y + 1.2, plaza.z + math.sin(angle) * 48), GOLD)
	end
	-- A small boardwalk over the west edge for the crane's cargo.
	for index = 0, 5 do
		part(
			string.format("MarketPier_%02d", index + 1),
			Vector3.new(7, 0.5, 8),
			Vector3.new(plaza.x - plaza.w / 2 - 4 - index * 7, plaza.y + 0.9, plaza.z + 26),
			WOOD,
			Enum.Material.WoodPlanks,
			market,
			true
		)
	end

	-- ------------------------------------------------------------------- trees
	local trees = folder(isle, "CrownTrees")
	local veinSpots = CrownPlan.veins()
	local treeIndex = 0
	local function free_for_tree(x: number, z: number): boolean
		if line_distance(x, z, centerX, centerZ, process) < 16 then
			return false
		end
		if x > plaza.x - plaza.w / 2 - 10 and x < plaza.x + plaza.w / 2 + 10
			and z > plaza.z - plaza.d / 2 - 10 and z < plaza.z + plaza.d / 2 + 10
		then
			return false
		end
		for _, spot in veinSpots do
			local at = CrownPlan.vein_position(spot)
			local dx = x - at.x
			local dz = z - at.z
			if dx * dx + dz * dz < 100 then
				return false
			end
		end
		return true
	end
	for index = 0, 175 do
		local angle = index * 47.7
		local terrace = terraces[(index % 3) + 1]
		local radius = terrace.inner + 8 + (index % 7) * ((terrace.outer - terrace.inner - 12) / 7)
		local x = centerX + math.cos(math.rad(angle)) * radius
		local z = centerZ + math.sin(math.rad(angle)) * radius
		if free_for_tree(x, z) then
			treeIndex += 1
			local y = terrace.top
			if treeIndex % 2 == 0 then
				round_tree(trees, Vector3.new(x, y, z), 24 + (treeIndex % 4) * 3, treeIndex)
			else
				MapKit.place(trees, templates, {
					key = if treeIndex % 3 == 0 then "ForestTreeTall" elseif treeIndex % 3 == 1 then "ForestTreeBroad" else "ForestTreeYoung",
					at = Vector3.new(x, y, z),
					yaw = math.rad(angle + 30),
					collide = true,
					target = 28 + (treeIndex % 3) * 3,
				})
			end
		end
	end

	-- Seam host rocks keep the mining line readable from the processional way.
	for _, spot in veinSpots do
		local at = CrownPlan.vein_position(spot)
		local host = folder(isle, "CrownSeam_" .. spot.id)
		for index = 1, 6 do
			local angle = index / 6 * TAU
			part(
				string.format("HostRock_%02d", index),
				Vector3.new(2.2, 1.6 + (index % 2) * 1.2, 2.4),
				Vector3.new(at.x + math.cos(angle) * 4.4, at.y + 0.8, at.z + math.sin(angle) * 4.4),
				if index % 2 == 0 then STONE else STONE_DARK,
				Enum.Material.Rock,
				host,
				false
			)
		end
		MapKit.crystal(host, "CrownCrystal_" .. spot.id, Vector3.new(at.x, at.y, at.z), if spot.top == 330 then GOLD else CYAN, 0.9, true, 4)
	end

	-- Floating islets around the crown, and a small island beyond the bridge.
	for index = 1, 6 do
		local angle = index / 6 * TAU + 0.3
		local distance = radius + 54 + (index % 3) * 26
		local y = center.y - 18 + (index % 4) * 16
		local x = centerX + math.cos(angle) * distance
		local z = centerZ + math.sin(angle) * distance
		disc("IsletTop", 9 + (index % 3) * 4, 2, Vector3.new(x, y, z), GRASS_LIGHT, Enum.Material.Grass, isle, false)
		local rock = part("IsletRock", Vector3.new(14 + index, 18 + index * 2, 14 + index), Vector3.new(x, y - 10, z), ROCK_DARK, Enum.Material.Rock, isle, false)
		rock.Shape = Enum.PartType.Ball
		round_tree(isle, Vector3.new(x, y + 1, z), 10 + index, index + 20)
	end

	-- ------------------------------------------------------------------- sky rays
	local rayGroup = folder(isle, "SkyRays")
	local rays: { Model } = {}
	for index = 1, 3 do
		local model = Instance.new("Model")
		model.Name = "SkyRay_" .. index
		model.Parent = rayGroup
		local body = part("RayBody", Vector3.new(3, 1.2, 7), Vector3.new(centerX, center.y + 30, centerZ), if index % 2 == 0 then CYAN else GOLD, Enum.Material.Neon, model, false)
		body.Shape = Enum.PartType.Ball
		model.PrimaryPart = body
		for side = -1, 1, 2 do
			local wing = part("RayWing", Vector3.new(9, 0.35, 4.5), Vector3.new(centerX + side * 5, center.y + 30, centerZ), if index % 2 == 0 then CYAN else GOLD, Enum.Material.Neon, model, false)
			wing.CFrame = wing.CFrame * CFrame.Angles(0, 0, math.rad(side * 18))
			local tip = part("RayTip", Vector3.new(2.2, 0.3, 2.2), Vector3.new(centerX + side * 9.4, center.y + 30.8, centerZ), WHITE, Enum.Material.Neon, model, false)
			tip.Shape = Enum.PartType.Ball
		end
		table.insert(rays, model)
	end
	task.spawn(function()
		local clock = 0
		while rayGroup.Parent do
			clock += task.wait(0.05)
			for index, ray in rays do
				if ray.Parent and ray.PrimaryPart then
					local angle = clock * 0.055 + index * 2.1
					local at = Vector3.new(
						centerX + math.cos(angle) * (215 + index * 18),
						center.y + 30 + math.sin(clock * 0.4 + index) * 7,
						centerZ + math.sin(angle) * (215 + index * 18)
					)
					local ahead = Vector3.new(
						centerX + math.cos(angle + 0.1) * (215 + index * 18),
						at.Y,
						centerZ + math.sin(angle + 0.1) * (215 + index * 18)
					)
					ray:PivotTo(CFrame.lookAt(at, ahead) * CFrame.Angles(0, 0, math.sin(clock * 1.4 + index) * 0.12))
				end
			end
		end
	end)

	-- ------------------------------------------------------------------- portals
	local quarryAt = CrownPlan.quarry_portal()
	local quarryPortal = folder(parent, "CrownPortal")
	portal(
		quarryPortal,
		Vector3.new(quarryAt.x, quarryAt.y, quarryAt.z),
		0,
		"CROWN ISLE",
		"TRAVEL",
		function(player: Player)
			local arrival = CrownPlan.arrival()
			teleport(player, Vector3.new(arrival.x, arrival.y, arrival.z))
			if options.notify then
				options.notify(player, "Cross the sky bridge to Crown Isle.")
			end
		end
	)
	sign(quarryPortal, Vector3.new(quarryAt.x - 23, quarryAt.y, quarryAt.z - 4), "SKYBRIDGE", "Crown Isle · the endless descent", math.rad(90), GOLD)

	-- Motes on the crater lip and over the market.
	for index, at in {
		{ centerX, center.y + 8, centerZ - 100 },
		{ plaza.x, plaza.y + 5, plaza.z },
	} do
		local mote = part("CrownMote", Vector3.new(1, 1, 1), Vector3.new(at[1], at[2], at[3]), CYAN, Enum.Material.Neon, isle, false)
		mote.Transparency = 1
		local emitter = Instance.new("ParticleEmitter")
		emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		emitter.Rate = 12
		emitter.Lifetime = NumberRange.new(1.4, 3.2)
		emitter.Speed = NumberRange.new(0.4, 1.6)
		emitter.Size = NumberSequence.new(0.5)
		emitter.Color = ColorSequence.new(if index == 1 then CYAN else GOLD)
		emitter.LightEmission = 0.7
		emitter.Parent = mote
	end
	isle:SetAttribute("TreeCount", treeIndex)
	isle:SetAttribute("Rays", #rays)

	local veins: { Vector3 } = {}
	for _, spot in veinSpots do
		local at = CrownPlan.vein_position(spot)
		table.insert(veins, Vector3.new(at.x, at.y, at.z))
	end

	local blocks = 0
	for _, item in isle:GetDescendants() do
		if item:IsA("BasePart") then
			blocks += 1
		end
	end
	isle:SetAttribute("Blocks", blocks)

	print(string.format("[server] Crown Isle built: %d seams, %d trees, %d blocks", #veins, treeIndex, blocks))
	return { folder = isle, veins = veins, blocks = blocks, rays = #rays }
end

return { build = build }
