--!strict
-- Server-owned garage and arcade vehicles. The seat input is server-read; the server
-- writes the chassis velocity and wheel hinge speed, so a client cannot spoof a free
-- vehicle or an arbitrary teleport. Wheels use HingeConstraints; the buggy/rig also get
-- a SpringConstraint per corner for the suspension read.

local InsertService = game:GetService("InsertService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Configs = require(Shared:WaitForChild("Configs"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local Layout = require(Shared:WaitForChild("ArchipelagoLayout"))
local OriginalAssets = require(Shared:WaitForChild("OriginalAssets"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local AirControl = require(Shared:WaitForChild("AirControl"))
local Vehicles = require(Shared:WaitForChild("Vehicles"))

export type Garage = {
	folder: Folder,
}

type Spawned = {
	model: Model,
	spec: Vehicles.VehicleSpec,
	seat: VehicleSeat,
	chassis: BasePart,
	wheels: { BasePart },
	engine: any,
	owner: Player,
	lastOccupied: number,
	climb: number,
}

local GARAGE_AT = Vector3.new(Configs.garageAt.x, Configs.garageAt.y, Configs.garageAt.z)
local MIN_LEVEL = 1
local CLEANUP_SECONDS = Configs.vehicleCleanupSeconds

local spawned: { [Player]: Spawned } = {}
local all: { Spawned } = {}
local lastSpawn: { [Player]: number } = {}
-- Every garage/outpost bay registers here once, so the HUD quick-summon button can
-- resolve the nearest legal terminal without a client-supplied coordinate.
local bays: { { spec: Vehicles.VehicleSpec, at: Vector3 } } = {}
local launch_point: (BasePart) -> Vector3?
local started = false
local ferryTemplate: Model? = nil
local SPAWN_COOLDOWN = 0.5
-- These primitive names are the exact fallback silhouette. They stay in the playable
-- model until a real original MeshPart loads, then become invisible but welded, so an
-- asset failure can never remove the water vehicle.
local FERRY_PRIMITIVES: { [string]: boolean } = {
	FerryHull = true,
	FerryBow = true,
	FerryPontoon = true,
	FerryCanopy = true,
	FerryMast = true,
	FerrySail = true,
	FerryJib = true,
	FerryPennant = true,
	FerryCargo_1 = true,
	FerryCargo_2 = true,
}
local TAPERED = Enum.RollOffMode.InverseTapered
local WAKE_WHITE = Color3.fromRGB(236, 252, 255)
local ENGINES: { [string]: string } = {
	buggy = "EngineBuggy",
	ferry = "EngineSkiff",
	skiff = "EngineSkiff",
	rig = "EngineRig",
	sub = "EngineSub",
	bathysphere = "EngineSub",
	sky = "EngineSky",
}
type Outpost = { name: string, at: Vector3, vehicles: { string } }
local OUTPOSTS: { Outpost } = {}
for _, outpost in Layout.outposts() do
	table.insert(OUTPOSTS, {
		name = outpost.name,
		at = Vector3.new(outpost.x, outpost.y, outpost.z),
		vehicles = outpost.vehicles,
	})
end
local VehicleBay = {}

-- The client sends only a -1..1 climb request while the player is in the drive
-- seat. The server checks ownership and the seat occupant before changing the air
-- target; the chassis velocity remains server-written.
local vehicleInput = Instance.new("RemoteEvent")
vehicleInput.Name = "HiddenGemsVehicleInput"
vehicleInput.Parent = ReplicatedStorage
-- A headless or edit-mode build loads this module without a running server, and
-- OnServerEvent is server-only. Connect it only when a game actually runs.
if RunService:IsRunning() then
	vehicleInput.OnServerEvent:Connect(function(player: Player, requested: any)
		if typeof(requested) ~= "number" then
			return
		end
		local entry = spawned[player]
		if not entry or entry.spec.mode ~= "air" then
			return
		end
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not humanoid or entry.seat.Occupant ~= humanoid then
			return
		end
		entry.climb = AirControl.clamp_climb(requested)
	end)
end

local function new_sound(): Sound
	return Instance.new("Sound")
end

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
	item.CanCollide = true
	item.CanQuery = true
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function label(parent: BasePart, title: string, subtitle: string, color: Color3)
	local gui = Instance.new("BillboardGui")
	gui.Name = "GarageSign"
	gui.Size = UDim2.fromOffset(240, 58)
	gui.StudsOffset = Vector3.new(0, 3.2, 0)
	gui.AlwaysOnTop = true
	gui.MaxDistance = 100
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
	sub.TextColor3 = Color3.fromRGB(205, 220, 230)
	sub.TextScaled = true
	sub.Parent = gui
end

local function attachment(parent: BasePart, name: string, position: Vector3): Attachment
	local item = Instance.new("Attachment")
	item.Name = name
	item.Position = position
	item.Parent = parent
	return item
end

local function wheel(
	model: Model,
	chassis: BasePart,
	position: Vector3,
	size: Vector3,
	color: Color3,
	spec: Vehicles.VehicleSpec
): BasePart
	local item = part("Wheel", size, chassis.Position + position, color, Enum.Material.Rubber, model)
	item.Shape = Enum.PartType.Cylinder
	-- A Roblox cylinder's axle is its local X axis. Keep that axis across the chassis
	-- so the disc stands upright and the hinge rolls it forward; rotating it 90 degrees
	-- would lay the wheel flat like a plate.
	item.CFrame = CFrame.new(chassis.Position + position)
	item.Massless = false
	local chassisAttachment = attachment(chassis, "WheelMount", position)
	local wheelAttachment = attachment(item, "WheelAxle", Vector3.zero)
	local hinge = Instance.new("HingeConstraint")
	hinge.Name = "WheelHinge"
	hinge.Attachment0 = chassisAttachment
	hinge.Attachment1 = wheelAttachment
	hinge.ActuatorType = Enum.ActuatorType.Motor
	hinge.AngularVelocity = 0
	hinge.MotorMaxTorque = if spec.id == "rig" then 240000 else 90000
	hinge.Parent = chassis
	-- The wheel is tucked partly into the wheel well; without this, the tyre and chassis
	-- push each other apart every physics step. The hinge still transmits drive force.
	local noCollision = Instance.new("NoCollisionConstraint")
	noCollision.Part0 = chassis
	noCollision.Part1 = item
	noCollision.Parent = chassis
	if not spec.hover then
		-- The spring rest length is the authored chassis-to-axle gap, not a hard-coded
		-- 0.6 studs. A short free length would pull the wheel up into the chassis, and a
		-- 1.6-stud limit is shorter than the rig's real 2.4-stud gap.
		local rest = math.max(0.2, spec.clearance - 0.8)
		local spring = Instance.new("SpringConstraint")
		spring.Name = "Suspension"
		spring.Attachment0 = chassisAttachment
		spring.Attachment1 = wheelAttachment
		spring.FreeLength = rest
		spring.Stiffness = if spec.id == "rig" then 180 else 110
		spring.Damping = 14
		spring.MaxForce = 50000
		spring.LimitsEnabled = true
		spring.MinLength = 0.2
		spring.MaxLength = rest + 0.4
		spring.Parent = chassis
	end
	return item
end

local function weld_to(parent: Model, base: BasePart, item: BasePart): ()
	local joint = Instance.new("WeldConstraint")
	joint.Part0 = base
	joint.Part1 = item
	joint.Parent = parent
end

-- The mesh is a visual replacement, not a second physics body. LoadAsset is server-only
-- and the asset belongs to the experience owner; failure leaves the primitive ferry in
-- place. Loading once per server keeps a bay spawn cheap.
local function load_original_ferry(): ()
	if ferryTemplate then
		return
	end
	local spec = OriginalAssets.by_key("Tideferry")
	if not spec or spec.assetId <= 0 then
		return
	end
	local ok, loaded = pcall(function()
		return InsertService:LoadAsset(spec.assetId)
	end)
	if ok and loaded and loaded:IsA("Model") and loaded:FindFirstChildWhichIsA("BasePart", true) then
		ferryTemplate = loaded
	else
		warn(string.format("[vehicle] original Tideferry %d unavailable; Part fallback active", spec.assetId))
	end
end

local function attach_original_ferry(model: Model, chassis: BasePart, at: Vector3, chassisY: number): boolean
	if not ferryTemplate then
		return false
	end
	local spec = OriginalAssets.by_key("Tideferry")
	if not spec then
		return false
	end
	local cloned, clone = pcall(function()
		return ferryTemplate:Clone()
	end)
	if not cloned or not clone or not clone:IsA("Model") then
		return false
	end

	local sourceParts: { BasePart } = {}
	for _, item in clone:GetDescendants() do
		if item:IsA("BasePart") then
			table.insert(sourceParts, item)
		end
	end
	if #sourceParts == 0 then
		clone:Destroy()
		return false
	end

	local _, initial = clone:GetBoundingBox()
	local longest = math.max(initial.X, initial.Y, initial.Z)
	if longest <= 0 then
		clone:Destroy()
		return false
	end
	local scaled = pcall(function()
		clone:ScaleTo(spec.targetSize / longest)
	end)
	if not scaled then
		clone:Destroy()
		return false
	end

	-- glTF importers are allowed to choose the long axis. Rotate so the hull length runs
	-- along the chassis +Z, then centre the imported AABB on the waterline instead of
	-- trusting a pivot that an asset tool may have moved.
	local _, beforeYaw = clone:GetBoundingBox()
	local yaw = if beforeYaw.X > beforeYaw.Z then math.rad(90) else 0
	clone:PivotTo(CFrame.new(at.X, 0, at.Z + 0.2) * CFrame.Angles(0, yaw, 0))
	local bounds, extents = clone:GetBoundingBox()
	local targetBottom = chassisY - 1.7
	local target = Vector3.new(at.X, targetBottom + extents.Y / 2, at.Z + 0.2)
	clone:PivotTo(clone:GetPivot() + (target - bounds.Position))

	clone.Name = "TideferryMesh"
	clone:SetAttribute("OriginalAsset", "Tideferry")
	clone:SetAttribute("MeshAssetId", spec.assetId)
	clone.PrimaryPart = sourceParts[1]
	for _, item in clone:GetDescendants() do
		if item:IsA("BasePart") then
			item.Anchored = false
			item.CanCollide = false
			item.CanQuery = false
			item.CanTouch = false
			item.Massless = true
			local weld = Instance.new("WeldConstraint")
			weld.Name = "MeshWeld"
			weld.Part0 = chassis
			weld.Part1 = item
			weld.Parent = clone
		end
	end
	clone.Parent = model

	for _, item in model:GetChildren() do
		if item:IsA("BasePart") and FERRY_PRIMITIVES[item.Name] then
			item.Transparency = 1
			item.CanCollide = false
			item.CanQuery = false
		end
	end
	model:SetAttribute("OriginalMesh", "Tideferry")
	return true
end

local function build_vehicle(spec: Vehicles.VehicleSpec, at: Vector3): (Model, VehicleSeat, BasePart, { BasePart }, any)
	-- GarageApron is 0.7 thick with its top at 0.55. Build the machine on that surface
	-- rather than 0.55 studs inside it, so the wheel bottoms start on the pad.
	at += Vector3.new(0, 0.55, 0)
	local model = Instance.new("Model")
	model.Name = "Vehicle_" .. spec.id
	model:SetAttribute("VehicleId", spec.id)
	model:SetAttribute("VehicleName", spec.name)
	model:SetAttribute("Hover", spec.hover)
	model.Parent = nil

	local green = Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3])
	local bodyHeight = if spec.hover then 1.2 else 2.2
	-- `clearance` and `height` are authored numbers, not decoration. Clearance sets the
	-- chassis pivot above the apron; height sets how tall the welded roll cage reads.
	local chassisY = spec.clearance + 0.4
	local chassis = part(
		"Chassis",
		Vector3.new(7.5, bodyHeight, 12),
		at + Vector3.new(0, chassisY, 0),
		Color3.fromRGB(44, 56, 66),
		Enum.Material.Metal,
		model
	)
	chassis.CanCollide = true
	model.PrimaryPart = chassis
	local accent = part("AccentBar", Vector3.new(8.2, 0.4, 11.4), at + Vector3.new(0, chassisY + bodyHeight / 2, 0), green, Enum.Material.Neon, model)
	accent.CanCollide = false
	local rack = part("CargoRack", Vector3.new(5, 1.1, 3), at + Vector3.new(0, chassisY + bodyHeight / 2 + 0.8, -3.8), Color3.fromRGB(72, 82, 90), Enum.Material.DiamondPlate, model)
	rack.CanCollide = false
	local cageHeight = math.max(0.2, spec.height - chassisY - bodyHeight / 2)
	local cage = part("RollCage", Vector3.new(5.2, cageHeight, 5.5), at + Vector3.new(0, chassisY + bodyHeight / 2 + cageHeight / 2, 0), Color3.fromRGB(62, 72, 80), Enum.Material.DiamondPlate, model)
	cage.CanCollide = false
	local cageWeld = Instance.new("WeldConstraint")
	cageWeld.Part0 = chassis
	cageWeld.Part1 = cage
	cageWeld.Parent = model
	local accentWeld = Instance.new("WeldConstraint")
	accentWeld.Part0 = chassis
	accentWeld.Part1 = accent
	accentWeld.Parent = model
	local rackWeld = Instance.new("WeldConstraint")
	rackWeld.Part0 = chassis
	rackWeld.Part1 = rack
	rackWeld.Parent = model

	local seatY = chassisY + bodyHeight / 2 + 0.7
	local function make_seat(name: string, z: number): VehicleSeat
		local item = Instance.new("VehicleSeat")
		item.Name = name
		item.Size = Vector3.new(2.4, 1.2, 2.8)
		item.Position = at + Vector3.new(0, seatY, z)
		item.Color = green
		item.Material = Enum.Material.SmoothPlastic
		item.Anchored = false
		item.CanCollide = false
		item.MaxSpeed = spec.maxSpeed
		item.Torque = if spec.id == "rig" then 22 else 12
		item.TurnSpeed = spec.turnSpeed
		item.Parent = model
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = chassis
		weld.Part1 = item
		weld.Parent = model
		return item
	end
	local seat = make_seat("DriveSeat", 2)
	-- Spawning is blocked while this player's machine exists, so an unoccupied machine
	-- needs a reliable way back in. The prompt reaches a hovering Manta from the dock or
	-- an island below, instead of making the player wait 180 seconds for cleanup.
	local boardPrompt = Instance.new("ProximityPrompt")
	boardPrompt.Name = "BoardPrompt"
	boardPrompt.ActionText = "Board"
	boardPrompt.ObjectText = spec.name
	boardPrompt.HoldDuration = 0
	-- The Manta cruises 72 studs above the sky dock, and a climb can take it higher.
	-- Its prompt has to reach the parked/flying chassis; ground machines keep a tight
	-- 24-stud reach so their prompts do not overlap neighbouring bays.
	boardPrompt.MaxActivationDistance = AirControl.board_range(spec.mode)
	boardPrompt.RequiresLineOfSight = false
	boardPrompt.Parent = seat
	boardPrompt:SetAttribute("VehicleId", spec.id)
	boardPrompt.Triggered:Connect(function(player: Player)
		if seat.Occupant then
			return
		end
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if humanoid and humanoid.Health > 0 and root and root:IsA("BasePart") then
			if (root.Position - seat.Position).Magnitude > AirControl.board_range(spec.mode) then
				return
			end
			seat:Sit(humanoid)
		end
	end)
	-- A passenger seat is welded and rideable but the server only reads the drive seat,
	-- so a passenger cannot steer. The ferry has four seats; the other two-seaters one.
	-- Every passenger seat gets its own boarding prompt; otherwise a four-seat ferry can
	-- only be boarded by the driver and raw seat clicks.
	for index = 2, spec.seats do
		local passenger = make_seat("PassengerSeat_" .. index, -1.5 - (index - 2) * 2.0)
		local passengerPrompt = Instance.new("ProximityPrompt")
		passengerPrompt.Name = "BoardPrompt_" .. index
		passengerPrompt.ActionText = "Board"
		passengerPrompt.ObjectText = spec.name
		passengerPrompt.HoldDuration = 0
		passengerPrompt.MaxActivationDistance = AirControl.board_range(spec.mode)
		passengerPrompt.RequiresLineOfSight = false
		passengerPrompt.Parent = passenger
		passengerPrompt:SetAttribute("VehicleId", spec.id)
		passengerPrompt.Triggered:Connect(function(player: Player)
			if passenger.Occupant then
				return
			end
			local character = player.Character
			local humanoid = character and character:FindFirstChildOfClass("Humanoid")
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if humanoid and humanoid.Health > 0 and root and root:IsA("BasePart") then
				if (root.Position - passenger.Position).Magnitude > AirControl.board_range(spec.mode) then
					return
				end
				passenger:Sit(humanoid)
			end
		end)
	end

	local wheels: { BasePart } = {}
	-- Only land machines get sprung wheels. The ferry gets a pontoon hull, while the
	-- skiff, sub and sky ferry use thrusters so their silhouettes match their element.
	if spec.mode == "land" then
		local wheelOffsets: { Vector3 } = if spec.id == "rig" then {
			Vector3.new(-4, 0, 4),
			Vector3.new(4, 0, 4),
			Vector3.new(-4, 0, 0),
			Vector3.new(4, 0, 0),
			Vector3.new(-4, 0, -4),
			Vector3.new(4, 0, -4),
		} else {
			Vector3.new(-4, 0, 4),
			Vector3.new(4, 0, 4),
			Vector3.new(-4, 0, -4),
			Vector3.new(4, 0, -4),
		}
		-- After the apron lift, the chassis centre is 0.55 + clearance + 0.4 above the
		-- apron origin. The wheel centre belongs at apron top + 1.2 (its radius), which
		-- leaves this offset from the chassis.
		local wheelY = 0.8 - spec.clearance
		for _, baseOffset in wheelOffsets do
			local offset = baseOffset + Vector3.new(0, wheelY, 0)
			table.insert(wheels, wheel(model, chassis, offset, Vector3.new(2.4, 1.1, 2.4), Color3.fromRGB(25, 28, 32), spec))
		end
	elseif spec.mode == "water" then
		local hull = part("FerryHull", Vector3.new(8.4, 1.2, 13.2), at + Vector3.new(0, chassisY - 1.1, 0.2), Color3.fromRGB(64, 122, 138), Enum.Material.Metal, model)
		hull.CanCollide = false
		weld_to(model, chassis, hull)
		local bow = part("FerryBow", Vector3.new(5.6, 1.0, 3.4), at + Vector3.new(0, chassisY - 1.0, 7.2), Color3.fromRGB(86, 160, 174), Enum.Material.Metal, model)
		bow.CanCollide = false
		bow.CFrame = bow.CFrame * CFrame.Angles(math.rad(-8), 0, 0)
		weld_to(model, chassis, bow)
		for _, side in ipairs({ -1, 1 }) do
			local pontoon = part("FerryPontoon", Vector3.new(1.4, 0.9, 11.4), at + Vector3.new(side * 4.2, chassisY - 1.2, 0), green, Enum.Material.Metal, model)
			pontoon.CanCollide = false
			weld_to(model, chassis, pontoon)
		end
		local canopy = part("FerryCanopy", Vector3.new(6.2, 0.3, 5.6), at + Vector3.new(0, chassisY + 2.6, -0.5), Color3.fromRGB(238, 246, 246), Enum.Material.Fabric, model)
		canopy.CanCollide = false
		weld_to(model, chassis, canopy)
		-- The skiff is a small powered boat: hull, bow, pontoons and a canopy only, so it
		-- reads as a workboat beside the sailing ferry.
		if spec.id ~= "skiff" then
		-- A real sailing silhouette instead of a floating tea tray: mast, main sail,
		-- jib and a warm pennant make the ferry readable from every island shore.
		local mast = part("FerryMast", Vector3.new(0.55, 8.8, 0.55), at + Vector3.new(0, chassisY + 4.4, 2.2), Color3.fromRGB(86, 62, 44), Enum.Material.Wood, model)
		mast.CanCollide = false
		weld_to(model, chassis, mast)
		local sail = part("FerrySail", Vector3.new(6.6, 5.2, 0.22), at + Vector3.new(0, chassisY + 5.8, 2.2), Color3.fromRGB(246, 235, 205), Enum.Material.Fabric, model)
		sail.CanCollide = false
		weld_to(model, chassis, sail)
		local jib = part("FerryJib", Vector3.new(3.8, 3.4, 0.2), at + Vector3.new(0, chassisY + 4.7, 5.0), Color3.fromRGB(210, 242, 242), Enum.Material.Fabric, model)
		jib.CanCollide = false
		jib.CFrame = jib.CFrame * CFrame.Angles(math.rad(-18), 0, 0)
		weld_to(model, chassis, jib)
		end
		local pennant = part("FerryPennant", Vector3.new(2.4, 0.7, 0.08), at + Vector3.new(0, chassisY + 8.6, 4.3), green, Enum.Material.Neon, model)
		pennant.CanCollide = false
		weld_to(model, chassis, pennant)
		for index, offset in ipairs({ Vector3.new(-2.2, 1.4, -4.1), Vector3.new(1.6, 1.1, -4.1) }) do
			local cargo = part("FerryCargo_" .. index, Vector3.new(1.9, 1.4, 1.9), at + offset + Vector3.new(0, chassisY, 0), Color3.fromRGB(117, 79, 50), Enum.Material.WoodPlanks, model)
			cargo.CanCollide = false
			weld_to(model, chassis, cargo)
		end
		local wakePart = part("FerryWake", Vector3.new(2, 0.4, 1), at + Vector3.new(0, chassisY - 1.7, -6.6), WAKE_WHITE, Enum.Material.Neon, model)
		wakePart.CanCollide = false
		weld_to(model, chassis, wakePart)
		local wake = Instance.new("ParticleEmitter")
		wake.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		wake.Rate = 18
		wake.Lifetime = NumberRange.new(0.6, 1.3)
		wake.Speed = NumberRange.new(1, 2.6)
		wake.Size = NumberSequence.new(0.55)
		wake.Color = ColorSequence.new(Color3.fromRGB(236, 252, 255))
		wake.Transparency = NumberSequence.new(0.2)
		wake.Parent = wakePart
		-- A mesh failure is a cosmetic fallback, never a failed spawn. Keep the primitive
		-- ferry playable if any part of the imported model transform throws.
		local attached = false
		local attachOk, attachErr = pcall(function()
			attached = attach_original_ferry(model, chassis, at, chassisY)
		end)
		if not attachOk then
			warn("[vehicle] original Tideferry attach failed: " .. tostring(attachErr))
			attached = false
		end
		if not attached then
			model:SetAttribute("OriginalMesh", "PrimitiveFallback")
		end
	else
		for index, offset in ipairs({ Vector3.new(-3, -1.2, 3), Vector3.new(3, -1.2, 3), Vector3.new(-3, -1.2, -3), Vector3.new(3, -1.2, -3) }) do
			local thruster = part(
				string.format("HoverThruster_%02d", index),
				Vector3.new(1.6, 0.5, 1.6),
				at + offset + Vector3.new(0, spec.clearance * 0.55, 0),
				green,
				Enum.Material.Neon,
				model
			)
			thruster.CanCollide = false
			local thrusterWeld = Instance.new("WeldConstraint")
			thrusterWeld.Part0 = chassis
			thrusterWeld.Part1 = thruster
			thrusterWeld.Parent = model
			local glow = Instance.new("PointLight")
			glow.Range = 9
			glow.Brightness = 1.2
			glow.Color = green
			glow.Parent = thruster
		end
	end
	-- One headlight helps every machine read at night and in the reef. It is visual-only.
	local headlight = part("Headlight", Vector3.new(1.5, 0.5, 0.3), at + Vector3.new(0, chassisY + 0.3, 6.1), Color3.fromRGB(255, 246, 206), Enum.Material.Neon, model)
	headlight.CanCollide = false
	weld_to(model, chassis, headlight)
	local beam = Instance.new("SpotLight")
	beam.Range = 54
	beam.Brightness = 1.4
	beam.Angle = 55
	beam.Face = Enum.NormalId.Front
	beam.Color = Color3.fromRGB(255, 244, 214)
	beam.Parent = chassis

	-- A bright tail makes the silhouette readable from behind on a dark cave floor.
	local tail = part("TailLight", Vector3.new(2.4, 0.5, 0.3), at + Vector3.new(0, chassisY + 0.2, -6.2), green, Enum.Material.Neon, model)
	tail.CanCollide = false
	weld_to(model, chassis, tail)

	-- Distinct silhouettes, not just different paint: the sub gets a glass canopy and
	-- side fins, the sky ferry gets a wide wing pair and a dorsal fin. They are welded
	-- visual parts with collision off, so the driving envelope is unchanged.
	if spec.mode == "sub" then
		local canopy = part("GlassCanopy", Vector3.new(3.4, 1.1, 4.2), at + Vector3.new(0, chassisY + bodyHeight / 2 + 0.15, 0.2), Color3.fromRGB(150, 236, 232), Enum.Material.Glass, model)
		canopy.Shape = Enum.PartType.Ball
		canopy.Transparency = 0.45
		canopy.CanCollide = false
		weld_to(model, chassis, canopy)
		for _, side in ipairs({ -1, 1 }) do
			local fin = part("SubFin", Vector3.new(3.6, 0.3, 2.8), at + Vector3.new(side * 4.4, chassisY - 0.35, -2), green, Enum.Material.Neon, model)
			fin.CanCollide = false
			weld_to(model, chassis, fin)
		end
	elseif spec.mode == "air" then
		for _, side in ipairs({ -1, 1 }) do
			local wing = part("MantaWing", Vector3.new(6.2, 0.35, 5), at + Vector3.new(side * 6.1, chassisY + 0.35, -0.8), Color3.fromRGB(255, 226, 150), Enum.Material.Neon, model)
			wing.CanCollide = false
			weld_to(model, chassis, wing)
		end
		local fin = part("MantaFin", Vector3.new(0.4, 3.2, 3.4), at + Vector3.new(0, chassisY + 1.6, -4.5), green, Enum.Material.Neon, model)
		fin.CanCollide = false
		weld_to(model, chassis, fin)
		-- A small in-world control card saves the altitude feature from being invisible.
		local hint = part("MantaControlHint", Vector3.new(1, 1, 1), at + Vector3.new(0, chassisY + 2.2, 0), green, Enum.Material.Neon, model)
		hint.Transparency = 1
		hint.CanCollide = false
		hint.CanQuery = false
		weld_to(model, chassis, hint)
		label(hint, "SPACE / Y · SHIFT / B", "CLIMB · DIVE", green)
	end

	local engine = nil
	local cue = ENGINES[spec.id]
	if cue then
		local ok, sound = pcall(Sfx.make, SoundAssets, chassis, cue, new_sound, TAPERED)
		if ok and sound then
			engine = sound
			engine:Play()
		else
			warn(string.format("[vehicle] engine cue %s unavailable: %s", cue, tostring(sound)))
		end
	end
	return model, seat, chassis, wheels, engine
end

local function track(spawnedVehicle: Spawned)
	spawnedVehicle.lastOccupied = os.clock()
	table.insert(all, spawnedVehicle)
end

-- Headless-inspector hook only. It builds the same real assembly as a garage spawn but
-- does not parent or track it, so the live probe can prove the asset reached the chassis.
local spawn_for: (Player, Vehicles.VehicleSpec, Vector3) -> Model?
type VehicleBayModule = {
	build: (parent: Instance) -> Garage,
	start: () -> (),
	inspect_build: (specId: string, at: Vector3) -> Model?,
	quick_summon: (player: Player) -> boolean,
	register_bay: (spec: Vehicles.VehicleSpec, pad: BasePart) -> (),
	attach_pad: (spec: Vehicles.VehicleSpec, pad: BasePart) -> boolean,
	install_pads: () -> number,
	sweep_bays: () -> number,
	bay_count: () -> number,
}

function VehicleBay.inspect_build(specId: string, at: Vector3): Model?
	local spec = Vehicles.by_id(specId)
	if not spec then
		return nil
	end
	local ok, model = pcall(build_vehicle, spec, at)
	if ok and model then
		return model
	end
	warn("[vehicle] inspection build failed: " .. tostring(model))
	return nil
end

-- HUD quick-summon. The server picks the nearest registered bay, checks the player's
-- level and distance, and then uses the same spawn_for path as a physical prompt.
function VehicleBay.quick_summon(player: Player): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	local level = player:GetAttribute("Pickaxe")
	local levelNumber = if typeof(level) == "number" then level else MIN_LEVEL
	-- Find the pad at call time. The pad part is the bay; nothing is cached at boot.
	local nearestSpec: Vehicles.VehicleSpec? = nil
	local nearestAt: Vector3? = nil
	local best = 48
	for _, item in workspace:GetDescendants() do
		if item:IsA("BasePart") and string.sub(item.Name, 1, 10) == "GaragePad_" then
			local spec = Vehicles.by_id(string.sub(item.Name, 11))
			if spec and Vehicles.can_spawn(spec.id, levelNumber) then
				local distance = (root.Position - item.Position).Magnitude
				if distance <= best then
					best = distance
					nearestSpec = spec
					nearestAt = item.Position
				end
			end
		end
	end
	if not nearestSpec or not nearestAt then
		return false
	end
	local existing = spawned[player]
	if existing then
		if existing.seat.Occupant then
			existing.seat.Occupant.Sit = false
		end
		existing.model:Destroy()
		spawned[player] = nil
		for index = #all, 1, -1 do
			if all[index] == existing then
				table.remove(all, index)
			end
		end
	end
	local at = nearestAt
	if nearestSpec.mode == "water" or nearestSpec.mode == "sub" then
		local pad = workspace:FindFirstChild("GaragePad_" .. nearestSpec.id, true)
		local wet = if pad then launch_point(pad) else nil
		if not wet then
			return false
		end
		at = wet
	end
	return spawn_for(player, nearestSpec, at) ~= nil
end

spawn_for = function(player: Player, spec: Vehicles.VehicleSpec, at: Vector3): Model?
	local existing = spawned[player]
	if existing and existing.model.Parent then
		existing.model:Destroy()
	end
	local ok, model, seat, chassis, wheels, engine = pcall(build_vehicle, spec, at)
	if not ok or not model then
		warn("[vehicle] build failed: " .. tostring(model))
		return nil
	end
	model.Parent = workspace:FindFirstChild("HiddenGemsWorld") or workspace
	-- Roblox otherwise hands an unanchored assembly to the nearest player, which would
	-- let a client write the chassis velocity that this module treats as server-owned.
	-- Keep the whole welded assembly on the server; the seat input still drives it.
	local ownershipOk, ownershipErr = pcall(function()
		chassis:SetNetworkOwner(nil)
	end)
	if not ownershipOk then
		warn("[vehicle] could not pin server ownership: " .. tostring(ownershipErr))
	end
	local spawnedVehicle: Spawned = {
		model = model,
		spec = spec,
		seat = seat,
		chassis = chassis,
		wheels = wheels,
		engine = engine,
		owner = player,
		lastOccupied = os.clock(),
		climb = 0,
	}
	spawned[player] = spawnedVehicle
	track(spawnedVehicle)
	if player.Character then
		local humanoid = player.Character:FindFirstChildOfClass("Humanoid")
		if humanoid then
			seat:Sit(humanoid)
		end
	end
	-- driveUpdate owns idle cleanup. A delayed destroy here could delete a vehicle while
	-- its driver is still seated if the player idled past the timer.
	return model
end

local function driveUpdate()
	local now = os.clock()
	for index = #all, 1, -1 do
		local entry = all[index]
		if not entry.model.Parent then
			table.remove(all, index)
			if spawned[entry.owner] == entry then
				spawned[entry.owner] = nil
			end
		else
			local driver = entry.seat.Occupant
			local occupied = driver ~= nil
			if not occupied then
				-- A passenger alone still keeps the machine alive; only the driver can drive.
				for _, item in entry.model:GetChildren() do
					if item:IsA("VehicleSeat") and item.Occupant then
						occupied = true
						break
					end
				end
			end
			if not driver then
				entry.climb = 0
				-- A swimmer who reaches the hull must get in. Standing in water beside an
				-- empty seat used to do nothing, which stranded a player at sea.
				if entry.spec.mode == "water" or entry.spec.mode == "sub" then
					for _, player in Players:GetPlayers() do
						local character = player.Character
						local humanoid = character and character:FindFirstChildOfClass("Humanoid")
						local root = character and character:FindFirstChild("HumanoidRootPart")
						if humanoid and root and root:IsA("BasePart") and humanoid.Health > 0 and not humanoid.Sit then
							if (root.Position - entry.seat.Position).Magnitude <= 14 then
								entry.seat:Sit(humanoid)
								break
							end
						end
					end
				end
			end
			if occupied then
				entry.lastOccupied = now
				if driver then
					local throttle, steer = Vehicles.drive_command(entry.seat.ThrottleFloat, entry.seat.SteerFloat)
					local forward = entry.chassis.CFrame.LookVector
					local speed = if throttle >= 0 then throttle * entry.spec.maxSpeed else throttle * entry.spec.reverseSpeed
					local target = Vector3.new(forward.X, 0, forward.Z) * speed
					-- The 30-stud edge guard cannot stop an airborne chassis at Y 103.5. Nudge
					-- every vehicle back inside the authored frontier before it writes velocity.
					local bounds = Vehicles.bounds()
					local position = entry.chassis.Position
					local pushX = if position.X > bounds.maxX
						then math.clamp((bounds.maxX - position.X) * 3, -80, 80)
						elseif position.X < bounds.minX then math.clamp((bounds.minX - position.X) * 3, -80, 80)
						else 0
					local pushZ = if position.Z > bounds.maxZ
						then math.clamp((bounds.maxZ - position.Z) * 3, -80, 80)
						elseif position.Z < bounds.minZ then math.clamp((bounds.minZ - position.Z) * 3, -80, 80)
						else 0
					target += Vector3.new(pushX, 0, pushZ)
					local current = entry.chassis.AssemblyLinearVelocity
					local vertical = current.Y
					if entry.spec.mode == "air" then
						local cruise = entry.spec.cruiseY or (Layout.sky().top + 72)
						-- Space climbs toward +72 studs over cruise; Shift dives toward the
						-- sky landing. Clamp above terrain so a player cannot fly under an island.
						local targetY = AirControl.target_y(cruise, Layout.sky().top, entry.climb)
						vertical = math.clamp((targetY - entry.chassis.Position.Y) * 2, -18, 18)
					elseif entry.spec.mode == "sub" then
						local depth = entry.spec.depth or -14
						vertical = math.clamp((depth - entry.chassis.Position.Y) * 2, -10, 10)
					elseif entry.spec.mode == "water" then
						-- The hull floats with its waterline just under the chassis; the ferry never
						-- sinks when parked or climbs onto an island when throttled.
						local surface = Layout.water().surface
						vertical = math.clamp((surface + 1.6 - entry.chassis.Position.Y) * 3, -8, 8)
					elseif entry.spec.hover then
						local params = RaycastParams.new()
						params.FilterType = Enum.RaycastFilterType.Exclude
						params.FilterDescendantsInstances = { entry.model }
						local floor = workspace:Raycast(entry.chassis.Position, Vector3.new(0, -30, 0), params)
						local wantedY = if floor then floor.Position.Y + 5 else entry.chassis.Position.Y
						vertical = math.clamp((wantedY - entry.chassis.Position.Y) * 4, -6, 6)
					end
					entry.chassis.AssemblyLinearVelocity = Vector3.new(target.X, vertical, target.Z)
					entry.chassis.AssemblyAngularVelocity = Vector3.new(0, -steer * entry.spec.turnSpeed, 0)
					for _, wheelPart in entry.wheels do
						for _, child in entry.chassis:GetChildren() do
							if child:IsA("HingeConstraint") and child.Attachment1 and child.Attachment1.Parent == wheelPart then
								child.AngularVelocity = speed * 2.4
							end
						end
					end
					if entry.engine then
						entry.engine.PlaybackSpeed = 0.7 + math.abs(throttle) * 0.55
					end
				else
					-- A passenger-only ferry, sub or Manta must still hold its element even with
					-- no driver seated. Land and hover machines are allowed to settle normally.
					if entry.spec.mode == "water" then
						entry.chassis.AssemblyLinearVelocity = Vector3.new(0, math.clamp(((Layout.water().surface + 1.6) - entry.chassis.Position.Y) * 2, -6, 6), 0)
					elseif entry.spec.mode == "sub" then
						entry.chassis.AssemblyLinearVelocity = Vector3.new(0, math.clamp(((entry.spec.depth or -14) - entry.chassis.Position.Y) * 2, -6, 6), 0)
					elseif entry.spec.mode == "air" then
						local cruise = entry.spec.cruiseY or (Layout.sky().top + 72)
						entry.chassis.AssemblyLinearVelocity = Vector3.new(0, math.clamp((cruise - entry.chassis.Position.Y) * 2, -12, 12), 0)
					end
				end
			else
				-- A parked air machine settles onto the surface below so its rider can step
				-- off and reboard from high islands, docks, ground or water. The sub still
				-- holds its authored depth while empty.
				if entry.spec.mode == "air" then
					local params = RaycastParams.new()
					params.FilterType = Enum.RaycastFilterType.Exclude
					params.FilterDescendantsInstances = { entry.model }
					local floor = workspace:Raycast(entry.chassis.Position, Vector3.new(0, -260, 0), params)
					local water = Layout.water()
					local overWater = entry.chassis.Position.X >= water.minX
						and entry.chassis.Position.X <= water.maxX
						and entry.chassis.Position.Z >= water.minZ
						and entry.chassis.Position.Z <= water.maxZ
					-- Seven studs leaves the parked chassis above the player's head while
					-- keeping the seat inside the 24-stud reboard prompt.
					local wantedY = if overWater
						then water.surface + 7
						elseif floor then floor.Position.Y + 7
						else entry.spec.cruiseY or 103.5
					entry.chassis.AssemblyLinearVelocity = Vector3.new(0, math.clamp((wantedY - entry.chassis.Position.Y) * 2, -12, 12), 0)
				elseif entry.spec.mode == "water" then
					entry.chassis.AssemblyLinearVelocity = Vector3.new(0, math.clamp(((Layout.water().surface + 1.6) - entry.chassis.Position.Y) * 2, -6, 6), 0)
				elseif entry.spec.mode == "sub" then
					entry.chassis.AssemblyLinearVelocity = Vector3.new(0, math.clamp(((entry.spec.depth or -14) - entry.chassis.Position.Y) * 2, -6, 6), 0)
				else
					entry.chassis.AssemblyLinearVelocity = Vector3.zero
				end
				entry.chassis.AssemblyAngularVelocity = Vector3.zero
				if now - entry.lastOccupied > CLEANUP_SECONDS then
					if entry.spec.mode == "water" or entry.spec.mode == "sub" then
						-- A boat is never deleted at sea. It goes home to a bay of its own kind,
						-- empty and still, so an abandoned run costs a walk back, not a vehicle.
						local home = GARAGE_AT
						for _, bay in bays do
							if bay.spec.mode == entry.spec.mode then
								home = bay.at
								break
							end
						end
						entry.chassis.CFrame = CFrame.new(home + Vector3.new(0, 4, 0))
						entry.chassis.AssemblyLinearVelocity = Vector3.zero
						entry.chassis.AssemblyAngularVelocity = Vector3.zero
						entry.lastOccupied = now
					else
						entry.model:Destroy()
						entry.lastOccupied = now
					end
				end
			end
		end

		-- No player is stranded at sea. A swimmer far from land with no boat within reach
		-- gets their own boat brought to them, at the surface, after a short wait.
		for _, player in Players:GetPlayers() do
			local entry = spawned[player]
			if entry and entry.spec.mode == "water" and entry.model.Parent and not entry.seat.Occupant then
				local character = player.Character
				local root = character and character:FindFirstChild("HumanoidRootPart")
				local humanoid = character and character:FindFirstChildOfClass("Humanoid")
				if root and root:IsA("BasePart") and humanoid and humanoid.Health > 0 then
					local water = Layout.water()
					local swimming = root.Position.Y < water.surface - 2
					local away = (root.Position - entry.chassis.Position).Magnitude > 140
					local lastRecall = tonumber(player:GetAttribute("BoatRecall")) or 0
					if swimming and away and now - lastRecall > 6 then
						player:SetAttribute("BoatRecall", now)
						-- One boat per player: bring it to open water beside the swimmer.
						local at = Vector3.new(root.Position.X, water.surface + 3, root.Position.Z)
						entry.chassis.CFrame = CFrame.new(at)
						entry.chassis.AssemblyLinearVelocity = Vector3.zero
						entry.chassis.AssemblyAngularVelocity = Vector3.zero
						entry.lastOccupied = now
					end
				end
			end
		end
	end
end

local function add_bay(parent: Instance, spec: Vehicles.VehicleSpec, at: Vector3): ()
	local pad = part("GaragePad_" .. spec.id, Vector3.new(7, 0.5, 10), at + Vector3.new(0, 0.25, 0), Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3]), Enum.Material.Neon, parent)
	pad.Anchored = true
	pad.Transparency = 0.35
	pad:SetAttribute("VehicleId", spec.id)
	local marker = part("GarageMarker_" .. spec.id, Vector3.new(1.2, 3.6, 1.2), at + Vector3.new(0, 2.2, -5), Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3]), Enum.Material.Neon, parent)
	marker.Anchored = true
	marker.CanCollide = false
	label(marker, string.upper(spec.name), string.format("LV %d · %s", spec.unlockLevel, spec.role), Color3.fromRGB(spec.accent[1], spec.accent[2], spec.accent[3]))
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "GaragePrompt_" .. spec.id
	prompt.ActionText = "Spawn"
	prompt.ObjectText = spec.name
	prompt.HoldDuration = 0.35
	prompt.MaxActivationDistance = 12
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt:SetAttribute("VehicleId", spec.id)
	table.insert(bays, { spec = spec, at = at })
	prompt.Triggered:Connect(function(player: Player)
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		local level = player:GetAttribute("Pickaxe")
		if not root or not root:IsA("BasePart") or (root.Position - pad.Position).Magnitude > 16 then
			return
		end
		local now = os.clock()
		local last = lastSpawn[player]
		if last and now - last < SPAWN_COOLDOWN then
			return
		end
		-- v58 auto-replace: the pad swaps the previous machine instead of telling the
		-- player to go and park it. Eject the driver before the old physics assembly
		-- disappears so a character is never left seated on a destroyed chassis.
		local existing = spawned[player]
		if existing then
			if existing.seat.Occupant then
				existing.seat.Occupant.Sit = false
			end
			existing.model:Destroy()
			if spawned[player] == existing then
				spawned[player] = nil
			end
			for index = #all, 1, -1 do
				if all[index] == existing then
					table.remove(all, index)
				end
			end
		end
		local allowed, reason = Vehicles.can_spawn(spec.id, if typeof(level) == "number" then level else MIN_LEVEL)
		if not allowed then
			player:SetAttribute("LastActionEvent", string.format("%d|%s", #all + 1, reason))
			return
		end
		lastSpawn[player] = now
		-- A ferry or sub belongs in the water beside the pad, not on top of the wooden
		-- float. Radial offset is away from the hub, which is open water for every dock.
		local spawnAt = at
		if spec.mode == "water" or spec.mode == "sub" then
			local radial = Vector3.new(at.X, 0, at.Z)
			if radial.Magnitude > 1 then
				spawnAt = at + radial.Unit * 38
			end
		end
		local model = spawn_for(player, spec, spawnAt)
		if model then
			player:SetAttribute("LastActionEvent", string.format("%d|%s ready — take the driver's seat", #all + 1, spec.name))
		end
	end)
end

function VehicleBay.build(parent: Instance): Garage
	load_original_ferry()
	local garage = Instance.new("Folder")
	garage.Name = "WildsGarage"
	garage.Parent = parent
	local ferrySpec = OriginalAssets.by_key("Tideferry")
	garage:SetAttribute("TideferryAssetId", if ferrySpec then ferrySpec.assetId else 0)
	garage:SetAttribute("TideferryMeshLoaded", ferryTemplate ~= nil)
	local base = GARAGE_AT
	local floor = part("GarageApron", Vector3.new(32, 0.7, 20), base + Vector3.new(0, 0.2, 0), Color3.fromRGB(62, 68, 72), Enum.Material.Concrete, garage)
	floor.Anchored = true
	floor.CanCollide = true
	local roof = part("GarageBeacon", Vector3.new(5, 1.2, 32), base + Vector3.new(-14, 6, 0), Color3.fromRGB(255, 190, 92), Enum.Material.Neon, garage)
	roof.Anchored = true
	roof.CanCollide = false
	local glow = Instance.new("PointLight")
	glow.Range = 26
	glow.Brightness = 1.4
	glow.Color = Color3.fromRGB(255, 190, 92)
	glow.Parent = roof
	label(roof, "WILDS GARAGE", "Three land machines · ferry, reef and sky outposts.", Color3.fromRGB(255, 204, 122))

	for index, id in ipairs({ "buggy", "skiff", "rig" }) do
		add_bay(garage, Vehicles.require(id), base + Vector3.new(-9 + (index - 1) * 9, 0, 8))
	end

	-- Remote outposts keep the sub and sky machines at the water and air routes that
	-- need them, instead of putting every vehicle in one courtyard.
	for outpostIndex, outpost in ipairs(OUTPOSTS) do
		local outpostFolder = Instance.new("Folder")
		outpostFolder.Name = string.format("VehicleOutpost_%02d", outpostIndex)
		outpostFolder.Parent = garage
		-- Water outposts already have a wooden float from the archipelago builder. A
		-- concrete apron here would sit above the waterline and intersect a ferry hull.
		local waterOutpost = false
		for _, id in outpost.vehicles do
			if id == "ferry" or id == "sub" then
				waterOutpost = true
			end
		end
		if not waterOutpost then
			part("OutpostApron", Vector3.new(20, 0.7, 22), outpost.at + Vector3.new(0, 0.2, 0), Color3.fromRGB(62, 68, 72), Enum.Material.Concrete, outpostFolder).Anchored = true
		end
		-- Offset the beacon toward the back corner so a spawned Manta's wings do not
		-- intersect the post; the apron still labels the pad.
		local beacon = part("OutpostBeacon", Vector3.new(2.4, 8, 2.4), outpost.at + Vector3.new(-8, 4, -8), Color3.fromRGB(255, 214, 120), Enum.Material.Neon, outpostFolder)
		beacon.Anchored = true
		beacon.CanCollide = false
		label(beacon, string.upper(outpost.name), "TRAVEL OUTPOST", Color3.fromRGB(255, 224, 158))
		local count = #outpost.vehicles
		for bayIndex, id in ipairs(outpost.vehicles) do
			-- A hub outpost can host three machines. Spread their pads along the float
			-- instead of stacking three prompts in the same square metre.
			local offset = if count > 1 then Vector3.new(((bayIndex - 1) - (count - 1) / 2) * 9, 0, 0) else Vector3.zero
			add_bay(outpostFolder, Vehicles.require(id), outpost.at + offset)
		end
	end
	-- Whoever builds the garage has to start the module too: the drive loop and the bay
	-- registration live in start(), and boot only ever called build().
	VehicleBay.start()
	return { folder = garage }
end

-- A pad that exists in the world must be a bay, whoever built it. The archipelago and
-- the outpost builders both make GaragePad_* parts, so the pad itself is the source of
-- truth: register it once, by name, and never depend on a builder remembering to call in.
function VehicleBay.register_bay(spec: Vehicles.VehicleSpec, pad: BasePart): ()
	for _, bay in bays do
		if bay.spec.id == spec.id and (bay.at - pad.Position).Magnitude < 6 then
			return
		end
	end
	table.insert(bays, { spec = spec, at = pad.Position + Vector3.new(0, -0.25, 0) })
end

-- Startup sweep. Register every GaragePad_<vehicle> part in the world, including pads
-- built after this module started.
function VehicleBay.sweep_bays(): number
	for _, part in workspace:GetDescendants() do
		if part:IsA("BasePart") and string.sub(part.Name, 1, 10) == "GaragePad_" then
			local spec = Vehicles.by_id(string.sub(part.Name, 11))
			if spec then
				VehicleBay.register_bay(spec, part)
			end
		end
	end
	return #bays
end

function VehicleBay.bay_count(): number
	return #bays
end

-- The pad owns its spawn. A GaragePad_<vehicle> part carries its own prompt, reads its own
-- name for the spec and uses its own position, so no builder has to register anything and no
-- cached table can go stale.
function VehicleBay.attach_pad(spec: Vehicles.VehicleSpec, pad: BasePart): boolean
	if pad:GetAttribute("PadReady") then
		return false
	end
	pad:SetAttribute("PadReady", true)
	pad:SetAttribute("VehicleId", spec.id)
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "PadPrompt_" .. spec.id
	prompt.ActionText = "Summon " .. spec.name
	prompt.ObjectText = "Vehicle pad"
	prompt.HoldDuration = 0.15
	prompt.MaxActivationDistance = 16
	prompt.RequiresLineOfSight = false
	prompt.Parent = pad
	prompt.Triggered:Connect(function(player: Player)
		local level = player:GetAttribute("Pickaxe")
		local levelNumber = if typeof(level) == "number" then level else MIN_LEVEL
		if not Vehicles.can_spawn(spec.id, levelNumber) then
			return
		end
		local at = pad.Position
		if spec.mode == "water" or spec.mode == "sub" then
			local wet = launch_point(pad)
			if not wet then
				prompt.ActionText = "No water to launch"
				return
			end
			at = wet
		end
		spawn_for(player, spec, at)
	end)
	return true
end

function VehicleBay.install_pads(): number
	local attached = 0
	for _, item in workspace:GetDescendants() do
		if item:IsA("BasePart") and string.sub(item.Name, 1, 10) == "GaragePad_" then
			local spec = Vehicles.by_id(string.sub(item.Name, 11))
			if spec and VehicleBay.attach_pad(spec, item) then
				attached += 1
			end
		end
	end
	return attached
end

-- A water craft must launch on water. Step seaward from the pad two studs at a time and take
-- the first point where the downward ray finds sea, so a hull never spawns on rock.
launch_point = function(pad: BasePart): Vector3?
	local radial = Vector3.new(pad.Position.X, 0, pad.Position.Z)
	local seaward = if radial.Magnitude > 1 then radial.Unit else Vector3.new(0, 0, 1)
	local surface = Layout.water().surface
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { pad.Parent }
	for step = 4, 60, 2 do
		local probe = pad.Position + seaward * step
		local hit = workspace:Raycast(Vector3.new(probe.X, surface + 60, probe.Z), Vector3.new(0, -160, 0), params)
		local wet = (not hit) or hit.Material == Enum.Material.Water or hit.Position.Y <= surface + 0.4
		if wet then
			return Vector3.new(probe.X, surface + 1.6, probe.Z)
		end
	end
	return nil
end

function VehicleBay.start()
	if started then
		return
	end
	started = true
	VehicleBay.sweep_bays()
	-- The world is built after this module starts, so the pads arrive later. Register each
	-- one as it appears, and keep sweeping until at least one bay exists.
	VehicleBay.install_pads()
	workspace.DescendantAdded:Connect(function(item)
		if item:IsA("BasePart") and string.sub(item.Name, 1, 10) == "GaragePad_" then
			local spec = Vehicles.by_id(string.sub(item.Name, 11))
			if spec then
				VehicleBay.attach_pad(spec, item)
			end
		end
	end)
	task.spawn(function()
		for _ = 1, 240 do
			if #bays > 0 then
				return
			end
			VehicleBay.sweep_bays()
			task.wait(0.25)
		end
	end)
	Players.PlayerRemoving:Connect(function(player)
		lastSpawn[player] = nil
	end)
	RunService.Heartbeat:Connect(function()
		driveUpdate()
	end)
end

local exported: VehicleBayModule = {
	register_bay = VehicleBay.register_bay,
	attach_pad = VehicleBay.attach_pad,
	install_pads = VehicleBay.install_pads,
	sweep_bays = VehicleBay.sweep_bays,
	bay_count = VehicleBay.bay_count,
	build = VehicleBay.build,
	start = VehicleBay.start,
	inspect_build = VehicleBay.inspect_build,
	quick_summon = VehicleBay.quick_summon,
}

return exported
