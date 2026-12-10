--!strict
-- v57 Glasswater Archipelago. Seven full-size biome islands ring the quarry hub,
-- separated by open ocean. Skyreach is a large floating island above the hub. The
-- v54 handcrafted biome scenes are mounted, scaled and recentred on their islands;
-- this module supplies the land, beaches, docks, ferries, reef, sky and lighting.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")

local MapKit = require(script.Parent:WaitForChild("MapKit"))
local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Layout = require(Shared:WaitForChild("ArchipelagoLayout"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local Wilds = require(script.Parent:WaitForChild("Wilds"))
local FloorDress = require(script.Parent:WaitForChild("FloorDress"))

export type Build = {
	folder: Folder,
	veins: { Vector3 },
	biomes: { string },
}

type BuilderMap = { [string]: (Instance, MapKit.TemplateMap) -> () }
type WildsModule = { builders: BuilderMap }
local builders = (Wilds :: any).builders :: BuilderMap

local MEADOW = Color3.fromRGB(73, 126, 77)
local MEADOW_LIGHT = Color3.fromRGB(100, 156, 92)
local PINE = Color3.fromRGB(42, 84, 62)
local MOSS = Color3.fromRGB(74, 132, 90)
local SAND = Color3.fromRGB(196, 170, 118)
local SAND_WET = Color3.fromRGB(154, 132, 92)
local ROCK = Color3.fromRGB(94, 92, 84)
local ROCK_DARK = Color3.fromRGB(54, 56, 58)
local SNOW = Color3.fromRGB(218, 231, 238)
local CANYON = Color3.fromRGB(146, 76, 58)
local ASHEN = Color3.fromRGB(119, 77, 68)
local SKY_GRASS = Color3.fromRGB(118, 196, 126)
local WOOD = Color3.fromRGB(102, 77, 53)
local WOOD_DARK = Color3.fromRGB(70, 52, 36)
local GOLD = Color3.fromRGB(255, 205, 116)
local CYAN = Color3.fromRGB(102, 238, 218)
local WHITE = Color3.fromRGB(244, 252, 255)
local REEF = Color3.fromRGB(56, 154, 168)
local REEF_LIGHT = Color3.fromRGB(116, 244, 224)
local FLOWER_PINK = Color3.fromRGB(246, 142, 190)

-- Each biome ends in its own colour, so a player on foot can tell the zones apart at the
-- shoreline instead of seeing one shared sand ring on every island.
local RIM_TONE: { [string]: Color3 } = {
	meadow = SAND,
	pines = Color3.fromRGB(176, 156, 108),
	lake = Color3.fromRGB(206, 186, 134),
	canyon = Color3.fromRGB(178, 96, 72),
	frost = Color3.fromRGB(226, 238, 244),
	ashen = Color3.fromRGB(138, 92, 82),
	mossback = Color3.fromRGB(186, 168, 116),
}
local TAPERED = Enum.RollOffMode.InverseTapered

local CONTENT_ORIGIN: { [string]: Vector3 } = {
	meadow = Vector3.new(0, 0, 100),
	pines = Vector3.new(-150, 0, 160),
	lake = Vector3.new(144, 0, 166),
	canyon = Vector3.new(0, 0, 270),
	frost = Vector3.new(-135, 0, 295),
	ashen = Vector3.new(0, 0, 500),
	mossback = Vector3.new(-330, 0, 590),
}

local FLOOR_COLOR: { [string]: Color3 } = {
	meadow = MEADOW_LIGHT,
	pines = PINE,
	lake = MEADOW,
	canyon = CANYON,
	frost = SNOW,
	ashen = ASHEN,
	mossback = MOSS,
}

local FLOOR_MATERIAL: { [string]: Enum.Material } = {
	meadow = Enum.Material.Grass,
	pines = Enum.Material.Grass,
	lake = Enum.Material.Grass,
	canyon = Enum.Material.Sandstone,
	frost = Enum.Material.Snow,
	ashen = Enum.Material.Basalt,
	mossback = Enum.Material.Grass,
}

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

local function billboard(parent: BasePart, title: string, subtitle: string, color: Color3, distance: number?): ()
	local gui = Instance.new("BillboardGui")
	gui.Name = "ArchipelagoLabel"
	gui.Size = UDim2.fromOffset(320, 92)
	gui.StudsOffset = Vector3.new(0, 2.8, 0)
	gui.AlwaysOnTop = false
	gui.MaxDistance = distance or 260
	gui.LightInfluence = 0.1
	gui.Parent = parent

	local main = Instance.new("TextLabel")
	main.BackgroundTransparency = 1
	main.Size = UDim2.fromScale(1, 0.58)
	main.Font = Enum.Font.GothamBlack
	main.Text = title
	main.TextColor3 = color
	main.TextScaled = true
	main.TextStrokeTransparency = 0.35
	main.Parent = gui

	local sub = Instance.new("TextLabel")
	sub.BackgroundTransparency = 1
	sub.Position = UDim2.fromScale(0, 0.58)
	sub.Size = UDim2.fromScale(1, 0.36)
	sub.Font = Enum.Font.GothamBold
	sub.Text = subtitle
	sub.TextColor3 = Color3.fromRGB(218, 232, 238)
	sub.TextScaled = true
	sub.Parent = gui
end

local function sign_board(
	parent: Instance,
	name: string,
	at: Vector3,
	title: string,
	subtitle: string,
	color: Color3
): BasePart
	local post = part(name .. "Post", Vector3.new(1.2, 6, 1.2), at + Vector3.new(0, 3, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
	local board = part(
		name .. "Board",
		Vector3.new(18, 4.2, 0.6),
		at + Vector3.new(0, 6.3, 0),
		Color3.fromRGB(30, 36, 44),
		Enum.Material.Wood,
		parent,
		false
	)
	board.CanCollide = false
	billboard(board, title, subtitle, color)
	-- Lift the label clear of the board. At the default offset the lower line sat
	-- behind the board when the sign was seen from the water.
	local label = board:FindFirstChild("ArchipelagoLabel")
	if label and label:IsA("BillboardGui") then
		label.StudsOffset = Vector3.new(0, 5.2, 0)
	end
	local light = Instance.new("PointLight")
	light.Range = 16
	light.Brightness = 0.7
	light.Color = color
	light.Parent = board
	return post
end

local function outpost_marker(
	parent: Instance,
	at: Vector3,
	title: string,
	subtitle: string,
	color: Color3
): ()
	local post = part("OutpostPost", Vector3.new(1.3, 8, 1.3), at + Vector3.new(0, 3.6, 0), WOOD_DARK, Enum.Material.Wood, parent, true)
	local cap = part("OutpostLamp", Vector3.new(1.6, 1.6, 1.6), at + Vector3.new(0, 8, 0), color, Enum.Material.Neon, parent, false)
	local light = Instance.new("PointLight")
	light.Range = 22
	light.Brightness = 1.4
	light.Color = color
	light.Parent = cap
	billboard(cap, title, subtitle, color, 220)
end

local function ambient(parent: Instance, name: string, at: Vector3, cue: string): ()
	local anchor = part(name, Vector3.new(1, 1, 1), at, Color3.new(1, 1, 1), Enum.Material.SmoothPlastic, parent, false)
	anchor.Transparency = 1
	anchor.CanCollide = false
	anchor.CanQuery = false
	local ok, sound = pcall(Sfx.make, SoundAssets, anchor, cue, function()
		return Instance.new("Sound")
	end, TAPERED)
	if ok and sound then
		sound:Play()
	else
		warn(string.format("[archipelago] ambient cue %s unavailable: %s", cue, tostring(sound)))
	end
end

local function lift(
	parent: Instance,
	at: Vector3,
	target: Vector3,
	name: string,
	action: string,
	hint: string
): ()
	local pad = part(name, Vector3.new(9, 0.7, 9), at, CYAN, Enum.Material.Neon, parent, true)
	pad.Transparency = 0.18
	local beam = part(name .. "Beam", Vector3.new(1.4, 22, 1.4), at + Vector3.new(0, 11, 0), CYAN, Enum.Material.Neon, parent, false)
	beam.Transparency = 0.6
	local light = Instance.new("PointLight")
	light.Range = 30
	light.Brightness = 1.5
	light.Color = CYAN
	light.Parent = beam
	local gui = Instance.new("BillboardGui")
	gui.Name = name .. "Label"
	gui.Size = UDim2.fromOffset(280, 54)
	gui.StudsOffset = Vector3.new(0, 4, 0)
	gui.AlwaysOnTop = false
	gui.MaxDistance = 180
	gui.Parent = pad
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBlack
	label.Text = hint
	label.TextColor3 = CYAN
	label.TextScaled = true
	label.TextStrokeTransparency = 0.35
	label.Parent = gui

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = name .. "Prompt"
	prompt.ActionText = action
	prompt.ObjectText = "Skyreach"
	prompt.HoldDuration = 0.45
	prompt.MaxActivationDistance = 16
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt.Triggered:Connect(function(player: Player)
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if not character or not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 20 then
			return
		end
		character:PivotTo(CFrame.new(target + Vector3.new(0, 3, 0)))
		local ok, sound = pcall(Sfx.make, SoundAssets, pad, "SkyLift", function()
			return Instance.new("Sound")
		end, TAPERED)
		if ok and sound then
			sound:Play()
		end
	end)
end

-- ------------------------------------------------------------------- land

local function build_base(
	parent: Instance,
	id: string,
	name: string,
	x: number,
	z: number,
	radius: number,
	top: number,
	color: Color3,
	material: Enum.Material,
	sky: boolean
): Folder
	local island = folder(parent, "Island_" .. id)
	island:SetAttribute("IslandId", id)
	island:SetAttribute("IslandName", name)
	island:SetAttribute("Radius", radius)
	island:SetAttribute("TopY", top)
	island:SetAttribute("SkyIsland", sky)
	island:SetAttribute("Biome", name)

	local surface = disc(id .. "_Surface", radius, 2.2, Vector3.new(x, top - 1.1, z), color, material, island, true)
	surface.Name = id .. "_Surface"

	-- Layered ground: tone patches break the one-colour disc, and a soft sand rim fades
	-- the grass into the beach so the biome edge reads from standing height. Both are
	-- flat and non-colliding, so the walk surface stays exactly the disc above.
	local dress = folder(island, "GroundDress")
	local dockAt = Layout.dock(id)
	local dressAvoid: { Vector3 } = {}
	if dockAt then
		table.insert(dressAvoid, Vector3.new(dockAt.x, top, dockAt.z))
	end
	FloorDress.skin({
		id = id,
		parent = dress,
		center = Vector3.new(x, top, z),
		inner = radius * 0.04,
		outer = radius,
		tones = FloorDress.tones(color, if material == Enum.Material.Snow or material == Enum.Material.Sandstone then ROCK else SAND),
		material = material,
		seed = 9100 + math.floor(x) + math.floor(z) * 2,
		count = if sky then 14 else 24,
		avoid = dressAvoid,
		avoidRadius = 40,
		rim = not sky,
		rimTone = RIM_TONE[id] or SAND,
	})
	-- A second, darker fringe inside the sand band gives the edge two steps instead of one
	-- hard cut. Count zero keeps it to the rim wedges only.
	if not sky then
		FloorDress.skin({
			id = id .. "_Fringe",
			parent = dress,
			center = Vector3.new(x, top, z),
			inner = 0,
			outer = radius - 9,
			tones = { color },
			material = material,
			seed = 4700 + math.floor(z),
			count = 0,
			rim = true,
			rimTone = color:Lerp(Color3.new(0, 0, 0), 0.16),
		})
	end
	-- A wet sand lip and a translucent shallow shelf make the shoreline readable from
	-- the air before the player reaches it.
	if not sky then
		-- The sand lip is walked on, not just painted: walking off the grass must land on
		-- a real beach rather than drop through it into the ocean.
		disc(id .. "_Beach", radius + 13, 1.4, Vector3.new(x, top - 1.45, z), SAND, Enum.Material.Sand, island, true)
		local shelf = disc(id .. "_Foam", radius + 26, 0.1, Vector3.new(x, -1.44, z), Color3.fromRGB(176, 240, 240), Enum.Material.SmoothPlastic, island, false)
		shelf.Transparency = 0.52
		shelf.CanQuery = false
	else
		disc(id .. "_Beach", radius + 10, 1.3, Vector3.new(x, top - 1.4, z), SAND_WET, Enum.Material.Sand, island, true)
	end

	disc(id .. "_Shelf", radius * 0.97, 10, Vector3.new(x, top - 6.5, z), ROCK, Enum.Material.Rock, island, true)
	disc(id .. "_Root", radius * 0.78, 18, Vector3.new(x, top - 19, z), ROCK_DARK, Enum.Material.Rock, island, true)
	disc(id .. "_Keel", radius * 0.48, 18, Vector3.new(x, top - 35, z), ROCK_DARK, Enum.Material.Rock, island, true)

	-- Headland wedges make the coastline irregular instead of a perfect circular
	-- platform. They stop short of the dock so a ferry channel stays clear.
	if not sky and id ~= "hub" then
		local dock = Layout.dock(id)
		local dockAngle = if dock then math.atan2(dock.z - z, dock.x - x) else nil
		for index = 1, 8 do
			local angle = index / 8 * math.pi * 2 + (if id == "meadow" then 0.3 else 0)
			local delta = if dockAngle
				then math.atan2(math.sin(angle - dockAngle), math.cos(angle - dockAngle))
				else math.pi
			if math.abs(delta) > 0.55 then
				local width = radius * (0.24 + (index % 3) * 0.035)
				local height = 3.5 + (index % 3) * 2.2
				-- Reach past the sand lip so the waterline is a rocky point, not a
				-- perfect cylinder with a green box parked inland.
				local depth = radius * 0.18
				local headland = part(
					string.format("%s_Headland_%02d", id, index),
					Vector3.new(width, height, depth),
					Vector3.new(
						x + math.cos(angle) * radius * 0.97,
						top + height / 2 - 0.6,
						z + math.sin(angle) * radius * 0.97
					),
					if index % 2 == 0 then FLOOR_COLOR[id] or MEADOW else ROCK,
					if index % 2 == 0 then Enum.Material.Grass else Enum.Material.Rock,
					island,
					true
				)
				headland.CFrame = headland.CFrame * CFrame.Angles(0, angle + math.pi / 2, 0)
			end
		end
	end

	-- Offshore skerries break the remaining foam ring into readable sea stacks.
	if not sky and id ~= "hub" then
		local dock = Layout.dock(id)
		local dockAngle = if dock then math.atan2(dock.z - z, dock.x - x) else nil
		for index = 1, 8 do
			local angle = index / 8 * math.pi * 2 + 0.19
			local delta = if dockAngle
				then math.atan2(math.sin(angle - dockAngle), math.cos(angle - dockAngle))
				else math.pi
			if math.abs(delta) > 0.4 then
				local skerry = part(
					string.format("%s_Skerry_%02d", id, index),
					Vector3.new(radius * 0.1, 6 + (index % 3) * 1.5, radius * 0.075),
					Vector3.new(
						x + math.cos(angle) * (radius + 34 + (index % 3) * 4),
						-3.2,
						z + math.sin(angle) * (radius + 34 + (index % 3) * 4)
					),
					if index % 2 == 0 then ROCK else ROCK_DARK,
					Enum.Material.Rock,
					island,
					false
				)
				skerry.CFrame = skerry.CFrame * CFrame.Angles(math.rad(index * 13), math.rad(index * 41), math.rad(index * 7))
			end
		end
	end

	-- Lumpy underside boulders break the stacked-cylinder silhouette.
	for index = 1, 10 do
		local angle = index / 10 * math.pi * 2 + (if sky then 0.4 else 0)
		local boulder = part(
			string.format("%s_Boulder_%02d", id, index),
			Vector3.new(radius * 0.2, radius * 0.3, radius * 0.22),
			Vector3.new(x + math.cos(angle) * radius * 0.58, top - 26 - (index % 3) * 5, z + math.sin(angle) * radius * 0.58),
			if index % 2 == 0 then ROCK else ROCK_DARK,
			Enum.Material.Rock,
			island,
			false
		)
		boulder.Shape = Enum.PartType.Ball
		boulder.CFrame = boulder.CFrame * CFrame.Angles(math.rad(index * 19), math.rad(index * 31), math.rad(index * 7))
	end

	if not sky then
		for index = 1, 2 do
			local angle = index * 2.6 + (if id == "meadow" then 0.4 else 0)
			local foam = part(
				string.format("%s_ShoreFoam_%02d", id, index),
				Vector3.new(1, 1, 1),
				Vector3.new(x + math.cos(angle) * (radius + 18), -1.35, z + math.sin(angle) * (radius + 18)),
				WHITE,
				Enum.Material.SmoothPlastic,
				island,
				false
			)
			foam.Transparency = 1
			foam.CanQuery = false
			local emitter = Instance.new("ParticleEmitter")
			emitter.Name = "ShoreFoam"
			emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
			emitter.Rate = 9
			emitter.Lifetime = NumberRange.new(0.7, 1.5)
			emitter.Speed = NumberRange.new(0.4, 1.4)
			emitter.Size = NumberSequence.new(0.55)
			emitter.Color = ColorSequence.new(WHITE)
			emitter.LightEmission = 0.5
			emitter.Parent = foam
		end
	end
	return island
end

local function mount_content(island: Folder, spec: Layout.Island, templates: MapKit.TemplateMap): ()
	local builder = builders[spec.content]
	if not builder then
		warn("[archipelago] missing biome builder " .. spec.content)
		return
	end
	local content = Instance.new("Model")
	content.Name = spec.id .. "_Content"
	content:SetAttribute("BiomeId", spec.id)
	content:SetAttribute("Scale", spec.scale)
	content.Parent = island

	local temp = folder(island, "ContentSource")
	builder(temp, templates)
	for _, child in temp:GetChildren() do
		child.Parent = content
	end
	temp:Destroy()
	if #content:GetChildren() == 0 then
		warn("[archipelago] biome builder produced nothing for " .. spec.id)
		return
	end
	local origin = CONTENT_ORIGIN[spec.id] or Vector3.new(0, 0, 0)
	content.WorldPivot = CFrame.new(origin.X, 0, origin.Z)
	content:ScaleTo(spec.scale)
	content:PivotTo(CFrame.new(spec.x, spec.top, spec.z))
	-- The v54 lake sheet scales to Y +0.47 above the island and reads as a floating
	-- blue rectangle. Drop its top to the sand shore so it reads as a pond in the
	-- lake bed instead.
	if spec.content == "lake" then
		for _, item in content:GetDescendants() do
			if item:IsA("BasePart") and item.Name == "LakeWater" then
				item.Position = Vector3.new(item.Position.X, spec.top - 0.09, item.Position.Z)
			end
		end
	end
end

local function near_any(at: Vector3, points: { Vector3 }, radius: number): boolean
	for _, point in points do
		if (Vector3.new(at.X, 0, at.Z) - Vector3.new(point.X, 0, point.Z)).Magnitude < radius then
			return true
		end
	end
	return false
end

local function herd_center(spec: Layout.Island): Vector3
	return Vector3.new(spec.x + 178, spec.top, spec.z + 146)
end

local function scatter_island(
	island: Folder,
	spec: Layout.Island,
	templates: MapKit.TemplateMap,
	dock: Layout.Dock,
	veins: { Vector3 }
): ()
	local rng = Random.new(5700 + math.floor(spec.x) + math.floor(spec.z))
	local avoid: { Vector3 } = {
		Vector3.new(dock.x, 0, dock.z),
	}
	for _, vein in veins do
		table.insert(avoid, vein)
	end
	-- Landmark clearances are owned by the map plan so every mounted biome scene
	-- gets the same protection, not just the meadow's three hand-placed props.
	local landmarkPoints: { Vector3 } = {}
	for _, point in Layout.landmarks(spec.name) do
		table.insert(landmarkPoints, Vector3.new(point.x, 0, point.z))
	end
	local sanctuary = if spec.id == "meadow" then herd_center(spec) else nil
	local target = math.floor(spec.scatter * 1.5)
	local placed = 0
	for _ = 1, target * 6 do
		if placed >= target then
			break
		end
		local angle = rng:NextNumber(0, math.pi * 2)
		-- Start near the centre instead of leaving a 206-stud empty disc in the
		-- middle of every island. The biome scenes occupy that centre, so the
		-- trees and rocks read as growth around their paths rather than a ring.
		local distance = rng:NextNumber(math.max(70, spec.radius * 0.16), spec.radius - 42)
		local at = Vector3.new(spec.x + math.cos(angle) * distance, spec.top, spec.z + math.sin(angle) * distance)
		local blocked = near_any(at, avoid, 46) or near_any(at, landmarkPoints, 72)
		if sanctuary then
			blocked = blocked or near_any(at, { sanctuary }, 96)
		end
		if not blocked then
			local key = spec.keys[(placed % #spec.keys) + 1]
			local targetSize = if key == "ForestRock" then rng:NextNumber(8, 15) else rng:NextNumber(17, 27)
			local model = MapKit.place(island, templates, {
				key = key,
				at = at,
				yaw = rng:NextNumber(0, math.pi * 2),
				collide = key ~= "ForestBush",
				target = targetSize,
			})
			if model then
				placed += 1
			end
		end
	end

	-- Glowing ground flora and a firefly column give each island a night silhouette.
	for index = 1, 14 do
		local angle = rng:NextNumber(0, math.pi * 2)
		local distance = rng:NextNumber(80, spec.radius - 60)
		MapKit.crystal(
			island,
			string.format("%s_Bloom_%02d", spec.id, index),
			Vector3.new(spec.x + math.cos(angle) * distance, spec.top + 0.1, spec.z + math.sin(angle) * distance),
			Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3]),
			0.55 + (index % 3) * 0.12,
			false,
			4
		)
	end
	local firefly = part(
		spec.id .. "_Fireflies",
		Vector3.new(1, 1, 1),
		Vector3.new(spec.x, spec.top + 7, spec.z),
		Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3]),
		Enum.Material.Neon,
		island,
		false
	)
	firefly.Transparency = 1
	firefly.CanQuery = false
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = "Fireflies"
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Rate = 6
	emitter.Lifetime = NumberRange.new(2, 4)
	emitter.Speed = NumberRange.new(0.2, 0.8)
	emitter.Size = NumberSequence.new(0.28)
	emitter.Color = ColorSequence.new(Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3]))
	emitter.LightEmission = 1
	emitter.Parent = firefly
end

-- Small painted details keep the islands from reading as a flat green disc. These
-- are deliberately cheap, non-colliding parts: grass tufts, flower clusters, wet
-- pebbles and biome-tinted ground patches. The meadow also gets a fenced herd pen
-- so the animal life is visible from the first path, in the spirit of modern
-- safari-pen worlds, without copying their shooting loop.
local function ground_cover(island: Folder, spec: Layout.Island, veins: { Vector3 }): ()
	local rng = Random.new(6200 + math.floor(spec.x) + math.floor(spec.z))
	local cover = folder(island, "GroundDetail")
	local base = FLOOR_COLOR[spec.id] or MEADOW
	local accent = Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3])
	local lush = spec.id == "meadow" or spec.id == "pines" or spec.id == "lake" or spec.id == "mossback"
	local patchMaterial = if spec.id == "frost"
		then Enum.Material.Snow
		elseif spec.id == "ashen"
			then Enum.Material.Basalt
		elseif spec.id == "canyon"
			then Enum.Material.Sandstone
		else Enum.Material.LeafyGrass

	local patches = if lush then 18 else 10
	for index = 1, patches do
		local angle = rng:NextNumber(0, math.pi * 2)
		local distance = rng:NextNumber(70, spec.radius - 58)
		local at = Vector3.new(spec.x + math.cos(angle) * distance, spec.top + 0.06, spec.z + math.sin(angle) * distance)
		if not near_any(at, veins, 18) then
			local patch = disc(
				string.format("%s_ColorPatch_%02d", spec.id, index),
				rng:NextNumber(4.5, 13),
				0.1,
				at,
				base:Lerp(accent, rng:NextNumber(0.1, 0.34)),
				patchMaterial,
				cover,
				false
			)
			patch.CanQuery = false
		end
	end

	if lush then
		-- Short, readable silhouettes rather than a carpet of tiny noise.
		for index = 1, 18 do
			local angle = rng:NextNumber(0, math.pi * 2)
			local distance = rng:NextNumber(50, spec.radius - 42)
			local at = Vector3.new(spec.x + math.cos(angle) * distance, spec.top, spec.z + math.sin(angle) * distance)
			if not near_any(at, veins, 14) then
				local tint = base:Lerp(MEADOW_LIGHT, rng:NextNumber(0.2, 0.55)):Lerp(accent, 0.12)
				for blade = 1, 3 do
					local height = rng:NextNumber(0.7, 1.35)
					local tuft = part(
						string.format("%s_Grass_%02d_%d", spec.id, index, blade),
						Vector3.new(0.12, height, 0.12),
						at + Vector3.new((blade - 2) * 0.32, height * 0.5, (index % 2) * 0.18),
						tint,
						Enum.Material.Grass,
						cover,
						false
					)
					tuft.CFrame = tuft.CFrame * CFrame.Angles(0, rng:NextNumber(0, math.pi), math.rad(rng:NextNumber(-12, 12)))
					tuft.CanQuery = false
				end
			end
		end

		for index = 1, 8 do
			local angle = rng:NextNumber(0, math.pi * 2)
			local distance = rng:NextNumber(76, spec.radius - 74)
			local at = Vector3.new(spec.x + math.cos(angle) * distance, spec.top, spec.z + math.sin(angle) * distance)
			if not near_any(at, veins, 12) then
				local stem = part(
					string.format("%s_FlowerStem_%02d", spec.id, index),
					Vector3.new(0.08, 0.9, 0.08),
					at + Vector3.new(0, 0.45, 0),
					MEADOW,
					Enum.Material.Grass,
					cover,
					false
				)
				stem.CanQuery = false
				local flowerColor = if index % 3 == 0 then FLOWER_PINK elseif index % 3 == 1 then GOLD else CYAN
				for petal = 1, 4 do
					local angle2 = petal * math.pi / 2
					local bloom = part(
						string.format("%s_Flower_%02d_%d", spec.id, index, petal),
						Vector3.new(0.28, 0.22, 0.28),
						at + Vector3.new(math.cos(angle2) * 0.18, 0.98, math.sin(angle2) * 0.18),
						flowerColor,
						Enum.Material.SmoothPlastic,
						cover,
						false
					)
					bloom.Shape = Enum.PartType.Ball
					bloom.CanQuery = false
				end
			end
		end
	end

	for index = 1, 10 do
		local angle = rng:NextNumber(0, math.pi * 2)
		local distance = rng:NextNumber(42, spec.radius - 50)
		local at = Vector3.new(spec.x + math.cos(angle) * distance, spec.top + 0.28, spec.z + math.sin(angle) * distance)
		local pebble = part(
			string.format("%s_Pebble_%02d", spec.id, index),
			Vector3.new(rng:NextNumber(0.35, 0.8), rng:NextNumber(0.22, 0.48), rng:NextNumber(0.35, 0.8)),
			at,
			base:Lerp(ROCK, rng:NextNumber(0.35, 0.7)),
			Enum.Material.Rock,
			cover,
			false
		)
		pebble.Shape = Enum.PartType.Ball
		pebble.CanQuery = false
	end

	if spec.id ~= "meadow" then
		return
	end

	-- Meadow sanctuary: a readable golden gate, fence, trough and three grazing
	-- creatures. It is decorative, like the ambient wildlife, and leaves the mining
	-- routes and seam collisions untouched.
	local sanctuary = folder(island, "MeadowHerd")
	local center = herd_center(spec)
	local function post(name: string, offset: Vector3, height: number): ()
		part(name, Vector3.new(0.55, height, 0.55), center + offset + Vector3.new(0, height * 0.5, 0), WOOD_DARK, Enum.Material.Wood, sanctuary, true)
	end
	for index = -4, 4 do
		if index ~= 0 then
			post(string.format("HerdPostFront_%d", index), Vector3.new(index * 10, 0, 29), 3.4)
		end
		post(string.format("HerdPostBack_%d", index), Vector3.new(index * 10, 0, -29), 3.4)
	end
	for index = -2, 2 do
		if index ~= 0 then
			post(string.format("HerdPostLeft_%d", index), Vector3.new(-45, 0, index * 12), 3.4)
			post(string.format("HerdPostRight_%d", index), Vector3.new(45, 0, index * 12), 3.4)
		end
	end
	local function rail(name: string, offset: Vector3, size: Vector3): ()
		part(name, size, center + offset, WOOD, Enum.Material.WoodPlanks, sanctuary, false)
	end
	for _, height in ipairs({ 1.3, 2.4 }) do
		rail("HerdRailBack_" .. tostring(height), Vector3.new(0, height, -29), Vector3.new(90, 0.18, 0.18))
		rail("HerdRailLeft_" .. tostring(height), Vector3.new(-45, height, 0), Vector3.new(0.18, 0.18, 58))
		rail("HerdRailRight_" .. tostring(height), Vector3.new(45, height, 0), Vector3.new(0.18, 0.18, 58))
		rail("HerdRailFrontLeft_" .. tostring(height), Vector3.new(-28, height, 29), Vector3.new(34, 0.18, 0.18))
		rail("HerdRailFrontRight_" .. tostring(height), Vector3.new(28, height, 29), Vector3.new(34, 0.18, 0.18))
	end
	local trough = part("HerdTrough", Vector3.new(12, 1.4, 3), center + Vector3.new(-24, 1.2, -4), WOOD, Enum.Material.WoodPlanks, sanctuary, false)
	trough.CanQuery = false
	part("HerdHay", Vector3.new(5, 2.2, 5), center + Vector3.new(24, 1.1, -8), GOLD, Enum.Material.Fabric, sanctuary, false)
	local sign = part("HerdSign", Vector3.new(1, 5, 7), center + Vector3.new(-6, 3, 35), WOOD_DARK, Enum.Material.Wood, sanctuary, true)
	billboard(sign, "MEADOW HERD", "WILDLIFE SANCTUARY", GOLD, 190)

	local herdHeads: { { part: BasePart, base: CFrame, phase: number } } = {}

	local function grazer(name: string, at: Vector3, bodyColor: Color3, hornColor: Color3, yaw: number): BasePart?
		local model = Instance.new("Model")
		model.Name = name
		model:SetAttribute("Sanctuary", true)
		local body = part("Body", Vector3.new(1.8, 1.4, 3.0), Vector3.new(0, 1.35, 0), bodyColor, Enum.Material.SmoothPlastic, model, false)
		body.Shape = Enum.PartType.Ball
		local head = part("Head", Vector3.new(0.95, 0.9, 1.2), Vector3.new(0, 1.9, 1.55), bodyColor:Lerp(WHITE, 0.2), Enum.Material.SmoothPlastic, model, false)
		head.Shape = Enum.PartType.Ball
		for _, x in ipairs({ -0.4, 0.4 }) do
			local ear = part("Ear", Vector3.new(0.12, 0.5, 0.18), Vector3.new(x, 2.45, 1.35), hornColor, Enum.Material.SmoothPlastic, model, false)
			ear.CFrame = ear.CFrame * CFrame.Angles(math.rad(x * 12), 0, 0)
		end
		for _, x in ipairs({ -0.45, 0.45 }) do
			local antler = part("Antler", Vector3.new(0.12, 1.2, 0.12), Vector3.new(x, 2.8, 1.3), hornColor, Enum.Material.SmoothPlastic, model, false)
			antler.CFrame = antler.CFrame * CFrame.Angles(0, 0, math.rad(x * 18))
		end
		for _, x in ipairs({ -0.55, 0.55 }) do
			for _, z in ipairs({ -0.9, 0.9 }) do
				part("Leg", Vector3.new(0.28, 1.25, 0.28), Vector3.new(x, 0.65, z), bodyColor:Lerp(WOOD, 0.25), Enum.Material.SmoothPlastic, model, false)
			end
		end
		part("Tail", Vector3.new(0.2, 0.65, 0.2), Vector3.new(0, 1.45, -1.65), hornColor, Enum.Material.SmoothPlastic, model, false)
		model:PivotTo(CFrame.new(at) * CFrame.Angles(0, yaw, 0))
		model.Parent = sanctuary
		return head
	end
	local head1 = grazer("MeadowGrazer_01", center + Vector3.new(-18, 0, 8), Color3.fromRGB(244, 218, 166), GOLD, math.rad(30))
	local head2 = grazer("MeadowGrazer_02", center + Vector3.new(4, 0, -7), Color3.fromRGB(226, 184, 126), Color3.fromRGB(255, 176, 92), math.rad(-20))
	local head3 = grazer("MeadowGrazer_03", center + Vector3.new(23, 0, 12), Color3.fromRGB(250, 238, 209), CYAN, math.rad(110))
	for index, head in ipairs({ head1, head2, head3 }) do
		if head then
			table.insert(herdHeads, { part = head, base = head.CFrame, phase = index * 1.7 })
		end
	end
	-- A slow grazing bob gives the sanctuary life without adding a second wildlife AI.
	-- The loop exits with the island if this build is ever torn down.
	task.spawn(function()
		while sanctuary.Parent do
			local now = os.clock()
			for _, entry in herdHeads do
				if entry.part.Parent then
					entry.part.CFrame = entry.base * CFrame.Angles(math.rad(math.sin(now * 1.1 + entry.phase) * 5), 0, 0)
				end
			end
			task.wait(0.14)
		end
	end)
end

-- ------------------------------------------------------------------- docks

local function outpost_for(id: string): Layout.Outpost?
	for _, outpost in Layout.outposts() do
		if outpost.id == id then
			return outpost
		end
	end
	return nil
end

local function build_water_float(parent: Instance, outpost: Layout.Outpost, color: Color3): ()
	local float = part(
		"FerryFloat_" .. outpost.id,
		Vector3.new(34, 1.5, 34),
		Vector3.new(outpost.x, -1.35, outpost.z),
		WOOD,
		Enum.Material.WoodPlanks,
		parent,
		true
	)
	float:SetAttribute("OutpostId", outpost.id)
	for index, corner in ipairs({
		Vector3.new(-14, 0, -14),
		Vector3.new(14, 0, -14),
		Vector3.new(-14, 0, 14),
		Vector3.new(14, 0, 14),
	}) do
		part(
			string.format("FerryFloatPost_%02d", index),
			Vector3.new(1.1, 5, 1.1),
			Vector3.new(outpost.x + corner.X, -2.5, outpost.z + corner.Z),
			WOOD_DARK,
			Enum.Material.Wood,
			parent,
			true
		)
	end
	-- The hub pier already has the GLASSWATER HARBOR sign. A second marker at the
	-- same dock overlapped it from the water, so only the island outposts get one.
	if outpost.id ~= "hub-ferry" then
		outpost_marker(
			parent,
			Vector3.new(outpost.x + 11, -0.6, outpost.z + 11),
			string.upper(outpost.name),
			"FERRY OUTPOST",
			color
		)
	end
end

local function build_dock(parent: Instance, dock: Layout.Dock, island: Layout.Island, color: Color3): ()
	local length = dock.outer - dock.inner
	if dock.island == "sky" then
		return
	end
	local group = folder(parent, dock.id)
	local center = Vector3.new(dock.x, dock.top - 0.4, dock.z)
	local deck = part("Deck", Vector3.new(14, 0.8, length), center, WOOD, Enum.Material.WoodPlanks, group, true)
	deck.CFrame = CFrame.lookAt(center, center + Vector3.new(dock.dirX, 0, dock.dirZ))
	local perpX = -dock.dirZ
	local perpZ = dock.dirX
	for _, side in ipairs({ -1, 1 }) do
		local rail = part(
			"Rail",
			Vector3.new(0.35, 1.2, length),
			center + Vector3.new(perpX * 6.6 * side, 1.2, perpZ * 6.6 * side),
			WOOD_DARK,
			Enum.Material.Wood,
			group,
			false
		)
		rail.CFrame = CFrame.lookAt(rail.Position, rail.Position + Vector3.new(dock.dirX, 0, dock.dirZ))
	end
	for index, t in ipairs({ 0, 0.5, 1 }) do
		local along = (t - 0.5) * length
		for side, offset in ipairs({ -6.4, 6.4 }) do
			part(
				string.format("Post_%02d_%d", index, side),
				Vector3.new(1, 6, 1),
				center + Vector3.new(dock.dirX * along + perpX * offset, -1.4, dock.dirZ * along + perpZ * offset),
				WOOD_DARK,
				Enum.Material.Wood,
				group,
				true
			)
		end
	end
	local outerCenter = center + Vector3.new(dock.dirX * (length / 2 - 2), 0, dock.dirZ * (length / 2 - 2))
	for side, offset in ipairs({ -5.6, 5.6 }) do
		local lamp = part(
			"DockLamp" .. side,
			Vector3.new(1, 7, 1),
			outerCenter + Vector3.new(perpX * offset, 3.5, perpZ * offset),
			WOOD_DARK,
			Enum.Material.Wood,
			group,
			true
		)
		local cap = part(
			"DockLampGlow" .. side,
			Vector3.new(1.5, 1.5, 1.5),
			lamp.Position + Vector3.new(0, 3.4, 0),
			color,
			Enum.Material.Neon,
			group,
			false
		)
		local light = Instance.new("PointLight")
		light.Range = 20
		light.Brightness = 1.3
		light.Color = color
		light.Parent = cap
	end

	-- Keep the sign at the inner end, where its board faces the pier, but move it
	-- further to the side so it does not stack on the hub's GLASSWATER ARCHIPELAGO sign.
	local signAt = Vector3.new(
		dock.x - dock.dirX * (length / 2) - dock.dirX * 12 + perpX * 24,
		island.top + 2,
		dock.z - dock.dirZ * (length / 2) - dock.dirZ * 12 + perpZ * 24
	)
	sign_board(
		group,
		dock.id .. "Sign",
		signAt,
		if dock.island == "hub" then "GLASSWATER HARBOR" else string.upper(island.name),
		if dock.island == "hub" then "FERRY TO SEVEN ISLANDS" else "FERRY DOCK · " .. string.upper(island.name),
		color
	)
end

local function build_sky_landing(parent: Instance, color: Color3): ()
	local sky = Layout.sky()
	local group = folder(parent, "SkyLanding")
	local platform = part(
		"SkyLandingPlatform",
		Vector3.new(52, 2, 48),
		Vector3.new(sky.x, sky.top - 1, sky.z - 270),
		SKY_GRASS,
		Enum.Material.Grass,
		group,
		true
	)
	platform:SetAttribute("Landing", true)
	for index, x in ipairs({ -23, 23 }) do
		for _, z in ipairs({ -291, -249 }) do
			part(
				"SkyLandingPost_" .. index .. "_" .. tostring(z),
				Vector3.new(1.3, 8, 1.3),
				Vector3.new(x, sky.top + 3.5, z),
				WOOD_DARK,
				Enum.Material.Wood,
				group,
				true
			)
		end
	end
	part("SkyLandingRailL", Vector3.new(1, 1.2, 46), Vector3.new(-25, sky.top + 0.8, sky.z - 270), WOOD_DARK, Enum.Material.Wood, group, false)
	part("SkyLandingRailR", Vector3.new(1, 1.2, 46), Vector3.new(25, sky.top + 0.8, sky.z - 270), WOOD_DARK, Enum.Material.Wood, group, false)
	sign_board(group, "SkyLandingSign", Vector3.new(18, sky.top, sky.z - 248), "SKYREACH", "LANDING · MANTA DOCK", color)
	part("SkyMantaPad", Vector3.new(30, 1.2, 26), Vector3.new(sky.x, sky.top + 0.4, sky.z - 255), WOOD, Enum.Material.WoodPlanks, group, true)
	outpost_marker(group, Vector3.new(sky.x + 18, sky.top + 0.1, sky.z - 266), "SKYREACH HIGH", "MANTA OUTPOST", color)
	part("SkyLandingBridge", Vector3.new(12, 1.4, 26), Vector3.new(sky.x, sky.top - 0.5, sky.z - 296), SKY_GRASS, Enum.Material.Grass, group, true)
	lift(group, Vector3.new(sky.x, sky.top + 0.6, sky.z - 300), Vector3.new(70, 0, 150), "SkyLiftDown", "Descend", "RETURN TO THE HARBOR")
end

-- ------------------------------------------------------------------- hub

local function tree_at(parent: Instance, templates: MapKit.TemplateMap, at: Vector3, index: number): ()
	MapKit.place(parent, templates, {
		key = if index % 3 == 0 then "ForestTreeTall" elseif index % 3 == 1 then "ForestTreeBroad" else "ForestTreeYoung",
		at = at,
		yaw = index * 1.1,
		collide = true,
		target = 16 + (index % 4) * 3,
	})
end

local function build_hub(world: Instance, templates: MapKit.TemplateMap): Folder
	local hub = build_base(world, "hub", "Glasswater Harbor", 0, 0, 300, -0.05, MEADOW, Enum.Material.Grass, false)
	hub.Name = "GlasswaterHub"
	local paths = folder(hub, "HarborPaths")
	local mainPath = part("HarborPath", Vector3.new(16, 0.35, 150), Vector3.new(0, 0.12, 108), SAND, Enum.Material.Sandstone, paths, true)
	mainPath.CanCollide = true
	part("GaragePath", Vector3.new(112, 0.3, 12), Vector3.new(-62, 0.1, 90), SAND, Enum.Material.Sandstone, paths, true)
	part("SkyPath", Vector3.new(34, 0.3, 10), Vector3.new(52, 0.1, 150), SAND, Enum.Material.Sandstone, paths, true)

	-- The dock sign already names the harbor. A second wide sign at the gate stacked
	-- its text on the dock sign from the water, so the gate keeps only its own label.
	-- The old gate board is gone: from the hub path it stacked on the harbor sign and
	-- the quarry blocks. The pier sign carries the ferry route, and the quarry has its
	-- own labels, so a third board here only added clutter.

	for index, z in ipairs({ 62, 92, 122, 152 }) do
		for side, x in ipairs({ -11, 11 }) do
			local post = part("HarborLantern_" .. index .. "_" .. side, Vector3.new(0.7, 5, 0.7), Vector3.new(x, 2.5, z), WOOD_DARK, Enum.Material.Wood, paths, true)
			local cap = part("HarborLanternGlow_" .. index .. "_" .. side, Vector3.new(1.1, 1.1, 1.1), post.Position + Vector3.new(0, 2.7, 0), GOLD, Enum.Material.Neon, paths, false)
			local light = Instance.new("PointLight")
			light.Range = 14
			light.Brightness = 0.9
			light.Color = GOLD
			light.Parent = cap
		end
	end

	-- A harbor lighthouse beside the pier gives the hub a silhouette from every island.
	local tower = part("HarborLighthouse", Vector3.new(8, 22, 8), Vector3.new(54, 10.5, 258), Color3.fromRGB(238, 238, 226), Enum.Material.Concrete, hub, true)
	tower.Name = "HarborLighthouse"
	part("HarborLighthouseBand", Vector3.new(8.6, 4, 8.6), tower.Position + Vector3.new(0, 4, 0), Color3.fromRGB(214, 88, 74), Enum.Material.SmoothPlastic, hub, false)
	-- Trim for the cream tower: a plinth at the foot, a cornice band under the lamp and
	-- four dark window slits, so the tower is not one plain box.
	FloorDress.contact("HarborLighthouseShadow", hub, Vector3.new(54, 0.07, 258), 14, 14, Color3.fromRGB(46, 58, 46))
	part("HarborLighthousePlinth", Vector3.new(9.6, 1.2, 9.6), tower.Position + Vector3.new(0, -10.1, 0), WOOD_DARK, Enum.Material.Slate, hub, true)
	part("HarborLighthouseCornice", Vector3.new(9.2, 0.9, 9.2), tower.Position + Vector3.new(0, 9.4, 0), Color3.fromRGB(214, 88, 74), Enum.Material.SmoothPlastic, hub, false)
	for index = 1, 4 do
		local angle = index * math.pi / 2
		local slit = part("HarborLighthouseWindow", Vector3.new(1.6, 2.4, 0.4), tower.Position + Vector3.new(math.cos(angle) * 4.05, 5.2, math.sin(angle) * 4.05), Color3.fromRGB(46, 62, 74), Enum.Material.Glass, hub, false)
		slit.CFrame = CFrame.new(slit.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
	end
	local lamp = part("HarborLighthouseLamp", Vector3.new(5, 3, 5), tower.Position + Vector3.new(0, 12.5, 0), CYAN, Enum.Material.Neon, hub, false)
	local lampLight = Instance.new("PointLight")
	lampLight.Range = 80
	lampLight.Brightness = 4
	lampLight.Color = CYAN
	lampLight.Parent = lamp
	part("HarborLighthouseRoof", Vector3.new(6, 1, 6), tower.Position + Vector3.new(0, 14.4, 0), WOOD_DARK, Enum.Material.Wood, hub, false)

	lift(hub, Vector3.new(70, 0.6, 150), Vector3.new(0, 330, -250), "SkyLiftUp", "Ascend", "ASCEND TO SKYREACH")
	for index, at in ipairs({
		Vector3.new(-72, 0, 152),
		Vector3.new(-224, 0, 138),
		Vector3.new(128, 0, 226),
		Vector3.new(-196, 0, 224),
		Vector3.new(170, 0, 126),
		Vector3.new(-236, 0, 62),
		Vector3.new(118, 0, 62),
		Vector3.new(-142, 0, 246),
	}) do
		tree_at(hub, templates, at, index)
	end
	for index, spec in ipairs({
		{ x = 188, z = 192, key = "ForestRock", size = 12 },
		{ x = -176, z = 190, key = "ForestRock", size = 14 },
		{ x = 146, z = 74, key = "ForestBush", size = 7 },
		{ x = -120, z = 174, key = "ForestBush", size = 7 },
		{ x = 196, z = 104, key = "ForestTreeYoung", size = 14 },
	}) do
		MapKit.place(hub, templates, {
			key = spec.key,
			at = Vector3.new(spec.x, 0, spec.z),
			yaw = index * 1.3,
			collide = spec.key ~= "ForestBush",
			target = spec.size,
		})
	end
	for index = 1, 10 do
		local angle = index * 2.1
		MapKit.crystal(
			hub,
			"HarborBloom_" .. index,
			Vector3.new(math.cos(angle) * 250, 0.1, math.sin(angle) * 250),
			if index % 2 == 0 then CYAN else GOLD,
			0.6,
			false,
			3
		)
	end
	ambient(hub, "HarborBirds", Vector3.new(0, 2, 100), "ForestBirds")
	ambient(hub, "HarborWater", Vector3.new(0, -1, 300), "WaterLap")
	return hub
end


-- ------------------------------------------------------------------- sky

local build_high_tor: (Instance, Layout.Sky) -> ()

local function build_sky(world: Instance, templates: MapKit.TemplateMap, veins: { Vector3 }): Folder
	local plan = Layout.sky()
	local sky = build_base(world, "sky", "Skyreach", plan.x, plan.z, plan.radius, plan.top, SKY_GRASS, Enum.Material.Grass, true)
	local group = folder(sky, "SkyreachLandmark")
	local y = plan.top
	-- A ring of standing stones around a cyan observatory.
	for index = 1, 8 do
		local angle = index / 8 * math.pi * 2
		local x = plan.x + math.cos(angle) * 20
		local z = plan.z + 28 + math.sin(angle) * 20
		part(
			string.format("ObservatoryColumn_%02d", index),
			Vector3.new(2.4, 13, 2.4),
			Vector3.new(x, y + 6.5, z),
			if index % 2 == 0 then Color3.fromRGB(174, 184, 190) else Color3.fromRGB(120, 132, 140),
			Enum.Material.Rock,
			group,
			true
		)
	end
	part("ObservatoryRing", Vector3.new(48, 1.2, 48), Vector3.new(plan.x, y + 13, plan.z + 28), Color3.fromRGB(130, 144, 152), Enum.Material.Rock, group, true)
	local dome = part("ObservatoryDome", Vector3.new(26, 18, 26), Vector3.new(plan.x, y + 21, plan.z + 28), Color3.fromRGB(146, 236, 236), Enum.Material.Glass, group, false)
	dome.Shape = Enum.PartType.Ball
	dome.Transparency = 0.58
	local beacons = part("ObservatoryBeacon", Vector3.new(2.4, 12, 2.4), Vector3.new(plan.x, y + 8, plan.z + 28), CYAN, Enum.Material.Neon, group, false)
	local light = Instance.new("PointLight")
	light.Range = 56
	light.Brightness = 3
	light.Color = CYAN
	light.Parent = beacons

	local pool = disc("SkyreachPool", 22, 0.18, Vector3.new(plan.x, y + 0.05, plan.z + 190), Color3.fromRGB(92, 190, 214), Enum.Material.Water, group, false)
	pool.Transparency = 0.2
	-- Pool edge is at Z +212, the waterfall lip at Z +426. The old 110-stud stream
	-- stopped 31 studs short; this one meets both ends without a dry gap.
	part("SkyreachStream", Vector3.new(8, 0.12, 214), Vector3.new(plan.x, y + 0.02, plan.z + 319), Color3.fromRGB(92, 190, 214), Enum.Material.Water, group, false).Transparency = 0.25
	local falls = part(
		"SkyreachFalls",
		Vector3.new(16, 340, 7),
		Vector3.new(plan.x, y / 2, plan.z + plan.radius - 4),
		Color3.fromRGB(120, 214, 238),
		Enum.Material.Water,
		group,
		false
	)
	falls.Transparency = 0.36
	falls.CanQuery = false
	build_high_tor(group, plan)
	local mist = part("SkyreachMist", Vector3.new(1, 1, 1), Vector3.new(plan.x, -1, plan.z + plan.radius - 2), WHITE, Enum.Material.SmoothPlastic, group, false)
	mist.Transparency = 1
	local mistEmitter = Instance.new("ParticleEmitter")
	mistEmitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	mistEmitter.Rate = 14
	mistEmitter.Lifetime = NumberRange.new(0.8, 1.8)
	mistEmitter.Speed = NumberRange.new(2, 5)
	mistEmitter.Size = NumberSequence.new(1.3)
	mistEmitter.Color = ColorSequence.new(WHITE)
	mistEmitter.Transparency = NumberSequence.new(0.35)
	mistEmitter.Parent = mist

	for index, at in ipairs({
		{ -90, -60 }, { -150, 30 }, { 140, 100 }, { 150, -90 },
		{ -70, 140 }, { 80, 170 }, { -180, -130 }, { 210, 30 },
	}) do
		MapKit.place(group, templates, {
			key = if index % 2 == 0 then "ForestTreeTall" else "ForestTreeBroad",
			at = Vector3.new(plan.x + at[1], y, plan.z + at[2]),
			yaw = index * 1.7,
			collide = true,
			target = 19 + (index % 3) * 4,
		})
	end
	for index = 1, 7 do
		local angle = index * 1.9
		MapKit.crystal(
			group,
			"SkyreachCrystal_" .. index,
			Vector3.new(plan.x + math.cos(angle) * 230, y + 0.1, plan.z + math.sin(angle) * 230),
			if index % 2 == 0 then CYAN else GOLD,
			0.8,
			true,
			5
		)
	end

	-- Floating shards and cloud bundles around the island make the height legible.
	for index = 1, 12 do
		local angle = index / 12 * math.pi * 2
		local distance = plan.radius + 55 + (index % 4) * 26
		local shard = part(
			string.format("SkyShard_%02d", index),
			Vector3.new(18 + index % 3 * 6, 10 + index % 4 * 5, 16 + index % 2 * 8),
			Vector3.new(plan.x + math.cos(angle) * distance, y - 14 + (index % 5) * 13, plan.z + math.sin(angle) * distance),
			if index % 2 == 0 then ROCK else ROCK_DARK,
			Enum.Material.Rock,
			group,
			false
		)
		shard.Shape = Enum.PartType.Ball
		shard.CFrame = shard.CFrame * CFrame.Angles(math.rad(index * 23), math.rad(index * 29), math.rad(index * 11))
	end
	for index = 1, 5 do
		local angle = index / 5 * math.pi * 2
		for offset = -1, 1 do
			local cloud = part(
				string.format("SkyCloud_%02d_%d", index, offset),
				Vector3.new(38, 12, 24),
				Vector3.new(plan.x + math.cos(angle) * (plan.radius + 120) + offset * 24, y + 30 + offset * 4, plan.z + math.sin(angle) * (plan.radius + 120)),
				WHITE,
				Enum.Material.SmoothPlastic,
				group,
				false
			)
			cloud.Shape = Enum.PartType.Ball
			cloud.Transparency = 0.68
			cloud.CanQuery = false
		end
	end
	ambient(sky, "SkyreachWind", Vector3.new(plan.x, y + 3, plan.z), "SkyWind")
	local skyVeinGroup = folder(sky, "SkyreachSeams")
	for _, vein in veins do
		for index = 1, 6 do
			local angle = index / 6 * math.pi * 2
			part(
				string.format("SkySeamStone_%02d", index),
				Vector3.new(1.5, 0.8, 1.5),
				Vector3.new(vein.X + math.cos(angle) * 5, y + 0.4, vein.Z + math.sin(angle) * 5),
				Color3.fromRGB(170, 180, 190),
				Enum.Material.Rock,
				skyVeinGroup,
				false
			)
		end
	end
	return sky
end

-- ------------------------------------------------------------------- reef

local function build_reef(world: Instance, ambientParent: Instance): Folder
	local reef = folder(world, "GlasswaterDeeps")
	local base = Vector3.new(0, -18, 650)
	local floor = part("ReefFloor", Vector3.new(260, 2, 220), base, SAND_WET, Enum.Material.Sand, reef, true)
	floor.CanCollide = true
	sign_board(reef, "ReefSign", Vector3.new(0, -16, 555), "GLASSWATER DEEPS", "REEF · SUBMERSIBLE LANE", REEF_LIGHT)
	for index, spec in ipairs({
		{ 80, -16, 590, 1.4 },
		{ 140, -16, 650, 1.0 },
		{ -100, -16, 600, 1.2 },
		{ -150, -16, 690, 0.9 },
		{ 30, -16, 720, 1.1 },
		{ -40, -16, 575, 0.8 },
		{ 170, -16, 710, 1.3 },
	}) do
		MapKit.crystal(reef, string.format("ReefCoral_%02d", index), Vector3.new(spec[1], spec[2], spec[3]), if index % 3 == 0 then FLOWER_PINK elseif index % 3 == 1 then REEF_LIGHT else GOLD, spec[4], true, 5)
	end
	for index, z in ipairs({ 600, 630, 675, 705 }) do
		part("ReefArchA_" .. index, Vector3.new(3, 14, 3), Vector3.new(-34, -14, z), REEF, Enum.Material.Rock, reef, true)
		part("ReefArchB_" .. index, Vector3.new(3, 14, 3), Vector3.new(34, -14, z), REEF, Enum.Material.Rock, reef, true)
		part("ReefArchTop_" .. index, Vector3.new(71, 2, 3), Vector3.new(0, -8, z), REEF_LIGHT, Enum.Material.Rock, reef, true)
	end
	local wreck = folder(reef, "Shipwreck")
	local hull = part("WreckHull", Vector3.new(44, 9, 16), Vector3.new(-210, -15, 585), Color3.fromRGB(84, 64, 44), Enum.Material.WoodPlanks, wreck, true)
	hull.CFrame = hull.CFrame * CFrame.Angles(math.rad(-8), math.rad(28), math.rad(6))
	part("WreckMast", Vector3.new(1.4, 28, 1.4), Vector3.new(-218, -2, 585), WOOD_DARK, Enum.Material.Wood, wreck, true).CFrame *= CFrame.Angles(0, 0, math.rad(18))

	-- The Field Guide promises two reef landmarks: a boardwalk at the water's edge
	-- and a dome beneath it. Build both at the mapped reef coordinates so the hint
	-- leads to real geometry instead of a dead reference from the retired frontier.
	local boardwalk = folder(reef, "ReefBoardwalk")
	part("ReefBoardwalkDeck", Vector3.new(14, 1.2, 58), Vector3.new(8, -0.5, 656), WOOD, Enum.Material.WoodPlanks, boardwalk, true)
	for _, z in ipairs({ 630, 650, 670, 690 }) do
		part("ReefBoardwalkPost_" .. z, Vector3.new(1.2, 14, 1.2), Vector3.new(8, -7, z), WOOD_DARK, Enum.Material.Wood, boardwalk, true)
	end
	part("ReefBoardwalkRailWest", Vector3.new(0.5, 2.2, 58), Vector3.new(1.4, 1.1, 656), WOOD_DARK, Enum.Material.Wood, boardwalk, false)
	part("ReefBoardwalkRailEast", Vector3.new(0.5, 2.2, 58), Vector3.new(14.6, 1.1, 656), WOOD_DARK, Enum.Material.Wood, boardwalk, false)

	local dome = part("ReefDome", Vector3.new(12, 12, 12), Vector3.new(0, -11, 662), REEF_LIGHT, Enum.Material.Glass, reef, false)
	dome.Shape = Enum.PartType.Ball
	dome.Transparency = 0.8
	dome.CanQuery = false
	local domeLight = Instance.new("PointLight")
	domeLight.Range = 34
	domeLight.Brightness = 1.1
	domeLight.Color = REEF_LIGHT
	domeLight.Parent = dome
	MapKit.crystal(reef, "ReefDomeHeart", Vector3.new(0, -13, 662), REEF_LIGHT, 1.1, true, 5)
	local bubble = part("ReefBubbles", Vector3.new(1, 1, 1), Vector3.new(0, -14, 650), WHITE, Enum.Material.SmoothPlastic, reef, false)
	bubble.Transparency = 1
	local bubbles = Instance.new("ParticleEmitter")
	bubbles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	bubbles.Rate = 12
	bubbles.Lifetime = NumberRange.new(1.4, 2.8)
	bubbles.Speed = NumberRange.new(1.2, 3)
	bubbles.Size = NumberSequence.new(0.28)
	bubbles.Color = ColorSequence.new(REEF_LIGHT)
	bubbles.LightEmission = 0.7
	bubbles.Parent = bubble
	ambient(ambientParent, "ReefAmbience", Vector3.new(0, -10, 650), "WaterLap")
	-- A surface mooring marks the reef from the hub. The sub outpost pad is here.
	local outpost = outpost_for("reef-sub")
	if outpost then
		build_water_float(reef, outpost, REEF_LIGHT)
	end
	return reef
end

-- ------------------------------------------------------------------- ocean

local function build_ocean(world: Instance, veins: { Vector3 }): ()
	local ocean = folder(world, "Ocean")
	local water = Layout.water()
	local width = water.maxX - water.minX
	local depth = water.maxZ - water.minZ
	-- A BasePart axis cannot exceed 2,048 studs. Split the 3,980-stud floor into
	-- legal quadrants so the outer island routes actually have a seabed under them.
	local function tiled_floor(
		name: string,
		size: Vector3,
		at: Vector3,
		color: Color3,
		material: Enum.Material,
		parent: Instance,
		collide: boolean
	): ()
		local columns = math.max(1, math.ceil(size.X / 2048))
		local rows = math.max(1, math.ceil(size.Z / 2048))
		local tileX = size.X / columns
		local tileZ = size.Z / rows
		for column = 0, columns - 1 do
			for row = 0, rows - 1 do
				local tile = part(
					string.format("%s_%02d_%02d", name, column, row),
					Vector3.new(tileX, size.Y, tileZ),
					at + Vector3.new(-size.X / 2 + tileX * (column + 0.5), 0, -size.Z / 2 + tileZ * (row + 0.5)),
					color,
					material,
					parent,
					collide
				)
				tile.CanQuery = collide
			end
		end
	end
	tiled_floor("Seafloor", Vector3.new(width, 4, depth), Vector3.new(0, -20, 0), SAND_WET, Enum.Material.Sand, ocean, true)
	tiled_floor("SeafloorBasin", Vector3.new(width * 0.8, 14, depth * 0.8), Vector3.new(0, -28, 0), ROCK_DARK, Enum.Material.Rock, ocean, false)
	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		terrain:FillBlock(CFrame.new(0, -9.5, 0), Vector3.new(width, 16, depth), Enum.Material.Water)
		terrain.WaterWaveSize = 0.5
		terrain.WaterWaveSpeed = 5
		terrain.WaterColor = Color3.fromRGB(54, 162, 184)
		terrain.WaterTransparency = 0.18
		terrain.WaterReflectance = 0.28
	end

	-- One continuous ocean: the terrain water block above is the only swimming surface and
	-- it now covers the whole map, volcano included. Three huge translucent sheets under it
	-- give a shallow-to-deep tint from the air without adding a second surface a swimmer
	-- could stand on: they do not collide and do not answer a raycast.
	local bands = {
		{ y = -5.5, color = Color3.fromRGB(104, 216, 216), alpha = 0.7, scale = 0.995 },
		{ y = -13, color = Color3.fromRGB(32, 138, 170), alpha = 0.78, scale = 0.97 },
		{ y = -21, color = Color3.fromRGB(12, 64, 98), alpha = 0.86, scale = 0.94 },
	}
	for index, band in bands do
		for column = 0, 1 do
			for row = 0, 1 do
				local sizeX = width * band.scale / 2
				local sizeZ = depth * band.scale / 2
				local sheet = part(
					string.format("DepthBand_%d_%d_%d", index, column, row),
					Vector3.new(sizeX, 0.14, sizeZ),
					Vector3.new(-sizeX / 2 + sizeX * column, band.y, -sizeZ / 2 + sizeZ * row),
					band.color,
					Enum.Material.SmoothPlastic,
					ocean,
					false
				)
				sheet.Transparency = band.alpha
				sheet.CanQuery = false
				sheet.CastShadow = false
			end
		end
	end

	-- A still foam ring on every shore, so the waterline reads from the air and from a boat
	-- deck. Flat, half transparent and non-colliding: the beach walk is unchanged.
	for _, island in Layout.islands() do
		local segments = 18
		local mid = island.radius + 9
		local segmentWidth = 2 * mid * math.tan(math.pi / segments) * 1.7
		for index = 1, segments do
			local angle = (index - 1) * math.pi * 2 / segments
			local foam = part(
				string.format("ShorelineFoam_%s_%02d", island.id, index),
				Vector3.new(segmentWidth, 0.12, 9),
				Vector3.new(island.x + math.cos(angle) * mid, 0.1, island.z + math.sin(angle) * mid),
				WHITE,
				Enum.Material.SmoothPlastic,
				ocean,
				false
			)
			foam.Transparency = 0.55
			foam.CanQuery = false
			foam.CastShadow = false
			foam.CFrame = CFrame.new(foam.Position) * CFrame.Angles(0, -angle + math.pi / 2, 0)
		end
	end

	local rocks = Random.new(5701)
	for index = 1, 24 do
		local angle = rocks:NextNumber(0, math.pi * 2)
		local distance = rocks:NextNumber(600, 1710)
		local rock = part(
			string.format("OceanRock_%02d", index),
			Vector3.new(rocks:NextNumber(5, 20), rocks:NextNumber(4, 14), rocks:NextNumber(5, 20)),
			Vector3.new(math.cos(angle) * distance, -18.5, math.sin(angle) * distance),
			if index % 2 == 0 then ROCK else ROCK_DARK,
			Enum.Material.Rock,
			ocean,
			false
		)
		rock.Shape = Enum.PartType.Ball
		rock.CFrame = rock.CFrame * CFrame.Angles(0, rocks:NextNumber(0, math.pi * 2), 0)
	end
	for index = 1, 26 do
		local angle = rocks:NextNumber(0, math.pi * 2)
		local distance = rocks:NextNumber(710, 920)
		part(
			string.format("Kelp_%02d", index),
			Vector3.new(0.8, rocks:NextNumber(10, 24), 0.8),
			Vector3.new(math.cos(angle) * distance, -6, math.sin(angle) * distance),
			Color3.fromRGB(54, 134, 86),
			Enum.Material.Grass,
			ocean,
			false
		)
	end

	-- Buoys trace each ferry channel. They are deliberately sparse: a sightline, not a
	-- fence. Their colour matches the destination island.
	for _, island in Layout.islands() do
		local color = Color3.fromRGB(island.accent[1], island.accent[2], island.accent[3])
		for _, t in ipairs({ 0.32, 0.45, 0.58 }) do
			local x = island.x * t
			local z = island.z * t
			local buoy = part(
				string.format("Buoy_%s_%d", island.id, math.floor(t * 100)),
				Vector3.new(2.2, 4.4, 2.2),
				Vector3.new(x, -0.2, z),
				color,
				Enum.Material.Neon,
				ocean,
				false
			)
			buoy.Shape = Enum.PartType.Cylinder
			-- A Roblox cylinder's axle is local X. Rotate it upright so the buoy stands
			-- in the water instead of lying across the channel like a log.
			buoy.CFrame = CFrame.new(x, -0.2, z) * CFrame.Angles(0, 0, math.rad(90))
			local light = Instance.new("PointLight")
			light.Range = 18
			light.Brightness = 1.1
			light.Color = color
			light.Parent = buoy
		end
	end

	-- The reef lanes need visible markers from above.
	for index, z in ipairs({ 590, 650, 710 }) do
		local marker = part("ReefMarker_" .. index, Vector3.new(1.4, 1.4, 1.4), Vector3.new(0, 0.2, z), REEF_LIGHT, Enum.Material.Neon, ocean, false)
		local light = Instance.new("PointLight")
		light.Range = 22
		light.Brightness = 1.4
		light.Color = REEF_LIGHT
		light.Parent = marker
	end

	for _, vein in veins do
		local ring = part("ReefSeam_" .. tostring(vein.X) .. "_" .. tostring(vein.Z), Vector3.new(10, 0.2, 10), Vector3.new(vein.X, vein.Y - 1.6, vein.Z), REEF_LIGHT, Enum.Material.Neon, ocean, false)
		ring.Transparency = 0.6
	end
end

local function build_cairn(parent: Instance, x: number, z: number): ()
	local group = folder(parent, "WayfarersCairn")
	local stones = {
		{ size = Vector3.new(14, 2, 13), y = 1 },
		{ size = Vector3.new(10.5, 2, 9.5), y = 3 },
		{ size = Vector3.new(7.5, 2, 7), y = 5 },
		{ size = Vector3.new(5, 2, 4.8), y = 7 },
		{ size = Vector3.new(3, 2, 3), y = 9 },
	}
	for index, spec in ipairs(stones) do
		local stone = part(
			string.format("CairnStone_%02d", index),
			spec.size,
			Vector3.new(x, spec.y, z),
			if index % 2 == 0 then Color3.fromRGB(148, 156, 160) else Color3.fromRGB(102, 110, 114),
			Enum.Material.Rock,
			group,
			true
		)
		stone.CFrame = stone.CFrame * CFrame.Angles(0, math.rad(index * 23), 0)
	end
	local beacon = part("CairnBeacon", Vector3.new(2.6, 5, 2.6), Vector3.new(x, 12.5, z), GOLD, Enum.Material.Neon, group, false)
	local light = Instance.new("PointLight")
	light.Range = 34
	light.Brightness = 1.7
	light.Color = GOLD
	light.Parent = beacon
	sign_board(group, "CairnSign", Vector3.new(x + 14, 0, z + 6), "WAYFARER'S CAIRN", "NINE ISLANDS · ROAM FREE", GOLD)
end

local function build_camp(parent: Instance, x: number, z: number): ()
	local group = folder(parent, "SunriseCamp")
	-- The Gateway Meadow scene already builds the stone ring; the camp fills it with a
	-- fire and two logs instead of stacking a second ring on the same grass.
	local fire = part("CampFire", Vector3.new(3, 0.6, 3), Vector3.new(x, 0.35, z), Color3.fromRGB(255, 140, 72), Enum.Material.Neon, group, false)
	local light = Instance.new("PointLight")
	light.Range = 26
	light.Brightness = 1.8
	light.Color = Color3.fromRGB(255, 170, 92)
	light.Parent = fire
	part("CampLogA", Vector3.new(8, 0.6, 0.8), Vector3.new(x, 0.35, z + 4), WOOD_DARK, Enum.Material.Wood, group, false).CFrame *= CFrame.Angles(0, math.rad(18), 0)
	part("CampLogB", Vector3.new(8, 0.6, 0.8), Vector3.new(x, 0.35, z - 4), WOOD_DARK, Enum.Material.Wood, group, false).CFrame *= CFrame.Angles(0, math.rad(-18), 0)
end

-- A raised rock tor gives the Skyreach "highest grass" note a real place to stand.
-- Six broad steps let a player walk up instead of needing a jump.
build_high_tor = function(parent: Instance, sky: Layout.Sky): ()
	local group = folder(parent, "SkyHighTor")
	local x = sky.x - 58
	local z = sky.z - 208
	disc("SkyHighTorRock", 27, 7, Vector3.new(x, sky.top + 2.5, z), ROCK, Enum.Material.Rock, group, true)
	disc("SkyHighTorGrass", 24, 1, Vector3.new(x, sky.top + 5.7, z), SKY_GRASS, Enum.Material.Grass, group, true)
	for index = 1, 6 do
		part(
			string.format("SkyHighStep_%02d", index),
			Vector3.new(18, 0.8, 6),
			Vector3.new(x, sky.top + 0.4 + index * 0.8, z + 33 - index * 5),
			Color3.fromRGB(154, 164, 168),
			Enum.Material.Rock,
			group,
			true
		)
	end
	part("SkyHighStandingStone", Vector3.new(2.4, 9, 2.4), Vector3.new(x + 12, sky.top + 10.5, z + 6), Color3.fromRGB(176, 186, 190), Enum.Material.Rock, group, true)
	part("SkyHighStandingStoneCap", Vector3.new(3, 1, 3), Vector3.new(x + 12, sky.top + 15.5, z + 6), GOLD, Enum.Material.Neon, group, false)
	local path = part("SkyHighPath", Vector3.new(12, 0.2, 250), Vector3.new(sky.x, sky.top + 0.1, sky.z - 140), SAND, Enum.Material.Sandstone, group, false)
	path.CanQuery = false
end

-- ------------------------------------------------------------------- main

local function build_veins(world: Instance): { Vector3 }
	local group = folder(world, "IslandSeams")
	local veins: { Vector3 } = {}
	for index, island in Layout.islands() do
		for seam = 1, 2 do
			local angle = index * 1.37 + seam * 2.4
			local distance = island.radius * 0.62
			local at = Vector3.new(island.x + math.cos(angle) * distance, island.top + 0.1, island.z + math.sin(angle) * distance)
			table.insert(veins, at)
			local ring = folder(group, island.id .. "_Seam_" .. seam)
			-- A real rock collar, not a pebble circle: eight tall stones form a mouth
			-- around the vein and the gem sits recessed inside it. The collar is
			-- decorative, so it never blocks the mining ray or the player.
			part(
				"SeamMouth",
				Vector3.new(11, 1.2, 11),
				Vector3.new(at.X, island.top - 0.5, at.Z),
				Color3.fromRGB(58, 62, 66),
				Enum.Material.Rock,
				ring,
				false
			)
			for stone = 1, 8 do
				local stoneAngle = stone / 8 * math.pi * 2
				part(
					string.format("SeamStone_%02d", stone),
					Vector3.new(4.2, 5.5, 4.2),
					Vector3.new(at.X + math.cos(stoneAngle) * 5.6, island.top + 2.2, at.Z + math.sin(stoneAngle) * 5.6),
					Color3.fromRGB(120, 128, 132),
					Enum.Material.Rock,
					ring,
					false
				)
			end
		end
	end
	local sky = Layout.sky()
	table.insert(veins, Vector3.new(sky.x + 90, sky.top + 0.1, sky.z + 45))
	table.insert(veins, Vector3.new(sky.x - 105, sky.top + 0.1, sky.z - 55))
	-- Two underwater seams give Glasswater Deeps real mining content.
	table.insert(veins, Vector3.new(110, -16, 690))
	table.insert(veins, Vector3.new(-115, -16, 700))
	return veins
end

local function build_world(parent: Instance, templates: MapKit.TemplateMap): Build
	local world = Instance.new("Folder")
	world.Name = "VerdantWilds"
	world:SetAttribute("TerritoryId", "quarry")
	world:SetAttribute("TerritoryName", "Glasswater Archipelago")
	world:SetAttribute("Layout", "Archipelago")
	world:SetAttribute("IslandCount", #Layout.islands())
	world:SetAttribute("BiomeCount", #Layout.biomes())
	world:SetAttribute("OceanSurface", Layout.water().surface)
	world:SetAttribute("SkyTop", Layout.sky().top)
	world:SetAttribute("WorldSize", Layout.water().maxX - Layout.water().minX)
	world:SetAttribute("TravelModes", "land,water,sky")
	world.Parent = parent

	local problems = Layout.validate()
	if #problems > 0 then
		warn("[archipelago] layout failed: " .. table.concat(problems, "; "))
	end

	local docks = folder(world, "Docks")
	local islandByID: { [string]: Layout.Island } = {}
	for _, island in Layout.islands() do
		islandByID[island.id] = island
	end
	local veins = build_veins(world)
	local islandVeins: { [string]: { Vector3 } } = {}
	for _, vein in veins do
		for _, island in Layout.islands() do
			local dx = vein.X - island.x
			local dz = vein.Z - island.z
			if math.sqrt(dx * dx + dz * dz) <= island.radius then
				local list = islandVeins[island.id]
				if not list then
					list = {}
					islandVeins[island.id] = list
				end
				table.insert(list, vein)
			end
		end
	end

	for _, island in Layout.islands() do
		local color = Color3.fromRGB(island.accent[1], island.accent[2], island.accent[3])
		local group = build_base(
			world,
			island.id,
			island.name,
			island.x,
			island.z,
			island.radius,
			island.top,
			FLOOR_COLOR[island.id] or MEADOW,
			FLOOR_MATERIAL[island.id] or Enum.Material.Grass,
			false
		)
		mount_content(group, island, templates)
		if island.id == "meadow" then
			-- Build from the same legacy points the Field Guide maps, not from
			-- coordinates that only happened to match the old land ring.
			local gateAt = Layout.place("Gateway Meadow", { x = 0, y = 0, z = 44 })
			local cairnAt = Layout.place("Gateway Meadow", { x = 22, y = 0, z = 190 })
			local campAt = Layout.place("Gateway Meadow", { x = -14, y = 0, z = 96 })
			MapKit.arch(group, "WayfarersGate", Vector3.new(gateAt.x, 0, gateAt.z), 0, 18, 11, GOLD)
			build_cairn(group, cairnAt.x, cairnAt.z)
			build_camp(group, campAt.x, campAt.z)
		end
		local dock = Layout.dock(island.id)
		local seams = islandVeins[island.id] or {}
		if dock then
			scatter_island(group, island, templates, dock, seams)
		end
		ground_cover(group, island, seams)
	end

	build_hub(world, templates)
	build_sky(world, templates, {
		Vector3.new(Layout.sky().x + 90, Layout.sky().top, Layout.sky().z + 45),
		Vector3.new(Layout.sky().x - 105, Layout.sky().top, Layout.sky().z - 55),
	})

	for _, dock in Layout.docks() do
		if dock.island == "hub" then
			build_dock(docks, dock, {
				id = "hub",
				name = "Glasswater Harbor",
				x = 0,
				z = 0,
				radius = 300,
				top = 0,
				scale = 1,
				accent = { 124, 212, 128 },
				content = "meadow",
				keys = {},
				scatter = 0,
			}, GOLD)
		elseif dock.island == "sky" then
			build_sky_landing(docks, GOLD)
		else
			local island = islandByID[dock.island]
			if island then
				build_dock(docks, dock, island, Color3.fromRGB(island.accent[1], island.accent[2], island.accent[3]))
				local outpost = outpost_for(island.id .. "-ferry")
				if outpost then
					build_water_float(docks, outpost, Color3.fromRGB(island.accent[1], island.accent[2], island.accent[3]))
				end
			end
		end
	end
	local hubOutpost = outpost_for("hub-ferry")
	if hubOutpost then
		build_water_float(docks, hubOutpost, GOLD)
	end

	build_reef(world, world)
	build_ocean(world, veins)

	-- The sky island is built with its own seam rings; add a dock marker on its north
	-- edge so the Manta landing is readable from the hub.
	ambient(world, "ArchipelagoSurf", Vector3.new(0, -1, 250), "WaterLap")
	for _, island in Layout.islands() do
		ambient(world, "IslandWind_" .. island.id, Vector3.new(island.x, island.top + 3, island.z), "CanyonWind")
	end
	world:SetAttribute("DockCount", #Layout.docks())
	world:SetAttribute("OutpostCount", #Layout.outposts())
	return {
		folder = world,
		veins = veins,
		biomes = Layout.biomes(),
	}
end

-- A small presentation layer on top of DayNight: physical sun rays, shallow depth of
-- field, clouds and warmer colour. It never overwrites the day/night curve itself.
local function presentation(): ()
	Lighting.EnvironmentDiffuseScale = 0.5
	Lighting.EnvironmentSpecularScale = 0.5
	Lighting.GlobalShadows = true
	Lighting.ShadowSoftness = 0.28

	local bloom = Lighting:FindFirstChildOfClass("BloomEffect")
	if not bloom then
		bloom = Instance.new("BloomEffect")
		bloom.Parent = Lighting
	end
	bloom.Intensity = 0.75
	bloom.Size = 30
	bloom.Threshold = 1.0

	local color = Lighting:FindFirstChildOfClass("ColorCorrectionEffect")
	if not color then
		color = Instance.new("ColorCorrectionEffect")
		color.Parent = Lighting
	end
	color.Brightness = 0.02
	color.Contrast = 0.14
	color.Saturation = 0.2
	color.TintColor = Color3.fromRGB(255, 247, 234)

	local rays = Lighting:FindFirstChildOfClass("SunRaysEffect")
	if not rays then
		rays = Instance.new("SunRaysEffect")
		rays.Parent = Lighting
	end
	rays.Intensity = 0.08
	rays.Spread = 0.45

	local atmosphere = Lighting:FindFirstChildOfClass("Atmosphere")
	if not atmosphere then
		atmosphere = Instance.new("Atmosphere")
		atmosphere.Parent = Lighting
	end
	-- A soft warm haze gives the horizon depth and keeps the new ocean from looking
	-- like a flat blue plane. It is intentionally subtle under the day/night curve.
	atmosphere.Density = 0.26
	atmosphere.Offset = 0.15
	atmosphere.Color = Color3.fromRGB(222, 226, 218)
	atmosphere.Decay = Color3.fromRGB(116, 126, 142)
	atmosphere.Glare = 0.08
	atmosphere.Haze = 0.9

	local dof = Lighting:FindFirstChildOfClass("DepthOfFieldEffect")
	if not dof then
		dof = Instance.new("DepthOfFieldEffect")
		dof.Parent = Lighting
	end
	dof.NearIntensity = 0.02
	dof.FarIntensity = 0.025
	dof.FocusDistance = 90
	dof.InFocusRadius = 130

	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		local clouds = terrain:FindFirstChildOfClass("Clouds")
		if not clouds then
			clouds = Instance.new("Clouds")
			clouds.Parent = terrain
		end
		clouds.Cover = 0.38
		clouds.Density = 0.42
		clouds.Color = Color3.fromRGB(255, 252, 246)
		clouds.Enabled = true
	end
end

return { build = build_world, presentation = presentation }
