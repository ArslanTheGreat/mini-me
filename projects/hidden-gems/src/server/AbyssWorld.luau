--!strict
-- v58 server builder for the Abyssal Forge. The module owns the map and the seam hosts;
-- Boot owns the existing mining/reward system and passes a make_vein callback, so a
-- marine seam uses the exact same server-authoritative HP and reward path as a surface
-- seam. No client input can create a seam, a reward or a structure prompt.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Abyss = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Abyss"))

export type VeinSpec = {
	at: Vector3,
	parent: Instance,
	zone: string,
	gemName: string,
	gemColor: { number },
	rarity: string,
	kind: string,
}

export type BuildOptions = {
	make_vein: (spec: VeinSpec) -> (),
	terminal: ((player: Player, structure: any) -> ())?,
	elevator: ((player: Player, structure: any) -> ())?,
}

export type Build = {
	folder: Folder,
	marineSeams: { Vector3 },
	ignisSeams: { Vector3 },
	dome: BasePart?,
	research: BasePart?,
	forge: BasePart?,
}

local AbyssWorld = {}

local function part(
	parent: Instance,
	name: string,
	size: Vector3,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	collide: boolean
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.CFrame = CFrame.new(at)
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = collide
	item.CanQuery = collide
	item.CanTouch = collide
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function disc(
	parent: Instance,
	name: string,
	radius: number,
	height: number,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	collide: boolean
): Part
	-- Roblox cylinders use X as their axis. Keep the short axis at height and rotate it
	-- upright, or a 300-stud shield becomes an upright pancake instead of a terrace.
	local item = part(parent, name, Vector3.new(height, radius * 2, radius * 2), at, color, material, collide)
	item.Shape = Enum.PartType.Cylinder
	item.CFrame = CFrame.new(at) * CFrame.Angles(0, 0, math.rad(90))
	return item
end

local function light(parent: BasePart, color: Color3, range: number, brightness: number): PointLight
	local item = Instance.new("PointLight")
	item.Color = color
	item.Range = range
	item.Brightness = brightness
	item.Parent = parent
	return item
end

local function label(parent: BasePart, title: string, subtitle: string, color: Color3): BillboardGui
	local gui = Instance.new("BillboardGui")
	gui.Name = "Sign"
	gui.Size = UDim2.fromOffset(260, 58)
	gui.StudsOffset = Vector3.new(0, 5, 0)
	gui.AlwaysOnTop = true
	gui.MaxDistance = 100
	gui.Parent = parent

	local titleLabel = Instance.new("TextLabel")
	titleLabel.BackgroundTransparency = 1
	titleLabel.Size = UDim2.new(1, 0, 0.55, 0)
	titleLabel.Font = Enum.Font.GothamBlack
	titleLabel.Text = title
	titleLabel.TextColor3 = color
	titleLabel.TextSize = 16
	titleLabel.TextStrokeTransparency = 0.4
	titleLabel.Parent = gui

	local subLabel = Instance.new("TextLabel")
	subLabel.BackgroundTransparency = 1
	subLabel.Position = UDim2.new(0, 0, 0.55, 0)
	subLabel.Size = UDim2.new(1, 0, 0.45, 0)
	subLabel.Font = Enum.Font.Gotham
	subLabel.Text = subtitle
	subLabel.TextColor3 = Color3.fromRGB(218, 230, 238)
	subLabel.TextSize = 10
	subLabel.TextStrokeTransparency = 0.55
	subLabel.Parent = gui
	titleLabel.TextWrapped = true
	subLabel.TextWrapped = true
	return gui
end

local function near(player: Player, at: Vector3, range: number): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return root ~= nil and root:IsA("BasePart") and (root.Position - at).Magnitude <= range
end

local function prompt(parent: BasePart, action: string, text: string, callback: (player: Player) -> ()): ProximityPrompt
	local item = Instance.new("ProximityPrompt")
	item.ActionText = action
	item.ObjectText = text
	item.HoldDuration = 0.35
	item.MaxActivationDistance = 16
	item.RequiresLineOfSight = false
	item.Parent = parent
	item.Triggered:Connect(callback)
	return item
end

local function folder(parent: Instance, name: string): Folder
	local item = Instance.new("Folder")
	item.Name = name
	item.Parent = parent
	return item
end

local function build_seabed(world: Folder, root: Instance): ()
	-- Archipelago owns the old shallow floor under VerdantWilds/Ocean, not under the new
	-- AbyssForge folder. Remove every old surface-ocean block from the real root before
	-- adding the deep floor; otherwise players hit Y -20 and never reach the reef.
	for _, descendant in root:GetDescendants() do
		if descendant.Name:match("^Seafloor") or descendant.Name:match("^Kelp_") or descendant.Name:match("^OceanRock_") then
			descendant:Destroy()
		end
	end
	local ocean = folder(world, "Ocean")
	local floor = folder(ocean, "AbyssalSeabed")
	-- The old flat -20 floor is removed above; the continuous water column now reaches a
	-- real abyssal floor. 995-stud quadrant parts stay under Roblox's 2,048 limit.
	local size = 3980
	local tile = size / 4
	for column = 0, 3 do
		for row = 0, 3 do
			local at = Vector3.new(-size / 2 + tile * (column + 0.5), -1082, -size / 2 + tile * (row + 0.5))
			part(floor, string.format("AbyssFloor_%02d_%02d", column, row), Vector3.new(tile, 4, tile), at, Color3.fromRGB(28, 34, 42), Enum.Material.Rock, true)
		end
	end
	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		-- Split the deep water into legal 1990-stud quadrants and leave a small overlap so
		-- no seam between regions creates a dry column.
		for x = -1, 1, 2 do
			for z = -1, 1, 2 do
				terrain:FillBlock(
					CFrame.new(x * 995, -541, z * 995),
					Vector3.new(1990, 1078, 1990),
					Enum.Material.Water
				)
			end
		end
		terrain.WaterWaveSize = 0.55
		terrain.WaterWaveSpeed = 5
		terrain.WaterColor = Color3.fromRGB(34, 132, 160)
		terrain.WaterTransparency = 0.22
		terrain.WaterReflectance = 0.24
	end
end

local function host_rock(parent: Instance, at: Vector3, color: Color3, normal: Vector3): Part
	local rock = part(
		parent,
		"HostRock",
		Vector3.new(12, 7, 10),
		at - Vector3.new(0, 4.6, 0),
		color,
		Enum.Material.Rock,
		true
	)
	rock.CFrame = CFrame.lookAt(rock.Position, rock.Position + normal) * CFrame.Angles(0, 0, math.rad(22))
	return rock
end

-- One owner builds each zone shelf. This function is defined before the landmark
-- builder that calls it, so the server never looks up a nil global at runtime.
local function zone_shelf(parent: Instance, zone: Abyss.Zone): ()
	local name = zone.id .. "Shelf"
	if parent:FindFirstChild(name) then
		return
	end
	local shelf = part(
		parent,
		name,
		Vector3.new(460, 8, 460),
		Vector3.new(zone.landmark.x, zone.landmark.y - 8, zone.landmark.z),
		Color3.fromRGB(36, 42, 48),
		Enum.Material.Rock,
		true
	)
	shelf:SetAttribute("ZoneShelf", zone.id)
end

local function build_zone_landmark(parent: Instance, zone: Abyss.Zone): ()
	zone_shelf(parent, zone)
	local at = Vector3.new(zone.landmark.x, zone.landmark.y, zone.landmark.z)
	local color = Color3.fromRGB(zone.accent[1], zone.accent[2], zone.accent[3])
	local marker = part(parent, zone.id .. "Landmark", Vector3.new(5, 14, 5), at, color, Enum.Material.Neon, false)
	marker.Transparency = 0.28
	light(marker, color, 42, 1.8)
	label(marker, string.upper(zone.name), string.upper(zone.subtitle), color)
	-- A landmark ring gives the zone a readable silhouette even before the player reaches
	-- its seam. It is deliberately sparse; the zone's rock forms do the rest.
	for index = 1, 6 do
		local angle = index / 6 * math.pi * 2
		local rock = part(
			parent,
			zone.id .. "Pillar_" .. index,
			Vector3.new(8, 24 + index * 4, 8),
			at + Vector3.new(math.cos(angle) * 34, 5, math.sin(angle) * 34),
			Color3.fromRGB(54 + index * 3, 60 + index * 2, 68 + index * 2),
			Enum.Material.Rock,
			true
		)
		rock.CFrame = CFrame.new(rock.Position) * CFrame.Angles(math.rad(index * 4), math.rad(angle), math.rad(index * 2))
	end
end

local function build_reef_landmark(parent: Instance): ()
	local reef = folder(parent, "ReefLandmark")
	local reefZone = Abyss.zone_by_id("reef") :: Abyss.Zone
	zone_shelf(reef, reefZone)
	for index = 1, 14 do
		local angle = index / 14 * math.pi * 2
		local coral = part(
			reef,
			"CoralFan_" .. index,
			Vector3.new(2 + index % 3, 8 + index % 5, 1.2),
			Vector3.new(math.cos(angle) * (55 + index % 4 * 12), -27 + index % 4 * 3, 620 + math.sin(angle) * (45 + index % 3 * 9)),
			if index % 3 == 0 then Color3.fromRGB(255, 144, 188) elseif index % 3 == 1 then Color3.fromRGB(255, 210, 112) else Color3.fromRGB(116, 232, 214),
			Enum.Material.Neon,
			false
		)
		coral.Transparency = 0.08
		coral.CFrame *= CFrame.Angles(math.rad(index * 5), math.rad(angle), math.rad(index * 3))
	end
	local sign = part(reef, "ReefDiveSign", Vector3.new(14, 1.4, 4), Vector3.new(0, -24, 565), Color3.fromRGB(118, 228, 214), Enum.Material.Neon, false)
	label(sign, "SUNLIT REEF", "DIVE BOARD · FOLLOW THE CYAN LIGHT", Color3.fromRGB(150, 248, 226))
	-- Slanted translucent columns read as god-rays in the shallow water without adding
	-- a second terrain material or a client-only effect that other players cannot see.
	for index = 1, 7 do
		local angle = index / 7 * math.pi * 2
		local ray = part(
			reef,
			"SunGodRay_" .. index,
			Vector3.new(1.4, 86, 1.4),
			Vector3.new(math.cos(angle) * 92, -18, 620 + math.sin(angle) * 92),
			Color3.fromRGB(126, 236, 224),
			Enum.Material.Neon,
			false
		)
		ray.Transparency = 0.93
		ray.CanQuery = false
		ray.CFrame *= CFrame.Angles(math.rad(-12), math.rad(angle), math.rad(8))
	end
	local motes = Instance.new("ParticleEmitter")
	motes.Name = "ReefMotes"
	motes.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	motes.Rate = 8
	motes.Lifetime = NumberRange.new(3, 6)
	motes.Speed = NumberRange.new(0.2, 0.8)
	motes.SpreadAngle = Vector2.new(180, 180)
	motes.Size = NumberSequence.new(0.14)
	motes.LightEmission = 0.7
	motes.Color = ColorSequence.new(Color3.fromRGB(176, 255, 236))
	motes.Parent = sign
end

local function build_kelp(parent: Instance): ()
	local kelp = folder(parent, "GiantKelp")
	for index = 1, 48 do
		local x = -880 + (index % 8) * 24
		local z = -180 + math.floor(index / 8) * 76
		local height = 24 + (index % 7) * 11
		local stalk = part(
			kelp,
			"KelpStalk_" .. index,
			Vector3.new(1.0, height, 1.0),
			-- The kelp shelf top is -114. The stalk roots sit just above it so the forest
			-- grows from the rock instead of hanging under it.
			Vector3.new(x, -114 - height / 2 + (index % 3) * 2, z),
			if index % 2 == 0 then Color3.fromRGB(46, 122, 72) else Color3.fromRGB(76, 154, 88),
			Enum.Material.Grass,
			false
		)
		stalk.Transparency = 0.1
		stalk.CFrame *= CFrame.Angles(math.rad((index % 5) * 3), 0, math.rad((index % 7) - 3))
	end
	-- The central build loop owns every zone landmark; this function only owns kelp.
end

local function build_ruins(parent: Instance): ()
	local ruins = folder(parent, "SunkenRuins")
	for index = 1, 8 do
		local z = 720 + index * 28
		part(ruins, "RuinColumnA_" .. index, Vector3.new(3, 18, 3), Vector3.new(540, -470, z), Color3.fromRGB(116, 124, 122), Enum.Material.Rock, true)
		part(ruins, "RuinColumnB_" .. index, Vector3.new(3, 18, 3), Vector3.new(660, -470, z), Color3.fromRGB(116, 124, 122), Enum.Material.Rock, true)
		part(ruins, "RuinLintel_" .. index, Vector3.new(123, 2.5, 4), Vector3.new(600, -462, z), Color3.fromRGB(92, 102, 104), Enum.Material.Rock, true)
	end
	local arch = part(ruins, "RuinArch", Vector3.new(50, 9, 6), Vector3.new(600, -465, 900), Color3.fromRGB(146, 138, 118), Enum.Material.Rock, true)
	arch.CFrame *= CFrame.Angles(math.rad(-7), math.rad(11), math.rad(2))
end

local function build_trench(parent: Instance): ()
	local trench = folder(parent, "TrenchWall")
	for index = 1, 10 do
		local z = -1040 + index * 52
		part(trench, "TrenchWallL_" .. index, Vector3.new(20, 220, 30), Vector3.new(-150, -800, z), Color3.fromRGB(22, 30, 48), Enum.Material.Rock, true)
		part(trench, "TrenchWallR_" .. index, Vector3.new(20, 220, 30), Vector3.new(150, -800, z), Color3.fromRGB(22, 30, 48), Enum.Material.Rock, true)
	end
end

local function build_vent(parent: Instance): ()
	local vent = folder(parent, "VentCathedral")
	for index = 1, 10 do
		local angle = index / 10 * math.pi * 2
		local chimney = part(
			vent,
			"BlackSmoker_" .. index,
			Vector3.new(7 + index % 3 * 2, 30 + index % 5 * 8, 7 + index % 2 * 2),
			Vector3.new(math.cos(angle) * 58, -975, math.sin(angle) * 58),
			Color3.fromRGB(38, 28, 26),
			Enum.Material.Rock,
			true
		)
		chimney.CFrame *= CFrame.Angles(math.rad(index * 3), math.rad(angle), math.rad(index * 2))
		local crust = part(vent, "VentCrust_" .. index, Vector3.new(6, 1, 6), chimney.Position + Vector3.new(0, 3, 0), if index % 2 == 0 then Color3.fromRGB(170, 118, 52) else Color3.fromRGB(228, 174, 92), Enum.Material.Neon, false)
		crust.Transparency = 0.2
		light(crust, Color3.fromRGB(255, 146, 78), 24, 1.4)
	end
	-- The cathedral: one enormous shell, deliberately one-of-a-kind.
	local shell = part(vent, "CathedralGeode", Vector3.new(42, 62, 42), Vector3.new(0, -958, 0), Color3.fromRGB(212, 170, 244), Enum.Material.Glass, false)
	shell.Transparency = 0.22
	shell.CFrame *= CFrame.Angles(0, math.rad(18), math.rad(8))
	light(shell, Color3.fromRGB(255, 158, 228), 70, 3)
	label(shell, "THE VENT CATHEDRAL", "ABYSSAL OPAL · PRESSURE RATING IV", Color3.fromRGB(255, 186, 232))
end

local function build_air_dome(parent: Instance, structure: Abyss.Structure, opts: BuildOptions): BasePart
	local domeFolder = folder(parent, "ReefAirDome")
	local at = Vector3.new(structure.at.x, structure.at.y, structure.at.z)
	disc(domeFolder, "DomeFloor", 34, 2, at - Vector3.new(0, 17, 0), Color3.fromRGB(148, 168, 176), Enum.Material.Metal, true)
	local shell = part(domeFolder, "DomeShell", Vector3.new(52, 34, 52), at, Color3.fromRGB(122, 224, 226), Enum.Material.Glass, false)
	shell.Shape = Enum.PartType.Ball
	shell.Transparency = 0.32
	shell.CanQuery = false
	local beacon = part(domeFolder, "DomeBeacon", Vector3.new(3, 9, 3), at + Vector3.new(0, 20, 0), Color3.fromRGB(142, 255, 230), Enum.Material.Neon, false)
	light(beacon, Color3.fromRGB(142, 255, 230), 46, 2.2)
	label(beacon, "REEF AIR-DOME", "OXYGEN REFILL · MK II GEAR", Color3.fromRGB(158, 255, 238))
	local console = part(domeFolder, "DomeConsole", Vector3.new(8, 5, 4), at + Vector3.new(14, -12, 16), Color3.fromRGB(52, 70, 86), Enum.Material.Metal, false)
	prompt(console, "Dock", "AIR-DOME TERMINAL", function(player)
		if opts.terminal and near(player, at, 40) then
			opts.terminal(player, structure)
		end
	end)
	-- A real air pocket inside the water volume; the dome is a dry safe stop, not just a
	-- blue prop.
	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		terrain:FillBall(at, 23, Enum.Material.Air)
	end
	return beacon
end

local function build_research(parent: Instance, structure: Abyss.Structure): BasePart
	local group = folder(parent, "TidewreckResearch")
	local at = Vector3.new(structure.at.x, structure.at.y, structure.at.z)
	part(group, "ResearchBase", Vector3.new(56, 3, 40), at - Vector3.new(0, 22, 0), Color3.fromRGB(58, 70, 82), Enum.Material.Metal, true)
	part(group, "ResearchTower", Vector3.new(12, 34, 12), at, Color3.fromRGB(104, 124, 132), Enum.Material.Metal, true)
	local beacon = part(group, "ResearchBeacon", Vector3.new(3, 8, 3), at + Vector3.new(0, 20, 0), Color3.fromRGB(126, 190, 255), Enum.Material.Neon, false)
	light(beacon, Color3.fromRGB(126, 190, 255), 42, 2)
	label(beacon, "TIDEWRECK RESEARCH", "MARINE CODEX · ARCHIVE OF THE DROWNED", Color3.fromRGB(140, 200, 255))
	return beacon
end

local function build_elevator(parent: Instance, structure: Abyss.Structure, opts: BuildOptions): BasePart
	local at = Vector3.new(structure.at.x, structure.at.y, structure.at.z)
	local group = folder(parent, "RuinElevator")
	part(group, "ElevatorPlatform", Vector3.new(18, 2, 18), at - Vector3.new(0, 26, 0), Color3.fromRGB(88, 100, 110), Enum.Material.Metal, true)
	local tower = part(group, "ElevatorTower", Vector3.new(3, 90, 3), at + Vector3.new(0, 20, 0), Color3.fromRGB(62, 76, 84), Enum.Material.Metal, false)
	light(tower, Color3.fromRGB(120, 222, 255), 30, 1.2)
	prompt(tower, "Ride", "RUIN ELEVATOR", function(player)
		if opts.elevator and near(player, at, 40) then
			opts.elevator(player, structure)
		end
	end)
	return tower
end

local function build_forge(parent: Instance, structure: Abyss.Structure, opts: BuildOptions): BasePart
	local group = folder(parent, "VolcanicForge")
	local at = Vector3.new(structure.at.x, structure.at.y, structure.at.z)
	local floor = part(group, "ForgeFloor", Vector3.new(70, 2, 50), at - Vector3.new(0, 4, 0), Color3.fromRGB(38, 30, 30), Enum.Material.Basalt, true)
	part(group, "ForgeAnvil", Vector3.new(12, 6, 7), at + Vector3.new(-18, 1, 0), Color3.fromRGB(34, 34, 38), Enum.Material.Metal, true)
	local cupola = part(group, "ForgeCupola", Vector3.new(24, 30, 18), at + Vector3.new(0, 12, -16), Color3.fromRGB(44, 36, 33), Enum.Material.Basalt, true)
	local core = part(group, "ForgeCore", Vector3.new(12, 8, 8), at + Vector3.new(0, 2, -2), Color3.fromRGB(255, 142, 70), Enum.Material.Neon, false)
	light(core, Color3.fromRGB(255, 142, 70), 50, 2.6)
	part(group, "ForgeChimney", Vector3.new(8, 30, 8), at + Vector3.new(0, 30, -16), Color3.fromRGB(50, 42, 38), Enum.Material.Basalt, false)
	local sign = part(group, "ForgeSign", Vector3.new(20, 4, 2), at + Vector3.new(0, 6, 22), Color3.fromRGB(255, 174, 92), Enum.Material.Neon, false)
	label(sign, "VOLCANIC FORGE", "IGNIS TERMINAL · HEAT-RATED GEAR", Color3.fromRGB(255, 186, 102))
	prompt(cupola, "Use", "VOLCANIC FORGE", function(player)
		if opts.terminal and near(player, at, 34) then
			opts.terminal(player, structure)
		end
	end)
	return floor
end

local function build_volcano(parent: Instance, opts: BuildOptions): BasePart?
	local group = folder(parent, "VolcanoIsland")
	local plan = Abyss.volcano()
	local x, z = plan.x, plan.z
	local black = Color3.fromRGB(28, 24, 26)
	local basalt = Color3.fromRGB(48, 40, 42)
	local ember = Color3.fromRGB(255, 116, 54)
	-- Black-sand shore and shield terraces. The parts collide so the island is walkable.
	disc(group, "VolcanoShore", plan.radius + 16, 3, Vector3.new(x, 0.8, z), Color3.fromRGB(34, 30, 30), Enum.Material.Sand, true)
	disc(group, "VolcanoShield_1", plan.radius, 34, Vector3.new(x, 18, z), black, Enum.Material.Basalt, true)
	disc(group, "VolcanoShield_2", plan.radius * 0.76, 30, Vector3.new(x, 52, z), basalt, Enum.Material.Basalt, true)
	disc(group, "VolcanoShield_3", plan.radius * 0.55, 32, Vector3.new(x, 88, z), black, Enum.Material.Basalt, true)
	disc(group, "VolcanoShield_4", plan.radius * 0.36, 34, Vector3.new(x, 128, z), basalt, Enum.Material.Basalt, true)
	disc(group, "VolcanoRim", plan.radius * 0.22, 28, Vector3.new(x, 164, z), black, Enum.Material.Basalt, true)
	local lava = disc(group, "CalderaLava", plan.radius * 0.16, 2, Vector3.new(x, plan.calderaY, z), ember, Enum.Material.Neon, false)
	light(lava, ember, 90, 3.2)
	local smoke = part(group, "CalderaColumn", Vector3.new(36, 120, 36), Vector3.new(x, plan.calderaY + 64, z), Color3.fromRGB(40, 36, 38), Enum.Material.Slate, false)
	smoke.Transparency = 0.5
	smoke.CanQuery = false
	local ash = Instance.new("ParticleEmitter")
	ash.Name = "VolcanicAsh"
	ash.Texture = "rbxasset://textures/particles/smoke_main.dds"
	ash.Rate = 18
	ash.Lifetime = NumberRange.new(5, 9)
	ash.Speed = NumberRange.new(3, 8)
	ash.SpreadAngle = Vector2.new(28, 28)
	ash.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 2), NumberSequenceKeypoint.new(1, 6) })
	ash.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(1, 1) })
	ash.Color = ColorSequence.new(Color3.fromRGB(72, 62, 58))
	ash.Parent = smoke
	local embers = Instance.new("ParticleEmitter")
	embers.Name = "CalderaEmbers"
	embers.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	embers.Rate = 24
	embers.Lifetime = NumberRange.new(1.4, 3.6)
	embers.Speed = NumberRange.new(6, 14)
	embers.SpreadAngle = Vector2.new(32, 32)
	embers.Size = NumberSequence.new(0.22)
	embers.LightEmission = 1
	embers.Color = ColorSequence.new(ember)
	embers.Parent = lava
	-- Obsidian spires around the rim; they are the island's horizon silhouette.
	for index = 1, 9 do
		local angle = index / 9 * math.pi * 2
		local spire = part(
			group,
			"ObsidianSpire_" .. index,
			Vector3.new(8 + index % 3 * 4, 26 + index % 4 * 11, 8 + index % 2 * 4),
			Vector3.new(x + math.cos(angle) * 80, 174 + index % 3 * 7, z + math.sin(angle) * 80),
			Color3.fromRGB(22, 20, 30),
			Enum.Material.Glass,
			true
		)
		spire.CFrame *= CFrame.Angles(math.rad(index * 5), math.rad(angle), math.rad(index * 4))
		-- The silhouette is scenery; it must not block the summit stair.
		spire.CanCollide = false
		spire.CanQuery = false
	end
	-- Lava rivers: hazard-only neon strips, never collide and never grant loot.
	for index, offset in ipairs({ -52, 10, 64 }) do
		local river = part(group, "LavaRiver_" .. index, Vector3.new(7, 1, 190), Vector3.new(x + offset, 98, z + 36), ember, Enum.Material.Neon, false)
		river.CFrame *= CFrame.Angles(0, math.rad(offset * 0.16), 0)
		light(river, ember, 32, 1.4)
	end
	-- Three lava-tube mouths at the south base, with a basalt stair up to the forge.
	for index = 1, 3 do
		local tubeX = x - 34 + index * 22
		part(group, "LavaTubeWallL_" .. index, Vector3.new(5, 22, 20), Vector3.new(tubeX - 9, 16, z + 220), black, Enum.Material.Basalt, true)
		part(group, "LavaTubeWallR_" .. index, Vector3.new(5, 22, 20), Vector3.new(tubeX + 9, 16, z + 220), black, Enum.Material.Basalt, true)
		part(group, "LavaTubeRoof_" .. index, Vector3.new(23, 4, 22), Vector3.new(tubeX, 28, z + 220), basalt, Enum.Material.Basalt, true)
		local mouth = part(group, "LavaTubeGlow_" .. index, Vector3.new(10, 2, 1), Vector3.new(tubeX, 10, z + 230), ember, Enum.Material.Neon, false)
		light(mouth, ember, 16, 1.2)
		-- A short walkable tunnel, not just a decorative mouth. The roof and side walls
		-- leave a real interior that a player can follow toward the forge stair.
		part(group, "LavaTubeFloor_" .. index, Vector3.new(20, 2, 92), Vector3.new(tubeX, 1, z + 174), basalt, Enum.Material.Basalt, true)
		part(group, "LavaTubeCeiling_" .. index, Vector3.new(23, 3, 92), Vector3.new(tubeX, 22, z + 174), black, Enum.Material.Basalt, true)
		part(group, "LavaTubeInnerGlow_" .. index, Vector3.new(1.5, 1.5, 82), Vector3.new(tubeX + 8, 3, z + 174), ember, Enum.Material.Neon, false)
	end
	-- A two-turn basalt stair climbs outside every shield terrace. It starts on the
	-- south shore and ends on the caldera rim, so the summit is reachable on foot.
	local stairCount = 120
	for index = 1, stairCount do
		local t = (index - 1) / (stairCount - 1)
		local angle = math.pi / 2 + t * math.pi * 4
		local radius = (plan.radius + 38) + t * ((plan.radius * 0.13) - (plan.radius + 38))
		local y = 3 + t * (plan.summit - 3)
		local step = part(
			group,
			"ForgeStair_" .. index,
			Vector3.new(34, 1.4, 56),
			Vector3.new(x + math.cos(angle) * radius, y, z + math.sin(angle) * radius),
			Color3.fromRGB(40, 34, 34),
			Enum.Material.Basalt,
			true
		)
		step.CFrame = CFrame.new(step.Position) * CFrame.Angles(0, -angle, 0)
	end
	-- The forge is a surface destination on its own shelf. The solid cone no longer
	-- hides the terminal or the forgekeeper. The approach joins the black-sand shore
	-- to the first stair step, so the route starts on land.
	part(group, "StairApproach", Vector3.new(64, 3, 90), Vector3.new(x, 1.5, z + 350), basalt, Enum.Material.Basalt, true)
	part(group, "ForgeShelf", Vector3.new(170, 10, 160), Vector3.new(x, -3, z + 440), basalt, Enum.Material.Rock, true)
	part(group, "ForgeCauseway", Vector3.new(36, 5, 230), Vector3.new(x, 0, z + 330), basalt, Enum.Material.Basalt, true)
	local forgeStructure: Abyss.Structure? = nil
	for _, structure in Abyss.structures() do
		if structure.id == "volcanicforge" then
			forgeStructure = structure
		end
	end
	local forge = if forgeStructure then build_forge(group, forgeStructure, opts) else nil
	local dock = part(group, "ForgeDockDeck", Vector3.new(22, 2, 58), Vector3.new(x, 2, z + 320), Color3.fromRGB(72, 58, 48), Enum.Material.WoodPlanks, true)
	part(group, "ForgeDockPostL", Vector3.new(3, 18, 3), Vector3.new(x - 9, -5, z + 342), Color3.fromRGB(56, 46, 40), Enum.Material.Wood, true)
	part(group, "ForgeDockPostR", Vector3.new(3, 18, 3), Vector3.new(x + 9, -5, z + 342), Color3.fromRGB(56, 46, 40), Enum.Material.Wood, true)
	label(dock, "FORGE DOCK", "VOLCANO ISLAND · IGNIS SEAMS", Color3.fromRGB(255, 178, 98))
	group:SetAttribute("VolcanoX", x)
	group:SetAttribute("VolcanoZ", z)
	group:SetAttribute("CalderaY", plan.calderaY)
	return forge
end

local function build_structures(parent: Instance, opts: BuildOptions): { [string]: BasePart }
	local built: { [string]: BasePart } = {}
	for _, structure in Abyss.structures() do
		if structure.kind == "AirDome" then
			built.airDome = build_air_dome(parent, structure, opts)
		elseif structure.kind == "Research" then
			built.research = build_research(parent, structure)
		elseif structure.kind == "Elevator" then
			built.elevator = build_elevator(parent, structure, opts)
		-- The Forge is built once by build_volcano, which owns the island silhouette.
		-- Building the authored structure here too would put two prompt-bearing forges
		-- in the same cupola.
		elseif structure.kind == "SubDock" then
			local dock = part(parent, "SubDock", Vector3.new(18, 1.5, 26), Vector3.new(structure.at.x, -0.5, structure.at.z), Color3.fromRGB(76, 88, 94), Enum.Material.Metal, true)
			label(dock, "GLASSWING DOCK", "SUBMERSIBLE SUMMON · AUTO-REPLACE", Color3.fromRGB(116, 244, 224))
			built.subDock = dock
		elseif structure.kind == "DiveBoard" then
			local board = part(parent, "HarborDiveBoard", Vector3.new(10, 4, 3), Vector3.new(structure.at.x, 2, structure.at.z), Color3.fromRGB(92, 72, 52), Enum.Material.Wood, true)
			label(board, "DIVE BOARD", "OXYGEN · PRESSURE · FOUR DIVE TIERS", Color3.fromRGB(142, 240, 226))
			prompt(board, "Buy gear", "DIVE BOARD", function(player)
				if opts.terminal and near(player, Vector3.new(structure.at.x, structure.at.y, structure.at.z), 18) then
					opts.terminal(player, structure)
				end
			end)
			built.diveBoard = board
		-- The vent cathedral is built by build_vent, which already owns its landmark.
		-- Do not build a second shell or a second set of pillars here.
		-- The Forge Dock is built once by build_volcano, which owns the island shelf.
		end
	end
	return built
end

function AbyssWorld.build(parent: Instance, opts: BuildOptions): Build
	local folder = folder(parent, "AbyssForge")
	folder:SetAttribute("ZoneCount", #Abyss.zones())
	folder:SetAttribute("MarineSeamCount", #Abyss.marine_veins())
	folder:SetAttribute("IgnisSeamCount", #Abyss.ignis_veins())
	folder:SetAttribute("Survival", true)
	build_seabed(folder, parent)
	build_reef_landmark(folder)
	for _, zone in Abyss.zones() do
		if zone.id ~= "reef" then
			build_zone_landmark(folder, zone)
		end
	end
	build_kelp(folder)
	build_ruins(folder)
	build_trench(folder)
	build_vent(folder)
	local structures = build_structures(folder, opts)
	local forge = build_volcano(folder, opts)

	local marineSeams: { Vector3 } = {}
	for _, point in Abyss.marine_veins() do
		-- The Abyss data tables carry {x, y, z}; every seam use below needs a Vector3.
		local at = Vector3.new(point.x, point.y, point.z)
		local zone = Abyss.zone_at(at.y)
		if zone then
			local color = Color3.fromRGB(zone.gemColor[1], zone.gemColor[2], zone.gemColor[3])
			-- Every seam gets a small collision shelf. Marine bands and the outer volcano
			-- seams can then be mined without a hidden drop to the -1082 floor.
			part(folder, "MarineSeamShelf", Vector3.new(58, 6, 58), Vector3.new(at.x, at.y - 7, at.z), Color3.fromRGB(42, 48, 54), Enum.Material.Rock, true)
			host_rock(folder, Vector3.new(at.x, at.y, at.z), Color3.fromRGB(58, 66, 72), Vector3.new(0, 1, 0))
			local gem = Abyss.gem_for(zone.id, 0.2)
			opts.make_vein({
				at = Vector3.new(at.x, at.y, at.z),
				parent = folder,
				zone = zone.id,
				gemName = gem.name,
				gemColor = gem.color,
				rarity = gem.rarity,
				kind = "marine",
			})
			local marker = part(folder, "MarineSeamGlow", Vector3.new(3, 3, 3), at + Vector3.new(0, 2.8, 0), color, Enum.Material.Neon, false)
			marker.Transparency = 0.45
			light(marker, color, 16, 1.1)
			table.insert(marineSeams, at)
		end
	end
	local ignisSeams: { Vector3 } = {}
	for _, point in Abyss.ignis_veins() do
		local at = Vector3.new(point.x, point.y, point.z)
		part(folder, "IgnisSeamShelf", Vector3.new(48, 6, 48), Vector3.new(at.x, at.y - 7, at.z), Color3.fromRGB(44, 34, 32), Enum.Material.Basalt, true)
		host_rock(folder, Vector3.new(at.x, at.y, at.z), Color3.fromRGB(40, 34, 34), Vector3.new(0, 1, 0))
		-- The old thresholds described the buried cone heights. The surface seams use
		-- terrace height as the tier: high rim, middle shields, low shield.
		local gem = if at.y >= 145 then "Ignis Ruby" elseif at.y >= 100 then "Magma Heart Diamond" else "Obsidian Shard"
		opts.make_vein({
			at = Vector3.new(at.x, at.y, at.z),
			parent = folder,
			zone = "volcano",
			gemName = gem,
			gemColor = { 255, 116, 58 },
			rarity = "Legendary",
			kind = "ignis",
		})
		table.insert(ignisSeams, at)
	end
	folder:SetAttribute("MarineSeamsBuilt", #marineSeams)
	folder:SetAttribute("IgnisSeamsBuilt", #ignisSeams)
	return {
		folder = folder,
		marineSeams = marineSeams,
		ignisSeams = ignisSeams,
		dome = structures.airDome,
		research = structures.research,
		forge = forge,
	}
end

return AbyssWorld
