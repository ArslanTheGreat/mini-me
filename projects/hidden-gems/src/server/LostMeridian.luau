--!strict
-- Lost Meridian: the third Atlas territory, ancient ruins around a deep shaft.
--
-- The concept route is kept and walkable: ruined gate, shaft overlook, bridge crossing,
-- lower excavation hall and a monumental door. Two stairs work the 20-stud drop: one
-- descends from the south rim, the other climbs to the north hall. The hazard line sits
-- below the hall floor, so falling from the bridge lands in the hall instead of the void.
-- All geometry is primitives plus the existing CC0 modular kit.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MapKit = require(script.Parent:WaitForChild("MapKit"))

local BASE = Vector3.new(-420, 40, 0)

export type Gate = {
	to: string,
	at: Vector3,
	yaw: number,
}

export type Build = {
	folder: Folder,
	spawn: Vector3,
	veins: { Vector3 },
	upgrade: Vector3,
	gates: { Gate },
	floorY: number,
	hazardY: number?,
}

local STONE_DARK = Color3.fromRGB(54, 50, 47)
local STONE_MID = Color3.fromRGB(82, 76, 68)
local STONE_LIGHT = Color3.fromRGB(112, 104, 92)
local STONE_WARM = Color3.fromRGB(131, 115, 92)
local GOLD = Color3.fromRGB(246, 198, 108)
local JADE = Color3.fromRGB(104, 224, 178)
local GARNET = Color3.fromRGB(196, 84, 96)
local RELIC = Color3.fromRGB(168, 200, 255)
local DUST = Color3.fromRGB(214, 190, 152)
local HAZARD_Y = 18

local function p(x: number, y: number, z: number): Vector3
	return BASE + Vector3.new(x, y, z)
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
	return MapKit.part(name, size, at, color, material, parent, collide)
end

local function folder(parent: Instance, name: string): Folder
	local item = Instance.new("Folder")
	item.Name = name
	item.Parent = parent
	return item
end

local function build_platforms(ruins: Instance)
	local ground = folder(ruins, "Platforms")
	-- South courtyard (arrival) and north hall are one level; the chasm between them is
	-- the deep shaft. Two thick slabs guarantee there is always ground.
	part("SouthPlatform", Vector3.new(86, 2, 38), p(0, -1, 22), STONE_MID, Enum.Material.Slate, ground)
	part("NorthPlatform", Vector3.new(86, 2, 42), p(0, -1, -29), STONE_MID, Enum.Material.Slate, ground)

	-- A paved processional strip on each side breaks up the flat stone.
	for index, spec in ipairs({
		{ x = 0, z = 34, w = 16, d = 8 },
		{ x = 0, z = 26, w = 14, d = 7 },
		{ x = 0, z = 14, w = 12, d = 6 },
		{ x = 0, z = -16, w = 12, d = 6 },
		{ x = 0, z = -26, w = 14, d = 8 },
	}) do
		local slab = part(
			string.format("ProcessionalSlab_%02d", index),
			Vector3.new(spec.w, 0.4, spec.d),
			p(spec.x, 0.1, spec.z),
			STONE_LIGHT,
			Enum.Material.Slate,
			ground,
			false
		)
		slab.CFrame = slab.CFrame * CFrame.Angles(0, math.rad((index % 3 - 1) * 2), 0)
	end

	-- Chasm walls and the lower excavation hall. The hall is a real destination below
	-- the bridge, reached by the south stair and left by the north stair.
	part("ChasmSouthWall", Vector3.new(86, 20, 2.4), p(0, -10, 4), STONE_DARK, Enum.Material.Rock, ground)
	part("ChasmNorthWall", Vector3.new(86, 20, 2.4), p(0, -10, -11), STONE_DARK, Enum.Material.Rock, ground)
	part("ExcavationHall", Vector3.new(86, 2, 15), p(0, -21, -3.5), STONE_DARK, Enum.Material.Slate, ground)
	part("HallWest", Vector3.new(2.4, 20, 15), p(-41, -10, -3.5), STONE_DARK, Enum.Material.Rock, ground)
	part("HallEast", Vector3.new(2.4, 20, 15), p(41, -10, -3.5), STONE_DARK, Enum.Material.Rock, ground)

	-- Keep the rubble clear of the two stair runs at x -39..-14 and x 14..39.
	for index, spec in ipairs({
		{ x = -28, z = 2, w = 8, d = 5, h = 3 },
		{ x = -8, z = -6, w = 6, d = 4, h = 2.4 },
		{ x = 18, z = -8, w = 9, d = 4, h = 3.4 },
		{ x = 32, z = -7, w = 5, d = 4, h = 2 },
	}) do
		local rubble = part(
			string.format("HallRubble_%02d", index),
			Vector3.new(spec.w, spec.h, spec.d),
			p(spec.x, -20 + spec.h / 2, spec.z),
			if index % 2 == 0 then STONE_LIGHT else STONE_MID,
			Enum.Material.Rock,
			ground
		)
		rubble.CFrame = rubble.CFrame * CFrame.Angles(0, math.rad(index * 27), math.rad((index % 3 - 1) * 3))
	end

	-- The shaft current: a cold glow in the excavation hall that reads as a way back up.
	local current = part("ShaftCurrent", Vector3.new(18, 0.4, 10), p(0, -19.8, -3.5), Color3.fromRGB(122, 180, 255), Enum.Material.Neon, ground, false)
	current.Transparency = 0.45
	local light = Instance.new("PointLight")
	light.Range = 30
	light.Brightness = 1.4
	light.Color = Color3.fromRGB(122, 180, 255)
	light.Parent = current
end

-- A walkable route down and back up. Each step is a solid block from the chasm floor to
-- its tread, so there is no gap to fall through and the stair reads as built masonry.
local function build_stairs(ruins: Instance)
	local stairs = folder(ruins, "ShaftStairs")
	local SOUTH_STEPS = 11
	local NORTH_STEPS = 12
	-- 20 studs over 12 risers: the north top step lands exactly on the platform.
	local RISE = 20 / 12
	local RUN = 2.1
	-- South rim -> excavation hall, descending westward along the south chasm wall.
	for index = 1, SOUTH_STEPS do
		local top = -index * RISE
		local height = math.max(0.8, top + 20)
		part(
			string.format("SouthStair_%02d", index),
			Vector3.new(RUN, height, 6),
			p(38 - (index - 0.5) * RUN, -20 + height / 2, 0.5),
			if index % 2 == 0 then STONE_LIGHT else STONE_MID,
			Enum.Material.Slate,
			stairs
		)
	end
	-- Hall -> north platform, climbing westward along the north chasm wall.
	for index = 1, NORTH_STEPS do
		local top = -20 + index * RISE
		local height = math.max(0.8, top + 20)
		part(
			string.format("NorthStair_%02d", index),
			Vector3.new(RUN, height, 6),
			p(-14 - (index - 0.5) * RUN, -20 + height / 2, -7.5),
			if index % 2 == 0 then STONE_LIGHT else STONE_MID,
			Enum.Material.Slate,
			stairs
		)
	end
	-- A small landing joins the top step to the north platform edge.
	part("NorthStairLanding", Vector3.new(5, 1, 5), p(-38, -0.5, -7.5), STONE_LIGHT, Enum.Material.Slate, stairs)
end

local function build_bridge(ruins: Instance)
	local bridge = folder(ruins, "ShaftBridge")
	part("BridgeDeck", Vector3.new(10, 1, 18), p(0, -0.5, -3.5), STONE_LIGHT, Enum.Material.Slate, bridge)
	for _, x in ipairs({ -5.2, 5.2 }) do
		part("BridgeRail", Vector3.new(0.8, 1.6, 18), p(x, 0.8, -3.5), STONE_MID, Enum.Material.Rock, bridge)
	end
	-- Broken rail posts at both ends, so the crossing reads as old work that survived.
	for index, spec in ipairs({
		{ x = -5.2, z = 5 },
		{ x = 5.2, z = 5 },
		{ x = -5.2, z = -12 },
		{ x = 5.2, z = -12 },
	}) do
		local post = part(
			string.format("BridgePost_%02d", index),
			Vector3.new(1.6, 5, 1.6),
			p(spec.x, 2.5, spec.z),
			STONE_WARM,
			Enum.Material.Rock,
			bridge
		)
		post.CFrame = post.CFrame * CFrame.Angles(math.rad((index % 3 - 1) * 2), 0, math.rad((index % 2 * 2 - 1) * 3))
	end
	local banner = part("BridgeBanner", Vector3.new(4.5, 7, 0.2), p(-5.2, 6.5, 5), GARNET, Enum.Material.Fabric, bridge, false)
	banner.Transparency = 0.1
end

local function build_gate(ruins: Instance, templates: MapKit.TemplateMap)
	local gate = folder(ruins, "RuinedGate")
	MapKit.arch(gate, "MeridianGate", p(0, 0, 17), 0, 18, 15, STONE_WARM)

	-- The gate's fallen lintel and two leaning columns sell the ruin without blocking
	-- the 18-stud opening the player walks through.
	local fallen = part("FallenLintel", Vector3.new(9, 1.8, 2.2), p(-13, 0.9, 20), STONE_LIGHT, Enum.Material.Rock, gate)
	fallen.CFrame = fallen.CFrame * CFrame.Angles(0, math.rad(21), math.rad(4))
	for index, spec in ipairs({
		{ x = -17, z = 24, h = 13 },
		{ x = 19, z = 12, h = 10 },
	}) do
		local column = MapKit.place(gate, templates, {
			key = "Column",
			at = p(spec.x, 0, spec.z),
			yaw = math.rad(index * 24),
			collide = true,
			target = spec.h,
		})
		if column then
			column.Name = string.format("LeaningColumn_%02d", index)
		end
	end
end

local function build_walls(ruins: Instance, templates: MapKit.TemplateMap)
	local walls = folder(ruins, "RuinedWalls")
	-- South boundary is broken into bays so the courtyard has an open, ruined skyline.
	for index, x in ipairs({ -36, -28, 28, 36 }) do
		MapKit.place(walls, templates, {
			key = if index % 2 == 0 then "WallPillar" else "Wall",
			at = p(x, 0, 39),
			yaw = 0,
			collide = true,
			target = 8,
		})
	end
	for index, z in ipairs({ 32, 22, 8, -18, -30, -42 }) do
		MapKit.place(walls, templates, {
			key = if index % 2 == 0 then "Wall" else "WallPillar",
			at = p(-42, 0, z),
			yaw = math.rad(90),
			collide = true,
			target = 8,
		})
		MapKit.place(walls, templates, {
			key = if index % 3 == 0 then "WallPillar" else "Wall",
			at = p(42, 0, z),
			yaw = math.rad(-90),
			collide = true,
			target = 8,
		})
	end
	MapKit.place(walls, templates, { key = "ArchWindow", at = p(-42, 0, 14), yaw = math.rad(90), collide = true, target = 8 })
	MapKit.place(walls, templates, { key = "ArchWindow", at = p(42, 0, -24), yaw = math.rad(-90), collide = true, target = 8 })
	for index, spec in ipairs({
		{ x = -34, z = 30, yaw = 18 },
		{ x = 32, z = 32, yaw = -24 },
		{ x = -30, z = -36, yaw = 42 },
		{ x = 30, z = -20, yaw = -12 },
	}) do
		MapKit.place(walls, templates, {
			key = "Rubble",
			at = p(spec.x, 0, spec.z),
			yaw = math.rad(spec.yaw),
			collide = true,
			target = 7,
		})
	end
end

local function build_overlook(ruins: Instance, templates: MapKit.TemplateMap)
	local overlook = folder(ruins, "ShaftOverlook")
	part("OverlookDeck", Vector3.new(14, 1, 8), p(-20, -0.5, 4), STONE_LIGHT, Enum.Material.Slate, overlook)
	for _, x in ipairs({ -26.5, -13.5 }) do
		part("OverlookRail", Vector3.new(0.7, 3.2, 8), p(x, 1.6, 4), STONE_MID, Enum.Material.Rock, overlook)
	end
	-- Leave a 4-stud opening in the back rail: without it the only way onto the balcony is
	-- to jump the rail from the courtyard.
	part("OverlookRailBackWest", Vector3.new(5, 3.2, 0.7), p(-24.5, 1.6, 8), STONE_MID, Enum.Material.Rock, overlook)
	part("OverlookRailBackEast", Vector3.new(5, 3.2, 0.7), p(-15.5, 1.6, 8), STONE_MID, Enum.Material.Rock, overlook)
	local telescope = part("ShaftMarker", Vector3.new(1.2, 5, 1.2), p(-20, 2.5, 1), GOLD, Enum.Material.Neon, overlook, false)
	local light = Instance.new("PointLight")
	light.Range = 18
	light.Brightness = 1.2
	light.Color = GOLD
	light.Parent = telescope
	MapKit.place(overlook, templates, { key = "Rubble", at = p(-24, 0, 6), yaw = math.rad(36), collide = true, target = 4 })
end

local function build_monument(ruins: Instance)
	local monument = folder(ruins, "MonumentalDoor")
	part("DoorPylonWest", Vector3.new(6, 24, 7), p(-11, 12, -43), STONE_WARM, Enum.Material.Rock, monument)
	part("DoorPylonEast", Vector3.new(6, 24, 7), p(11, 12, -43), STONE_WARM, Enum.Material.Rock, monument)
	part("DoorLintel", Vector3.new(28, 3.4, 7), p(0, 22, -43), STONE_LIGHT, Enum.Material.Rock, monument)
	local door = part("SealedDoor", Vector3.new(16, 20, 1.6), p(0, 10, -43.2), STONE_DARK, Enum.Material.Slate, monument)
	door.Name = "SealedDoor"

	-- Glyph lines are part of the door's read, not a prompt: the door is the landmark,
	-- not a promised feature.
	for index = 1, 5 do
		local glyph = part(
			string.format("DoorGlyph_%02d", index),
			Vector3.new(1.1, 13 - index * 1.2, 0.2),
			p(-5.4 + index * 2.7, 9.5, -42.3),
			if index % 2 == 0 then JADE else GOLD,
			Enum.Material.Neon,
			monument,
			false
		)
		glyph.CFrame = glyph.CFrame * CFrame.Angles(0, 0, math.rad((index % 3 - 1) * 14))
	end
	local seal = part("DoorSeal", Vector3.new(4.4, 4.4, 0.3), p(0, 16, -42.4), RELIC, Enum.Material.Neon, monument, false)
	seal.CFrame = seal.CFrame * CFrame.Angles(0, 0, math.rad(45))
	local light = Instance.new("PointLight")
	light.Range = 26
	light.Brightness = 1.6
	light.Color = RELIC
	light.Parent = seal

	-- A short stair up to the door, rising as it approaches the sealed door at z=-43.2.
	for index = 1, 3 do
		part(
			string.format("DoorStep_%02d", index),
			Vector3.new(22 + index * 1.5, 0.9, 2.4),
			p(0, index * 0.45, -36.8 - (index - 1) * 2.4),
			STONE_LIGHT,
			Enum.Material.Slate,
			monument
		)
	end
end

local function build_skyline(ruins: Instance)
	local skyline = folder(ruins, "DistantRuins")
	for index, spec in ipairs({
		{ x = -62, z = -50, h = 38, w = 12 },
		{ x = -54, z = 24, h = 26, w = 9 },
		{ x = 60, z = -52, h = 44, w = 14 },
		{ x = 58, z = 18, h = 30, w = 10 },
		{ x = -70, z = -8, h = 20, w = 8 },
		{ x = 70, z = -16, h = 24, w = 9 },
	}) do
		local tower = part(
			string.format("BrokenTower_%02d", index),
			Vector3.new(spec.w, spec.h, spec.w),
			p(spec.x, spec.h / 2, spec.z),
			if index % 2 == 0 then STONE_MID else STONE_DARK,
			Enum.Material.Rock,
			skyline,
			false
		)
		tower.CFrame = tower.CFrame * CFrame.Angles(0, math.rad(index * 19), math.rad((index % 3 - 1) * 2))
		part(
			string.format("TowerCap_%02d", index),
			Vector3.new(spec.w * 0.6, spec.h * 0.18, spec.w * 0.6),
			p(spec.x, spec.h + spec.h * 0.09, spec.z),
			STONE_LIGHT,
			Enum.Material.Rock,
			skyline,
			false
		)
	end
end

local function build_camp(ruins: Instance, templates: MapKit.TemplateMap)
	local camp = folder(ruins, "ExpeditionCamp")
	local ring = part("ArrivalRing", Vector3.new(0.3, 12, 12), p(0, 0.16, 30), GOLD, Enum.Material.Neon, camp, false)
	ring.Transparency = 0.5
	ring.Shape = Enum.PartType.Cylinder
	ring.CFrame = ring.CFrame * CFrame.Angles(0, 0, math.rad(90))
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		part(
			string.format("ArrivalStone_%02d", index),
			Vector3.new(1.5, 0.9, 1.2),
			p(math.cos(angle) * 6.4, 0.45, 30 + math.sin(angle) * 6.4),
			STONE_LIGHT,
			Enum.Material.Rock,
			camp
		)
	end
	MapKit.place(camp, templates, { key = "Crates", at = p(12, 0, 24), yaw = math.rad(22), collide = true, target = 3.2 })
	MapKit.place(camp, templates, { key = "Barrel", at = p(15, 0, 27), yaw = math.rad(-16), collide = true, target = 3 })
	MapKit.place(camp, templates, { key = "Anvil", at = p(-16, 0, 28), yaw = math.rad(78), collide = true, target = 2.4 })
	MapKit.place(camp, templates, { key = "Lantern", at = p(10, 4.4, 27), yaw = math.rad(12), collide = false, target = 1.8 })
end

local function build_braziers(ruins: Instance, templates: MapKit.TemplateMap)
	local braziers = folder(ruins, "Braziers")
	for index, spec in ipairs({
		{ x = -20, z = 15, yaw = math.rad(0) },
		{ x = 20, z = 15, yaw = math.rad(0) },
		{ x = -18, z = -18, yaw = math.rad(0) },
		{ x = 18, z = -18, yaw = math.rad(0) },
		{ x = -18, z = -36, yaw = math.rad(0) },
		{ x = 18, z = -36, yaw = math.rad(0) },
	}) do
		local torch = MapKit.place(braziers, templates, {
			key = "Torch",
			at = p(spec.x, 4.6, spec.z),
			yaw = spec.yaw,
			collide = false,
			target = 2.4,
		})
		if torch then
			MapKit.glow(torch, 16, Color3.fromRGB(255, 176, 92), GOLD)
		end
	end
	-- Dust in the shafts of light, kept local to the courtyard.
	local dust = part("DustAnchor", Vector3.new(1, 1, 1), p(0, 8, 22), DUST, Enum.Material.SmoothPlastic, braziers, false)
	dust.Transparency = 1
	local emitter = Instance.new("ParticleEmitter")
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Rate = 5
	emitter.Lifetime = NumberRange.new(3, 7)
	emitter.Speed = NumberRange.new(0.1, 0.6)
	emitter.SpreadAngle = Vector2.new(180, 180)
	emitter.Size = NumberSequence.new(0.16)
	emitter.Color = ColorSequence.new(DUST)
	emitter.Parent = dust
end

function build(parent: Instance, templates: MapKit.TemplateMap): Build
	local ruins = Instance.new("Folder")
	ruins.Name = "LostMeridian"
	ruins:SetAttribute("TerritoryId", "meridian")
	ruins:SetAttribute("TerritoryName", "Lost Meridian")
	-- Exposed so the live inspector can confirm the hazard line stays below the hall.
	ruins:SetAttribute("HazardY", HAZARD_Y)
	ruins.Parent = parent

	build_platforms(ruins)
	build_stairs(ruins)
	build_bridge(ruins)
	build_gate(ruins, templates)
	build_walls(ruins, templates)
	build_overlook(ruins, templates)
	build_monument(ruins)
	build_skyline(ruins)
	build_camp(ruins, templates)
	build_braziers(ruins, templates)

	return {
		folder = ruins,
		spawn = p(0, 0, 30),
		veins = {
			p(-34, 0, 20),
			p(34, 0, 20),
			p(-30, 0, -26),
			p(30, 0, -30),
			p(-16, 0, -38),
			p(18, 0, -22),
		},
		upgrade = p(-14, 0, 22),
		gates = {
			{ to = "hollow", at = p(-26, 0, 30), yaw = math.rad(90) },
			{ to = "quarry", at = p(26, 0, 30), yaw = math.rad(90) },
		},
		floorY = BASE.Y,
		-- Below the excavation-hall floor (y=20): the hall is walkable, the void below it is not.
		hazardY = HAZARD_Y,
	}
end

return { build = build }
