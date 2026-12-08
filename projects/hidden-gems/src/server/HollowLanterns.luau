--!strict
-- Hollow Lanterns: the second Atlas territory, a bioluminescent cavern.
--
-- It is a separate island in the same place, far below the quarry, reached through the
-- expedition gate. The route in the concept guide is kept short and readable: a lit
-- arrival shelf, a stream, a crystal gallery, a still pool under the hanging cluster,
-- an optional ledge alcove and the stone arch out. Everything is server-built from
-- primitives plus the existing CC0 KayKit kit, so the map ships without new uploads.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MapKit = require(script.Parent:WaitForChild("MapKit"))

local BASE = Vector3.new(0, -160, 420)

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

local ROCK_DARK = Color3.fromRGB(27, 31, 44)
local ROCK_MID = Color3.fromRGB(41, 47, 64)
local ROCK_LIGHT = Color3.fromRGB(56, 64, 84)
local MOSS = Color3.fromRGB(42, 74, 71)
local TEAL = Color3.fromRGB(92, 238, 214)
local VIOLET = Color3.fromRGB(176, 134, 255)
local SILVER = Color3.fromRGB(222, 236, 242)
local AMBER = Color3.fromRGB(255, 190, 108)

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

local function build_shell(cavern: Instance)
	local shell = folder(cavern, "Shell")
	part("CavernFloor", Vector3.new(78, 2, 62), p(0, -1, 0), ROCK_DARK, Enum.Material.Slate, shell)
	part("CavernCeiling", Vector3.new(82, 4, 66), p(0, 26, 0), ROCK_DARK, Enum.Material.Rock, shell)
	part("CavernNorth", Vector3.new(82, 26, 4), p(0, 13, -31), ROCK_MID, Enum.Material.Rock, shell)
	part("CavernSouth", Vector3.new(82, 26, 4), p(0, 13, 31), ROCK_MID, Enum.Material.Rock, shell)
	part("CavernWest", Vector3.new(4, 26, 62), p(-39, 13, 0), ROCK_MID, Enum.Material.Rock, shell)
	part("CavernEast", Vector3.new(4, 26, 62), p(39, 13, 0), ROCK_MID, Enum.Material.Rock, shell)

	-- Broken buttresses and one walkable ledge give the room a silhouette that is not a box.
	for index, spec in ipairs({
		{ x = -34, z = -26, h = 19, w = 9 },
		{ x = 34, z = -28, h = 23, w = 8 },
		{ x = -35, z = 26, h = 15, w = 7 },
		{ x = 35, z = 25, h = 17, w = 9 },
		{ x = -22, z = -30, h = 12, w = 6 },
		{ x = 22, z = 29, h = 10, w = 7 },
	}) do
		local buttress = part(
			string.format("CavernButtress_%02d", index),
			Vector3.new(spec.w, spec.h, spec.w),
			p(spec.x, spec.h / 2, spec.z),
			if index % 2 == 0 then ROCK_LIGHT else ROCK_MID,
			Enum.Material.Rock,
			shell
		)
		buttress.CFrame = buttress.CFrame * CFrame.Angles(0, math.rad(index * 23), math.rad((index % 3 - 1) * 2))
	end

	local ledge = part("CrystalLedge", Vector3.new(16, 4, 26), p(30, 2, -10), ROCK_LIGHT, Enum.Material.Rock, shell)
	ledge.Name = "CrystalLedge"
	for index = 1, 3 do
		part(
			string.format("LedgeStep_%02d", index),
			Vector3.new(8, 4 / 3, 2.2),
			p(29, 4 - (4 / 3) * (index - 0.5), 4 + (index - 1) * 2.1),
			ROCK_MID,
			Enum.Material.Rock,
			shell
		)
	end

	-- Stalactites break the ceiling line and read as the roof of a real cavern.
	for index, spec in ipairs({
		{ x = -26, z = -18, h = 9 },
		{ x = -14, z = -24, h = 6 },
		{ x = 26, z = -14, h = 11 },
		{ x = 16, z = -26, h = 7 },
		{ x = -30, z = 16, h = 8 },
		{ x = 32, z = 20, h = 6 },
		{ x = 6, z = -28, h = 5 },
		{ x = -8, z = 28, h = 6 },
	}) do
		local tip = part(
			string.format("Stalactite_%02d", index),
			Vector3.new(2.2 + index % 3, spec.h, 2.2 + index % 2),
			p(spec.x, 26 - spec.h / 2, spec.z),
			ROCK_MID,
			Enum.Material.Rock,
			shell,
			false
		)
		tip.CFrame = tip.CFrame * CFrame.Angles(0, math.rad(index * 31), math.rad((index % 3 - 1) * 3))
	end
end

local function build_pool(cavern: Instance)
	local water = folder(cavern, "StillPool")
	local sheet = part(
		"PoolSurface",
		Vector3.new(22, 0.24, 14),
		p(-4, -159.78, 2),
		Color3.fromRGB(58, 208, 214),
		Enum.Material.Neon,
		water,
		false
	)
	sheet.Transparency = 0.24
	local glow = Instance.new("PointLight")
	glow.Range = 22
	glow.Brightness = 0.8
	glow.Color = Color3.fromRGB(88, 234, 226)
	glow.Parent = sheet

	local sparkles = Instance.new("ParticleEmitter")
	sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparkles.Rate = 3
	sparkles.Lifetime = NumberRange.new(1.2, 2.6)
	sparkles.Speed = NumberRange.new(0.1, 0.4)
	sparkles.Size = NumberSequence.new(0.22)
	sparkles.LightEmission = 1
	sparkles.Color = ColorSequence.new(TEAL)
	sparkles.Parent = sheet

	for index, spec in ipairs({
		{ x = -12, z = -2, s = 3.2 },
		{ x = -7, z = 5, s = 2.6 },
		{ x = 1, z = -1, s = 3.4 },
		{ x = 5, z = 6, s = 2.2 },
	}) do
		local stone = part(
			string.format("PoolStone_%02d", index),
			Vector3.new(spec.s, 0.8, spec.s),
			p(spec.x, -159.5, spec.z),
			ROCK_LIGHT,
			Enum.Material.Rock,
			water,
			false
		)
		stone.CFrame = stone.CFrame * CFrame.Angles(0, math.rad(index * 37), 0)
	end
end

local function build_stream(cavern: Instance)
	local stream = folder(cavern, "Stream")
	local strips = {
		{ x = 0, z = -26, w = 5, d = 9, r = 18 },
		{ x = 3, z = -19, w = 4.4, d = 8, r = -14 },
		{ x = 1, z = -12, w = 5.6, d = 8, r = 9 },
		{ x = 3, z = -5, w = 4.6, d = 7, r = -6 },
	}
	for index, spec in ipairs(strips) do
		local strip = part(
			string.format("Stream_%02d", index),
			Vector3.new(spec.w, 0.18, spec.d),
			p(spec.x, -159.82, spec.z),
			Color3.fromRGB(76, 224, 215),
			Enum.Material.Neon,
			stream,
			false
		)
		strip.Transparency = 0.32
		strip.CFrame = strip.CFrame * CFrame.Angles(0, math.rad(spec.r), 0)
	end
	for index, spec in ipairs({
		{ x = -1, z = -23, s = 3.2 },
		{ x = 4, z = -16, s = 2.6 },
		{ x = 0, z = -9, s = 3 },
	}) do
		local stone = part(
			string.format("SteppingStone_%02d", index),
			Vector3.new(spec.s, 1.1, spec.s),
			p(spec.x, -159.55, spec.z),
			ROCK_LIGHT,
			Enum.Material.Rock,
			stream,
			true
		)
		stone.CFrame = stone.CFrame * CFrame.Angles(0, math.rad(index * 41), 0)
	end
end

local function build_gallery(cavern: Instance)
	local gallery = folder(cavern, "CrystalGallery")
	local clusters = {
		{ at = p(-32, 0, -22), color = TEAL, scale = 1.15, light = true },
		{ at = p(33, 0, -24), color = VIOLET, scale = 1.05, light = true },
		{ at = p(30, 4, -8), color = Color3.fromRGB(132, 156, 255), scale = 0.95, light = true },
		{ at = p(-33, 0, 12), color = Color3.fromRGB(198, 148, 255), scale = 0.9, light = false },
		{ at = p(-12, 0, -27), color = SILVER, scale = 0.8, light = false },
		{ at = p(19, 0, 26), color = TEAL, scale = 0.7, light = false },
	}
	for index, spec in ipairs(clusters) do
		MapKit.crystal(gallery, string.format("LanternCluster_%02d", index), spec.at, spec.color, spec.scale, spec.light, 6)
	end

	-- A few single shards read as crystals growing out of the wall seams.
	for index, spec in ipairs({
		{ x = -36, z = -8, h = 7 },
		{ x = 36, z = 4, h = 9 },
		{ x = -18, z = 28, h = 5 },
		{ x = 34, z = -14, h = 6 },
	}) do
		local shard = part(
			string.format("WallShard_%02d", index),
			Vector3.new(1.4, spec.h, 1.2),
			p(spec.x, spec.h / 2, spec.z),
			if index % 2 == 0 then VIOLET else TEAL,
			Enum.Material.Glass,
			gallery,
			false
		)
		shard.CFrame = shard.CFrame * CFrame.Angles(math.rad(-8 + index * 3), math.rad(index * 47), math.rad(10 - index * 4))
	end
end

local function build_landmark(cavern: Instance)
	local landmark = folder(cavern, "HangingLanterns")
	local heart = part(
		"HangingHeart",
		Vector3.new(2.2, 7, 2.2),
		p(-4, 10.5, 2),
		Color3.fromRGB(150, 255, 236),
		Enum.Material.Neon,
		landmark,
		false
	)
	local light = Instance.new("PointLight")
	light.Range = 44
	light.Brightness = 2.4
	light.Color = Color3.fromRGB(122, 240, 226)
	light.Shadows = true
	light.Parent = heart

	local halo = part(
		"HaloRing",
		Vector3.new(9, 0.4, 9),
		p(-4, 15.5, 2),
		Color3.fromRGB(176, 142, 255),
		Enum.Material.Neon,
		landmark,
		false
	)
	halo.Transparency = 0.35

	local specs = {
		{ x = -6, z = 0, h = 13, w = 2.8, c = VIOLET },
		{ x = -2, z = 1, h = 15, w = 3.4, c = TEAL },
		{ x = 2, z = -1, h = 11, w = 2.4, c = SILVER },
		{ x = 5, z = 2, h = 9, w = 2, c = Color3.fromRGB(198, 148, 255) },
		{ x = -4, z = 4, h = 12, w = 2.2, c = TEAL },
		{ x = 0, z = 5, h = 8, w = 1.8, c = VIOLET },
		{ x = -7, z = 3, h = 7, w = 1.6, c = SILVER },
		{ x = 4, z = -4, h = 10, w = 2, c = TEAL },
		{ x = -1, z = -3, h = 9, w = 1.7, c = VIOLET },
	}
	for index, spec in ipairs(specs) do
		local shard = part(
			string.format("HangingShard_%02d", index),
			Vector3.new(spec.w, spec.h, spec.w),
			p(-4 + spec.x, 25 - spec.h / 2, 2 + spec.z),
			spec.c,
			Enum.Material.Glass,
			landmark,
			false
		)
		shard.CFrame = shard.CFrame * CFrame.Angles(math.rad((index % 3 - 1) * 4), math.rad(index * 33), math.rad((index % 2 * 2 - 1) * 5))
	end

	local sparkles = Instance.new("ParticleEmitter")
	sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparkles.Rate = 14
	sparkles.Lifetime = NumberRange.new(1.4, 3)
	sparkles.Speed = NumberRange.new(0.2, 1.1)
	sparkles.Size = NumberSequence.new(0.3)
	sparkles.LightEmission = 1
	sparkles.Color = ColorSequence.new(Color3.fromRGB(174, 248, 240))
	sparkles.Parent = heart

	-- Bioluminescent motes drifting through the whole cavern.
	local motes = part("FireflyAnchor", Vector3.new(1, 1, 1), p(0, 8, 0), TEAL, Enum.Material.SmoothPlastic, landmark, false)
	motes.Transparency = 1
	local emitter = Instance.new("ParticleEmitter")
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Rate = 18
	emitter.Lifetime = NumberRange.new(4, 8)
	emitter.Speed = NumberRange.new(0.2, 1)
	emitter.SpreadAngle = Vector2.new(180, 180)
	emitter.Size = NumberSequence.new(0.18)
	emitter.LightEmission = 1
	emitter.Color = ColorSequence.new(TEAL)
	emitter.Parent = motes
end

local function build_camp(cavern: Instance, templates: MapKit.TemplateMap)
	local camp = folder(cavern, "ExpeditionCamp")

	-- A rune circle marks the arrival shelf without another imported asset.
	local ring = part("ArrivalRing", Vector3.new(0.3, 12, 12), p(0, 0.15, 24), Color3.fromRGB(74, 214, 200), Enum.Material.Neon, camp, false)
	ring.Transparency = 0.55
	ring.Shape = Enum.PartType.Cylinder
	ring.CFrame = ring.CFrame * CFrame.Angles(0, 0, math.rad(90))
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		part(
			string.format("ArrivalStone_%02d", index),
			Vector3.new(1.4, 0.9, 1.1),
			p(math.cos(angle) * 6.4, 0.45, 24 + math.sin(angle) * 6.4),
			ROCK_LIGHT,
			Enum.Material.Rock,
			camp
		)
	end

	MapKit.place(camp, templates, { key = "Crates", at = p(-12, 0, 18), yaw = math.rad(18), collide = true, target = 3.2 })
	MapKit.place(camp, templates, { key = "Barrel", at = p(-15, 0, 21), yaw = math.rad(-24), collide = true, target = 3 })
	MapKit.place(camp, templates, { key = "Lantern", at = p(-9, 4.2, 22), yaw = math.rad(10), collide = false, target = 1.8 })
	MapKit.place(camp, templates, { key = "Rubble", at = p(34, 0, 16), yaw = math.rad(48), collide = true, target = 6 })
end

local function build_arches(cavern: Instance)
	local arches = folder(cavern, "StoneArches")
	MapKit.arch(arches, "WestGalleryArch", p(-18, 0, -20), 0, 14, 12, ROCK_LIGHT)
	MapKit.arch(arches, "EastGalleryArch", p(18, 0, -21), 0, 14, 12, ROCK_MID)
	MapKit.arch(arches, "StreamArch", p(0, 0, -14), math.rad(90), 10, 9, ROCK_LIGHT)
end

local function build_lamps(cavern: Instance, templates: MapKit.TemplateMap)
	local lamps = folder(cavern, "LanternLights")
	for index, spec in ipairs({
		{ x = -36, z = -26, yaw = math.rad(90) },
		{ x = 36, z = -26, yaw = math.rad(-90) },
		{ x = -36, z = 20, yaw = math.rad(90) },
		{ x = 36, z = 20, yaw = math.rad(-90) },
		{ x = -12, z = -30, yaw = 0 },
		{ x = 12, z = -30, yaw = 0 },
	}) do
		local torch = MapKit.place(lamps, templates, {
			key = "Torch",
			at = p(spec.x, 4.6, spec.z),
			yaw = spec.yaw,
			collide = false,
			target = 2.2,
		})
		if torch then
			MapKit.glow(torch, 15, Color3.fromRGB(110, 244, 226), Color3.fromRGB(188, 148, 255))
		end
	end
end

function build(parent: Instance, templates: MapKit.TemplateMap): Build
	local cavern = Instance.new("Folder")
	cavern.Name = "HollowLanterns"
	cavern:SetAttribute("TerritoryId", "hollow")
	cavern:SetAttribute("TerritoryName", "Hollow Lanterns")
	cavern.Parent = parent

	build_shell(cavern)
	build_pool(cavern)
	build_stream(cavern)
	build_gallery(cavern)
	build_landmark(cavern)
	build_camp(cavern, templates)
	build_arches(cavern)
	build_lamps(cavern, templates)

	-- A big cold light at the pool so the landmark reads from the arrival shelf.
	local poolLight = part("PoolLight", Vector3.new(2, 2, 2), p(-4, 1.5, 2), Color3.fromRGB(94, 240, 224), Enum.Material.Neon, cavern, false)
	local light = Instance.new("PointLight")
	light.Range = 34
	light.Brightness = 1.5
	light.Color = Color3.fromRGB(94, 240, 224)
	light.Shadows = true
	light.Parent = poolLight

	return {
		folder = cavern,
		spawn = p(0, 0, 24),
		veins = {
			p(-30, 0, 8),
			p(28, 0, 12),
			p(-30, 0, -16),
			-- Keep the 5.2-wide base clear of the shell's inner faces at z +/-29.
			p(24, 0, -24),
			p(12, 0, -25),
			p(-8, 0, 25),
		},
		upgrade = p(14, 0, 16),
		gates = {
			{ to = "quarry", at = p(-26, 0, 22), yaw = math.rad(90) },
			{ to = "meridian", at = p(26, 0, 22), yaw = math.rad(90) },
		},
		floorY = BASE.Y,
	}
end

return { build = build }
