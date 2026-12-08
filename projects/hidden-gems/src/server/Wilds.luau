--!strict
-- Amberdeep frontier: the open surface expansion beyond the quarry's south wall.
--
-- One continuous 960 x 720-stud ground plane connects nine readable biomes: the
-- original five plus Ashen Reach, Mossback Highlands, Glasswater Deeps and Skyreach.
-- The quarry's courtyard remains the arrival hub; the south arch opens onto a single
-- trail network, so players can walk from the quarry to the far north without a
-- teleport. All scenery is cloned from the existing CC0 KayKit registry.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MapKit = require(script.Parent:WaitForChild("MapKit"))
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local SkyLayout = require(Shared:WaitForChild("SkyLayout"))
local WildsLayout = require(Shared:WaitForChild("WildsLayout"))

export type Build = {
	folder: Folder,
	veins: { Vector3 },
	biomes: { string },
}

local MEADOW = Color3.fromRGB(73, 126, 77)
local MEADOW_LIGHT = Color3.fromRGB(100, 156, 92)
local PINE = Color3.fromRGB(42, 84, 62)
local SAND = Color3.fromRGB(196, 170, 118)
local WATER = Color3.fromRGB(53, 137, 164)
local CANYON = Color3.fromRGB(146, 76, 58)
local CANYON_LIGHT = Color3.fromRGB(184, 103, 75)
local SNOW = Color3.fromRGB(218, 231, 238)
local ICE = Color3.fromRGB(154, 218, 232)
local STONE = Color3.fromRGB(99, 105, 112)
local ROCK_DARK = Color3.fromRGB(56, 61, 67)
local STONE_LIGHT = Color3.fromRGB(139, 145, 148)
local GOLD = Color3.fromRGB(255, 205, 116)
local CYAN = Color3.fromRGB(102, 238, 218)
local REEF = Color3.fromRGB(56, 154, 168)
local REEF_LIGHT = Color3.fromRGB(116, 244, 224)
local ASHEN = Color3.fromRGB(119, 77, 68)
local LAVA = Color3.fromRGB(255, 112, 58)
local SKY = Color3.fromRGB(96, 186, 224)
local SKY_GRASS = Color3.fromRGB(118, 196, 126)
local TAPERED = Enum.RollOffMode.InverseTapered

local function new_sound(): Sound
	return Instance.new("Sound")
end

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
	return MapKit.part(name, size, at, color, material, parent, collide)
end

local function sign(parent: Instance, name: string, at: Vector3, title: string, color: Color3): ()
	local post = part(name .. "Post", Vector3.new(1.1, 5.6, 1.1), at + Vector3.new(0, 2.8, 0), STONE, Enum.Material.Rock, parent)
	post.CanCollide = true
	local board = part(
		name .. "Board",
		Vector3.new(12, 3.2, 0.6),
		at + Vector3.new(0, 6.1, 0),
		Color3.fromRGB(32, 38, 47),
		Enum.Material.Wood,
		parent,
		false
	)
	board.CanCollide = false

	local billboard = Instance.new("BillboardGui")
	billboard.Name = name .. "Label"
	billboard.Size = UDim2.fromOffset(260, 64)
	billboard.StudsOffset = Vector3.new(0, 1.2, 0)
	billboard.AlwaysOnTop = false
	billboard.MaxDistance = 240
	billboard.LightInfluence = 0
	billboard.Parent = board

	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBlack
	label.Text = title
	label.TextColor3 = color
	label.TextScaled = true
	label.TextStrokeTransparency = 0.4
	label.Parent = billboard

	local glow = Instance.new("PointLight")
	glow.Range = 10
	glow.Brightness = 0.5
	glow.Color = color
	glow.Parent = board
end

local function tree(
	parent: Instance,
	templates: MapKit.TemplateMap,
	key: string,
	at: Vector3,
	target: number,
	collide: boolean
): Model?
	return MapKit.place(parent, templates, {
		key = key,
		at = at,
		yaw = math.rad((math.floor(at.X * 3 + at.Z * 7) % 360)),
		collide = collide,
		target = target,
	})
end

local function build_ground(wilds: Instance)
	local ground = folder(wilds, "Ground")
	-- The original 480 x 320 wilds are the southern half of a 960 x 720 frontier. The
	-- four ground panels leave a real open basin for Glasswater Deeps; Terrain water is
	-- filled into that hole below. Top surfaces stay at y=0.05 so the quarry step is tiny.
	part("WildsGroundWest", Vector3.new(740, 2.1, 720), Vector3.new(-110, -1, 360), MEADOW, Enum.Material.Grass, ground)
	part("WildsGroundEast", Vector3.new(50, 2.1, 720), Vector3.new(455, -1, 360), MEADOW, Enum.Material.Grass, ground)
	part("WildsGroundNorth", Vector3.new(170, 2.1, 540), Vector3.new(345, -1, 270), MEADOW, Enum.Material.Grass, ground)
	part("WildsGroundSouth", Vector3.new(170, 2.1, 40), Vector3.new(345, -1, 700), MEADOW, Enum.Material.Grass, ground)

	-- The reef basin is a real hole, not a blue decal on the grass. Its floor, four walls
	-- and water fill are all server-built; the dock is the safe land entrance.
	part("ReefFloor", Vector3.new(170, 2, 140), Vector3.new(345, -25, 610), SAND, Enum.Material.Sand, ground, true)
	part("ReefWallWest", Vector3.new(4, 30, 140), Vector3.new(258, -15, 610), REEF, Enum.Material.Rock, ground, true)
	part("ReefWallEast", Vector3.new(4, 30, 140), Vector3.new(432, -15, 610), REEF, Enum.Material.Rock, ground, true)
	part("ReefWallNorth", Vector3.new(170, 30, 4), Vector3.new(345, -15, 538), REEF, Enum.Material.Rock, ground, true)
	part("ReefWallSouth", Vector3.new(170, 30, 4), Vector3.new(345, -15, 682), REEF, Enum.Material.Rock, ground, true)

	-- Biome fields overlap at their edges. Each sits at a distinct height so the
	-- shared spans are layered, not coplanar; the trail is still the highest surface.
	part("MeadowFloor", Vector3.new(190, 0.12, 120), Vector3.new(0, 0.03, 100), MEADOW_LIGHT, Enum.Material.Grass, ground, false)
	part("PineFloor", Vector3.new(170, 0.12, 150), Vector3.new(-145, 0.06, 165), PINE, Enum.Material.Grass, ground, false)
	part("LakeShore", Vector3.new(170, 0.12, 130), Vector3.new(145, 0.09, 160), SAND, Enum.Material.Sand, ground, false)
	part("CanyonFloor", Vector3.new(230, 0.12, 110), Vector3.new(0, 0.12, 270), CANYON, Enum.Material.Sandstone, ground, false)
	part("FrostFloor", Vector3.new(180, 0.12, 115), Vector3.new(-135, 0.15, 295), SNOW, Enum.Material.Snow, ground, false)
	part("AshenFloor", Vector3.new(300, 0.12, 180), Vector3.new(0, 0.18, 470), ASHEN, Enum.Material.Basalt, ground, false)
	part("MossbackFloor", Vector3.new(250, 0.12, 190), Vector3.new(-330, 0.18, 590), PINE, Enum.Material.Grass, ground, false)

	-- The trail leaves the quarry's south arch through the cliff gap and enters the meadow.
	part("QuarryTrail", Vector3.new(14, 0.3, 26), Vector3.new(0, 0.1, 46), SAND, Enum.Material.Sandstone, ground, true)
	part("TrailThreshold", Vector3.new(20, 0.4, 4), Vector3.new(0, 0.14, 34.5), STONE_LIGHT, Enum.Material.Slate, ground, true)
	MapKit.arch(wilds, "WildsGate", Vector3.new(0, 0, 35), 0, 18, 11, STONE_LIGHT)

	-- A wide boardwalk runs from the land onto the basin. It is intentionally two studs
	-- above the waterline so a player can choose to dive by stepping off.
	part("GlasswaterDockDeck", Vector3.new(34, 0.8, 10), Vector3.new(250, 0.55, 604), Color3.fromRGB(102, 77, 53), Enum.Material.WoodPlanks, ground, true)
	part("GlasswaterDockRamp", Vector3.new(12, 0.5, 10), Vector3.new(268, 0.35, 604), Color3.fromRGB(102, 77, 53), Enum.Material.WoodPlanks, ground, true)
	for index, x in ipairs({ 238, 248, 258, 268 }) do
		part("ReefDockPost_" .. index, Vector3.new(0.8, 5, 0.8), Vector3.new(x, -0.4, 599), Color3.fromRGB(72, 54, 38), Enum.Material.Wood, ground, true)
		part("ReefDockPostBack_" .. index, Vector3.new(0.8, 5, 0.8), Vector3.new(x, -0.4, 609), Color3.fromRGB(72, 54, 38), Enum.Material.Wood, ground, true)
	end

	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		-- Top at Y 0.15, just above the ground and below the 0.95-stud dock deck. The old
		-- Y 2 surface would have submerged the boardwalk and left the player no dry way in.
		-- Match the 170 x 140 wall opening exactly. The old 166 x 136 fill left a
		-- two-stud dry trench between the water and every wall, deep enough to strand a
		-- player at Y -24.
		terrain:FillBlock(CFrame.new(345, -11.925, 610), Vector3.new(170, 24.15, 140), Enum.Material.Water)
		terrain.WaterWaveSize = 0.35
		terrain.WaterWaveSpeed = 5
		terrain.WaterColor = Color3.fromRGB(72, 188, 204)
	end
end

local function build_paths(wilds: Instance)
	local paths = folder(wilds, "Trails")
	for index, trail in WildsLayout.trails() do
		-- Branches overlap their parent by a stud or two. A sub-millimetre rise per
		-- segment keeps those overlaps from being exactly coplanar without a real step.
		local frontier = trail.z > 390
		part(
			trail.id,
			Vector3.new(trail.w, 0.22, trail.d),
			Vector3.new(trail.x, 0.32 + index * 0.0008, trail.z),
			if frontier then CANYON else SAND,
			Enum.Material.Sandstone,
			paths,
			true
		)
	end
end

local function build_meadow(wilds: Instance, templates: MapKit.TemplateMap)
	local meadow = folder(wilds, "GatewayMeadow")
	sign(meadow, "MeadowSign", Vector3.new(10, 0, 68), "GATEWAY MEADOW", GOLD)

	for index, spec in ipairs({
		{ x = -36, z = 82, key = "ForestBush", size = 5 },
		{ x = 34, z = 92, key = "ForestBush", size = 6 },
		{ x = -50, z = 112, key = "ForestRock", size = 8 },
		{ x = 52, z = 104, key = "ForestRock", size = 9 },
		{ x = 26, z = 62, key = "ForestTreeBroad", size = 18 },
		{ x = -30, z = 64, key = "ForestTreeYoung", size = 12 },
	}) do
		tree(meadow, templates, spec.key, Vector3.new(spec.x, 0, spec.z), spec.size, spec.key ~= "ForestBush")
	end

	-- A low stone ring gives the meadow a wayfinding landmark without a new asset.
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		part(
			string.format("MeadowStone_%02d", index),
			Vector3.new(2.4, 1.2, 1.6),
			Vector3.new(-14 + math.cos(angle) * 5.2, 0.6, 96 + math.sin(angle) * 5.2),
			STONE_LIGHT,
			Enum.Material.Rock,
			meadow,
			true
		)
	end
	for index = 1, 18 do
		local angle = index * 2.4
		part(
			string.format("MeadowFlower_%02d", index),
			Vector3.new(0.4, 0.5, 0.4),
			Vector3.new(math.cos(angle) * (16 + index % 5 * 4), 0.25, 74 + math.sin(angle) * 16),
			if index % 3 == 0 then CYAN else GOLD,
			Enum.Material.Neon,
			meadow,
			false
		)
	end
end

local function build_pines(wilds: Instance, templates: MapKit.TemplateMap)
	local pines = folder(wilds, "WhisperingPines")
	sign(pines, "PineSign", Vector3.new(-70, 0, 142), "WHISPERING PINES", Color3.fromRGB(155, 240, 178))

	local positions = {
		{ -190, 100 }, { -172, 118 }, { -205, 138 }, { -160, 150 }, { -186, 168 },
		{ -150, 186 }, { -196, 202 }, { -168, 218 }, { -134, 208 }, { -118, 172 },
		{ -126, 150 }, { -108, 118 }, { -142, 108 }, { -206, 112 }, { -214, 174 },
		{ -176, 236 }, { -146, 244 }, { -122, 228 }, { -98, 214 }, { -82, 176 },
		{ -94, 158 }, { -82, 142 }, { -204, 90 }, { -158, 78 }, { -120, 88 },
	}
	for index, at in positions do
		tree(
			pines,
			templates,
			if index % 3 == 0 then "ForestTreeBroad" elseif index % 3 == 1 then "ForestTreeTall" else "ForestTreeYoung",
			Vector3.new(at[1], 0, at[2]),
			if index % 2 == 0 then 18 else 21,
			true
		)
	end
	for index, at in ipairs({
		{ -184, 146 }, { -138, 164 }, { -116, 202 }, { -166, 92 }, { -92, 112 },
	}) do
		tree(pines, templates, "ForestRock", Vector3.new(at[1], 0, at[2]), 9, true)
		if index <= 3 then
			tree(pines, templates, "ForestBush", Vector3.new(at[1] + 4, 0, at[2] + 5), 6, false)
		end
	end
	-- The forest shrine: three columns and a cyan beacon visible between the trunks,
	-- set east of the pine trail rather than across it.
	for index, x in ipairs({ -148, -140, -132 }) do
		part("ShrineColumn_" .. index, Vector3.new(2.2, 8, 2.2), Vector3.new(x, 4, 180), STONE, Enum.Material.Rock, pines, true)
	end
	part("ShrineLintel", Vector3.new(20, 1.6, 2.4), Vector3.new(-140, 8.8, 180), STONE_LIGHT, Enum.Material.Rock, pines, true)
	part("ShrineBeacon", Vector3.new(1.4, 5, 1.4), Vector3.new(-140, 2.5, 180), CYAN, Enum.Material.Neon, pines, false)
	local shrineLight = Instance.new("PointLight")
	shrineLight.Range = 24
	shrineLight.Brightness = 1.5
	shrineLight.Color = CYAN
	shrineLight.Parent = pines.ShrineBeacon
end

local function build_lake(wilds: Instance, templates: MapKit.TemplateMap)
	local lake = folder(wilds, "SunkenLake")
	sign(lake, "LakeSign", Vector3.new(64, 0, 142), "SUNKEN LAKE", Color3.fromRGB(120, 226, 244))

	local water = part("LakeWater", Vector3.new(104, 0.25, 80), Vector3.new(144, 0.18, 166), WATER, Enum.Material.Water, lake, false)
	water.Transparency = 0.18
	local waterLight = Instance.new("PointLight")
	waterLight.Range = 28
	waterLight.Brightness = 0.35
	waterLight.Color = Color3.fromRGB(120, 220, 255)
	waterLight.Parent = water

	-- A solid boardwalk runs from the end of the lake trail (x=87) out over the
	-- water (x=92+), with a wider end platform and posts. It never covers the trail.
	part("DockRamp", Vector3.new(4, 0.4, 8), Vector3.new(88, 0.2, 158), Color3.fromRGB(102, 77, 53), Enum.Material.WoodPlanks, lake, true)
	part("DockDeck", Vector3.new(34, 0.8, 8), Vector3.new(104, 0.55, 158), Color3.fromRGB(102, 77, 53), Enum.Material.WoodPlanks, lake, true)
	part("DockEnd", Vector3.new(10, 0.8, 14), Vector3.new(125, 0.55, 158), Color3.fromRGB(102, 77, 53), Enum.Material.WoodPlanks, lake, true)
	for index, x in ipairs({ 90, 102, 114, 124 }) do
		part("DockPost_" .. index, Vector3.new(0.7, 4, 0.7), Vector3.new(x, 1.8, 154), Color3.fromRGB(72, 54, 38), Enum.Material.Wood, lake, true)
		part("DockPostBack_" .. index, Vector3.new(0.7, 4, 0.7), Vector3.new(x, 1.8, 162), Color3.fromRGB(72, 54, 38), Enum.Material.Wood, lake, true)
	end

	local island = part("LakeIsland", Vector3.new(20, 2, 16), Vector3.new(156, 0.2, 166), SAND, Enum.Material.Sand, lake, true)
	island.CanCollide = true
	tree(lake, templates, "ForestTreeBroad", Vector3.new(156, 1.2, 166), 17, true)
	for index, spec in ipairs({
		{ x = 104, z = 138, key = "ForestRock", size = 8 },
		{ x = 190, z = 140, key = "ForestRock", size = 9 },
		{ x = 102, z = 196, key = "ForestBush", size = 5 },
		{ x = 196, z = 194, key = "ForestBush", size = 6 },
		{ x = 68, z = 196, key = "ForestTreeYoung", size = 12 },
		{ x = 200, z = 126, key = "ForestTreeYoung", size = 12 },
	}) do
		tree(lake, templates, spec.key, Vector3.new(spec.x, 0, spec.z), spec.size, spec.key ~= "ForestBush")
	end
end

local function build_canyon(wilds: Instance)
	local canyon = folder(wilds, "RedstoneCanyon")
	sign(canyon, "CanyonSign", Vector3.new(10, 0, 214), "REDSTONE CANYON", Color3.fromRGB(255, 146, 98))
	MapKit.arch(canyon, "CanyonArch", Vector3.new(0, 0, 244), 0, 18, 12, CANYON_LIGHT)

	-- Layered mesas frame the trail; the pure layout spec proves none of their
	-- footprints cut through a walkable corridor.
	for index, spec in ipairs(WildsLayout.mesas()) do
		local mesa = part(
			spec.id,
			Vector3.new(spec.w, spec.h, spec.d),
			Vector3.new(spec.x, spec.h / 2, spec.z),
			if index % 2 == 0 then CANYON else CANYON_LIGHT,
			Enum.Material.Sandstone,
			canyon,
			true
		)
		mesa.CFrame = mesa.CFrame * CFrame.Angles(0, math.rad(index * 17), math.rad((index % 3 - 1) * 2))
	end
	for index, x in ipairs({ -68, 70 }) do
		part("CanyonPost_" .. index, Vector3.new(3.4, 9, 3.4), Vector3.new(x, 4.5, 228), STONE, Enum.Material.Rock, canyon, true)
	end
	part("CanyonLintel", Vector3.new(146, 2.4, 3.4), Vector3.new(1, 9.2, 228), STONE_LIGHT, Enum.Material.Rock, canyon, true)
end

local function build_frost(wilds: Instance, templates: MapKit.TemplateMap)
	local frost = folder(wilds, "FrostRidge")
	sign(frost, "FrostSign", Vector3.new(-78, 0, 320), "FROST RIDGE", Color3.fromRGB(190, 242, 255))

	part("FrozenPond", Vector3.new(54, 0.3, 40), Vector3.new(-132, 0.2, 334), ICE, Enum.Material.Ice, frost, true)
	for index, at in ipairs({
		{ -198, 274 }, { -176, 288 }, { -160, 314 }, { -200, 330 }, { -108, 280 },
		{ -92, 324 }, { -56, 300 }, { -118, 296 }, { -190, 310 }, { -64, 330 },
	}) do
		tree(frost, templates, if index % 2 == 0 then "ForestTreeTall" else "ForestTreeYoung", Vector3.new(at[1], 0, at[2]), if index % 2 == 0 then 18 else 14, true)
	end
	for index, spec in ipairs({
		{ x = -154, z = 286, s = 0.8 },
		{ x = -208, z = 306, s = 1.1 },
		{ x = -104, z = 322, s = 0.9 },
		{ x = -146, z = 352, s = 0.7 },
	}) do
		MapKit.crystal(frost, string.format("IceSpire_%02d", index), Vector3.new(spec.x, 0, spec.z), ICE, spec.s, true, 6)
	end
	part("FrostObelisk", Vector3.new(3, 12, 3), Vector3.new(-132, 6, 288), Color3.fromRGB(190, 244, 255), Enum.Material.Ice, frost, true)
	local light = Instance.new("PointLight")
	light.Range = 40
	light.Brightness = 1.2
	light.Color = Color3.fromRGB(160, 232, 255)
	light.Parent = frost.FrostObelisk
end

local function play_ambient(parent: Instance, name: string, at: Vector3, cue: string): ()
	local anchor = part(name, Vector3.new(1, 1, 1), at, Color3.new(1, 1, 1), Enum.Material.SmoothPlastic, parent, false)
	anchor.Transparency = 1
	anchor.CanCollide = false
	anchor.CanQuery = false
	local ok, sound = pcall(Sfx.make, SoundAssets, anchor, cue, new_sound, TAPERED)
	if ok and sound then
		sound:Play()
	else
		warn(string.format("[wilds] ambient cue %s unavailable: %s", cue, tostring(sound)))
	end
end

local function sky_lift(parent: Instance, at: Vector3, target: Vector3, name: string, action: string): ()
	local pad = part(name, Vector3.new(8, 0.6, 8), at, SKY, Enum.Material.Neon, parent, true)
	pad.Transparency = 0.18
	local beam = part(name .. "Beam", Vector3.new(1.2, 18, 1.2), at + Vector3.new(0, 9, 0), SKY, Enum.Material.Neon, parent, false)
	beam.Transparency = 0.55
	local light = Instance.new("PointLight")
	light.Range = 24
	light.Brightness = 1.2
	light.Color = SKY
	light.Parent = beam
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = name .. "Prompt"
	prompt.ActionText = action
	prompt.ObjectText = "Skyreach"
	prompt.HoldDuration = 0.45
	prompt.MaxActivationDistance = 16
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt.Triggered:Connect(function(player)
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not character or not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 20 then
			return
		end
		character:PivotTo(CFrame.new(target + Vector3.new(0, 3, 0)))
		local ok, sound = pcall(Sfx.make, SoundAssets, pad, "SkyLift", new_sound, TAPERED)
		if ok and sound then
			sound:Play()
		end
		player:SetAttribute("LastActionEvent", string.format("%d|%s", os.time(), action))
	end)
end

local function build_ashen(wilds: Instance)
	local ashen = folder(wilds, "AshenReach")
	sign(ashen, "AshenSign", Vector3.new(10, 0, 404), "ASHEN REACH", LAVA)
	MapKit.arch(ashen, "AshenGate", Vector3.new(0, 0, 500), 0, 18, 11, ASHEN)

	for index, spec in ipairs({
		{ x = -38, z = 420, h = 18 },
		{ x = 38, z = 440, h = 24 },
		{ x = -52, z = 490, h = 20 },
		{ x = 48, z = 520, h = 28 },
		{ x = -30, z = 545, h = 16 },
	}) do
		local pillar = part(
			"AshenPillar_" .. index,
			Vector3.new(7, spec.h, 7),
			Vector3.new(spec.x, spec.h / 2, spec.z),
			if index % 2 == 0 then ASHEN else ROCK_DARK,
			Enum.Material.Basalt,
			ashen,
			true
		)
		pillar.CFrame = pillar.CFrame * CFrame.Angles(0, math.rad(index * 23), math.rad((index % 3 - 1) * 3))
	end
	for index, spec in ipairs({ { -84, 468 }, { 84, 468 }, { -70, 552 }, { 70, 552 } }) do
		local crack = part(
			"AshenFissure_" .. index,
			Vector3.new(22, 0.12, 1.5),
			Vector3.new(spec[1], 0.28, spec[2]),
			LAVA,
			Enum.Material.Neon,
			ashen,
			false
		)
		crack.CanQuery = false
	end
	MapKit.crystal(ashen, "AshenCrystal_01", Vector3.new(-70, 0, 600), LAVA, 1.1, true, 7)
	MapKit.crystal(ashen, "AshenCrystal_02", Vector3.new(72, 0, 620), LAVA, 0.8, true, 6)
	play_ambient(ashen, "AshenBreath", Vector3.new(0, 1, 470), "CinderBreath")
end

local function build_mossback(wilds: Instance, templates: MapKit.TemplateMap)
	local moss = folder(wilds, "MossbackHighlands")
	sign(moss, "MossbackSign", Vector3.new(-236, 0, 540), "MOSSBACK HIGHLANDS", Color3.fromRGB(155, 240, 178))

	for index, spec in ipairs({
		{ x = -280, z = 516, h = 13 },
		{ x = -390, z = 528, h = 17 },
		{ x = -268, z = 646, h = 15 },
		{ x = -386, z = 660, h = 20 },
		{ x = -312, z = 680, h = 11 },
	}) do
		part("MossbackStone_" .. index, Vector3.new(6, spec.h, 6), Vector3.new(spec.x, spec.h / 2, spec.z), STONE_LIGHT, Enum.Material.Rock, moss, true)
	end
	for index, x in ipairs({ -370, -350, -330, -310 }) do
		part("MossbackColumn_" .. index, Vector3.new(4, 12, 4), Vector3.new(x, 6, 576), STONE, Enum.Material.Rock, moss, true)
	end
	part("MossbackLintel", Vector3.new(68, 2, 5), Vector3.new(-340, 12, 576), STONE_LIGHT, Enum.Material.Rock, moss, true)
	part("MossbackBeacon", Vector3.new(2, 6, 2), Vector3.new(-340, 3, 576), CYAN, Enum.Material.Neon, moss, false)
	for index, spec in ipairs({
		{ -220, 520, 16 }, { -430, 600, 20 }, { -250, 660, 18 }, { -430, 540, 14 },
	}) do
		tree(moss, templates, if index % 2 == 0 then "ForestTreeTall" else "ForestTreeBroad", Vector3.new(spec[1], 0, spec[2]), spec[3], true)
	end
end

local function build_reef(wilds: Instance)
	local reef = folder(wilds, "GlasswaterDeeps")
	sign(reef, "ReefSign", Vector3.new(242, 0, 560), "GLASSWATER DEEPS", REEF_LIGHT)
	local dome = part("ReefDome", Vector3.new(12, 12, 12), Vector3.new(345, -11, 610), REEF_LIGHT, Enum.Material.Glass, reef, false)
	dome.Shape = Enum.PartType.Ball
	dome.Transparency = 0.8
	dome.CanQuery = false
	local domeLight = Instance.new("PointLight")
	domeLight.Range = 34
	domeLight.Brightness = 1.1
	domeLight.Color = REEF_LIGHT
	domeLight.Parent = dome

	for index, spec in ipairs({
		{ 300, -20, 560, 11 }, { 380, -20, 560, 9 }, { 300, -20, 650, 10 },
		{ 390, -20, 650, 13 }, { 345, -20, 680, 8 }, { 345, -20, 545, 7 },
	}) do
		MapKit.crystal(reef, string.format("ReefCoral_%02d", index), Vector3.new(spec[1], spec[2], spec[3]), REEF, spec[4] / 10, true, 5)
	end
	-- The Glasswing's chassis/cage reaches roughly Y -12.7. The old lintel bottom at
	-- Y -13 left a 0.3-stud collision; this opening starts at Y -11.5 and the posts
	-- reach up to Y -9, so the sub can actually pass under every arch.
	for index, z in ipairs({ 570, 590, 630, 650 }) do
		part("ReefArchPostA_" .. index, Vector3.new(3, 15, 3), Vector3.new(320, -16.5, z), REEF, Enum.Material.Rock, reef, true)
		part("ReefArchPostB_" .. index, Vector3.new(3, 15, 3), Vector3.new(370, -16.5, z), REEF, Enum.Material.Rock, reef, true)
		part("ReefArchLintel_" .. index, Vector3.new(53, 2, 3), Vector3.new(345, -10.5, z), REEF_LIGHT, Enum.Material.Rock, reef, true)
	end
	local bubbles = part("ReefBubbles", Vector3.new(2, 2, 2), Vector3.new(345, -20, 610), Color3.new(1, 1, 1), Enum.Material.SmoothPlastic, reef, false)
	bubbles.Transparency = 1
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = "ReefBubbles"
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Rate = 7
	emitter.Lifetime = NumberRange.new(1.2, 2.4)
	emitter.Speed = NumberRange.new(1, 3)
	emitter.Size = NumberSequence.new(0.2)
	emitter.Color = ColorSequence.new(REEF_LIGHT)
	emitter.Parent = bubbles
	play_ambient(reef, "ReefAmbience", Vector3.new(345, -10, 610), "WaterLap")
end

local function build_sky(wilds: Instance, templates: MapKit.TemplateMap)
	local sky = folder(wilds, "Skyreach")
	local problems = SkyLayout.validate()
	if #problems > 0 then
		warn("[wilds] sky plan failed: " .. table.concat(problems, "; "))
	end
	local dock = SkyLayout.dock()
	sign(sky, "SkySign", Vector3.new(dock.x, dock.top, dock.z - 20), "SKYREACH", GOLD)
	part(
		"SkyDock",
		Vector3.new(dock.w, 2, dock.d),
		Vector3.new(dock.x, dock.top - 1, dock.z),
		SKY_GRASS,
		Enum.Material.Grass,
		sky,
		true
	)
	part(
		"SkyDockStone",
		Vector3.new(dock.w, 4, dock.d),
		Vector3.new(dock.x, dock.top - 4, dock.z),
		ROCK_DARK,
		Enum.Material.Rock,
		sky,
		true
	)
	for _, island in SkyLayout.islands() do
		part(
			island.id,
			Vector3.new(island.w, 2.4, island.d),
			Vector3.new(island.x, island.top - 1.2, island.z),
			SKY_GRASS,
			Enum.Material.Grass,
			sky,
			true
		)
		part(
			island.id .. "Rock",
			Vector3.new(island.w * 0.8, 8, island.d * 0.8),
			Vector3.new(island.x, island.top - 6.2, island.z),
			ROCK_DARK,
			Enum.Material.Rock,
			sky,
			true
		)
	end
	for _, pine in SkyLayout.trees() do
		tree(sky, templates, "ForestTreeYoung", Vector3.new(pine.x, pine.top, pine.z), pine.size, true)
	end
	for _, bridge in SkyLayout.bridges() do
		part(
			bridge.id,
			Vector3.new(bridge.w, 1, bridge.d),
			Vector3.new(bridge.x, bridge.top - 0.5, bridge.z),
			SKY_GRASS,
			Enum.Material.Grass,
			sky,
			true
		)
	end
	sky_lift(sky, Vector3.new(0, 0.6, 580), Vector3.new(0, dock.top - 1, dock.z), "SkyLiftUp", "Ascend")
	sky_lift(sky, Vector3.new(0, dock.top - 0.4, 650), Vector3.new(0, 0, 580), "SkyLiftDown", "Return")
	play_ambient(sky, "SkyWind", Vector3.new(0, dock.top + 3, dock.z), "SkyWind")
end

local function build_cairn(wilds: Instance)
	local cairn = folder(wilds, "WayfarersCairn")
	local cairnX = 22
	local stones = {
		{ size = Vector3.new(12, 2, 11), y = 1 },
		{ size = Vector3.new(9, 2, 8), y = 3 },
		{ size = Vector3.new(6.5, 2, 6), y = 5 },
		{ size = Vector3.new(4.5, 2, 4.2), y = 7 },
		{ size = Vector3.new(2.6, 2, 2.6), y = 9 },
	}
	for index, spec in ipairs(stones) do
		local stone = part(
			string.format("CairnStone_%02d", index),
			spec.size,
			Vector3.new(cairnX, spec.y, 190),
			if index % 2 == 0 then STONE_LIGHT else STONE,
			Enum.Material.Rock,
			cairn,
			true
		)
		stone.CFrame = stone.CFrame * CFrame.Angles(0, math.rad(index * 23), 0)
	end
	part("CairnBeacon", Vector3.new(2.4, 4.5, 2.4), Vector3.new(cairnX, 12.3, 190), GOLD, Enum.Material.Neon, cairn, false)
	local light = Instance.new("PointLight")
	light.Range = 30
	light.Brightness = 1.4
	light.Color = GOLD
	light.Parent = cairn.CairnBeacon

	local board = part("CairnBoard", Vector3.new(10, 4, 0.5), Vector3.new(cairnX + 8, 5.2, 190), Color3.fromRGB(32, 38, 47), Enum.Material.Wood, cairn, false)
	board.CanCollide = false
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "CairnLabel"
	billboard.Size = UDim2.fromOffset(230, 72)
	billboard.StudsOffset = Vector3.new(0, 1.5, 0)
	billboard.MaxDistance = 260
	billboard.LightInfluence = 0
	billboard.Parent = board
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBold
	label.Text = "WAYFARER'S CAIRN\nNine biomes. Roam free."
	label.TextColor3 = GOLD
	label.TextSize = 12
	label.TextWrapped = true
	label.Parent = billboard
end

local function build_road_lanterns(wilds: Instance, templates: MapKit.TemplateMap)
	local lights = folder(wilds, "TrailLanterns")
	for index, z in ipairs({ 72, 112, 152, 192, 232, 272, 312 }) do
		local side = if index % 2 == 0 then 1 else -1
		local model = MapKit.place(lights, templates, {
			key = "Lantern",
			at = Vector3.new(side * 9, 0, z),
			yaw = math.rad(if side > 0 then -90 else 90),
			collide = false,
			target = 2.2,
		})
		if model then
			MapKit.glow(model, 16, Color3.fromRGB(255, 196, 112), GOLD)
		end
	end
end

local function build_edge_relief(wilds: Instance)
	local relief = folder(wilds, "EdgeCliffs")
	-- Visible rock ridges sit just inside the invisible hard limits, so the world ends
	-- in a readable mountain rim instead of an unexplained invisible wall.
	local ridgeZ = { 52, 92, 132, 172, 212, 252, 292, 332, 372, 412, 452, 492, 532, 572, 612, 652, 692 }
	for index, z in ipairs(ridgeZ) do
		local height = 14 + (index % 3) * 4
		part(
			string.format("WestRidge_%02d", index),
			Vector3.new(18, height, 36),
			Vector3.new(-471, height / 2, z),
			if index % 2 == 0 then STONE else ROCK_DARK,
			Enum.Material.Rock,
			relief,
			true
		)
		part(
			string.format("EastRidge_%02d", index),
			Vector3.new(18, height + 2, 36),
			Vector3.new(471, (height + 2) / 2, z),
			if index % 2 == 0 then ROCK_DARK else STONE,
			Enum.Material.Rock,
			relief,
			true
		)
	end
	for index, x in ipairs({ -420, -336, -252, -168, -84, 0, 84, 168, 252, 336, 420 }) do
		local height = 15 + (index % 4) * 3
		part(
			string.format("NorthRidge_%02d", index),
			Vector3.new(38, height, 18),
			Vector3.new(x, height / 2, 710),
			if index % 2 == 0 then STONE_LIGHT else STONE,
			Enum.Material.Rock,
			relief,
			true
		)
	end
	-- South shoulder: the quarry wall closes the middle; these close the open flanks.
	part("SouthRidgeWest", Vector3.new(188, 13, 18), Vector3.new(-132, 6.5, 41), ROCK_DARK, Enum.Material.Rock, relief, true)
	part("SouthRidgeEast", Vector3.new(188, 13, 18), Vector3.new(132, 6.5, 41), ROCK_DARK, Enum.Material.Rock, relief, true)
	part("SouthRidgeFarWest", Vector3.new(240, 13, 18), Vector3.new(-360, 6.5, 41), ROCK_DARK, Enum.Material.Rock, relief, true)
	part("SouthRidgeFarEast", Vector3.new(240, 13, 18), Vector3.new(360, 6.5, 41), ROCK_DARK, Enum.Material.Rock, relief, true)
end

local function build_edge_guard(wilds: Instance)
	local guard = folder(wilds, "EdgeGuard")
	-- Invisible hard limits keep roving players on the ground plane. The south limit is
	-- split so the quarry trail still passes through x = -10..10.
	local walls = {
		part("NorthEdge", Vector3.new(960, 30, 3), Vector3.new(0, 15, 713), ROCK_DARK, Enum.Material.Rock, guard, true),
		part("SouthEdgeWest", Vector3.new(230, 30, 3), Vector3.new(-125, 15, 37), ROCK_DARK, Enum.Material.Rock, guard, true),
		part("SouthEdgeEast", Vector3.new(230, 30, 3), Vector3.new(125, 15, 37), ROCK_DARK, Enum.Material.Rock, guard, true),
		part("SouthEdgeFarWest", Vector3.new(240, 30, 3), Vector3.new(-360, 15, 37), ROCK_DARK, Enum.Material.Rock, guard, true),
		part("SouthEdgeFarEast", Vector3.new(240, 30, 3), Vector3.new(360, 15, 37), ROCK_DARK, Enum.Material.Rock, guard, true),
		part("WestEdge", Vector3.new(3, 30, 720), Vector3.new(-478, 15, 360), ROCK_DARK, Enum.Material.Rock, guard, true),
		part("EastEdge", Vector3.new(3, 30, 720), Vector3.new(478, 15, 360), ROCK_DARK, Enum.Material.Rock, guard, true),
	}
	for _, wall in walls do
		wall.Transparency = 1
		wall.CanQuery = false
	end
end

function build(parent: Instance, templates: MapKit.TemplateMap): Build
	local wilds = Instance.new("Folder")
	wilds.Name = "VerdantWilds"
	wilds:SetAttribute("TerritoryId", "quarry")
	wilds:SetAttribute("TerritoryName", "Verdant Wilds")
	wilds:SetAttribute("BiomeCount", 9)
	wilds:SetAttribute("FrontierSizeX", 960)
	wilds:SetAttribute("FrontierSizeZ", 720)
	wilds:SetAttribute("TravelModes", "land,water,sky")
	wilds.Parent = parent

	local layout_problems = WildsLayout.validate()
	if #layout_problems > 0 then
		warn("[wilds] route plan failed: " .. table.concat(layout_problems, "; "))
	end

	build_ground(wilds)
	build_paths(wilds)
	build_meadow(wilds, templates)
	build_pines(wilds, templates)
	build_lake(wilds, templates)
	build_canyon(wilds)
	build_frost(wilds, templates)
	build_ashen(wilds)
	build_mossback(wilds, templates)
	build_reef(wilds)
	build_sky(wilds, templates)
	build_cairn(wilds)
	build_road_lanterns(wilds, templates)
	-- One ambient anchor per outdoor biome. Pines, Lake and Mossback used to be silent
	-- despite having signs and landmarks; these beds make the whole walk audible.
	play_ambient(wilds, "MeadowBirds", Vector3.new(0, 1, 100), "ForestBirds")
	play_ambient(wilds, "PineBirds", Vector3.new(-150, 1, 160), "ForestBirds")
	play_ambient(wilds, "LakeWater", Vector3.new(144, 1, 166), "WaterLap")
	play_ambient(wilds, "CanyonWind", Vector3.new(0, 1, 270), "CanyonWind")
	play_ambient(wilds, "FrostWind", Vector3.new(-135, 1, 295), "FrostWind")
	play_ambient(wilds, "MossbackWind", Vector3.new(-330, 1, 590), "CanyonWind")
	build_edge_relief(wilds)
	build_edge_guard(wilds)

	local veins = {
		Vector3.new(18, 0, 76),
		Vector3.new(-140, 0, 136),
		Vector3.new(66, 0, 110),
		Vector3.new(22, 0, 252),
		Vector3.new(-150, 0, 272),
		Vector3.new(72, 0, 220),
		Vector3.new(58, 0, 430),
		Vector3.new(-62, 0, 540),
		Vector3.new(-300, 0, 620),
		Vector3.new(-360, 0, 540),
		Vector3.new(300, -20, 570),
		Vector3.new(390, -20, 640),
	}
	-- The sky seams and their island surface heights live in SkyLayout, not in a second
	-- literal list here. That keeps the vein, pine and bridge plan on one source.
	for _, vein in SkyLayout.veins() do
		table.insert(veins, Vector3.new(vein.x, vein.top, vein.z))
	end
	return {
		folder = wilds,
		biomes = { "Gateway Meadow", "Whispering Pines", "Sunken Lake", "Redstone Canyon", "Frost Ridge", "Ashen Reach", "Mossback Highlands", "Glasswater Deeps", "Skyreach" },
		veins = veins,
	}
end

return { build = build }
