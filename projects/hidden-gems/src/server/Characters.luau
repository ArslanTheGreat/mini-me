--!strict
-- Animated R6 crew for the Amberdeep quarry.
--
-- Mica, Bram and Nell are original server-owned characters assembled from Parts. The
-- rigs use the standard R6 joint offsets so Roblox's own R6 idle, walk and slash
-- animations can drive them. Roots stay anchored and are tweened between waypoints;
-- that keeps the same performance deterministic in a live server and in the Open Cloud
-- Luau inspector, where player physics is not simulated.
--
-- The held pickaxes and Bram's lantern are the uploaded CC0 KayKit meshes. They are
-- welded to the animated arm, so they follow the default animations instead of floating.

local TweenService = game:GetService("TweenService")

local Characters = {}

export type StrikeCallback = (Vector3) -> boolean
export type StartOptions = {
	pickaxe: Model?,
	lantern: Model?,
	on_strike: StrikeCallback?,
}

local IDLE_ANIMATION = 180435571
local WALK_ANIMATION = 180426354
local SLASH_ANIMATION = 129967390

local MINT = Color3.fromRGB(116, 235, 202)
local AMBER = Color3.fromRGB(255, 193, 95)
local CYAN = Color3.fromRGB(105, 210, 236)
local SKIN_LIGHT = Color3.fromRGB(236, 202, 178)
local SKIN_WARM = Color3.fromRGB(214, 164, 128)
local SKIN_DEEP = Color3.fromRGB(158, 103, 73)
local HAIR_DARK = Color3.fromRGB(55, 38, 30)
local HAIR_RED = Color3.fromRGB(133, 65, 40)

local function part(
	name: string,
	size: Vector3,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = at
	item.Color = color
	item.Material = material
	item.Anchored = false
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.Massless = true
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function weld(name: string, part0: BasePart, part1: BasePart): WeldConstraint
	local joint = Instance.new("WeldConstraint")
	joint.Name = name
	joint.Part0 = part0
	joint.Part1 = part1
	joint.Parent = part0
	return joint
end

local function motor(
	name: string,
	part0: BasePart,
	part1: BasePart,
	c0: CFrame,
	c1: CFrame
): Motor6D
	local joint = Instance.new("Motor6D")
	joint.Name = name
	joint.Part0 = part0
	joint.Part1 = part1
	joint.C0 = c0
	joint.C1 = c1
	joint.Parent = part0
	return joint
end

local function add_face(head: BasePart)
	local face = Instance.new("Decal")
	face.Name = "Face"
	face.Texture = "rbxasset://textures/face.png"
	face.Face = Enum.NormalId.Front
	face.Parent = head
end

local function nameplate(head: BasePart, name: string, role: string, accent: Color3, subtitle: string)
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "CrewTag"
	billboard.Size = UDim2.fromOffset(236, 72)
	billboard.StudsOffset = Vector3.new(0, 1.55, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 120
	billboard.Parent = head

	local frame = Instance.new("Frame")
	frame.Name = "Plate"
	frame.Size = UDim2.fromScale(1, 1)
	frame.BackgroundColor3 = Color3.fromRGB(10, 15, 22)
	frame.BackgroundTransparency = 0.22
	frame.BorderSizePixel = 0
	frame.Parent = billboard

	local stroke = Instance.new("UIStroke")
	stroke.Color = accent
	stroke.Transparency = 0.35
	stroke.Thickness = 1.5
	stroke.Parent = frame

	local title = Instance.new("TextLabel")
	title.Name = "Name"
	title.BackgroundTransparency = 1
	title.Size = UDim2.fromScale(1, 0.56)
	title.Font = Enum.Font.GothamBold
	title.Text = name
	title.TextColor3 = accent
	title.TextScaled = true
	title.Parent = frame

	local subtitleLabel = Instance.new("TextLabel")
	subtitleLabel.Name = "Role"
	subtitleLabel.BackgroundTransparency = 1
	subtitleLabel.Position = UDim2.fromScale(0, 0.55)
	subtitleLabel.Size = UDim2.fromScale(0.58, 0.34)
	subtitleLabel.Font = Enum.Font.GothamMedium
	subtitleLabel.Text = role
	subtitleLabel.TextColor3 = Color3.fromRGB(206, 223, 230)
	subtitleLabel.TextScaled = true
	subtitleLabel.Parent = frame

	local flavor = Instance.new("TextLabel")
	flavor.Name = "Subtitle"
	flavor.BackgroundTransparency = 1
	flavor.Position = UDim2.fromScale(0.58, 0.55)
	flavor.Size = UDim2.fromScale(0.42, 0.34)
	flavor.Font = Enum.Font.Gotham
	flavor.Text = subtitle
	flavor.TextColor3 = Color3.fromRGB(132, 161, 173)
	flavor.TextScaled = true
	flavor.Parent = frame

	local bar = Instance.new("Frame")
	bar.Name = "Accent"
	bar.Size = UDim2.fromScale(0.1, 0.06)
	bar.Position = UDim2.fromScale(0.45, 0.93)
	bar.BackgroundColor3 = accent
	bar.BorderSizePixel = 0
	bar.Parent = frame
end

local function held_mesh(template: Model?, target: number): MeshPart?
	if not template then
		return nil
	end
	local source: MeshPart? = nil
	for _, item in template:GetDescendants() do
		if not source and item:IsA("MeshPart") then
			source = item
		end
	end
	if not source then
		return nil
	end
	local mesh = source:Clone()
	local extent = mesh.Size
	local longest = math.max(extent.X, math.max(extent.Y, extent.Z))
	if longest <= 0 then
		mesh:Destroy()
		return nil
	end
	mesh.Size = extent * (target / longest)
	mesh.Anchored = false
	mesh.CanCollide = false
	mesh.CanQuery = false
	mesh.CanTouch = false
	mesh.Massless = true
	mesh.Transparency = 0
	return mesh
end

local function hold_dig_tool(model: Model, rightArm: BasePart, template: Model?)
	local mesh = held_mesh(template, 2.35)
	if not mesh then
		return
	end
	mesh.Name = "HeldPickaxe"
	mesh.CFrame = rightArm.CFrame * CFrame.new(0, -1.05, 0) * CFrame.Angles(0, math.rad(90), 0)
	mesh.Parent = model
	weld("PickaxeGrip", rightArm, mesh)
end

local function hold_lantern(model: Model, leftArm: BasePart, template: Model?)
	local mesh = held_mesh(template, 1.55)
	if not mesh then
		return
	end
	mesh.Name = "HeldLantern"
	mesh.CFrame = leftArm.CFrame * CFrame.new(0, -1.12, -0.15)
	mesh.Parent = model
	weld("LanternGrip", leftArm, mesh)

	local light = Instance.new("PointLight")
	light.Name = "LanternLight"
	light.Range = 16
	light.Brightness = 1.8
	light.Color = Color3.fromRGB(255, 189, 102)
	light.Shadows = true
	light.Parent = mesh

	local fire = Instance.new("Fire")
	fire.Name = "LanternFlame"
	fire.Size = 1.4
	fire.Heat = 0.8
	fire.Color = Color3.fromRGB(255, 185, 94)
	fire.Parent = mesh
end

local function load_track(
	animator: Animator,
	animationId: number,
	priority: Enum.AnimationPriority
): AnimationTrack?
	local animation = Instance.new("Animation")
	animation.AnimationId = string.format("rbxassetid://%d", animationId)
	animation.Parent = animator
	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	if not ok or not track then
		warn(string.format("[crew] animation %d did not load: %s", animationId, tostring(track)))
		return nil
	end
	track.Priority = priority
	return track
end

local function play(track: AnimationTrack?, speed: number?)
	if not track then
		return
	end
	pcall(function()
		track:Play(speed or 0.2)
	end)
end

local function stop(track: AnimationTrack?, speed: number?)
	if not track then
		return
	end
	pcall(function()
		track:Stop(speed or 0.2)
	end)
end

type Rig = {
	model: Model,
	humanoid: Humanoid,
	root: Part,
	torso: Part,
	head: Part,
	rightArm: Part,
	leftArm: Part,
	animator: Animator,
	idle: AnimationTrack?,
	walk: AnimationTrack?,
	slash: AnimationTrack?,
}

type CrewConfig = {
	modelName: string,
	displayName: string,
	role: string,
	subtitle: string,
	accent: Color3,
	origin: Vector3,
	facing: Vector3,
	kind: "miner" | "foreman" | "prospector",
	skin: Color3,
	shirt: Color3,
	pants: Color3,
	hair: Color3,
	route: { Vector3 },
	works: boolean,
	heldTool: boolean,
	heldLantern: boolean,
}

-- These are declared before build_rig so the closure resolves the same locals.
local worldCrewFolder: Folder? = nil
local TIMBER_LIKE = Color3.fromRGB(81, 57, 39)
local MOSS_LIKE = Color3.fromRGB(65, 93, 73)

local function build_rig(config: CrewConfig, options: StartOptions): Rig
	local model = Instance.new("Model")
	model.Name = config.modelName
	model:SetAttribute("NpcRole", config.role)
	model:SetAttribute("OriginalCharacter", true)

	local origin = config.origin
	local rootPosition = origin + Vector3.new(0, 3, 0)
	local root = part("HumanoidRootPart", Vector3.new(2, 2, 1), rootPosition, config.shirt, Enum.Material.SmoothPlastic, model)
	root.Transparency = 1
	root.Anchored = true
	root.Massless = false
	root.CFrame = CFrame.lookAt(rootPosition, rootPosition + config.facing)

	local torso = part("Torso", Vector3.new(2, 2, 1), rootPosition, config.shirt, Enum.Material.SmoothPlastic, model)
	local head = part("Head", Vector3.new(2, 1, 1), rootPosition + Vector3.new(0, 1.5, 0), config.skin, Enum.Material.SmoothPlastic, model)
	local rightArm = part("Right Arm", Vector3.new(1, 2, 1), rootPosition + Vector3.new(1.5, 0, 0), config.skin, Enum.Material.SmoothPlastic, model)
	local leftArm = part("Left Arm", Vector3.new(1, 2, 1), rootPosition + Vector3.new(-1.5, 0, 0), config.skin, Enum.Material.SmoothPlastic, model)
	local rightLeg = part("Right Leg", Vector3.new(1, 2, 1), rootPosition + Vector3.new(0.5, -2, 0), config.pants, Enum.Material.SmoothPlastic, model)
	local leftLeg = part("Left Leg", Vector3.new(1, 2, 1), rootPosition + Vector3.new(-0.5, -2, 0), config.pants, Enum.Material.SmoothPlastic, model)

	-- Standard R6 joint offsets. Keeping these exact is what makes Roblox's default
	-- R6 animation set fit a hand-built character.
	motor("RootJoint", root, torso, CFrame.new(), CFrame.new())
	motor("Neck", torso, head, CFrame.new(0, 1, 0), CFrame.new(0, -0.5, 0))
	motor("Right Shoulder", torso, rightArm, CFrame.new(1, 0.5, 0), CFrame.new(-0.5, 0.5, 0))
	motor("Left Shoulder", torso, leftArm, CFrame.new(-1, 0.5, 0), CFrame.new(0.5, 0.5, 0))
	motor("Right Hip", torso, rightLeg, CFrame.new(0.5, -1, 0), CFrame.new(0, 1, 0))
	motor("Left Hip", torso, leftLeg, CFrame.new(-0.5, -1, 0), CFrame.new(0, 1, 0))

	add_face(head)

	-- Hair, hats, vests and packs are all welded blocks. They move with the existing
	-- R6 animation rig and never add collision or extra network ownership.
	local shirtTrim = part("Collar", Vector3.new(2.04, 0.22, 1.04), torso.Position + Vector3.new(0, 0.87, 0), config.accent, Enum.Material.SmoothPlastic, model)
	weld("CollarWeld", torso, shirtTrim)

	if config.kind == "miner" then
		local hairBack = part("HairBack", Vector3.new(1.9, 1.15, 0.45), head.Position + Vector3.new(0, 0.05, 0.58), config.hair, Enum.Material.SmoothPlastic, model)
		weld("HairBackWeld", head, hairBack)
		for index = 1, 3 do
			local shard = part(
				"MintHairShard",
				Vector3.new(0.38, 0.95 + index * 0.12, 0.5),
				head.Position + Vector3.new(-0.65 + index * 0.65, 0.72, -0.42 + index * 0.16),
				config.hair,
				Enum.Material.SmoothPlastic,
				model
			)
			shard.CFrame = shard.CFrame * CFrame.Angles(math.rad(10), math.rad(index * 12), math.rad(-10 + index * 8))
			weld("HairShardWeld", head, shard)
		end
		local band = part("MinerHeadband", Vector3.new(2.05, 0.22, 0.1), head.Position + Vector3.new(0, 0.35, -0.56), config.accent, Enum.Material.Neon, model)
		weld("HeadbandWeld", head, band)
		local vest = part("MinerVest", Vector3.new(1.86, 1.2, 0.12), torso.Position + Vector3.new(0, -0.05, -0.57), config.pants, Enum.Material.SmoothPlastic, model)
		weld("VestWeld", torso, vest)
	elseif config.kind == "foreman" then
		local brim = part("HardHatBrim", Vector3.new(2.25, 0.16, 2.15), head.Position + Vector3.new(0, 0.58, 0), AMBER, Enum.Material.SmoothPlastic, model)
		local crown = part("HardHatCrown", Vector3.new(1.55, 0.45, 1.4), head.Position + Vector3.new(0, 0.88, 0), AMBER, Enum.Material.SmoothPlastic, model)
		weld("HatBrimWeld", head, brim)
		weld("HatCrownWeld", head, crown)
		local beard = part("Beard", Vector3.new(1.5, 0.55, 0.16), head.Position + Vector3.new(0, -0.32, -0.57), config.hair, Enum.Material.SmoothPlastic, model)
		weld("BeardWeld", head, beard)
		for _, z in ipairs({ -0.57, 0.57 }) do
			local vest = part("HiVisVest", Vector3.new(1.92, 1.25, 0.11), torso.Position + Vector3.new(0, -0.02, z), Color3.fromRGB(255, 177, 46), Enum.Material.Neon, model)
			weld("VestWeld", torso, vest)
		end
	else
		local brim = part("ProspectorBrim", Vector3.new(2.35, 0.14, 2.25), head.Position + Vector3.new(0, 0.56, 0), config.hair, Enum.Material.Wood, model)
		local crown = part("ProspectorCrown", Vector3.new(1.25, 0.68, 1.15), head.Position + Vector3.new(0, 0.86, 0), config.hair, Enum.Material.Wood, model)
		weld("BrimWeld", head, brim)
		weld("CrownWeld", head, crown)
		local scarf = part("Scarf", Vector3.new(1.9, 0.32, 0.16), torso.Position + Vector3.new(0, 0.9, -0.55), config.accent, Enum.Material.Fabric, model)
		weld("ScarfWeld", torso, scarf)
		local pack = part("ProspectorPack", Vector3.new(1.35, 1.55, 0.62), torso.Position + Vector3.new(0, -0.1, 0.7), TIMBER_LIKE, Enum.Material.Wood, model)
		weld("PackWeld", torso, pack)
		local bedroll = part("Bedroll", Vector3.new(1.5, 0.4, 0.5), torso.Position + Vector3.new(0, 0.78, 0.72), MOSS_LIKE, Enum.Material.Fabric, model)
		weld("BedrollWeld", torso, bedroll)
	end

	local humanoid = Instance.new("Humanoid")
	humanoid.Name = "Humanoid"
	humanoid.RigType = Enum.HumanoidRigType.R6
	humanoid.WalkSpeed = 0
	humanoid.JumpPower = 0
	humanoid.HipHeight = 0
	humanoid.Health = 100
	humanoid.BreakJointsOnDeath = false
	pcall(function()
		humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	end)
	humanoid.Parent = model

	local animator = Instance.new("Animator")
	animator.Parent = humanoid

	local idle = load_track(animator, IDLE_ANIMATION, Enum.AnimationPriority.Idle)
	local walk = load_track(animator, WALK_ANIMATION, Enum.AnimationPriority.Movement)
	local slash = load_track(animator, SLASH_ANIMATION, Enum.AnimationPriority.Action)
	if idle then
		idle.Looped = true
	end
	if walk then
		walk.Looped = true
	end
	if slash then
		slash.Looped = false
	end

	local loadedTracks = 0
	for _, track in { idle, walk, slash } do
		if track then
			loadedTracks += 1
		end
	end
	model:SetAttribute("AnimationTracks", loadedTracks)

	nameplate(head, config.displayName, config.role, config.accent, config.subtitle)

	if config.heldTool then
		hold_dig_tool(model, rightArm, options.pickaxe)
	end
	if config.heldLantern then
		hold_lantern(model, leftArm, options.lantern)
	end

	model.PrimaryPart = root
	if worldCrewFolder then
		model.Parent = worldCrewFolder
	end
	root.CFrame = CFrame.lookAt(rootPosition, rootPosition + config.facing)
	play(idle, 0.2)

	return {
		model = model,
		humanoid = humanoid,
		root = root,
		torso = torso,
		head = head,
		rightArm = rightArm,
		leftArm = leftArm,
		animator = animator,
		idle = idle,
		walk = walk,
		slash = slash,
	}
end

local function animate_idle(rig: Rig)
	stop(rig.walk, 0.2)
	play(rig.idle, 0.2)
end

local function animate_walk(rig: Rig)
	stop(rig.idle, 0.2)
	play(rig.walk, 0.2)
end

local function strike(rig: Rig, rootPosition: Vector3, onStrike: StrikeCallback?): boolean
	if not onStrike then
		return false
	end
	local struck = onStrike(rootPosition)
	if struck then
		stop(rig.walk, 0.1)
		if rig.slash then
			pcall(function()
				rig.slash:Play(0.05)
			end)
		end
		task.wait(0.85)
		if rig.slash then
			stop(rig.slash, 0.15)
		end
		animate_idle(rig)
	end
	return struck
end

local function patrol(rig: Rig, route: { Vector3 }, onStrike: StrikeCallback?)
	if #route == 0 then
		animate_idle(rig)
		return
	end
	task.spawn(function()
		local index = 1
		while rig.model.Parent do
			local target = route[index]
			local current = rig.root.Position
			local flatTarget = Vector3.new(target.X, current.Y, target.Z)
			local distance = (flatTarget - current).Magnitude
			local direction = if distance > 0.01 then (flatTarget - current) / distance else Vector3.new(0, 0, -1)
			rig.root.CFrame = CFrame.lookAt(current, current + direction)
			animate_walk(rig)

			local tween = TweenService:Create(
				rig.root,
				TweenInfo.new(math.max(0.45, distance / 3.4), Enum.EasingStyle.Linear),
				{ CFrame = CFrame.lookAt(flatTarget, flatTarget + direction) }
			)
			tween:Play()
			tween.Completed:Wait()

			animate_idle(rig)
			-- Only Mica carries the strike callback; the other crew simply walk and idle.
			strike(rig, rig.root.Position, onStrike)
			task.wait(0.65)
			index = index % #route + 1
		end
	end)
end

-- A summoned copy of the Mica crew rig: the same face, mint hair, headband, vest and
-- held pickaxe, with the default R6 idle and walk tracks. The caller owns the model and
-- moves it; the crew folder keeps its own Mica.
function Characters.build_companion(options: StartOptions): (Model, Part)
	local config: CrewConfig = {
		modelName = "CompanionMiner_mica",
		displayName = "MICA",
		role = "SEAM RUNNER",
		subtitle = "crew",
		accent = MINT,
		origin = Vector3.zero,
		facing = Vector3.new(0, 0, -1),
		kind = "miner",
		skin = SKIN_LIGHT,
		shirt = Color3.fromRGB(27, 55, 57),
		pants = Color3.fromRGB(49, 76, 82),
		hair = MINT,
		route = {},
		works = false,
		heldTool = true,
		heldLantern = false,
	}
	local rig = build_rig(config, options)
	local tag = rig.head:FindFirstChild("CrewTag")
	if tag and tag:IsA("BillboardGui") then
		tag.MaxDistance = 45
	end
	play(rig.idle, 0.2)
	return rig.model, rig.root
end

function Characters.start(world: Instance, options: StartOptions): Folder
	local crew = Instance.new("Folder")
	crew.Name = "MineCrew"
	crew.Parent = world
	worldCrewFolder = crew

	local definitions: { CrewConfig } = {
		{
			modelName = "MicaTheMiner",
			displayName = "MICA",
			role = "SEAM RUNNER",
			subtitle = "crew",
			accent = MINT,
			origin = Vector3.new(7, 0, 8),
			facing = Vector3.new(0, 0, -1),
			kind = "miner",
			skin = SKIN_LIGHT,
			shirt = Color3.fromRGB(27, 55, 57),
			pants = Color3.fromRGB(49, 76, 82),
			hair = MINT,
			route = {
				Vector3.new(4, 0, 6),
				Vector3.new(-4, 0, 7),
				Vector3.new(-7, 0, 10),
				Vector3.new(7, 0, 8),
			},
			works = true,
			heldTool = true,
			heldLantern = false,
		},
		{
			modelName = "BramTheForeman",
			displayName = "BRAM",
			role = "SHIFT FOREMAN",
			subtitle = "gate",
			accent = AMBER,
			origin = Vector3.new(-12, 0, -39.5),
			facing = Vector3.new(1, 0, 0),
			kind = "foreman",
			skin = SKIN_DEEP,
			shirt = Color3.fromRGB(112, 83, 55),
			pants = Color3.fromRGB(48, 56, 72),
			hair = HAIR_RED,
			route = {},
			works = false,
			heldTool = false,
			heldLantern = true,
		},
		{
			modelName = "NellTheProspector",
			displayName = "NELL",
			role = "PROSPECTOR",
			subtitle = "trader",
			accent = CYAN,
			origin = Vector3.new(18, 0, 28),
			facing = Vector3.new(0, 0, -1),
			kind = "prospector",
			skin = SKIN_WARM,
			shirt = Color3.fromRGB(47, 85, 91),
			pants = Color3.fromRGB(91, 67, 45),
			hair = HAIR_DARK,
			-- Nell keeps the market post rather than pacing through the canopy posts,
			-- crates, anvil or campfire. Her pickaxe and idle animation still read.
			route = {},
			works = false,
			heldTool = true,
			heldLantern = false,
		},
	}

	for _, definition in definitions do
		local rig = build_rig(definition, options)
		if definition.works then
			patrol(rig, definition.route, options.on_strike)
		elseif #definition.route > 0 then
			patrol(rig, definition.route, nil)
		else
			animate_idle(rig)
		end
	end

	world:SetAttribute("CrewCount", #definitions)
	return crew
end

return Characters
