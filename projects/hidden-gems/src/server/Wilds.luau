--!strict
-- v57 biome-scene library. The v54 connected 960 x 720 frontier is retired:
-- Archipelago.build mounts these same handcrafted scenes on seven separate islands.
-- Only the builders are exported; the old connected-world build path is gone.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MapKit = require(script.Parent:WaitForChild("MapKit"))
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local WildsLayout = require(Shared:WaitForChild("WildsLayout"))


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

return {
	-- v57 reuses these v54 handcrafted biome scenes on separate islands. Each builder
	-- still owns its furniture and landmarks; the archipelago supplies the land, sea
	-- and sky around them.
	builders = {
		meadow = build_meadow,
		pines = build_pines,
		lake = build_lake,
		canyon = function(parent: Instance, _templates: MapKit.TemplateMap)
			build_canyon(parent)
		end,
		frost = build_frost,
		ashen = function(parent: Instance, _templates: MapKit.TemplateMap)
			build_ashen(parent)
		end,
		mossback = build_mossback,
	},
}
