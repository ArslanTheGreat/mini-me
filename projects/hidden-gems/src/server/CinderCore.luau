--!strict
-- Cinder Descent: the three-tier deep expedition beneath the Atlas.
--
-- The three chambers are deliberately separated by lift pads rather than a single
-- unbroken fall: Ember Shelf, Glasswater Grotto and the Molten Abyssal Core. That keeps
-- the descent readable on mobile, gives each tier its own silhouette, and lets the server
-- own every transition. No new uploaded asset is needed; the map is primitives plus the
-- existing CC0 kit.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local MapKit = require(script.Parent:WaitForChild("MapKit"))
local Deepworks = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Deepworks"))

export type Lift = {
	fromTier: string,
	toTier: string,
	at: Vector3,
	label: string,
}

export type Build = {
	folder: Folder,
	spawns: { [string]: Vector3 },
	veins: { Vector3 },
	anchors: { BasePart },
	lifts: { Lift },
	returnPad: Vector3,
	boss: Model,
	heatZones: { BasePart },
}

local BASE = Deepworks.base()
local ORIGIN = Vector3.new(BASE.x, BASE.y, BASE.z)
local EMBER = Color3.fromRGB(255, 154, 82)
local EMBER_DARK = Color3.fromRGB(92, 52, 38)
local EMBER_LIGHT = Color3.fromRGB(255, 208, 132)
local BASALT = Color3.fromRGB(48, 44, 48)
local BASALT_LIGHT = Color3.fromRGB(75, 67, 70)
local GLASS = Color3.fromRGB(92, 238, 224)
local GLASS_DARK = Color3.fromRGB(16, 62, 68)
local MOSS = Color3.fromRGB(58, 112, 92)
local MAGMA = Color3.fromRGB(255, 88, 46)
local MAGMA_LIGHT = Color3.fromRGB(255, 182, 82)
local VOID = Color3.fromRGB(22, 18, 26)

local function v(at: Deepworks.Vec): Vector3
	return Vector3.new(at.x, at.y, at.z)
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

local function light(parent: BasePart, color: Color3, range: number, brightness: number, shadows: boolean?): PointLight
	local item = Instance.new("PointLight")
	item.Color = color
	item.Range = range
	item.Brightness = brightness
	item.Shadows = shadows == true
	item.Parent = parent
	return item
end

local function label(parent: BasePart, text: string, color: Color3, width: number?): BillboardGui
	local billboard = Instance.new("BillboardGui")
	billboard.Name = parent.Name .. "Sign"
	billboard.Size = UDim2.fromOffset(width or 230, 58)
	billboard.StudsOffset = Vector3.new(0, 4, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 260
	billboard.LightInfluence = 0
	billboard.Parent = parent

	local textLabel = Instance.new("TextLabel")
	textLabel.BackgroundTransparency = 1
	textLabel.Size = UDim2.fromScale(1, 1)
	textLabel.Font = Enum.Font.GothamBold
	textLabel.Text = text
	textLabel.TextColor3 = color
	textLabel.TextScaled = true
	textLabel.TextStrokeTransparency = 0.35
	textLabel.Parent = billboard
	return billboard
end

local function shell(parent: Instance, tier: Deepworks.Tier, dark: Color3, mid: Color3)
	local size = tier.radius * 2 + 20
	local shellFolder = folder(parent, "Shell")
	part("Floor", Vector3.new(size, 2, size), v(tier.landmark) - Vector3.new(0, 1, 0), dark, Enum.Material.Slate, shellFolder)
	part("Ceiling", Vector3.new(size + 4, 4, size + 4), v(tier.landmark) + Vector3.new(0, 34, 0), dark, Enum.Material.Rock, shellFolder)
	part("NorthWall", Vector3.new(size + 4, 38, 4), v(tier.landmark) + Vector3.new(0, 17, -size / 2), mid, Enum.Material.Rock, shellFolder)
	part("SouthWall", Vector3.new(size + 4, 38, 4), v(tier.landmark) + Vector3.new(0, 17, size / 2), mid, Enum.Material.Rock, shellFolder)
	part("WestWall", Vector3.new(4, 38, size), v(tier.landmark) + Vector3.new(-size / 2, 17, 0), mid, Enum.Material.Rock, shellFolder)
	part("EastWall", Vector3.new(4, 38, size), v(tier.landmark) + Vector3.new(size / 2, 17, 0), mid, Enum.Material.Rock, shellFolder)

	-- Broken ribs break the box silhouette and read as a natural chamber.
	for index = 1, 10 do
		local angle = index / 10 * math.pi * 2
		local radius = tier.radius - 8
		local height = 8 + (index % 4) * 4
		local rib = part(
			string.format("Rib_%02d", index),
			Vector3.new(5 + index % 3, height, 8 + index % 2),
			v(tier.landmark) + Vector3.new(math.cos(angle) * radius, height / 2, math.sin(angle) * radius),
			if index % 2 == 0 then mid else dark,
			Enum.Material.Rock,
			shellFolder,
			-- Broken ribs are silhouette, not an invisible maze: keep them out of both
			-- collision and the mining line-of-sight query.
			false
		)
		rib.CFrame = rib.CFrame * CFrame.Angles(0, -angle, math.rad((index % 3 - 1) * 5))
	end
end

local function crystals(parent: Instance, tier: Deepworks.Tier, color: Color3)
	local gallery = folder(parent, "CrystalGallery")
	for index, at in tier.veinSpots do
		local scale = 0.7 + (index % 3) * 0.2
		local crystal = MapKit.crystal(gallery, string.format("TierCrystal_%02d", index), v(at), color, scale, index <= 2, 5)
		crystal:SetAttribute("DeepTier", tier.id)
	end
end

local function ember_landmarks(parent: Instance, tier: Deepworks.Tier)
	local landmark = folder(parent, "EmberShelf")
	local center = v(tier.landmark)
	-- A quarry crane silhouette: two posts, a boom and a hanging basket.
	part("CranePostWest", Vector3.new(2.2, 17, 2.2), center + Vector3.new(-15, 8.5, -10), EMBER_DARK, Enum.Material.Metal, landmark)
	part("CranePostEast", Vector3.new(2.2, 17, 2.2), center + Vector3.new(15, 8.5, -10), EMBER_DARK, Enum.Material.Metal, landmark)
	part("CraneBoom", Vector3.new(34, 1.5, 1.5), center + Vector3.new(0, 17, -10), EMBER, Enum.Material.Metal, landmark)
	part("CraneCable", Vector3.new(0.4, 10, 0.4), center + Vector3.new(8, 11, -10), EMBER_LIGHT, Enum.Material.Metal, landmark, false)
	part("CraneBasket", Vector3.new(5, 2.4, 4), center + Vector3.new(8, 5.6, -10), EMBER_LIGHT, Enum.Material.Metal, landmark)

	-- Rope bridge over a shallow ornamental cut; the floor remains below, so a miss
	-- is a stumble rather than an untelegraphed void.
	part("BridgeNorth", Vector3.new(8, 0.7, 28), center + Vector3.new(0, 1.2, -30), Color3.fromRGB(95, 66, 46), Enum.Material.WoodPlanks, landmark)
	for index = 1, 6 do
		part(
			string.format("BridgeRope_%02d", index),
			Vector3.new(0.35, 4, 0.35),
			center + Vector3.new(if index % 2 == 0 then 4 else -4, 3.2, -42 + index * 4),
			EMBER_LIGHT,
			Enum.Material.Fabric,
			landmark,
			false
		)
	end

	local brazier = part("ShelfBeacon", Vector3.new(3, 7, 3), center + Vector3.new(0, 3.5, 18), EMBER_LIGHT, Enum.Material.Neon, landmark, false)
	light(brazier, EMBER, 34, 2.1, true)
	label(brazier, "EMBER SHELF", EMBER_LIGHT)
end

local function grotto_landmarks(parent: Instance, tier: Deepworks.Tier)
	local landmark = folder(parent, "GlasswaterGrotto")
	local center = v(tier.landmark)
	local pool = part("StillPool", Vector3.new(54, 0.35, 38), center + Vector3.new(-2, 0.2, 0), Color3.fromRGB(52, 210, 210), Enum.Material.Neon, landmark, false)
	pool.Transparency = 0.28
	light(pool, GLASS, 36, 1.3)

	-- A narrow squeeze: two fins leave a 10-stud walking channel through the chamber.
	part("SqueezeFinNorth", Vector3.new(64, 22, 5), center + Vector3.new(-18, 11, -16), GLASS_DARK, Enum.Material.Rock, landmark)
	part("SqueezeFinSouth", Vector3.new(64, 22, 5), center + Vector3.new(18, 11, 16), GLASS_DARK, Enum.Material.Rock, landmark)
	part("SqueezeLintel", Vector3.new(42, 4, 8), center + Vector3.new(0, 18, 0), MOSS, Enum.Material.Rock, landmark)

	for index, at in ipairs({
		center + Vector3.new(-32, 1.4, 22),
		center + Vector3.new(-18, 0.8, 27),
		center + Vector3.new(28, 1.2, -22),
		center + Vector3.new(38, 0.8, -8),
		center + Vector3.new(-42, 1.4, -20),
	}) do
		local stem = part(string.format("MushroomStem_%02d", index), Vector3.new(1.2, 4 + index % 2, 1.2), at, Color3.fromRGB(196, 218, 198), Enum.Material.SmoothPlastic, landmark)
		local cap = part(string.format("MushroomCap_%02d", index), Vector3.new(5 + index % 3, 0.8, 5 + index % 2), at + Vector3.new(0, 2.4 + index % 2, 0), GLASS, Enum.Material.Neon, landmark, false)
		cap.Transparency = 0.18
		light(cap, GLASS, 14, 0.55)
		stem:SetAttribute("GrottoMushroom", true)
	end

	local heart = part("GrottoHeart", Vector3.new(2.8, 8, 2.8), center + Vector3.new(0, 8, -2), Color3.fromRGB(174, 255, 238), Enum.Material.Neon, landmark, false)
	light(heart, GLASS, 44, 2.2, true)
	label(heart, "GLASSWATER GROTTO", Color3.fromRGB(172, 255, 240))
end

local function core_landmarks(parent: Instance, tier: Deepworks.Tier)
	local landmark = folder(parent, "MoltenCore")
	local center = v(tier.landmark)
	-- Magma fissures are non-collidable Neon so they read as heat, not a floor hole.
	for index, spec in ipairs({
		{ x = -34, z = -22, w = 24, d = 4, r = 18 },
		{ x = 30, z = -28, w = 20, d = 4, r = -24 },
		{ x = 0, z = 30, w = 4, d = 22, r = 8 },
		{ x = -42, z = 16, w = 22, d = 3, r = -8 },
	}) do
		local fissure = part(
			string.format("MagmaFissure_%02d", index),
			Vector3.new(spec.w, 0.2, spec.d),
			center + Vector3.new(spec.x, 0.18, spec.z),
			if index % 2 == 0 then MAGMA else MAGMA_LIGHT,
			Enum.Material.Neon,
			landmark,
			false
		)
		fissure.Transparency = 0.12
		fissure:SetAttribute("HeatHazard", true)
		fissure.CFrame = fissure.CFrame * CFrame.Angles(0, math.rad(spec.r), 0)
		light(fissure, MAGMA, 20, 0.8)
	end

	local geode = part("GeodeHeart", Vector3.new(9, 12, 9), center + Vector3.new(0, 6, -18), Color3.fromRGB(255, 112, 156), Enum.Material.Glass, landmark, false)
	geode.CFrame = geode.CFrame * CFrame.Angles(0, math.rad(45), math.rad(12))
	light(geode, Color3.fromRGB(255, 108, 142), 38, 2.2, true)
	label(geode, "MOLTEN ABYSSAL CORE", MAGMA_LIGHT)
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		MapKit.crystal(
			landmark,
			string.format("GeodeShard_%02d", index),
			center + Vector3.new(math.cos(angle) * 11, 0, -18 + math.sin(angle) * 11),
			if index % 2 == 0 then MAGMA else MAGMA_LIGHT,
			0.55,
			false,
			3
		)
	end
end

local function build_lift(parent: Instance, lift: Lift, accent: Color3)
	local model = Instance.new("Model")
	model.Name = "DeepLift_" .. lift.fromTier .. "_" .. lift.toTier
	model:SetAttribute("FromTier", lift.fromTier)
	model:SetAttribute("ToTier", lift.toTier)
	model.Parent = parent

	local pad = part("LiftPad", Vector3.new(9, 0.6, 9), lift.at + Vector3.new(0, 0.3, 0), accent, Enum.Material.Neon, model)
	pad.Transparency = 0.16
	local ring = part("LiftRing", Vector3.new(11, 0.3, 11), lift.at + Vector3.new(0, 0.66, 0), accent, Enum.Material.Neon, model, false)
	ring.Transparency = 0.2
	MapKit.arch(model, "LiftArch", lift.at, 0, 13, 10, Color3.fromRGB(52, 48, 54))
	local marker = part("LiftMarker", Vector3.new(1.2, 4.6, 1.2), lift.at + Vector3.new(0, 3, 0), accent, Enum.Material.Neon, model, false)
	light(marker, accent, 20, 1.6)
	label(marker, lift.label, accent, 250)
	return model
end

local function build_warden(parent: Instance, tier: Deepworks.Tier): Model
	local model = Instance.new("Model")
	model.Name = "AbyssalWarden"
	model:SetAttribute("Boss", true)
	model:SetAttribute("Dormant", true)
	model:SetAttribute("DeepTier", tier.id)
	model.Parent = parent
	local center = v(tier.landmark) + Vector3.new(0, 0, -4)
	local body = part("Torso", Vector3.new(15, 18, 10), center + Vector3.new(0, 16, 0), BASALT, Enum.Material.Rock, model)
	local chest = part("MagmaChest", Vector3.new(8, 7, 1.4), center + Vector3.new(0, 18, 5.2), MAGMA, Enum.Material.Neon, model, false)
	light(chest, MAGMA, 22, 1.6)
	local head = part("Head", Vector3.new(9, 7, 8), center + Vector3.new(0, 29, 0), BASALT_LIGHT, Enum.Material.Rock, model)
	part("EyeLeft", Vector3.new(1.2, 1.2, 0.8), center + Vector3.new(-2.4, 30, 4), MAGMA_LIGHT, Enum.Material.Neon, model, false)
	part("EyeRight", Vector3.new(1.2, 1.2, 0.8), center + Vector3.new(2.4, 30, 4), MAGMA_LIGHT, Enum.Material.Neon, model, false)
	local armLeft = part("ArmLeft", Vector3.new(4.5, 18, 4.5), center + Vector3.new(-11, 15, 0), BASALT, Enum.Material.Rock, model)
	local armRight = part("ArmRight", Vector3.new(4.5, 18, 4.5), center + Vector3.new(11, 15, 0), BASALT, Enum.Material.Rock, model)
	local legLeft = part("LegLeft", Vector3.new(5, 14, 5), center + Vector3.new(-4.5, 4, 0), BASALT, Enum.Material.Rock, model)
	local legRight = part("LegRight", Vector3.new(5, 14, 5), center + Vector3.new(4.5, 4, 0), BASALT, Enum.Material.Rock, model)
	model.PrimaryPart = body
	for _, item in { body, head, armLeft, armRight, legLeft, legRight } do
		item.CFrame = item.CFrame * CFrame.Angles(0, math.rad(-8), 0)
	end
	return model
end

local function build_tier(parent: Instance, tier: Deepworks.Tier): (Folder, Vector3)
	local tierFolder = folder(parent, (tier.name:gsub(" ", "")))
	tierFolder:SetAttribute("DeepTier", tier.id)
	tierFolder:SetAttribute("DepthY", tier.y)
	tierFolder:SetAttribute("Biome", tier.subtitle)

	if tier.id == "ember" then
		shell(tierFolder, tier, EMBER_DARK, BASALT)
		crystals(tierFolder, tier, EMBER_LIGHT)
		ember_landmarks(tierFolder, tier)
	elseif tier.id == "grotto" then
		shell(tierFolder, tier, GLASS_DARK, MOSS)
		crystals(tierFolder, tier, GLASS)
		grotto_landmarks(tierFolder, tier)
	else
		shell(tierFolder, tier, VOID, BASALT)
		crystals(tierFolder, tier, MAGMA)
		core_landmarks(tierFolder, tier)
	end
	return tierFolder, v(tier.landmark) + Vector3.new(0, 4, 22)
end

function build(parent: Instance): Build
	local descent = Instance.new("Folder")
	descent.Name = "CinderDescent"
	descent:SetAttribute("Deepworks", true)
	descent:SetAttribute("TierCount", #Deepworks.tiers())
	descent.Parent = parent

	local spawns: { [string]: Vector3 } = {}
	local veins: { Vector3 } = {}
	local anchors: { BasePart } = {}
	local heatZones: { BasePart } = {}

	for _, tier in Deepworks.tiers() do
		local tierFolder, spawn = build_tier(descent, tier)
		spawns[tier.id] = spawn
		for _, at in tier.veinSpots do
			table.insert(veins, v(at))
		end
		for index, at in tier.anchors do
			local anchor = part(
				string.format("GrappleAnchor_%s_%02d", tier.id, index),
				Vector3.new(2.4, 2.4, 2.4),
				v(at),
				if tier.id == "core" then MAGMA_LIGHT elseif tier.id == "grotto" then GLASS else EMBER,
				Enum.Material.Neon,
				tierFolder,
				false
			)
			anchor:SetAttribute("GrappleAnchor", true)
			anchor:SetAttribute("DeepTier", tier.id)
			anchor.Shape = Enum.PartType.Ball
			light(anchor, anchor.Color, 12, 0.8)
			table.insert(anchors, anchor)
		end
	end

	-- Every lift position is explicit; the server's prompt validation reads this list.
	local lifts: { Lift } = {
		{ fromTier = "ember", toTier = "grotto", at = Vector3.new(ORIGIN.X + 58, -40, ORIGIN.Z + 58), label = "DESCEND · GLASSWATER" },
		{ fromTier = "grotto", toTier = "ember", at = Vector3.new(ORIGIN.X - 58, -300, ORIGIN.Z + 58), label = "RETURN · EMBER SHELF" },
		{ fromTier = "grotto", toTier = "core", at = Vector3.new(ORIGIN.X + 58, -300, ORIGIN.Z + 58), label = "DESCEND · ABYSSAL CORE" },
		{ fromTier = "core", toTier = "grotto", at = Vector3.new(ORIGIN.X - 58, -800, ORIGIN.Z + 58), label = "RETURN · GLASSWATER" },
	}
	local liftFolder = folder(descent, "Lifts")
	for _, lift in lifts do
		build_lift(liftFolder, lift, if lift.toTier == "core" then MAGMA_LIGHT elseif lift.toTier == "grotto" then GLASS else EMBER)
	end

	local returnPad = Vector3.new(ORIGIN.X - 58, -40, ORIGIN.Z + 58)
	local returnModel = build_lift(liftFolder, {
		fromTier = "ember",
		toTier = "surface",
		at = returnPad,
		label = "RETURN · VERDANT REACH",
	}, EMBER)
	returnModel.Name = "SurfaceReturnLift"

	local bossFolder = folder(descent, "WardenArena")
	local boss = build_warden(bossFolder, Deepworks.require("core"))
	for _, item in boss:GetDescendants() do
		if item:IsA("BasePart") then
			item.Anchored = true
			item.CanCollide = true
		end
	end
	local arena = part("ArenaRing", Vector3.new(34, 0.4, 34), v(Deepworks.require("core").landmark) + Vector3.new(0, 0.25, -4), MAGMA, Enum.Material.Neon, bossFolder, false)
	arena.Transparency = 0.55
	arena:SetAttribute("WardenArena", true)

	for _, item in descent:GetDescendants() do
		if item:IsA("BasePart") and item:GetAttribute("HeatHazard") == true then
			table.insert(heatZones, item)
		end
	end

	local liftPromptFolder = folder(descent, "LiftAnchors")
	for _, lift in lifts do
		local marker = part("PromptMarker", Vector3.new(1, 1, 1), lift.at + Vector3.new(0, 1, 0), Color3.new(1, 1, 1), Enum.Material.SmoothPlastic, liftPromptFolder, false)
		marker.Transparency = 1
		marker:SetAttribute("DeepLiftFrom", lift.fromTier)
		marker:SetAttribute("DeepLiftTo", lift.toTier)
	end
	local returnMarker = part("SurfaceReturnMarker", Vector3.new(1, 1, 1), returnPad + Vector3.new(0, 1, 0), Color3.new(1, 1, 1), Enum.Material.SmoothPlastic, liftPromptFolder, false)
	returnMarker.Transparency = 1
	returnMarker:SetAttribute("DeepLiftFrom", "ember")
	returnMarker:SetAttribute("DeepLiftTo", "surface")

	return {
		folder = descent,
		spawns = spawns,
		veins = veins,
		anchors = anchors,
		lifts = lifts,
		returnPad = returnPad,
		boss = boss,
		heatZones = heatZones,
	}
end

return { build = build }
