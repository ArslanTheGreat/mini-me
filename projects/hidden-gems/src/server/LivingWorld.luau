--!strict
-- v55 Living World runtime.
--
-- Three persistent loops share one server-owned stage:
--   1. waystones and rare creature sightings fill a personal Field Guide;
--   2. three wayfarers offer a short exploration quest and reward the return trip;
--   3. echo wisps respawn on a per-player timer, so the guide keeps producing discovery
--      moments after every authored page has been read.
--
-- All rewards are validated here. The client only asks to advance a dialogue choice; it
-- cannot mark a discovery, finish a quest or move a mythical.

local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Discoveries = require(Shared:WaitForChild("Discoveries"))
local Layout = require(Shared:WaitForChild("ArchipelagoLayout"))
local Mythicals = require(Shared:WaitForChild("Mythicals"))
local Wayfarers = require(Shared:WaitForChild("Wayfarers"))

local function placed(biome: string, point: { x: number, y: number, z: number }): Vector3
	local mapped = Layout.place(biome, point)
	return Vector3.new(mapped.x, mapped.y, mapped.z)
end

export type RuntimeState = {
	codex: { [string]: boolean },
	quests: { [string]: string },
	echoes: number,
	gems: number,
	dirty: boolean,
}

export type Bindings = {
	actionRemote: RemoteEvent,
	notify: (Player, any, string) -> (),
	publish: (Player, any) -> (),
}

type Dialogue = {
	npc: string,
	node: string,
}

type NpcRuntime = {
	npc: Wayfarers.NPC,
	model: Model,
	base: Vector3,
	yaw: number,
	phase: number,
	orb: BasePart?,
}

type WorldMarker = {
	entry: Discoveries.Entry,
	model: Model,
	position: Vector3,
}

type MythicalRuntime = {
	def: Mythicals.Mythical,
	model: Model,
	primary: BasePart,
	animate: ((CFrame, number) -> ())?,
	burst: ParticleEmitter?,
	position: Vector3,
	phase: number,
}

type EchoNode = {
	site: Discoveries.EchoSite,
	model: Model,
	base: Vector3,
	phase: number,
	collected: { [Player]: number },
}

local ECHO_COOLDOWN = 240
local ECHO_COUNT = 18

local LivingWorld = {}
local started = false
local bound: { [Player]: RuntimeState } = {}
local dialogues: { [Player]: Dialogue } = {}
local lastAction: { [Player]: number } = {}
local dialogueSerial: { [Player]: number } = {}
local announcedReady: { [Player]: { [string]: boolean } } = {}
local npcRuntimes: { NpcRuntime } = {}
local markers: { WorldMarker } = {}
local mythicalRuntimes: { MythicalRuntime } = {}
local echoNodes: { EchoNode } = {}
local rng = Random.new()

local BINDINGS: Bindings? = nil

local function fire_action(player: Player, message: string)
	local bindings = BINDINGS
	local state = bound[player]
	if not bindings or not state then
		return
	end
	bindings.publish(player, state)
	bindings.notify(player, state, message)
end

local function part(
	name: string,
	size: Vector3,
	cframe: CFrame,
	color: Color3,
	material: Enum.Material,
	parent: Instance
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.CFrame = cframe
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function sphere(
	name: string,
	size: Vector3,
	cframe: CFrame,
	color: Color3,
	material: Enum.Material,
	parent: Instance
): Part
	local item = part(name, size, cframe, color, material, parent)
	item.Shape = Enum.PartType.Ball
	return item
end

local function add_light(parent: BasePart, color: Color3, range: number, brightness: number): PointLight
	local light = Instance.new("PointLight")
	light.Color = color
	light.Range = range
	light.Brightness = brightness
	light.Shadows = false
	light.Parent = parent
	return light
end

local function add_particles(parent: BasePart, color: Color3, rate: number, speed: number)
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = "MagicMotes"
	emitter.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	emitter.Rate = rate
	emitter.Lifetime = NumberRange.new(0.5, 1.4)
	emitter.Speed = NumberRange.new(speed * 0.4, speed)
	emitter.SpreadAngle = Vector2.new(30, 30)
	emitter.Size = NumberSequence.new(0.18)
	emitter.LightEmission = 1
	emitter.Color = ColorSequence.new(color)
	emitter.Parent = parent
	return emitter
end

local function add_nameplate(head: BasePart, npc: Wayfarers.NPC)
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "WayfarerTag"
	billboard.Size = UDim2.fromOffset(246, 82)
	billboard.StudsOffset = Vector3.new(0, 2.4, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 120
	billboard.LightInfluence = 0
	billboard.Parent = head

	local frame = Instance.new("Frame")
	frame.Name = "Plate"
	frame.Size = UDim2.fromScale(1, 1)
	frame.BackgroundColor3 = Color3.fromRGB(9, 14, 22)
	frame.BackgroundTransparency = 0.16
	frame.BorderSizePixel = 0
	frame.Parent = billboard

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = frame

	local stroke = Instance.new("UIStroke")
	stroke.Color = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	stroke.Transparency = 0.25
	stroke.Thickness = 1.5
	stroke.Parent = frame

	local name = Instance.new("TextLabel")
	name.BackgroundTransparency = 1
	name.Position = UDim2.fromOffset(10, 7)
	name.Size = UDim2.new(1, -20, 0, 24)
	name.Font = Enum.Font.GothamBold
	name.Text = string.upper(npc.name)
	name.TextColor3 = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	name.TextSize = 16
	name.TextXAlignment = Enum.TextXAlignment.Left
	name.Parent = frame

	local role = Instance.new("TextLabel")
	role.BackgroundTransparency = 1
	role.Position = UDim2.fromOffset(10, 31)
	role.Size = UDim2.new(1, -20, 0, 18)
	role.Font = Enum.Font.Gotham
	role.Text = npc.role
	role.TextColor3 = Color3.fromRGB(208, 220, 230)
	role.TextSize = 11
	role.TextXAlignment = Enum.TextXAlignment.Left
	role.Parent = frame

	local hint = Instance.new("TextLabel")
	hint.BackgroundTransparency = 1
	hint.Position = UDim2.fromOffset(10, 54)
	hint.Size = UDim2.new(1, -20, 0, 18)
	hint.Font = Enum.Font.GothamBold
	hint.Text = "TALK  ·  PRESS E"
	hint.TextColor3 = Color3.fromRGB(npc.trim[1], npc.trim[2], npc.trim[3])
	hint.TextSize = 10
	hint.TextXAlignment = Enum.TextXAlignment.Left
	hint.Parent = frame
end

local function build_wayfarer(npc: Wayfarers.NPC, parent: Instance): NpcRuntime?
	local model = Instance.new("Model")
	model.Name = "Wayfarer_" .. npc.id
	model:SetAttribute("WayfarerId", npc.id)
	model:SetAttribute("QuestId", npc.quest.id)
	model.Parent = parent

	local coat = Color3.fromRGB(npc.coat[1], npc.coat[2], npc.coat[3])
	local trim = Color3.fromRGB(npc.trim[1], npc.trim[2], npc.trim[3])
	local accent = Color3.fromRGB(npc.accent[1], npc.accent[2], npc.accent[3])
	local skin = Color3.fromRGB(232, 198, 170)

	local basePart = part("Base", Vector3.new(5.8, 0.2, 5.8), CFrame.new(0, 0.1, 0), Color3.fromRGB(26, 34, 42), Enum.Material.Slate, model)
	-- The model must pivot at the feet, not at the head. Otherwise every idle frame would
	-- move the head to the trail and sink the whole wayfarer into the ground.
	basePart.PivotOffset = CFrame.new(0, -0.1, 0)
	part("Robe", Vector3.new(2.5, 3.7, 1.8), CFrame.new(0, 2.0, 0), coat, Enum.Material.Fabric, model)
	part("Torso", Vector3.new(2.15, 2.4, 1.55), CFrame.new(0, 4.8, 0), coat, Enum.Material.Fabric, model)
	part("Sash", Vector3.new(2.2, 0.35, 1.6), CFrame.new(0, 3.7, 0), trim, Enum.Material.Fabric, model)
	part("Collar", Vector3.new(2.3, 0.3, 1.65), CFrame.new(0, 5.85, 0), trim, Enum.Material.Fabric, model)

	local head = sphere("Head", Vector3.new(1.65, 1.7, 1.65), CFrame.new(0, 6.85, -0.18), skin, Enum.Material.SmoothPlastic, model)
	part("HoodTop", Vector3.new(2.15, 0.32, 1.95), CFrame.new(0, 7.72, 0.3), coat, Enum.Material.Fabric, model)
	part("HoodLeft", Vector3.new(0.35, 2.35, 1.95), CFrame.new(-1.02, 7.1, 0.28), coat, Enum.Material.Fabric, model)
	part("HoodRight", Vector3.new(0.35, 2.35, 1.95), CFrame.new(1.02, 7.1, 0.28), coat, Enum.Material.Fabric, model)
	part("HoodBrim", Vector3.new(2.2, 0.2, 0.35), CFrame.new(0, 7.35, -0.95), trim, Enum.Material.Fabric, model)
	sphere("EyeLeft", Vector3.new(0.18, 0.18, 0.12), CFrame.new(-0.32, 6.95, -0.96), accent, Enum.Material.Neon, model)
	sphere("EyeRight", Vector3.new(0.18, 0.18, 0.12), CFrame.new(0.32, 6.95, -0.96), accent, Enum.Material.Neon, model)

	part("ArmLeft", Vector3.new(0.72, 2.5, 0.72), CFrame.new(-1.4, 4.45, 0) * CFrame.Angles(0, 0, math.rad(-7)), coat, Enum.Material.Fabric, model)
	part("ArmRight", Vector3.new(0.72, 2.5, 0.72), CFrame.new(1.4, 4.45, 0) * CFrame.Angles(0, 0, math.rad(7)), coat, Enum.Material.Fabric, model)
	part("HandLeft", Vector3.new(0.52, 0.5, 0.52), CFrame.new(-1.5, 3.15, -0.04), skin, Enum.Material.SmoothPlastic, model)
	part("HandRight", Vector3.new(0.52, 0.5, 0.52), CFrame.new(1.5, 3.15, -0.04), skin, Enum.Material.SmoothPlastic, model)

	part("Rune", Vector3.new(0.72, 0.72, 0.08), CFrame.new(0, 4.85, -0.82) * CFrame.Angles(0, 0, math.rad(45)), accent, Enum.Material.Neon, model)
	part("Satchel", Vector3.new(1.5, 1.25, 0.7), CFrame.new(0, 3.55, 0.94), trim, Enum.Material.Fabric, model)

	part("Staff", Vector3.new(0.22, 5.6, 0.22), CFrame.new(2.15, 3.4, -0.05), Color3.fromRGB(93, 66, 43), Enum.Material.Wood, model)
	part("StaffGrip", Vector3.new(0.32, 0.4, 0.32), CFrame.new(2.15, 3.2, -0.05), trim, Enum.Material.Fabric, model)
	local orb = sphere("StaffOrb", Vector3.new(0.78, 0.78, 0.78), CFrame.new(2.15, 6.35, -0.05), accent, Enum.Material.Neon, model)
	add_light(orb, accent, 16, 1.6)
	add_particles(orb, accent, 5, 1.4)

	part("Halo", Vector3.new(1.9, 0.12, 1.9), CFrame.new(0, 8.55, 0) * CFrame.Angles(0, math.rad(45), 0), accent, Enum.Material.Neon, model)
	part("HaloInner", Vector3.new(1.4, 0.14, 1.4), CFrame.new(0, 8.54, 0) * CFrame.Angles(0, math.rad(45), 0), Color3.fromRGB(22, 30, 42), Enum.Material.SmoothPlastic, model)

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "TalkPrompt"
	prompt.ActionText = "Talk"
	prompt.ObjectText = npc.name
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 16
	prompt.RequiresLineOfSight = false
	prompt.KeyboardKeyCode = Enum.KeyCode.E
	prompt.Parent = head

	prompt.Triggered:Connect(function(player: Player)
		LivingWorld.talk(player, npc.id)
	end)

	add_nameplate(head, npc)

	-- The authored position is the meeting point at chest height. The archipelago mapper
	-- moves the v54 coordinate onto this biome's island, then the model stands one stud
	-- lower so its base rests on the trail, dock or sky island.
	local base = placed(npc.biome, npc.position) - Vector3.new(0, 1, 0)
	model.PrimaryPart = basePart
	model:PivotTo(CFrame.new(base) * CFrame.Angles(0, npc.yaw, 0))

	return {
		npc = npc,
		model = model,
		base = base,
		yaw = npc.yaw,
		phase = npc.position.z * 0.01,
		orb = orb,
	}
end

local function build_marker(entry: Discoveries.Entry, parent: Instance): WorldMarker
	local model = Instance.new("Model")
	model.Name = "Waystone_" .. entry.id
	model:SetAttribute("DiscoveryId", entry.id)
	model:SetAttribute("DiscoveryKind", entry.kind)
	model.Parent = parent

	local color = Color3.fromRGB(entry.color[1], entry.color[2], entry.color[3])
	local position = placed(entry.biome, entry.position)
	-- Discovery centres are at chest height for a forgiving proximity check. The stone
	-- itself belongs on the ground, one stud below that centre.
	local ground = position - Vector3.new(0, 1, 0)

	part("Base", Vector3.new(5.2, 0.28, 5.2), CFrame.new(ground), Color3.fromRGB(44, 52, 58), Enum.Material.Rock, model)
	part("Plinth", Vector3.new(2.6, 0.55, 2.6), CFrame.new(ground + Vector3.new(0, 0.4, 0)), Color3.fromRGB(70, 78, 82), Enum.Material.Slate, model)
	local obelisk = part(
		"Obelisk",
		Vector3.new(1.15, 4.3, 1.15),
		CFrame.new(ground + Vector3.new(0, 2.7, 0)),
		Color3.fromRGB(28, 38, 46),
		Enum.Material.Basalt,
		model
	)
	for index, offset in ipairs({
		Vector3.new(-1.6, 1.1, 0.3),
		Vector3.new(1.45, 1.6, -0.2),
		Vector3.new(0.1, 1.25, 1.55),
	}) do
		local shard = part(
			string.format("Shard_%02d", index),
			Vector3.new(0.55, 1.8 + index * 0.2, 0.55),
			CFrame.new(ground + offset) * CFrame.Angles(math.rad(index * 17), 0, math.rad(index * 11)),
			color,
			Enum.Material.Glass,
			model
		)
		shard.Transparency = 0.16
	end
	-- The Quiet Ring promises a stone circle, not a lone waystone. Seven low standing
	-- stones make the hint true as soon as the player reaches the Mossback loop.
	if entry.id == "mossback_ring" then
		for index = 1, 7 do
			local angle = index / 7 * math.pi * 2
			part(
				string.format("RingStone_%02d", index),
				Vector3.new(1.4, 1.9, 1.0),
				CFrame.new(ground + Vector3.new(math.cos(angle) * 6.2, 0.95, math.sin(angle) * 6.2))
					* CFrame.Angles(0, -angle, math.rad(8)),
				Color3.fromRGB(64, 78, 70),
				Enum.Material.Rock,
				model
			)
		end
	end
	local rune = part(
		"Rune",
		Vector3.new(0.82, 0.82, 0.08),
		CFrame.new(ground + Vector3.new(0, 3.1, -0.62)) * CFrame.Angles(0, 0, math.rad(45)),
		color,
		Enum.Material.Neon,
		model
	)
	add_light(rune, color, 20, 1.5)
	add_particles(rune, color, 7, 1.8)

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "WaystoneTag"
	billboard.Size = UDim2.fromOffset(220, 58)
	billboard.StudsOffset = Vector3.new(0, 4.5, 0)
	billboard.AlwaysOnTop = false
	billboard.MaxDistance = 85
	billboard.LightInfluence = 0
	billboard.Parent = obelisk

	local tag = Instance.new("TextLabel")
	tag.BackgroundTransparency = 1
	tag.Size = UDim2.fromScale(1, 1)
	tag.Font = Enum.Font.GothamBold
	tag.Text = "FIELD NOTE  ·  " .. string.upper(entry.name)
	tag.TextColor3 = color
	tag.TextSize = 13
	tag.TextStrokeColor3 = Color3.fromRGB(5, 8, 14)
	tag.TextStrokeTransparency = 0.35
	tag.TextWrapped = true
	tag.Parent = billboard

	return { entry = entry, model = model, position = position }
end

local function add_effect(parent: BasePart, color: Color3, accent: Color3, rate: number): ParticleEmitter
	local emitter = add_particles(parent, accent, rate, 2.6)
	emitter.Lifetime = NumberRange.new(0.7, 1.8)
	emitter.Size = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.24),
		NumberSequenceKeypoint.new(1, 0),
	})
	emitter.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, accent),
		ColorSequenceKeypoint.new(1, color),
	})
	local light = add_light(parent, accent, 20, 1.2)
	light.Shadows = false
	return emitter
end

local function add_highlight(model: Model, color: Color3)
	local highlight = Instance.new("Highlight")
	highlight.Name = "MythicalGlow"
	highlight.Adornee = model
	highlight.FillColor = color
	highlight.FillTransparency = 0.88
	highlight.OutlineColor = color
	highlight.OutlineTransparency = 0.32
	highlight.DepthMode = Enum.HighlightDepthMode.AlwaysOnTop
	highlight.Parent = model
end

local function build_stag(def: Mythicals.Mythical, parent: Instance): (Model, BasePart, ((CFrame, number) -> ())?)
	local model = Instance.new("Model")
	model.Name = "Mythical_" .. def.id
	model:SetAttribute("MythicalId", def.id)
	model.Parent = parent
	local color = Color3.fromRGB(def.color[1], def.color[2], def.color[3])
	local accent = Color3.fromRGB(def.accent[1], def.accent[2], def.accent[3])
	local s = def.size / 3.2

	local body = part("Body", Vector3.new(3.4, 2.4, 5.2) * s, CFrame.new(0, 2.9 * s, 0), color, Enum.Material.SmoothPlastic, model)
	-- The orbit target is the ground under the stag, not the middle of its torso. Without
	-- this offset the legs and hooves would sit below the Frost Ridge terrain.
	body.PivotOffset = CFrame.new(0, -2.9 * s, 0)
	part("Chest", Vector3.new(3.0, 2.5, 2.2) * s, CFrame.new(0, 3.2 * s, -1.7 * s), color, Enum.Material.SmoothPlastic, model)
	part("Neck", Vector3.new(1.15, 3.1, 1.15) * s, CFrame.new(0, 4.7 * s, -2.35 * s) * CFrame.Angles(math.rad(-20), 0, 0), color, Enum.Material.SmoothPlastic, model)
	part("Head", Vector3.new(1.45, 1.35, 2.2) * s, CFrame.new(0, 6.0 * s, -3.1 * s), color, Enum.Material.SmoothPlastic, model)
	part("Muzzle", Vector3.new(0.85, 0.72, 1.3) * s, CFrame.new(0, 5.75 * s, -4.2 * s), accent, Enum.Material.SmoothPlastic, model)
	part("EarLeft", Vector3.new(0.4, 1.1, 0.28) * s, CFrame.new(-0.65 * s, 6.9 * s, -2.9 * s) * CFrame.Angles(math.rad(-20), 0, math.rad(-18)), color, Enum.Material.SmoothPlastic, model)
	part("EarRight", Vector3.new(0.4, 1.1, 0.28) * s, CFrame.new(0.65 * s, 6.9 * s, -2.9 * s) * CFrame.Angles(math.rad(-20), 0, math.rad(18)), color, Enum.Material.SmoothPlastic, model)
	sphere("EyeLeft", Vector3.new(0.22, 0.22, 0.16) * s, CFrame.new(-0.55 * s, 6.15 * s, -4.08 * s), accent, Enum.Material.Neon, model)
	sphere("EyeRight", Vector3.new(0.22, 0.22, 0.16) * s, CFrame.new(0.55 * s, 6.15 * s, -4.08 * s), accent, Enum.Material.Neon, model)

	for side, x in { -1, 1 } do
		for row, z in { -1.55, 1.55 } do
			part(
				string.format("Leg_%d_%d", side, row),
				Vector3.new(0.55, 2.5, 0.55) * s,
				CFrame.new(x * 1.2 * s, 1.4 * s, z * s),
				color,
				Enum.Material.SmoothPlastic,
				model
			)
			part(
				string.format("Hoof_%d_%d", side, row),
				Vector3.new(0.63, 0.28, 0.7) * s,
				CFrame.new(x * 1.2 * s, 0.16 * s, z * s),
				accent,
				Enum.Material.Neon,
				model
			)
		end
	end

	-- A crown of branching ice. These are deliberately thin: the silhouette should read
	-- as antlers at 80 studs, not as a second body.
	for index, spec in ipairs({
		{ x = -0.45, y = 7.1, z = -3.5, ax = -25, az = -28, length = 2.6 },
		{ x = 0.45, y = 7.1, z = -3.5, ax = -25, az = 28, length = 2.6 },
		{ x = -0.8, y = 8.2, z = -3.9, ax = -48, az = -15, length = 1.8 },
		{ x = 0.8, y = 8.2, z = -3.9, ax = -48, az = 15, length = 1.8 },
		{ x = -1.15, y = 8.9, z = -4.2, ax = -65, az = -36, length = 1.2 },
		{ x = 1.15, y = 8.9, z = -4.2, ax = -65, az = 36, length = 1.2 },
	}) do
		part(
			string.format("Antler_%02d", index),
			Vector3.new(0.18, spec.length, 0.18) * s,
			CFrame.new(spec.x * s, spec.y * s, spec.z * s) * CFrame.Angles(math.rad(spec.ax), 0, math.rad(spec.az)),
			accent,
			Enum.Material.Neon,
			model
		)
	end
	part("Moonmark", Vector3.new(0.1, 1.1, 0.45) * s, CFrame.new(0, 3.7 * s, 2.62 * s), accent, Enum.Material.Neon, model)
	part("Tail", Vector3.new(0.55, 0.9, 1.35) * s, CFrame.new(0, 3.25 * s, 2.9 * s) * CFrame.Angles(math.rad(-18), 0, 0), accent, Enum.Material.SmoothPlastic, model)

	local trail = add_effect(body, color, accent, 10)
	trail.Lifetime = NumberRange.new(0.8, 1.7)
	add_highlight(model, accent)
	model.PrimaryPart = body

	return model, body, function(rootCF: CFrame, time: number)
		model:PivotTo(rootCF * CFrame.Angles(0, 0, math.sin(time * 1.8) * 0.025))
	end
end

local function build_serpent(def: Mythicals.Mythical, parent: Instance): (Model, BasePart, ((CFrame, number) -> ())?)
	local model = Instance.new("Model")
	model.Name = "Mythical_" .. def.id
	model:SetAttribute("MythicalId", def.id)
	model.Parent = parent
	local color = Color3.fromRGB(def.color[1], def.color[2], def.color[3])
	local accent = Color3.fromRGB(def.accent[1], def.accent[2], def.accent[3])
	local s = def.size / 3.6

	local head = part("Head", Vector3.new(3.4, 2.8, 3.6) * s, CFrame.new(0, 0, 0), color, Enum.Material.SmoothPlastic, model)
	local jaw = part("Jaw", Vector3.new(2.6, 0.7, 2.8) * s, CFrame.new(0, -1.35 * s, 0.2 * s), accent, Enum.Material.SmoothPlastic, model)
	local crown = part("Crown", Vector3.new(2.2, 0.65, 0.5) * s, CFrame.new(0, 1.55 * s, -0.2 * s), accent, Enum.Material.Neon, model)
	sphere("EyeLeft", Vector3.new(0.3, 0.3, 0.22) * s, CFrame.new(-1.2 * s, 0.35 * s, -1.7 * s), accent, Enum.Material.Neon, model)
	sphere("EyeRight", Vector3.new(0.3, 0.3, 0.22) * s, CFrame.new(1.2 * s, 0.35 * s, -1.7 * s), accent, Enum.Material.Neon, model)
	local headParts: { BasePart } = { head, jaw, crown }
	for _, item in model:GetChildren() do
		if item:IsA("BasePart") and item.Name ~= "Head" and item.Name ~= "Jaw" and item.Name ~= "Crown" then
			table.insert(headParts, item)
		end
	end

	type Segment = { part: BasePart, fins: { BasePart }, index: number }
	local segments: { Segment } = {}
	for index = 1, 8 do
		local width = (2.8 - index * 0.18) * s
		local seg = part(
			string.format("Segment_%02d", index),
			Vector3.new(width, width * 0.92, 2.65 * s),
			CFrame.new(0, 0, index * 2.35 * s),
			color,
			Enum.Material.SmoothPlastic,
			model
		)
		local fins: { BasePart } = {}
		for side, x in { -1, 1 } do
			local fin = part(
				string.format("Fin_%02d_%d", index, side),
				Vector3.new(2.4 * s, 0.16 * s, 1.25 * s),
				CFrame.new(x * width * 0.72, 0, index * 2.35 * s) * CFrame.Angles(0, 0, math.rad(x * 22)),
				accent,
				Enum.Material.Neon,
				model
			)
			fin.Transparency = 0.2
			table.insert(fins, fin)
		end
		table.insert(segments, { part = seg, fins = fins, index = index })
	end
	local tail = part("Tail", Vector3.new(1.1, 0.35, 3.2) * s, CFrame.new(0, 0, 20.2 * s), accent, Enum.Material.Neon, model)
	table.insert(segments, { part = tail, fins = {}, index = 9 })

	local trail = add_effect(head, color, accent, 12)
	trail.Lifetime = NumberRange.new(1.0, 2.2)
	add_highlight(model, accent)
	model.PrimaryPart = head

	local headOffsets: { [BasePart]: CFrame } = {}
	for _, item in headParts do
		headOffsets[item] = head.CFrame:ToObjectSpace(item.CFrame)
	end

	return model, head, function(rootCF: CFrame, time: number)
		for _, item in headParts do
			local offset = headOffsets[item]
			if offset then
				item.CFrame = rootCF * offset
			end
		end
		for _, segment in segments do
			local wave = math.sin(time * 2.1 - segment.index * 0.52) * (0.35 + segment.index * 0.07) * s
			local segCF = rootCF * CFrame.new(0, wave, segment.index * 2.35 * s) * CFrame.Angles(0, math.sin(time * 1.7 - segment.index * 0.3) * math.rad(5), 0)
			segment.part.CFrame = segCF
			for finIndex, fin in segment.fins do
				local side = if finIndex % 2 == 0 then 1 else -1
				fin.CFrame = segCF * CFrame.new(side * 1.65 * s, 0, 0) * CFrame.Angles(0, 0, side * math.sin(time * 2.3 - segment.index * 0.4) * math.rad(20))
			end
		end
	end
end

local function build_skywhale(def: Mythicals.Mythical, parent: Instance): (Model, BasePart, ((CFrame, number) -> ())?)
	local model = Instance.new("Model")
	model.Name = "Mythical_" .. def.id
	model:SetAttribute("MythicalId", def.id)
	model.Parent = parent
	local color = Color3.fromRGB(def.color[1], def.color[2], def.color[3])
	local accent = Color3.fromRGB(def.accent[1], def.accent[2], def.accent[3])
	local s = def.size / 5.4

	local body = part("Body", Vector3.new(10, 4.2, 17) * s, CFrame.new(0, 0, 0), color, Enum.Material.SmoothPlastic, model)
	part("Head", Vector3.new(8, 4.8, 7) * s, CFrame.new(0, 0.5 * s, -10 * s), color, Enum.Material.SmoothPlastic, model)
	part("Brow", Vector3.new(7.2, 1.3, 2.4) * s, CFrame.new(0, 2.0 * s, -12 * s), accent, Enum.Material.SmoothPlastic, model)
	part("Meadow", Vector3.new(8.2, 0.45, 9.5) * s, CFrame.new(0, 2.35 * s, -1 * s), Color3.fromRGB(104, 176, 104), Enum.Material.Grass, model)
	for index, x in ipairs({ -2.8, -1.2, 0.8, 2.4 }) do
		sphere(string.format("Flower_%02d", index), Vector3.new(0.34, 0.34, 0.34) * s, CFrame.new(x * s, 2.8 * s, (-2 + index * 1.2) * s), accent, Enum.Material.Neon, model)
	end
	part("Tail", Vector3.new(4.8, 1.1, 6.2) * s, CFrame.new(0, 0.3 * s, 10.8 * s), color, Enum.Material.SmoothPlastic, model)
	part("Fluke", Vector3.new(8.5, 0.35, 3.0) * s, CFrame.new(0, 0.5 * s, 14.4 * s), accent, Enum.Material.Neon, model)

	local wingLeft = part("WingLeft", Vector3.new(16, 0.45, 7.2) * s, CFrame.new(-12 * s, 0.2 * s, 0.8 * s) * CFrame.Angles(0, 0, math.rad(-8)), color, Enum.Material.SmoothPlastic, model)
	local wingRight = part("WingRight", Vector3.new(16, 0.45, 7.2) * s, CFrame.new(12 * s, 0.2 * s, 0.8 * s) * CFrame.Angles(0, 0, math.rad(8)), color, Enum.Material.SmoothPlastic, model)
	local wingTipLeft = part("WingTipLeft", Vector3.new(3.4, 0.28, 4.3) * s, CFrame.new(-20 * s, 0.1 * s, 0.8 * s), accent, Enum.Material.Neon, model)
	local wingTipRight = part("WingTipRight", Vector3.new(3.4, 0.28, 4.3) * s, CFrame.new(20 * s, 0.1 * s, 0.8 * s), accent, Enum.Material.Neon, model)

	sphere("WhaleEyeLeft", Vector3.new(0.55, 0.55, 0.45) * s, CFrame.new(-3.5 * s, 1.1 * s, -12.4 * s), accent, Enum.Material.Neon, model)
	sphere("WhaleEyeRight", Vector3.new(0.55, 0.55, 0.45) * s, CFrame.new(3.5 * s, 1.1 * s, -12.4 * s), accent, Enum.Material.Neon, model)
	for index = 1, 5 do
		part(
			string.format("Rune_%02d", index),
			Vector3.new(0.7, 0.12, 0.7) * s,
			CFrame.new((index - 3) * 1.6 * s, 2.15 * s, 3.2 * s),
			accent,
			Enum.Material.Neon,
			model
		)
	end

	local trail = add_effect(body, color, accent, 8)
	trail.Lifetime = NumberRange.new(1.2, 2.6)
	add_highlight(model, accent)
	model.PrimaryPart = body

	local leftOffset = body.CFrame:ToObjectSpace(wingLeft.CFrame)
	local rightOffset = body.CFrame:ToObjectSpace(wingRight.CFrame)
	local leftTipOffset = body.CFrame:ToObjectSpace(wingTipLeft.CFrame)
	local rightTipOffset = body.CFrame:ToObjectSpace(wingTipRight.CFrame)
	return model, body, function(rootCF: CFrame, time: number)
		model:PivotTo(rootCF * CFrame.Angles(math.sin(time * 0.8) * math.rad(2), math.sin(time * 0.55) * math.rad(2), 0))
		local flap = math.sin(time * 1.5) * math.rad(14)
		wingLeft.CFrame = rootCF * leftOffset * CFrame.Angles(0, 0, flap)
		wingRight.CFrame = rootCF * rightOffset * CFrame.Angles(0, 0, -flap)
		wingTipLeft.CFrame = rootCF * leftTipOffset * CFrame.Angles(0, 0, flap)
		wingTipRight.CFrame = rootCF * rightTipOffset * CFrame.Angles(0, 0, -flap)
	end
end

local function build_mythical(def: Mythicals.Mythical, parent: Instance): MythicalRuntime?
	local model: Model
	local primary: BasePart
	local animate: ((CFrame, number) -> ())?
	if def.kind == "stag" then
		model, primary, animate = build_stag(def, parent)
	elseif def.kind == "serpent" then
		model, primary, animate = build_serpent(def, parent)
	else
		model, primary, animate = build_skywhale(def, parent)
	end
	local trail = primary:FindFirstChild("MagicMotes")
	return {
		def = def,
		model = model,
		primary = primary,
		animate = animate,
		burst = if trail and trail:IsA("ParticleEmitter") then trail else nil,
		position = placed(def.biome, def.center),
		phase = def.phase,
	}
end

local function build_echo(site: Discoveries.EchoSite, parent: Instance): EchoNode
	local model = Instance.new("Model")
	model.Name = "Echo_" .. site.id
	model:SetAttribute("EchoSite", site.id)
	model.Parent = parent
	local base = placed(site.biome, site.position)
	local color = Color3.fromRGB(112, 238, 255)

	local core = sphere("Core", Vector3.new(1.2, 1.2, 1.2), CFrame.new(base), color, Enum.Material.Neon, model)
	core.Transparency = 0.15
	add_light(core, color, 18, 1.8)
	add_particles(core, color, 9, 2.0)
	for index = 1, 4 do
		local angle = index * math.pi / 2
		local shard = part(
			string.format("Shard_%02d", index),
			Vector3.new(0.18, 0.9, 0.18),
			CFrame.new(base + Vector3.new(math.cos(angle) * 1.2, 0, math.sin(angle) * 1.2)) * CFrame.Angles(0, -angle, math.rad(18)),
			Color3.fromRGB(196, 255, 255),
			Enum.Material.Glass,
			model
		)
		shard.Transparency = 0.2
	end
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "EchoTag"
	billboard.Size = UDim2.fromOffset(154, 22)
	billboard.StudsOffset = Vector3.new(0, 1.5, 0)
	billboard.MaxDistance = 75
	billboard.LightInfluence = 0
	billboard.Parent = core
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBold
	label.Text = "ECHO WISP"
	label.TextColor3 = color
	label.TextStrokeColor3 = Color3.fromRGB(5, 8, 14)
	label.TextStrokeTransparency = 0.3
	label.TextSize = 11
	label.Parent = billboard

	model.PrimaryPart = core
	model:PivotTo(CFrame.new(base + Vector3.new(0, 1.8, 0)))
	return {
		site = site,
		model = model,
		base = base + Vector3.new(0, 1.8, 0),
		phase = (site.position.x + site.position.z) * 0.02,
		collected = {},
	}
end

local function publish_guide(player: Player, state: RuntimeState)
	local ids = Discoveries.found_ids(state.codex)
	player:SetAttribute("CodexIds", table.concat(ids, ","))
	player:SetAttribute("CodexFound", #ids)
	player:SetAttribute("CodexAll", Discoveries.count())
	player:SetAttribute("EchoCount", state.echoes)

	local rows: { string } = {}
	for _, npc in Wayfarers.list() do
		local status = state.quests[npc.id] or "none"
		local done = Wayfarers.progress(npc, state.codex)
		table.insert(rows, string.format("%s|%s|%d|%d", npc.id, status, done, npc.quest.goal))
	end
	player:SetAttribute("QuestData", table.concat(rows, ";"))
end

local function effect_at(position: Vector3, color: Color3)
	local ring = Instance.new("Part")
	ring.Name = "DiscoveryRing"
	ring.Shape = Enum.PartType.Ball
	ring.Size = Vector3.new(1, 1, 1)
	ring.CFrame = CFrame.new(position)
	ring.Color = color
	ring.Material = Enum.Material.Neon
	ring.Transparency = 0.1
	ring.Anchored = true
	ring.CanCollide = false
	ring.CanQuery = false
	ring.CanTouch = false
	ring.Parent = workspace
	TweenService:Create(
		ring,
		TweenInfo.new(0.65, Enum.EasingStyle.Quad, Enum.EasingDirection.Out),
		{ Size = Vector3.new(16, 16, 16), Transparency = 1 }
	):Play()
	Debris:AddItem(ring, 0.7)
end

local function quest_ready(state: RuntimeState, npc: Wayfarers.NPC): boolean
	return state.quests[npc.id] == "active" and Wayfarers.progress(npc, state.codex) >= npc.quest.goal
end

local function award_discovery(player: Player, state: RuntimeState, entry: Discoveries.Entry): boolean
	if state.codex[entry.id] then
		return false
	end
	state.codex[entry.id] = true
	state.gems += entry.reward
	state.dirty = true
	local bindings = BINDINGS
	if bindings then
		bindings.publish(player, state)
	end
	local serial = (tonumber(player:GetAttribute("DiscoverySerial")) or 0) + 1
	player:SetAttribute("DiscoverySerial", serial)
	player:SetAttribute("DiscoveryEvent", string.format("%d|%s|%d", serial, entry.id, entry.reward))
	publish_guide(player, state)
	local color = Color3.fromRGB(entry.color[1], entry.color[2], entry.color[3])
	effect_at(placed(entry.biome, entry.position), color)

	-- A quest that becomes ready gets one nudge, not a stream of them. This is the
	-- moment the player has a reason to walk back to the person who asked.
	local ready = announcedReady[player]
	if not ready then
		ready = {}
		announcedReady[player] = ready
	end
	for _, npc in Wayfarers.list() do
		if quest_ready(state, npc) then
			if not ready[npc.id] then
				ready[npc.id] = true
				fire_action(player, string.format("Field note ready to hand in: %s", npc.name))
			end
		elseif state.quests[npc.id] ~= "active" then
			ready[npc.id] = nil
		end
	end
	return true
end

local function award_echo(player: Player, state: RuntimeState, node: EchoNode)
	local now = os.clock()
	local last = node.collected[player]
	if last and now - last < ECHO_COOLDOWN then
		return
	end
	node.collected[player] = now
	state.echoes += 1
	local reward = 8 + rng:NextInteger(1, 10)
	state.gems += reward
	state.dirty = true
	local bindings = BINDINGS
	if bindings then
		bindings.publish(player, state)
	end
	player:SetAttribute("EchoEvent", string.format("%d|%d|%d", state.echoes, reward, ECHO_COOLDOWN))
	publish_guide(player, state)
	local color = Color3.fromRGB(112, 238, 255)
	effect_at(node.base, color)
end

local function distance_to(root: BasePart, point: Vector3): number
	return (root.Position - point).Magnitude
end

local function scan_players()
	for player, state in pairs(bound) do
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if humanoid and humanoid.Health > 0 and root and root:IsA("BasePart") then
			for _, marker in markers do
				if not state.codex[marker.entry.id] and distance_to(root, marker.position) <= marker.entry.radius then
					award_discovery(player, state, marker.entry)
				end
			end
			for _, runtime in mythicalRuntimes do
				if not state.codex[runtime.def.discoveryId] and distance_to(root, runtime.position) <= runtime.def.sightRadius then
					local entry = Discoveries.by_id(runtime.def.discoveryId)
					if entry and award_discovery(player, state, entry) then
						if runtime.burst then
							runtime.burst:Emit(42)
						end
						fire_action(player, string.format("Mythical sighting: %s", runtime.def.name))
					end
				end
			end
			for _, node in echoNodes do
				if distance_to(root, node.base) <= 10 then
					award_echo(player, state, node)
				end
			end
		end
	end
end

function LivingWorld.bind(player: Player, state: RuntimeState)
	bound[player] = state
	dialogues[player] = nil
	publish_guide(player, state)
end

function LivingWorld.unbind(player: Player)
	bound[player] = nil
	dialogues[player] = nil
	lastAction[player] = nil
	dialogueSerial[player] = nil
	announcedReady[player] = nil
	for _, node in echoNodes do
		node.collected[player] = nil
	end
end

function LivingWorld.talk(player: Player, npcId: string)
	local state = bound[player]
	local npc = Wayfarers.by_id(npcId)
	if not state or not npc then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	if distance_to(root, placed(npc.biome, npc.position)) > 24 then
		return
	end
	local entry = Discoveries.by_id(npc.discoveryId)
	if entry then
		award_discovery(player, state, entry)
	end
	local node = Wayfarers.node_for(npc, state.quests[npc.id], state.codex)
	dialogues[player] = { npc = npc.id, node = node }
	local serial = (dialogueSerial[player] or 0) + 1
	dialogueSerial[player] = serial
	player:SetAttribute("DialogueEvent", string.format("%d|%s|%s", serial, npc.id, node))
end

local function send_node(player: Player, dialogue: Dialogue, nodeId: string)
	local npc = Wayfarers.by_id(dialogue.npc)
	if not npc or not Wayfarers.node(npc, nodeId) then
		dialogues[player] = nil
		return
	end
	dialogue.node = nodeId
	local serial = (dialogueSerial[player] or 0) + 1
	dialogueSerial[player] = serial
	player:SetAttribute("DialogueEvent", string.format("%d|%s|%s", serial, npc.id, nodeId))
end

local function handle_choice(player: Player, payload: any)
	local state = bound[player]
	local dialogue = dialogues[player]
	if not state or not dialogue or type(payload) ~= "table" then
		return
	end
	local now = os.clock()
	if now - (lastAction[player] or 0) < 0.2 then
		return
	end
	lastAction[player] = now

	local npc = Wayfarers.by_id(dialogue.npc)
	local nodeId = payload.node
	local index = payload.choice
	if not npc or type(nodeId) ~= "string" or type(index) ~= "number" then
		return
	end
	-- A conversation can time out while the panel is open. Recheck the body against the
	-- NPC on every choice so a completed remote request cannot pay out from across the map.
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		dialogues[player] = nil
		return
	end
	if distance_to(root, placed(npc.biome, npc.position)) > 32 then
		dialogues[player] = nil
		return
	end
	if nodeId ~= dialogue.node or index ~= math.floor(index) then
		return
	end
	local node = Wayfarers.node(npc, nodeId)
	if not node then
		return
	end
	local choice = node.choices[index]
	if not choice then
		return
	end

	local action = choice.action
	if action == "close" then
		dialogues[player] = nil
		return
	end
	if action == "accept" then
		if state.quests[npc.id] ~= "done" then
			state.quests[npc.id] = "active"
			state.dirty = true
			player:SetAttribute("QuestEvent", string.format("%s|accepted|0", npc.id))
			local ready = announcedReady[player]
			if ready then
				ready[npc.id] = nil
			end
		end
		publish_guide(player, state)
		-- A player can read every target before first speaking to the wayfarer. In that
		-- case accepting should land on the hand-in node, not an active node with no
		-- next step. This is the difference between a quest and a fetch errand.
		if choice.next then
			send_node(player, dialogue, if quest_ready(state, npc) then "ready" else choice.next)
		end
		return
	end
	if action == "complete" then
		if not quest_ready(state, npc) then
			send_node(player, dialogue, "active")
			return
		end
		state.quests[npc.id] = "done"
		local ready = announcedReady[player]
		if ready then
			ready[npc.id] = nil
		end
		state.gems += npc.quest.reward
		state.dirty = true
		local bindings = BINDINGS
		if bindings then
			bindings.publish(player, state)
			bindings.notify(player, state, string.format("Quest complete: %s  +%d gems", npc.quest.title, npc.quest.reward))
		end
		player:SetAttribute("QuestEvent", string.format("%s|complete|%d", npc.id, npc.quest.reward))
		publish_guide(player, state)
	end
	if choice.next then
		send_node(player, dialogue, choice.next)
	end
end

local function update_world(delta: number)
	local now = os.clock()
	for _, runtime in npcRuntimes do
		local bob = math.sin(now * 1.35 + runtime.phase) * 0.07
		local sway = math.sin(now * 0.7 + runtime.phase) * 0.018
		runtime.model:PivotTo(
			CFrame.new(runtime.base + Vector3.new(0, bob, 0)) * CFrame.Angles(0, runtime.yaw + sway, 0)
		)
		if runtime.orb then
			runtime.orb.CFrame = runtime.orb.CFrame * CFrame.Angles(0, delta * 2.2, 0)
		end
	end

	for _, runtime in mythicalRuntimes do
		local point = Mythicals.orbit(runtime.def, now)
		local nextPoint = Mythicals.orbit(runtime.def, now + 0.08)
		local position = placed(runtime.def.biome, point)
		local ahead = placed(runtime.def.biome, nextPoint)
		local flat = Vector3.new(ahead.X - position.X, if runtime.def.kind == "skywhale" then ahead.Y - position.Y else 0, ahead.Z - position.Z)
		if flat.Magnitude < 0.001 then
			flat = Vector3.new(0, 0, -1)
		end
		local rootCF = CFrame.lookAt(position, position + flat)
		runtime.position = position
		if runtime.animate then
			runtime.animate(rootCF, now)
		else
			runtime.model:PivotTo(rootCF)
		end
	end

	for _, node in echoNodes do
		local bob = math.sin(now * 1.7 + node.phase) * 0.32
		node.model:PivotTo(
			CFrame.new(node.base + Vector3.new(0, bob, 0)) * CFrame.Angles(0, now * 0.85 + node.phase, 0)
		)
	end
end

function LivingWorld.start(world: Instance, bindings: Bindings)
	if started then
		return
	end
	started = true
	BINDINGS = bindings

	local folder = Instance.new("Folder")
	folder.Name = "LivingWorld"
	folder.Parent = world

	local markerFolder = Instance.new("Folder")
	markerFolder.Name = "Waystones"
	markerFolder.Parent = folder
	for _, entry in Discoveries.markers() do
		local ok, marker = pcall(build_marker, entry, markerFolder)
		if ok then
			table.insert(markers, marker)
		else
			warn(string.format("[living] waystone %s failed: %s", entry.id, tostring(marker)))
		end
	end

	local npcFolder = Instance.new("Folder")
	npcFolder.Name = "Wayfarers"
	npcFolder.Parent = folder
	for _, npc in Wayfarers.list() do
		local ok, runtime = pcall(build_wayfarer, npc, npcFolder)
		if ok and runtime then
			table.insert(npcRuntimes, runtime)
		else
			warn(string.format("[living] wayfarer %s failed: %s", npc.id, tostring(runtime)))
		end
	end

	local mythicalFolder = Instance.new("Folder")
	mythicalFolder.Name = "Mythicals"
	mythicalFolder.Parent = folder
	for _, def in Mythicals.list() do
		local ok, runtime = pcall(build_mythical, def, mythicalFolder)
		if ok and runtime then
			table.insert(mythicalRuntimes, runtime)
		else
			warn(string.format("[living] mythical %s failed: %s", def.id, tostring(runtime)))
		end
	end

	local echoFolder = Instance.new("Folder")
	echoFolder.Name = "EchoWisps"
	echoFolder.Parent = folder
	for index, site in Discoveries.echo_sites() do
		if index <= ECHO_COUNT then
			local ok, node = pcall(build_echo, site, echoFolder)
			if ok then
				table.insert(echoNodes, node)
			else
				warn(string.format("[living] echo %s failed: %s", site.id, tostring(node)))
			end
		end
	end

	folder:SetAttribute("WaystoneCount", #markers)
	folder:SetAttribute("WayfarerCount", #npcRuntimes)
	folder:SetAttribute("MythicalCount", #mythicalRuntimes)
	folder:SetAttribute("EchoCount", #echoNodes)
	folder:SetAttribute("DiscoveryCount", Discoveries.count())

	-- The headless inspector still gets the built world and its counts, but no standing
	-- heartbeat, action connection or scan loop. IsRunning is true in Studio Play and on
	-- a live server; a headless edit-mode build is not a running game.
	if RunService:IsRunning() then
		bindings.actionRemote.OnServerEvent:Connect(function(player: Player, action: string, payload: any)
			if action == "DialogueChoice" then
				handle_choice(player, payload)
			end
		end)

		RunService.Heartbeat:Connect(function(delta)
			update_world(delta)
		end)
		task.spawn(function()
			while true do
				task.wait(0.35)
				scan_players()
			end
		end)
	else
		update_world(0)
	end

	print(
		string.format(
			"[server] Living World: %d waystones, %d wayfarers, %d mythicals, %d echo wisps",
			#markers,
			#npcRuntimes,
			#mythicalRuntimes,
			#echoNodes
		)
	)
end

return LivingWorld
