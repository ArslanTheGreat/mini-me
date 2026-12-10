--!strict
-- Volcano Isle: a black basalt island at the far north-east of the ocean.
--
-- Shape: a stepped cone of concentric terrace discs, so every rise is two studs and the
-- whole climb is walkable without jumping, up and back down the same way. The summit is a
-- ring of rock terraces with an open middle, which makes a crater floor a player can walk
-- down into and look out of. A sand-and-ash beach and a small landing ledge face the world
-- hub, so a boat or a swimmer arrives on a real slope.
--
-- The builder owns no reward logic: like CrownIsle it returns seam positions and Boot turns
-- them into ordinary deposits, so mining authority, the roll and every save stay on the one
-- existing path. Heat is exposed as plain spheres; the server decides what damage means.

export type Options = {
	notify: ((Player, string) -> ())?,
}

export type Build = {
	folder: Folder,
	veins: { Vector3 },
	blocks: number,
}

export type HeatZone = {
	x: number,
	y: number,
	z: number,
	radius: number,
}

local TAU = math.pi * 2

-- Far side of the map, clear of every archipelago island (nearest is about 680 studs away).
local CENTRE = Vector3.new(775, 0, 373)
local BASE_RADIUS = 210
local STEP_COUNT = 25
local STEP_RADIUS = 6
local STEP_RISE = 2
local CRATER_INNER = 55
local CRATER_RINGS = 3

-- The beach faces the world hub at the origin.
local HUB_ANGLE = math.atan2(0 - CENTRE.Z, 0 - CENTRE.X)

-- Near-black rock, ash grey terraces, and a warm underside. Orange is kept for the
-- crater floor, the glow seams and one thin lava trickle, so the island reads as a
-- volcano from the harbour instead of a single orange mass.
local BASALT = Color3.fromRGB(20, 18, 21)
local BASALT_MID = Color3.fromRGB(34, 30, 34)
local BASALT_LIGHT = Color3.fromRGB(52, 46, 51)
local ASH = Color3.fromRGB(108, 104, 102)
local ASH_DARK = Color3.fromRGB(64, 62, 64)
local SAND_ASH = Color3.fromRGB(56, 53, 55)
local WARM_UNDER = Color3.fromRGB(84, 44, 36)
local LAVA = Color3.fromRGB(255, 108, 40)
local LAVA_CORE = Color3.fromRGB(255, 214, 140)
local EMBER = Color3.fromRGB(255, 92, 40)
local STEEL = Color3.fromRGB(78, 76, 80)
local ROPE = Color3.fromRGB(120, 96, 66)
local WHITE = Color3.fromRGB(246, 250, 255)

local VolcanoIsle = {}

local heatZones: { HeatZone } = {}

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

-- A flat, non-colliding disc used only to lift colour off a surface.
local function patch(name: string, radius: number, at: Vector3, color: Color3, parent: Instance): Part
	local item = disc(name, radius, 0.12, at, color, Enum.Material.Basalt, parent, false)
	item.CanQuery = false
	item.CastShadow = false
	return item
end

-- A ring of boxes with a hole in the middle. `top` is the walking surface.
local function ring_band(
	parent: Instance,
	name: string,
	center: Vector3,
	inner: number,
	outer: number,
	top: number,
	height: number,
	color: Color3,
	material: Enum.Material,
	segments: number,
	altColor: Color3?
): number
	local mid = (inner + outer) / 2
	local depth = outer - inner + 0.5
	local width = 2 * outer * math.tan(math.pi / segments) + 0.8
	local count = 0
	for index = 1, segments do
		local angle = (index - 1) * TAU / segments
		local tint = if altColor and index % 2 == 0 then altColor else color
		local item = part(
			string.format("%s_%02d", name, index),
			Vector3.new(width, height, depth),
			Vector3.new(center.X + math.cos(angle) * mid, top - height / 2, center.Z + math.sin(angle) * mid),
			tint,
			material,
			parent,
			true
		)
		item.CFrame = CFrame.new(item.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
		count += 1
	end
	return count
end

local function terrace_radius(level: number): number
	return BASE_RADIUS - (level - 1) * STEP_RADIUS
end

local function terrace_top(level: number): number
	return 0.5 + (level - 1) * STEP_RISE
end

local function strata_index(level: number): number
	-- Four visible bands, so the cone is not one flat colour.
	return ((level - 1) % 4) + 1
end

local function strata_color(level: number): Color3
	local index = strata_index(level)
	if index == 1 then
		return BASALT
	elseif index == 2 then
		return BASALT_MID
	elseif index == 3 then
		return BASALT_LIGHT
	end
	return ASH
end

-- --------------------------------------------------------------------------- body

local function build_body(isle: Folder, blocks: { number }): ()
	local body = folder(isle, "VolcanoBody")
	local craterFloorTop = terrace_top(STEP_COUNT - CRATER_RINGS)
	for level = 1, STEP_COUNT do
		local radius = terrace_radius(level)
		local top = terrace_top(level)
		local color = strata_color(level)
		if level > STEP_COUNT - CRATER_RINGS then
			-- The summit levels are rings with an open middle: that hole is the crater.
			local segments = 30
			blocks[1] += ring_band(body, "CraterRing_" .. level, CENTRE, CRATER_INNER, radius, top, STEP_RISE, color, Enum.Material.Basalt, segments, BASALT_MID)
		else
			disc("Terrace_" .. level, radius, STEP_RISE, Vector3.new(CENTRE.X, top - STEP_RISE / 2, CENTRE.Z), color, Enum.Material.Basalt, body, true)
			blocks[1] += 1
		end
	end

	-- Silhouette break-up: six radial spurs, one shoulder ridge and a ring of rim
	-- boulders. Without these the cone is a smooth triangle from the harbour.
	for index = 1, 6 do
		local angle = index * (math.pi * 2 / 6) + 0.35
		local level = 4 + (index % 3) * 3
		local radius = terrace_radius(level) * 0.94
		local spur = part(
			string.format("Spur_%02d", index),
			Vector3.new(26 + (index % 3) * 8, 12 + (index % 2) * 6, 44 + (index % 4) * 10),
			Vector3.new(CENTRE.X + math.cos(angle) * radius, terrace_top(level) - 3, CENTRE.Z + math.sin(angle) * radius),
			if index % 2 == 0 then BASALT_MID else BASALT,
			Enum.Material.Basalt,
			body,
			true
		)
		spur.CFrame = spur.CFrame * CFrame.Angles(0, -angle + math.pi / 2, math.rad(if index % 2 == 0 then 8 else -6))
		blocks[1] += 1
	end
	local shoulderAngle = 2.1
	local shoulderLevel = 9
	local shoulder = part(
		"ShoulderRidge",
		Vector3.new(120, 16, 40),
		Vector3.new(CENTRE.X + math.cos(shoulderAngle) * terrace_radius(shoulderLevel) * 0.8, terrace_top(shoulderLevel) - 2, CENTRE.Z + math.sin(shoulderAngle) * terrace_radius(shoulderLevel) * 0.8),
		BASALT_LIGHT,
		Enum.Material.Basalt,
		body,
		true
	)
	shoulder.CFrame = shoulder.CFrame * CFrame.Angles(0, -shoulderAngle + math.pi / 2, math.rad(6))
	blocks[1] += 1
	for index = 1, 8 do
		local angle = index * (math.pi * 2 / 8) + 0.2
		local radius = terrace_radius(STEP_COUNT - CRATER_RINGS) + 6
		local boulder = part(
			string.format("RimBoulder_%02d", index),
			Vector3.new(9 + (index % 3) * 4, 7 + (index % 2) * 3, 9 + (index % 4) * 3),
			Vector3.new(CENTRE.X + math.cos(angle) * radius, terrace_top(STEP_COUNT - CRATER_RINGS) + 2, CENTRE.Z + math.sin(angle) * radius),
			if index % 2 == 0 then BASALT else BASALT_MID,
			Enum.Material.Basalt,
			body,
			true
		)
		boulder.Shape = Enum.PartType.Ball
		boulder.CFrame = boulder.CFrame * CFrame.Angles(math.rad(index * 17), math.rad(index * 29), math.rad(index * 11))
		blocks[1] += 1
	end

	-- Flat tone patches break the terrace rings into something less machine-like.
	local tones = { BASALT_MID, ASH, BASALT_LIGHT }
	for index = 1, 14 do
		local level = 3 + (index % 14)
		local angle = index * 2.399
		local radius = terrace_radius(level) * 0.62
		patch(
			string.format("AshPatch_%02d", index),
			7 + (index % 4) * 3,
			Vector3.new(CENTRE.X + math.cos(angle) * radius, terrace_top(level) + 0.08, CENTRE.Z + math.sin(angle) * radius),
			tones[(index % #tones) + 1],
			body
		)
	end

	isle:SetAttribute("CraterFloorTop", craterFloorTop)
end

-- --------------------------------------------------------------------------- crater

local function build_crater(isle: Folder, blocks: { number }): ()
	local crater = folder(isle, "VolcanoCrater")
	local floorTop = terrace_top(STEP_COUNT - CRATER_RINGS)
	local rimTop = terrace_top(STEP_COUNT)

	-- Lava on the floor, flat and non-colliding so the floor stays walkable.
	for index, spec in {
		{ x = 0, z = 0, r = 22 },
		{ x = 24, z = 14, r = 12 },
		{ x = -20, z = -18, r = 10 },
		{ x = -6, z = 26, r = 7 },
		{ x = 18, z = -24, r = 6 },
	} do
		local pool = disc(
			string.format("LavaPool_%02d", index),
			spec.r,
			0.3,
			Vector3.new(CENTRE.X + spec.x, floorTop + 0.2, CENTRE.Z + spec.z),
			LAVA,
			Enum.Material.Neon,
			crater,
			false
		)
		pool.CanQuery = false
		pool.CastShadow = false
		blocks[1] += 1
	end

	-- A glowing column reads from the beach and from a third-person lens above the rim.
	local column = part(
		"LavaColumn",
		Vector3.new(10, 26, 10),
		Vector3.new(CENTRE.X, floorTop + 13, CENTRE.Z),
		LAVA_CORE,
		Enum.Material.Neon,
		crater,
		false
	)
	column.Transparency = 0.25
	column.CanQuery = false
	local light = Instance.new("PointLight")
	light.Brightness = 3.2
	light.Range = 96
	light.Color = LAVA
	light.Shadows = false
	light.Parent = column
	blocks[1] += 1

	-- Three steps down into the crater at the side the climb arrives on, so the crater is
	-- entered and left by the same route: no one-way drop.
	local entryAngle = HUB_ANGLE + math.pi
	for index = 1, CRATER_RINGS do
		local radius = CRATER_INNER + 3
		local top = rimTop - index * STEP_RISE
		local step = part(
			string.format("CraterStep_%02d", index),
			Vector3.new(12, STEP_RISE, 5),
			Vector3.new(
				CENTRE.X + math.cos(entryAngle) * radius,
				top - STEP_RISE / 2,
				CENTRE.Z + math.sin(entryAngle) * radius
			),
			BASALT_LIGHT,
			Enum.Material.Basalt,
			crater,
			true
		)
		step.CFrame = CFrame.new(step.Position) * CFrame.Angles(0, -entryAngle + math.pi / 2, 0)
		blocks[1] += 1
	end

	-- Embers over the pool.
	local ember = part("CraterEmbers", Vector3.new(1, 1, 1), Vector3.new(CENTRE.X, floorTop + 8, CENTRE.Z), LAVA, Enum.Material.Neon, crater, false)
	ember.Transparency = 1
	ember.CanQuery = false
	local emberEmitter = Instance.new("ParticleEmitter")
	emberEmitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emberEmitter.Rate = 26
	emberEmitter.Lifetime = NumberRange.new(1.2, 2.6)
	emberEmitter.Speed = NumberRange.new(4, 12)
	emberEmitter.SpreadAngle = Vector2.new(24, 24)
	emberEmitter.Acceleration = Vector3.new(0, -6, 0)
	emberEmitter.Size = NumberSequence.new(0.5)
	emberEmitter.Color = ColorSequence.new(EMBER)
	emberEmitter.LightEmission = 0.9
	emberEmitter.Parent = ember
	blocks[1] += 1

	-- Ash fall over the upper slopes: fair, slow and cosmetic.
	for index, at in {
		{ CENTRE.X - 40, rimTop + 26, CENTRE.Z - 40 },
		{ CENTRE.X + 60, rimTop + 22, CENTRE.Z + 40 },
	} do
		local ash = part(string.format("AshFall_%02d", index), Vector3.new(1, 1, 1), Vector3.new(at[1], at[2], at[3]), ASH, Enum.Material.SmoothPlastic, crater, false)
		ash.Transparency = 1
		ash.CanQuery = false
		local emitter = Instance.new("ParticleEmitter")
		emitter.Texture = "rbxasset://textures/particles/smoke_main.dds"
		emitter.Rate = 18
		emitter.Lifetime = NumberRange.new(3, 6)
		emitter.Speed = NumberRange.new(1, 3)
		emitter.SpreadAngle = Vector2.new(90, 90)
		emitter.Acceleration = Vector3.new(0, -4, 0)
		emitter.Size = NumberSequence.new(0.9)
		emitter.Color = ColorSequence.new(ASH)
		emitter.LightEmission = 0
		emitter.Parent = ash
		blocks[1] += 1
	end

	heatZones = {
		{ x = CENTRE.X, y = floorTop, z = CENTRE.Z, radius = 30 },
		{ x = CENTRE.X + 24, y = floorTop, z = CENTRE.Z + 14, radius = 18 },
		{ x = CENTRE.X - 20, y = floorTop, z = CENTRE.Z - 18, radius = 16 },
	}
	isle:SetAttribute("CraterRimTop", rimTop)
end

-- --------------------------------------------------------------------------- beach

local function build_beach(isle: Folder, blocks: { number }): ()
	local beach = folder(isle, "VolcanoBeach")
	local dirX = math.cos(HUB_ANGLE)
	local dirZ = math.sin(HUB_ANGLE)

	-- Three shallow discs from below the waterline up to the first terrace, so a swimmer
	-- walks out of the sea instead of hitting a wall.
	for index, spec in {
		{ radius = 58, y = -1.4, offset = 196 },
		{ radius = 50, y = 0.2, offset = 202 },
		{ radius = 42, y = 1.6, offset = 206 },
	} do
		local at = Vector3.new(CENTRE.X + dirX * spec.offset, spec.y, CENTRE.Z + dirZ * spec.offset)
		disc(
			string.format("Beach_%02d", index),
			spec.radius,
			2,
			at,
			if index == 1 then SAND_ASH:Lerp(WHITE, 0.1) else SAND_ASH,
			Enum.Material.Sand,
			beach,
			true
		)
		blocks[1] += 1
	end

	-- A landing ledge at the waterline for a boat arrival.
	local deckAt = Vector3.new(CENTRE.X + dirX * 232, 0.6, CENTRE.Z + dirZ * 232)
	local deck = part("BeachLanding", Vector3.new(22, 0.8, 14), deckAt, STEEL, Enum.Material.Metal, beach, true)
	deck.CFrame = CFrame.new(deckAt) * CFrame.Angles(0, -HUB_ANGLE + math.pi / 2, 0)
	blocks[1] += 1
	for side = -1, 1, 2 do
		local postAt = deckAt + Vector3.new(math.cos(HUB_ANGLE + math.pi / 2) * side * 9, 2.2, math.sin(HUB_ANGLE + math.pi / 2) * side * 9)
		part("BeachPost", Vector3.new(0.8, 4.4, 0.8), postAt, ROPE, Enum.Material.Wood, beach, false)
		blocks[1] += 1
	end

	-- A 30-stud timber pier out from the ledge. The skiff used to stop six studs past
	-- the island radius and leave the player in open water, so the arrival point is now
	-- timber a bow can touch and a humanoid can stand on.
	local pierAt = Vector3.new(CENTRE.X + dirX * 258, 0.6, CENTRE.Z + dirZ * 258)
	local pier = part("BeachPier", Vector3.new(30, 0.8, 12), pierAt, STEEL, Enum.Material.WoodPlanks, beach, true)
	pier.CFrame = CFrame.new(pierAt) * CFrame.Angles(0, -HUB_ANGLE + math.pi / 2, 0)
	blocks[1] += 1
	for _, offset in { 240, 252, 264 } do
		for _, side in { -1, 1 } do
			local at = Vector3.new(
				CENTRE.X + dirX * offset + math.cos(HUB_ANGLE + math.pi / 2) * side * 5.2,
				2.2,
				CENTRE.Z + dirZ * offset + math.sin(HUB_ANGLE + math.pi / 2) * side * 5.2
			)
			part("PierPost", Vector3.new(0.7, 4.4, 0.7), at, ROPE, Enum.Material.Wood, beach, false)
			blocks[1] += 1
		end
	end
	-- The ramp from the ledge down onto the sand, so a player walks straight ashore.
	local rampAt = Vector3.new(CENTRE.X + dirX * 222, 1.3, CENTRE.Z + dirZ * 222)
	local ramp = part("BeachRamp", Vector3.new(24, 0.6, 12), rampAt, SAND_ASH, Enum.Material.Sand, beach, true)
	ramp.CFrame = CFrame.new(rampAt) * CFrame.Angles(-0.045, -HUB_ANGLE + math.pi / 2, 0)
	blocks[1] += 1
	isle:SetAttribute("PierEnd", Vector3.new(CENTRE.X + dirX * 273, 0.6, CENTRE.Z + dirZ * 273))

	-- A signpost at the foot of the climb, so the way up is obvious.
	local signAt = Vector3.new(CENTRE.X + dirX * 178, 3.6, CENTRE.Z + dirZ * 178)
	local post = part("ClimbSignPost", Vector3.new(1, 6, 1), signAt + Vector3.new(0, 2, 0), ROPE, Enum.Material.Wood, beach, true)
	blocks[1] += 1
	local board = part("ClimbSignBoard", Vector3.new(14, 3.4, 0.4), signAt + Vector3.new(0, 5.4, 0), BASALT_LIGHT, Enum.Material.WoodPlanks, beach, false)
	board.CFrame = CFrame.new(board.Position) * CFrame.Angles(0, -HUB_ANGLE + math.pi / 2, 0)
	board:SetAttribute("SignText", "RIM TRAIL")
	blocks[1] += 1
	post:SetAttribute("ClimbMarker", true)

	-- Rope posts every third terrace on the climb line.
	local climbAngle = HUB_ANGLE + 0.35
	for level = 4, STEP_COUNT, 3 do
		local radius = terrace_radius(level) - 4
		local at = Vector3.new(
			CENTRE.X + math.cos(climbAngle) * radius,
			terrace_top(level) + 1.6,
			CENTRE.Z + math.sin(climbAngle) * radius
		)
		part(string.format("RopePost_%02d", level), Vector3.new(0.5, 3.2, 0.5), at, ROPE, Enum.Material.Wood, beach, false)
		blocks[1] += 1
	end
end

-- --------------------------------------------------------------------------- seams

local function build_seams(isle: Folder, blocks: { number }): { Vector3 }
	local seams = folder(isle, "VolcanoSeams")
	local veins: { Vector3 } = {}
	local glow = Color3.fromRGB(255, 138, 62)

	-- Two seams on each of five upper terraces, spread around the cone.
	local plan: { { level: number, angle: number } } = {
		{ level = 17, angle = 0.6 },
		{ level = 17, angle = 3.4 },
		{ level = 18, angle = 1.8 },
		{ level = 18, angle = 4.7 },
		{ level = 19, angle = 2.6 },
		{ level = 19, angle = 5.5 },
		{ level = 20, angle = 0.2 },
		{ level = 20, angle = 3.9 },
		{ level = 21, angle = 2.2 },
		{ level = 21, angle = 5.0 },
	}
	for index, spot in plan do
		local radius = terrace_radius(spot.level) - 6
		local top = terrace_top(spot.level)
		local at = Vector3.new(CENTRE.X + math.cos(spot.angle) * radius, top, CENTRE.Z + math.sin(spot.angle) * radius)
		table.insert(veins, at)

		local seam = folder(seams, string.format("VolcanoSeam_%d", index))
		-- Host rocks: six dark shards around the seam, like the Crown Isle clusters.
		for shardIndex = 1, 6 do
			local angle = shardIndex / 6 * TAU
			local shard = part(
				string.format("HostRock_%02d", shardIndex),
				Vector3.new(2.4, 1.8 + (shardIndex % 2) * 1.4, 2.6),
				Vector3.new(at.X + math.cos(angle) * 4.6, at.Y + 0.9, at.Z + math.sin(angle) * 4.6),
				if shardIndex % 2 == 0 then BASALT_MID else BASALT_LIGHT,
				Enum.Material.Basalt,
				seam,
				true
			)
			shard.CFrame = shard.CFrame * CFrame.Angles(0, angle, math.rad(8))
			blocks[1] += 1
		end

		-- A real BasePart at the seam position named like the deposit the server will place.
		-- It carries no reward data: Boot still owns attributes, hits and the roll.
		local model = Instance.new("Model")
		model.Name = string.format("CrystalVein_%d", index)
		model.Parent = seam
		local core = part("Core", Vector3.new(2.4, 4.4, 2.4), at + Vector3.new(0, 1.8, 0), glow, Enum.Material.Neon, model, false)
		core.CanQuery = false
		core.Transparency = 0.15
		local crystalLight = Instance.new("PointLight")
		crystalLight.Brightness = 1.6
		crystalLight.Range = 26
		crystalLight.Color = glow
		crystalLight.Parent = core
		blocks[1] += 1
	end
	return veins
end

-- --------------------------------------------------------------------------- shoreline

local function build_shoreline(isle: Folder, blocks: { number }): ()
	local shore = folder(isle, "VolcanoShore")
	-- A dark rock skirt below the waterline, so the island does not float on a cut edge.
	disc("VolcanoKeel", BASE_RADIUS + 6, 26, Vector3.new(CENTRE.X, -14, CENTRE.Z), WARM_UNDER, Enum.Material.Rock, shore, false)
	blocks[1] += 1
	for index = 1, 10 do
		local angle = index / 10 * TAU + 0.3
		local at = Vector3.new(CENTRE.X + math.cos(angle) * (BASE_RADIUS + 4), 0.35, CENTRE.Z + math.sin(angle) * (BASE_RADIUS + 4))
		local foam = part(string.format("ShoreFoam_%02d", index), Vector3.new(1, 1, 1), at, WHITE, Enum.Material.SmoothPlastic, shore, false)
		foam.Transparency = 1
		foam.CanQuery = false
		local emitter = Instance.new("ParticleEmitter")
		emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		emitter.Rate = 7
		emitter.Lifetime = NumberRange.new(0.7, 1.4)
		emitter.Speed = NumberRange.new(0.4, 1.2)
		emitter.Size = NumberSequence.new(0.6)
		emitter.Color = ColorSequence.new(WHITE)
		emitter.LightEmission = 0.4
		emitter.Parent = foam
		blocks[1] += 1
	end
end

-- --------------------------------------------------------------------------- public

-- --------------------------------------------------------------------------- trail

-- The cone is a stepped shell, so the climb is a spiral of shallow basalt treads: three
-- tiers of 150 degrees each, 9 studs wide, from the beach edge to the crater rim. Walking
-- it is a real path, and the same path runs back down to the beach.
local TRAIL_START = 202
local TRAIL_END = 62
local TRAIL_TURNS = 1.25
local TRAIL_TREADS = 66
local TRAIL_WIDTH = 9

-- The shell is stepped, not a smooth cone: a tread must sit on the terrace top that
-- actually owns that radius, or the trail is buried under the next step and the climb
-- blocks there.
local function surface_height(radius: number): number
	local level = math.clamp(math.ceil((BASE_RADIUS - radius) / STEP_RADIUS) + 1, 1, STEP_COUNT)
	return terrace_top(level) + 0.55
end

local function trail_point(t: number): Vector3
	local radius = TRAIL_START + (TRAIL_END - TRAIL_START) * t
	local angle = HUB_ANGLE + TAU * 0.5 + TRAIL_TURNS * TAU * t
	return Vector3.new(CENTRE.X + math.cos(angle) * radius, surface_height(radius) + 0.6, CENTRE.Z + math.sin(angle) * radius)
end

local function build_trail(isle: Folder, blocks: { number }): ()
	local trail = folder(isle, "VolcanoTrail")
	local points: { Vector3 } = {}
	for index = 0, TRAIL_TREADS do
		points[index + 1] = trail_point(index / TRAIL_TREADS)
	end

	local glowAt: { [number]: boolean } = { [10] = true, [30] = true, [52] = true }
	local posts: { BasePart } = {}
	for index = 1, #points - 1 do
		local from, to = points[index], points[index + 1]
		local mid = (from + to) / 2
		local tread = part(
			string.format("TrailTread_%02d", index),
			Vector3.new(TRAIL_WIDTH, 1.2, (to - from).Magnitude + 2),
			mid,
			if index % 3 == 0 then BASALT_LIGHT else BASALT,
			Enum.Material.Basalt,
			trail,
			true
		)
		-- lookAt gives the tread both heading and pitch, so the path follows the cone.
		tread.CFrame = CFrame.lookAt(mid, to)
		blocks[1] += 1

		-- Ash dusting on every fourth tread breaks the run of black rock.
		if index % 4 == 0 then
			local dust = part(string.format("TrailAsh_%02d", index), Vector3.new(TRAIL_WIDTH - 1.6, 0.2, 6), mid + Vector3.new(0, 0.7, 0), ASH, Enum.Material.Sand, trail, false)
			dust.CFrame = CFrame.lookAt(mid + Vector3.new(0, 0.7, 0), to)
			dust.CanQuery = false
			dust.CastShadow = false
			blocks[1] += 1
		end

		-- A warm glow line where the trail passes a seam, so the path reads at night.
		if glowAt[index] then
			local glow = part(string.format("TrailGlow_%02d", index), Vector3.new(TRAIL_WIDTH - 2, 0.25, 1.6), mid + Vector3.new(0, 0.75, 0), LAVA, Enum.Material.Neon, trail, false)
			glow.CFrame = CFrame.lookAt(mid + Vector3.new(0, 0.75, 0), to)
			glow.CanQuery = false
			glow.CastShadow = false
			local light = Instance.new("PointLight")
			light.Color = LAVA
			light.Range = 18
			light.Brightness = 1.4
			light.Parent = glow
			blocks[1] += 1
		end

		-- Rope posts on the landward side, every third tread, with a handrail between them.
		if index % 3 == 1 then
			local inward = Vector3.new(CENTRE.X - mid.X, 0, CENTRE.Z - mid.Z).Unit
			local postAt = mid + inward * (TRAIL_WIDTH / 2 - 0.7) + Vector3.new(0, 2.2, 0)
			local post = part(string.format("TrailPost_%02d", index), Vector3.new(0.8, 4.4, 0.8), postAt, ROPE, Enum.Material.Wood, trail, false)
			post.CanQuery = false
			blocks[1] += 1
			if #posts > 0 then
				local prev = posts[#posts]
				local span = (postAt - prev.Position).Magnitude
				local rail = part(string.format("TrailRail_%02d", index), Vector3.new(0.3, 0.3, span), (postAt + prev.Position) / 2 + Vector3.new(0, 1.7, 0), ROPE, Enum.Material.Wood, trail, false)
				rail.CFrame = CFrame.lookAt((postAt + prev.Position) / 2 + Vector3.new(0, 1.7, 0), postAt + Vector3.new(0, 1.7, 0))
				rail.CanQuery = false
				blocks[1] += 1
			end
			table.insert(posts, post)
		end
	end

	-- The rim landing, so the last tread meets flat rock at the crater edge.
	local landing = points[#points]
	local pad = part("TrailLanding", Vector3.new(16, 1, 16), landing + Vector3.new(0, -0.1, 0), BASALT_LIGHT, Enum.Material.Basalt, trail, true)
	pad.CanQuery = true
	blocks[1] += 1
	isle:SetAttribute("TrailTreads", #points - 1)
	isle:SetAttribute("TrailStart", Vector3.new(TRAIL_START, 0, 0))
	isle:SetAttribute("TrailEnd", landing)
end

-- --------------------------------------------------------------------------- beacon

-- From the harbour the island is 1100 studs away and the fog eats it. A lit ember column
-- and a warm rim ring rise above the fog line, so the silhouette still reads as a volcano.
local function build_beacon(isle: Folder, blocks: { number }): ()
	local beacon = folder(isle, "VolcanoBeacon")
	local base = Vector3.new(CENTRE.X, terrace_top(STEP_COUNT - CRATER_RINGS), CENTRE.Z)
	local column = part("EmberColumn", Vector3.new(38, 300, 38), base + Vector3.new(0, 176, 0), LAVA, Enum.Material.Neon, beacon, false)
	column.Shape = Enum.PartType.Cylinder
	column.CFrame = CFrame.new(base + Vector3.new(0, 176, 0)) * CFrame.Angles(0, 0, math.rad(90))
	column.Transparency = 0.55
	column.CanQuery = false
	column.CastShadow = false
	blocks[1] += 1

	local core = part("EmberCore", Vector3.new(11, 320, 11), base + Vector3.new(0, 176, 0), LAVA_CORE, Enum.Material.Neon, beacon, false)
	core.Shape = Enum.PartType.Cylinder
	core.CFrame = CFrame.new(base + Vector3.new(0, 176, 0)) * CFrame.Angles(0, 0, math.rad(90))
	core.Transparency = 0.35
	core.CanQuery = false
	core.CastShadow = false
	blocks[1] += 1

	local plume = Instance.new("ParticleEmitter")
	plume.Name = "SmokePlume"
	plume.Texture = "rbxasset://textures/particles/smoke_main.dds"
	plume.Color = ColorSequence.new(Color3.fromRGB(58, 52, 54), Color3.fromRGB(24, 22, 24))
	plume.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 18), NumberSequenceKeypoint.new(1, 70) })
	plume.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.45), NumberSequenceKeypoint.new(1, 1) })
	plume.Lifetime = NumberRange.new(8, 13)
	plume.Rate = 22
	plume.Speed = NumberRange.new(26, 40)
	plume.SpreadAngle = Vector2.new(9, 9)
	plume.LightEmission = 0.35
	plume.Parent = column

	-- A warm ring on the crater rim, above the fog line from the harbour.
	local rimTop = terrace_top(STEP_COUNT - CRATER_RINGS)
	local rimRadius = terrace_radius(STEP_COUNT - CRATER_RINGS) + 3
	local segments = 16
	for index = 1, segments do
		local angle = index * (TAU / segments)
		local glow = part(
			string.format("RimGlow_%02d", index),
			Vector3.new(9, 0.8, 3),
			Vector3.new(CENTRE.X + math.cos(angle) * rimRadius, rimTop + 1.2, CENTRE.Z + math.sin(angle) * rimRadius),
			LAVA,
			Enum.Material.Neon,
			beacon,
			false
		)
		glow.CFrame = CFrame.new(glow.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
		glow.CanQuery = false
		glow.CastShadow = false
		blocks[1] += 1
	end
	-- A warm halo above the crater: at 1100 studs this is the part that says "volcano"
	-- before the cone itself resolves out of the fog.
	local halo = patch("CraterHalo", 88, Vector3.new(CENTRE.X, rimTop + 40, CENTRE.Z), LAVA, beacon)
	halo.Transparency = 0.45
	halo.CastShadow = false
	local haloLight = Instance.new("PointLight")
	haloLight.Color = LAVA
	haloLight.Range = 240
	haloLight.Brightness = 3
	haloLight.Parent = halo
	blocks[1] += 1
	-- A warm lit rim on the harbour side: at 777 studs the cone is small in frame, so the
	-- facing rim carries the shape rather than the body.
	local facing = HUB_ANGLE
	for index = -3, 3 do
		local angle = facing + index * 0.16
		local glow = part(
			string.format("HarbourRim_%d", index),
			Vector3.new(16, 1.4, 5),
			Vector3.new(CENTRE.X + math.cos(angle) * (rimRadius + 4), rimTop + 1.6, CENTRE.Z + math.sin(angle) * (rimRadius + 4)),
			LAVA_CORE,
			Enum.Material.Neon,
			beacon,
			false
		)
		glow.CFrame = CFrame.new(glow.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
		glow.CanQuery = false
		glow.CastShadow = false
		blocks[1] += 1
	end
	isle:SetAttribute("BeaconTop", base.Y + 330)
end

function VolcanoIsle.build(parent: Instance, _templates: any, _options: Options?): Build
	local isle = folder(parent, "VolcanoIsle")
	isle:SetAttribute("Volcano", true)
	isle:SetAttribute("CentreX", CENTRE.X)
	isle:SetAttribute("CentreZ", CENTRE.Z)
	isle:SetAttribute("BaseRadius", BASE_RADIUS)

	-- One shared counter: parts added, not a full descendant sweep.
	local blocks = { 0 }
	build_body(isle, blocks)
	build_crater(isle, blocks)
	build_beach(isle, blocks)
	build_shoreline(isle, blocks)
	build_trail(isle, blocks)
	build_beacon(isle, blocks)
	local veins = build_seams(isle, blocks)

	isle:SetAttribute("Blocks", blocks[1])
	isle:SetAttribute("Seams", #veins)
	print(string.format("[server] Volcano Isle built: %d seams, %d blocks", #veins, blocks[1]))
	return { folder = isle, veins = veins, blocks = blocks[1] }
end

-- Zone lighting is owned by BiomeDirector, so this builder only exposes the hook.
function VolcanoIsle.presentation(): ()
	return
end

-- Plain spheres for the server: the beach and the whole climb sit outside every zone.
function VolcanoIsle.heat_zones(): { HeatZone }
	return heatZones
end

return {
	build = VolcanoIsle.build,
	presentation = VolcanoIsle.presentation,
	heat_zones = VolcanoIsle.heat_zones,
}
