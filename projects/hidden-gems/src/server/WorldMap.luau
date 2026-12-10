--!strict
-- Amberdeep quarry: the production map layer for Hidden Gems.
--
-- The 80 x 80 courtyard is laid out on the KayKit 4-stud modular grid: floor tiles are
-- 4 x 4, wall modules are scaled to 8 x 8, and the gate is a 12-stud arch. A walkable
-- timber-braced tunnel runs north into a crystal grotto. Wall and floor silhouettes are
	-- solid so players stop at the visible stone face instead of clipping into it. The invisible
	-- boundary remains a second perimeter guard for gaps and the gate opening. Camp crates,
	-- barrels and the anvil are deliberately solid small props.
--
-- The existing six veins, shop pad, nine Resource Bits props and arena radii are kept.
-- v52 opens the south wall so the Verdant Wilds surface trail is physically connected.

local InsertService = game:GetService("InsertService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SceneryAssets = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SceneryAssets"))

local WorldMap = {}

export type TemplateMap = { [string]: Model }
export type BuiltMap = {
	templates: TemplateMap,
	pickaxe: Model?,
}

local ROCK_DARK = Color3.fromRGB(42, 47, 60)
local ROCK_MID = Color3.fromRGB(58, 62, 74)
local ROCK_LIGHT = Color3.fromRGB(74, 77, 88)
local TIMBER = Color3.fromRGB(75, 52, 35)
local TIMBER_LIGHT = Color3.fromRGB(103, 73, 48)

local function make_part(
	name: string,
	size: Vector3,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance,
	collide: boolean?
): Part
	local part = Instance.new("Part")
	part.Name = name
	part.Size = size
	part.Position = at
	part.Color = color
	part.Material = material
	part.Anchored = true
	part.CanCollide = if collide == nil then true else collide
	part.CanQuery = true
	part.CanTouch = false
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Parent = parent
	return part
end

local function load_templates(): TemplateMap
	local templates: TemplateMap = {}
	for _, spec in SceneryAssets.specs do
		local ok, loaded = pcall(function()
			return InsertService:LoadAsset(spec.assetId)
		end)
		if ok and loaded and loaded:IsA("Model") and loaded:FindFirstChildWhichIsA("BasePart", true) then
			templates[spec.key] = loaded
			print(string.format("[map] loaded %s (%d)", spec.key, spec.assetId))
		else
			warn(string.format("[map] %s (%d) did not load: %s", spec.displayName, spec.assetId, tostring(loaded)))
		end
	end
	return templates
end

local function prepare_model(model: Model, collide: boolean)
	model:SetAttribute("Licence", "CC0-1.0")
	for _, item in model:GetDescendants() do
		if item:IsA("BasePart") then
			item.Anchored = true
			item.CanCollide = collide
			-- Solid structures must also stop line-of-sight mining rays; decorative
			-- scenery must not add raycast cost.
			item.CanQuery = collide
			item.CanTouch = false
			item.Massless = false
			item.CastShadow = true
		elseif item:IsA("ProximityPrompt") or item:IsA("Script") or item:IsA("LocalScript") then
			item:Destroy()
		end
	end
end

local function place(
	parent: Instance,
	templates: TemplateMap,
	key: string,
	name: string,
	at: Vector3,
	yaw: number?,
	collide: boolean?,
	target: number?
): Model?
	local spec = SceneryAssets.by_key(key)
	local template = templates[key]
	if not spec or not template then
		return nil
	end

	local model = template:Clone()
	model.Name = name
	model:SetAttribute("SceneryKey", key)
	model:SetAttribute("KayKitAssetId", spec.assetId)
	prepare_model(model, collide == true)

	local extent = model:GetExtentsSize()
	local longest = math.max(extent.X, math.max(extent.Y, extent.Z))
	local wanted = target or spec.targetSize
	if longest > 0 then
		local scaled, err = pcall(function()
			model:ScaleTo(wanted / longest)
		end)
		if not scaled then
			warn(string.format("[map] could not scale %s: %s", name, tostring(err)))
		end
	end

	-- Rotate around the intended grid position, then recentre the resulting AABB and
	-- put its bottom on the requested ground height. This is what keeps 4-stud tiles
	-- aligned and stops a tall wall from half-sinking into the floor.
	model:PivotTo(CFrame.new(at) * CFrame.Angles(0, yaw or 0, 0))
	local bounds, size = model:GetBoundingBox()
	model:PivotTo(
		model:GetPivot()
			+ Vector3.new(
				at.X - bounds.X,
				at.Y - (bounds.Y - size.Y / 2),
				at.Z - bounds.Z
			)
	)
	model.Parent = parent
	return model
end

local function first_part(model: Instance): BasePart?
	for _, item in model:GetDescendants() do
		if item:IsA("BasePart") then
			return item
		end
	end
	if model:IsA("BasePart") then
		return model
	end
	return nil
end

local function add_fire(model: Instance, light_range: number, color: Color3)
	local part = first_part(model)
	if not part then
		return
	end
	local fire = Instance.new("Fire")
	fire.Name = "TorchFire"
	fire.Size = 3.2
	fire.Heat = 1.2
	fire.Color = color
	fire.SecondaryColor = Color3.fromRGB(255, 163, 66)
	fire.Parent = part

	local light = Instance.new("PointLight")
	light.Name = "TorchLight"
	light.Range = light_range
	light.Brightness = 1.6
	light.Color = color
	light.Shadows = true
	light.Parent = part
end

-- ------------------------------------------------------------------ floor
local function build_floor(world: Instance, templates: TemplateMap)
	local folder = Instance.new("Folder")
	folder.Name = "Floor"
	folder.Parent = world

	local filled: { [string]: boolean } = {}
	local function add_tile(x: number, z: number): ()
		local key = string.format("%d:%d", x, z)
		if filled[key] then
			return
		end
		filled[key] = true
		local variant = if (x / 4 + z / 4) % 7 == 0 or (x + z) % 12 == 0 then "FloorTileRocks" else "FloorTile"
		place(
			folder,
			templates,
			variant,
			string.format("QuarryTile_%d_%d", x, z),
			Vector3.new(x, -0.13, z),
			0,
			false,
			4
		)
	end

	-- Spawn plaza: six by six 4-stud tiles, with the static 18-stud spawn pad on top.
	for ix = -2, 3 do
		for iz = 1, 6 do
			add_tile(ix * 4, iz * 4)
		end
	end
	-- Processional path from the spawn plaza to the mine gate.
	for iz = -9, 0 do
		add_tile(-2, iz * 4)
		add_tile(2, iz * 4)
	end
	-- Trader's market: a broad paved apron around the upgrade pad and canopy.
	for ix = 3, 8 do
		for iz = 3, 8 do
			add_tile(ix * 4, iz * 4)
		end
	end
	-- Link the plaza to the trader's apron.
	for ix = 2, 4 do
		add_tile(ix * 4, 4 * 4)
		add_tile(ix * 4, 5 * 4)
	end
	-- Gate apron: broad enough for Bram and the entrance crowd, narrow enough
	-- that the tunnel mouth still reads as a threshold.
	for ix = -3, 3 do
		for iz = -10, -9 do
			add_tile(ix * 4, iz * 4)
		end
	end

end

-- ------------------------------------------------------------------ walls
local function build_walls(world: Instance, templates: TemplateMap)
	local folder = Instance.new("Folder")
	folder.Name = "Walls"
	folder.Parent = world

	local wall_specs = {
		-- North wall, with a 12-stud gate gap at x=0.
		{ x = -36, z = -42, yaw = 0, key = "Wall" },
		{ x = -28, z = -42, yaw = 0, key = "WallPillar" },
		{ x = -20, z = -42, yaw = 0, key = "Wall" },
		{ x = -12, z = -42, yaw = 0, key = "WallScaffold" },
		{ x = 12, z = -42, yaw = 0, key = "WallScaffold" },
		{ x = 20, z = -42, yaw = 0, key = "Wall" },
		{ x = 28, z = -42, yaw = 0, key = "WallPillar" },
		{ x = 36, z = -42, yaw = 0, key = "Wall" },
		-- South wall: the centre two spans are omitted for the 16-stud Verdant Wilds gate.
		{ x = -36, z = 34, yaw = 0, key = "Wall" },
		{ x = -28, z = 34, yaw = 0, key = "WallPillar" },
		{ x = -20, z = 34, yaw = 0, key = "Wall" },
		{ x = -12, z = 34, yaw = 0, key = "Wall" },
		{ x = 12, z = 34, yaw = 0, key = "Wall" },
		{ x = 20, z = 34, yaw = 0, key = "WallPillar" },
		{ x = 28, z = 34, yaw = 0, key = "Wall" },
		{ x = 36, z = 34, yaw = 0, key = "Wall" },
	}
	-- Side walls use inward-facing fronts.
	for _, z in ipairs({ -38, -30, -22, -14, -6, 2, 10, 18, 26, 34 }) do
		local west_key = if z == -6 or z == 26 then "WallPillar" else "Wall"
		local east_key = if z == 2 or z == 18 then "WallPillar" else "Wall"
		table.insert(wall_specs, { x = -40, z = z, yaw = math.rad(90), key = west_key })
		table.insert(wall_specs, { x = 40, z = z, yaw = math.rad(-90), key = east_key })
	end

	for index, spec in wall_specs do
		place(
			folder,
			templates,
			spec.key,
			string.format("QuarryWall_%02d", index),
			Vector3.new(spec.x, 0, spec.z),
			spec.yaw,
			true,
			8
		)
	end

	-- Four stone corners. The corner mesh is smaller than two wall spans, so a
	-- solid pier behind it closes the gap and gives the courtyard a deliberate silhouette.
	local corners = {
		{ at = Vector3.new(-40, 0, -42), yaw = 0 },
		{ at = Vector3.new(40, 0, -42), yaw = math.rad(-90) },
		{ at = Vector3.new(-40, 0, 34), yaw = math.rad(90) },
		{ at = Vector3.new(40, 0, 34), yaw = math.rad(180) },
	}
	for index, corner in corners do
		place(folder, templates, "WallCorner", string.format("QuarryCorner_%02d", index), corner.at, corner.yaw, true, 8)
		local pier = make_part(
			"CornerPier",
			Vector3.new(4, 11, 4),
			corner.at + Vector3.new(0, 5.5, 0),
			ROCK_MID,
			Enum.Material.Rock,
			folder
		)
		pier.CanCollide = true
		pier.Shape = Enum.PartType.Block
	end

	-- Columns frame the spawn approach and the mine gate. They are solid ruins
	-- now, with the invisible boundary still backing them up.
	for index, column in ipairs({
		{ at = Vector3.new(-8, 0, 26), yaw = math.rad(8) },
		{ at = Vector3.new(8, 0, 26), yaw = math.rad(-8) },
		{ at = Vector3.new(-8.5, 0, -38.5), yaw = math.rad(4) },
		{ at = Vector3.new(8.5, 0, -38.5), yaw = math.rad(-4) },
	}) do
		place(folder, templates, "Column", string.format("QuarryColumn_%02d", index), column.at, column.yaw, true, 8)
	end

	-- Broken masonry at the wall feet.
			place(folder, templates, "Rubble", "WestWallRubble", Vector3.new(-30, 0, -38), math.rad(18), true, 6.5)
	place(folder, templates, "Rubble", "EastWallRubble", Vector3.new(30, 0, 28), math.rad(-20), true, 6.5)

	-- Inset arches are solid wall sections too: the boundary sits behind them, but
	-- the visible masonry itself should stop a player walking through the hole.
	place(folder, templates, "ArchWindow", "EastWallArch", Vector3.new(39.55, 0, 10), math.rad(-90), true, 8)
	place(folder, templates, "ArchWindow", "WestWallArch", Vector3.new(-39.55, 0, -26), math.rad(90), true, 8)

	-- The door is 8.7 studs wide when its 12-stud height is honoured. Solid stone
	-- jambs fill from the 6.85-stud arch opening out to the wall face, so there is no
	-- visible side hole around the gate.
	for _, x in ipairs({ -6, 6 }) do
		local jamb = make_part(
			"GateJamb",
			Vector3.new(4.8, 12, 4),
			Vector3.new(x, 6, -42),
			ROCK_DARK,
			Enum.Material.Rock,
			folder
		)
		jamb.CanCollide = true
	end

	-- Invisible, server-owned perimeter guard. Visible walls are solid now; this stays as
	-- the catch-all for corner gaps and the arch's side clearance.
	local boundary = Instance.new("Folder")
	boundary.Name = "Boundary"
	boundary.Parent = world
	local northGap = 3.35
	local northWidth = 40 - northGap
	make_part("NorthBoundaryLeft", Vector3.new(northWidth, 30, 2), Vector3.new(-(northGap + northWidth / 2), 15, -42), ROCK_DARK, Enum.Material.Slate, boundary)
	make_part("NorthBoundaryRight", Vector3.new(northWidth, 30, 2), Vector3.new(northGap + northWidth / 2, 15, -42), ROCK_DARK, Enum.Material.Slate, boundary)
	-- The south guard is split around the same 16-stud opening as the stone wall.
	make_part("SouthBoundaryLeft", Vector3.new(34, 30, 2), Vector3.new(-25, 15, 34), ROCK_DARK, Enum.Material.Slate, boundary)
	make_part("SouthBoundaryRight", Vector3.new(34, 30, 2), Vector3.new(25, 15, 34), ROCK_DARK, Enum.Material.Slate, boundary)
	make_part("WestBoundary", Vector3.new(2, 30, 84), Vector3.new(-40, 15, -4), ROCK_DARK, Enum.Material.Slate, boundary)
	make_part("EastBoundary", Vector3.new(2, 30, 84), Vector3.new(40, 15, -4), ROCK_DARK, Enum.Material.Slate, boundary)
	-- These guards must never be visible: the modular stone faces own the silhouette.
	-- They are the second line of collision behind those solid faces.
	for _, item in boundary:GetChildren() do
		if item:IsA("BasePart") then
			item.Transparency = 1
			item.CanQuery = false
			item.CanTouch = false
		end
	end

	-- A few high outcrops behind the walls break the straight skyline and make the
	-- courtyard read as cut into a mountain rather than placed on a lawn.
	local cliffs = {
		{ -50, 13, -34, 22, 26, 24 },
		{ -55, 10, 0, 20, 20, 30 },
		{ -49, 14, 30, 26, 28, 22 },
		{ 50, 12, -30, 24, 24, 26 },
		{ 55, 16, 4, 22, 32, 24 },
		{ 49, 11, 30, 24, 22, 24 },
		{ -26, 15, -55, 28, 30, 24 },
		{ 26, 13, -56, 30, 26, 24 },
		{ -26, 8, 49, 28, 16, 18 },
		{ 26, 9, 50, 30, 18, 18 },
	}
	for index, cliff in cliffs do
		local rock = make_part(
			string.format("Cliff_%02d", index),
			Vector3.new(cliff[4], cliff[5], cliff[6]),
			Vector3.new(cliff[1], cliff[2], cliff[3]),
			if index % 3 == 0 then ROCK_LIGHT elseif index % 2 == 0 then ROCK_MID else ROCK_DARK,
			Enum.Material.Rock,
			folder
		)
		rock.CFrame = rock.CFrame * CFrame.Angles(0, math.rad(index * 17), math.rad((index % 3 - 1) * 2))
	end
end

-- ------------------------------------------------------------------ forest ring
local function build_forest_ring(world: Instance, templates: TemplateMap)
	local folder = Instance.new("Folder")
	folder.Name = "ForestRing"
	folder.Parent = world

	-- Outside the invisible boundary, so the forest never narrows the playable courtyard.
	-- The ring softens the straight cliff silhouette and gives the quarry a wider world.
	local placements = {
		-- Cleared against the cliffs' rotated AABBs, not just their centres. The ring is
		-- background scenery beyond the outcrops; it is not walkable.
		{ key = "ForestTreeTall", x = -80, z = -34, yaw = math.rad(14) },
		{ key = "ForestTreeBroad", x = -86, z = -12, yaw = math.rad(-22) },
		{ key = "ForestTreeYoung", x = -82, z = 10, yaw = math.rad(42) },
		{ key = "ForestTreeTall", x = -84, z = 30, yaw = math.rad(-8) },
		{ key = "ForestBush", x = -78, z = -50, yaw = math.rad(30) },
		{ key = "ForestTreeBroad", x = 82, z = -38, yaw = math.rad(-16) },
		{ key = "ForestTreeYoung", x = 82, z = -16, yaw = math.rad(26) },
		{ key = "ForestTreeTall", x = 82, z = 6, yaw = math.rad(-36) },
		{ key = "ForestTreeBroad", x = 86, z = 28, yaw = math.rad(9) },
		{ key = "ForestBush", x = 80, z = -52, yaw = math.rad(-18) },
		-- The south ring parts around the new wilds trail instead of standing in it.
		{ key = "ForestTreeTall", x = -48, z = 80, yaw = math.rad(20) },
		{ key = "ForestTreeYoung", x = -30, z = 80, yaw = math.rad(-12) },
		{ key = "ForestTreeBroad", x = -70, z = 82, yaw = math.rad(6) },
		{ key = "ForestTreeTall", x = 30, z = 80, yaw = math.rad(-28) },
		{ key = "ForestTreeYoung", x = 48, z = 80, yaw = math.rad(34) },
		{ key = "ForestTreeBroad", x = -50, z = -86, yaw = math.rad(15) },
		{ key = "ForestTreeTall", x = 50, z = -86, yaw = math.rad(-21) },
		{ key = "ForestRock", x = -84, z = -30, yaw = math.rad(48) },
		{ key = "ForestRock", x = 82, z = -4, yaw = math.rad(-33) },
		{ key = "ForestRock", x = -44, z = 82, yaw = math.rad(11) },
		{ key = "ForestRock", x = 44, z = 82, yaw = math.rad(-44) },
		{ key = "ForestBush", x = -88, z = 0, yaw = math.rad(61) },
		{ key = "ForestBush", x = 88, z = 16, yaw = math.rad(-27) },
		{ key = "ForestBush", x = -12, z = 82, yaw = math.rad(8) },
		{ key = "ForestBush", x = 12, z = 82, yaw = math.rad(-39) },
	}
	local SOUTH_RING_Z = 60
	local function ring_is_solid(key: string, z: number): boolean
		return z >= SOUTH_RING_Z or key ~= "ForestBush"
	end
	for index, spec in placements do
		-- The v52 gate makes the south arc playable meadow, so those props stay solid.
		-- Players can also walk around the quarry there and reach the rest of the ring;
		-- every tree and rock is solid, so the backdrop cannot be walked through. Low
		-- bushes outside the south arc stay soft.
		local solid = ring_is_solid(spec.key, spec.z)
		place(
			folder,
			templates,
			spec.key,
			string.format("Forest_%02d_%s", index, spec.key),
			Vector3.new(spec.x, 0, spec.z),
			spec.yaw,
			solid
		)
	end
end

-- ------------------------------------------------------------------ torches
local function build_torches(world: Instance, templates: TemplateMap)
	local folder = Instance.new("Folder")
	folder.Name = "Torches"
	folder.Parent = world

	local torches = {
		{ at = Vector3.new(-18, 4.5, -40.5), yaw = 0 },
		{ at = Vector3.new(18, 4.5, -40.5), yaw = 0 },
		{ at = Vector3.new(-16, 4.5, 32.5), yaw = math.pi },
		{ at = Vector3.new(16, 4.5, 32.5), yaw = math.pi },
		{ at = Vector3.new(38.9, 4.5, -14), yaw = math.rad(-90) },
		{ at = Vector3.new(-38.9, 4.5, 18), yaw = math.rad(90) },
	}
	for index, torch in torches do
		local model = place(
			folder,
			templates,
			"Torch",
			string.format("WallTorch_%02d", index),
			torch.at,
			torch.yaw,
			false,
			2.2
		)
		if model then
			add_fire(model, 13, Color3.fromRGB(255, 164, 76))
		end
	end
end

-- ------------------------------------------------------------------ tunnel
local function build_tunnel(world: Instance, templates: TemplateMap)
	local folder = Instance.new("Folder")
	folder.Name = "Tunnel"
	folder.Parent = world

	local gate = place(folder, templates, "MineDoor", "MineGate", Vector3.new(0, 0, -42), 0, false, 12)

	-- Timbered portal framing the modular gate. These are structural colliders, not
	-- decoration: the player enters the mountain through this opening.
	for _, x in ipairs({ -5.9, 5.9 }) do
		local post = make_part("GatePost", Vector3.new(1.1, 13, 1.4), Vector3.new(x, 6.5, -41.2), TIMBER, Enum.Material.Wood, folder)
		post.CanCollide = true
	end
	local lintel = make_part("GateLintel", Vector3.new(14.5, 1.2, 1.6), Vector3.new(0, 12.4, -41.2), TIMBER_LIGHT, Enum.Material.Wood, folder)
	lintel.CanCollide = false

	make_part("TunnelFloor", Vector3.new(16, 0.5, 36), Vector3.new(0, -0.25, -60), Color3.fromRGB(37, 38, 46), Enum.Material.Slate, folder)
	make_part("TunnelWest", Vector3.new(3, 13, 36), Vector3.new(-8.5, 6.5, -60), ROCK_DARK, Enum.Material.Rock, folder)
	make_part("TunnelEast", Vector3.new(3, 13, 36), Vector3.new(8.5, 6.5, -60), ROCK_DARK, Enum.Material.Rock, folder)
	make_part("TunnelCeiling", Vector3.new(20, 1.5, 36), Vector3.new(0, 13.2, -60), ROCK_DARK, Enum.Material.Rock, folder)
	make_part("TunnelBack", Vector3.new(20, 13, 2), Vector3.new(0, 6.5, -77.5), ROCK_DARK, Enum.Material.Rock, folder)

	-- Modular timber-braced wall faces give the raw rock tunnel a built mine read.
	for index, z in ipairs({ -46, -54, -62, -70 }) do
		place(folder, templates, "WallScaffold", string.format("TunnelBraceWest_%02d", index), Vector3.new(-7.1, 0, z), math.rad(90), true, 8)
		place(folder, templates, "WallScaffold", string.format("TunnelBraceEast_%02d", index), Vector3.new(7.1, 0, z), math.rad(-90), true, 8)
	end

	for index, z in ipairs({ -47, -55, -63, -71 }) do
		for _, x in ipairs({ -5.2, 5.2 }) do
			local post = make_part(
				string.format("SupportPost_%02d", index),
				Vector3.new(0.75, 8, 0.75),
				Vector3.new(x, 4, z),
				TIMBER,
				Enum.Material.Wood,
				folder
			)
			post.CanCollide = true
		end
		local beam = make_part(
			string.format("SupportBeam_%02d", index),
			Vector3.new(11.2, 0.8, 0.8),
			Vector3.new(0, 8.1, z),
			TIMBER_LIGHT,
			Enum.Material.Wood,
			folder
		)
		beam.CanCollide = false
	end

	-- Tunnel lighting is low and warm so the crystal grotto at the end is the payoff.
	for index, z in ipairs({ -47, -63 }) do
		for _, x in ipairs({ -4.75, 4.75 }) do
			local torch = place(
				folder,
				templates,
				"Torch",
				string.format("TunnelTorch_%02d", index),
				Vector3.new(x, 4.2, z),
				if x < 0 then math.rad(90) else math.rad(-90),
				false,
				2
			)
			if torch then
				add_fire(torch, 12, Color3.fromRGB(255, 151, 66))
			end
		end
	end

	-- Continuous rails and sleepers, aligned with the outdoor line.
	for _, x in ipairs({ -1.65, 1.65 }) do
		make_part("TunnelRail", Vector3.new(0.35, 0.16, 30), Vector3.new(x, 0.22, -60), Color3.fromRGB(101, 108, 118), Enum.Material.Metal, folder, false)
	end
	for index = 1, 9 do
		make_part(
			string.format("TunnelTie_%02d", index),
			Vector3.new(4.6, 0.18, 0.65),
			Vector3.new(0, 0.16, -47 - (index - 1) * 3.4),
			TIMBER,
			Enum.Material.Wood,
			folder,
			false
		)
	end

	-- The rock grotto closes the route with a visual destination rather than a blank wall.
	local grotto = Instance.new("Folder")
	grotto.Name = "CrystalGrotto"
	grotto.Parent = folder
	make_part("GrottoBase", Vector3.new(13, 1, 9), Vector3.new(0, 0.4, -72.5), ROCK_MID, Enum.Material.Rock, grotto)
	for index = 1, 7 do
		local height = 6 + index * 1.4
		local shard = make_part(
			string.format("GrottoShard_%02d", index),
			Vector3.new(0.9 + (index % 3) * 0.35, height, 0.9 + (index % 2) * 0.3),
			Vector3.new(math.sin(index * 2.1) * 3.3, 1 + height / 2, -72.5 + math.cos(index * 1.7) * 2.4),
			if index % 2 == 0 then Color3.fromRGB(94, 239, 208) else Color3.fromRGB(122, 161, 255),
			Enum.Material.Glass,
			grotto,
			false
		)
		shard.CFrame = shard.CFrame * CFrame.Angles(math.rad((index % 4) * 6), math.rad(index * 27), math.rad((index % 3 - 1) * 9))
	end
	local grottoLight = make_part("GrottoHeart", Vector3.new(1.2, 1.2, 1.2), Vector3.new(0, 3, -72.5), Color3.fromRGB(118, 247, 218), Enum.Material.Neon, grotto, false)
	local light = Instance.new("PointLight")
	light.Range = 24
	light.Brightness = 2.2
	light.Color = Color3.fromRGB(108, 235, 218)
	light.Shadows = true
	light.Parent = grottoLight
	local sparkles = Instance.new("ParticleEmitter")
	sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparkles.Rate = 6
	sparkles.Lifetime = NumberRange.new(0.7, 1.6)
	sparkles.Speed = NumberRange.new(0.3, 1.2)
	sparkles.Size = NumberSequence.new(0.35)
	sparkles.LightEmission = 1
	sparkles.Color = ColorSequence.new(Color3.fromRGB(152, 255, 232))
	sparkles.Parent = grottoLight

	-- Minecart at the inner end, clear of the walking lane.
	local cart = Instance.new("Model")
	cart.Name = "MineCart"
	cart.Parent = folder
	make_part("CartBed", Vector3.new(3.6, 1.2, 4.8), Vector3.new(3.2, 1.35, -56), Color3.fromRGB(67, 58, 50), Enum.Material.Metal, cart, true)
	make_part("CartSideL", Vector3.new(0.35, 1.1, 4.8), Vector3.new(1.55, 2.3, -56), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	make_part("CartSideR", Vector3.new(0.35, 1.1, 4.8), Vector3.new(4.85, 2.3, -56), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	make_part("CartEndA", Vector3.new(3.6, 1.1, 0.35), Vector3.new(3.2, 2.3, -53.7), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	make_part("CartEndB", Vector3.new(3.6, 1.1, 0.35), Vector3.new(3.2, 2.3, -58.3), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	for _, z in ipairs({ -54.1, -57.9 }) do
		for _, x in ipairs({ 2.0, 4.4 }) do
			local wheel = make_part("CartWheel", Vector3.new(1.2, 0.35, 1.2), Vector3.new(x, 0.7, z), Color3.fromRGB(35, 34, 37), Enum.Material.Metal, cart, false)
			wheel.Shape = Enum.PartType.Cylinder
			wheel.CFrame = wheel.CFrame * CFrame.Angles(0, 0, math.rad(90))
		end
	end
	for index = 1, 3 do
		make_part("CartOre", Vector3.new(1.0, 0.8, 0.9), Vector3.new(2.4 + index * 0.6, 2.2, -56 + index * 0.5), Color3.fromRGB(74, 225, 201), Enum.Material.Glass, cart, false)
	end

	if gate then
		gate:SetAttribute("MapRole", "MineEntrance")
	end
end

-- ------------------------------------------------------------------ camp
local function build_camp(world: Instance, templates: TemplateMap)
	local folder = Instance.new("Folder")
	folder.Name = "Camp"
	folder.Parent = world

	-- Timber canopy over the upgrade pad, open toward the courtyard.
	for _, x in ipairs({ 17, 27 }) do
		for _, z in ipairs({ 15, 25 }) do
			make_part("CanopyPost", Vector3.new(0.65, 6.2, 0.65), Vector3.new(x, 3.1, z), TIMBER, Enum.Material.Wood, folder, true)
		end
	end
	local canopy = make_part("Canopy", Vector3.new(12, 0.45, 12), Vector3.new(22, 6.1, 20), Color3.fromRGB(39, 72, 72), Enum.Material.Wood, folder, true)
	canopy.CanCollide = true
	make_part("CanopyTrim", Vector3.new(12.2, 0.5, 0.4), Vector3.new(22, 6.1, 14.0), Color3.fromRGB(75, 122, 110), Enum.Material.Neon, folder, false)

	place(folder, templates, "Crates", "SupplyCrates", Vector3.new(29, 0, 16), math.rad(-18), true, 3.2)
	place(folder, templates, "Crates", "SupplyCratesSmall", Vector3.new(28.5, 0, 14.2), math.rad(24), true, 2.4)
	place(folder, templates, "Barrel", "WaterBarrels", Vector3.new(30.5, 0, 25), math.rad(12), true, 3)
	place(folder, templates, "Anvil", "ForgeAnvil", Vector3.new(29.5, 0, 19.5), math.rad(90), true, 2.4)

	local lantern = place(folder, templates, "Lantern", "CampLantern", Vector3.new(25, 5.2, 26), math.rad(15), false, 1.8)
	if lantern then
		add_fire(lantern, 10, Color3.fromRGB(255, 190, 105))
	end

	-- Campfire: a readable warm pocket beside the path, not on top of it.
	local fire = Instance.new("Folder")
	fire.Name = "Campfire"
	fire.Parent = folder
	for index = 1, 7 do
		local angle = index / 7 * math.pi * 2
		make_part(
			"CampfireStone",
			Vector3.new(1.2, 0.5, 0.9),
			Vector3.new(12 + math.cos(angle) * 2.1, 0.35, 24 + math.sin(angle) * 2.1),
			ROCK_MID,
			Enum.Material.Rock,
			fire
		)
	end
	for index = 1, 3 do
		local log = make_part("CampfireLog", Vector3.new(0.45, 0.45, 3.2), Vector3.new(12, 0.75, 24), TIMBER, Enum.Material.Wood, fire, false)
		log.CFrame = log.CFrame * CFrame.Angles(0, math.rad(index * 60), math.rad(7))
	end
	local flame = make_part("CampfireFlame", Vector3.new(1.2, 1.6, 1.2), Vector3.new(12, 1.4, 24), Color3.fromRGB(255, 139, 56), Enum.Material.Neon, fire, false)
	local fireEffect = Instance.new("Fire")
	fireEffect.Size = 4
	fireEffect.Heat = 2
	fireEffect.Color = Color3.fromRGB(255, 149, 53)
	fireEffect.SecondaryColor = Color3.fromRGB(255, 226, 146)
	fireEffect.Parent = flame
	local light = Instance.new("PointLight")
	light.Range = 18
	light.Brightness = 1.6
	light.Color = Color3.fromRGB(255, 167, 88)
	light.Shadows = true
	light.Parent = flame
end

-- ------------------------------------------------------------------ rails / cart
local function build_surface_rails(world: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "SurfaceRails"
	folder.Parent = world
	for _, x in ipairs({ -1.65, 1.65 }) do
		make_part("MineRail", Vector3.new(0.35, 0.16, 52), Vector3.new(x, 0.22, -16), Color3.fromRGB(102, 109, 119), Enum.Material.Metal, folder, false)
	end
	for index = 1, 13 do
		make_part(
			string.format("RailTie_%02d", index),
			Vector3.new(4.7, 0.18, 0.7),
			Vector3.new(0, 0.16, 9 - (index - 1) * 4),
			TIMBER,
			Enum.Material.Wood,
			folder,
			false
		)
	end
	local bumper = make_part("RailBumper", Vector3.new(3.8, 0.8, 0.5), Vector3.new(0, 0.8, -40.8), TIMBER_LIGHT, Enum.Material.Wood, folder)
	bumper.CanCollide = false

	local cart = Instance.new("Model")
	cart.Name = "SurfaceMineCart"
	cart.Parent = world:FindFirstChild("Quarry") or world
	make_part("CartBed", Vector3.new(3.6, 1.1, 4.8), Vector3.new(0, 1.3, -14), Color3.fromRGB(64, 56, 48), Enum.Material.Metal, cart, true)
	make_part("CartSideL", Vector3.new(0.3, 1, 4.8), Vector3.new(-1.65, 2.2, -14), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	make_part("CartSideR", Vector3.new(0.3, 1, 4.8), Vector3.new(1.65, 2.2, -14), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	make_part("CartEndA", Vector3.new(3.6, 1, 0.3), Vector3.new(0, 2.2, -11.7), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	make_part("CartEndB", Vector3.new(3.6, 1, 0.3), Vector3.new(0, 2.2, -16.3), Color3.fromRGB(82, 72, 61), Enum.Material.Metal, cart)
	for _, z in ipairs({ -12.0, -16.0 }) do
		for _, x in ipairs({ -1.8, 1.8 }) do
			local wheel = make_part("CartWheel", Vector3.new(1.15, 0.32, 1.15), Vector3.new(x, 0.68, z), Color3.fromRGB(34, 33, 37), Enum.Material.Metal, cart, false)
			wheel.Shape = Enum.PartType.Cylinder
			wheel.CFrame = wheel.CFrame * CFrame.Angles(0, 0, math.rad(90))
		end
	end
	for index = 1, 3 do
		make_part("CartOre", Vector3.new(0.9, 0.7, 0.8), Vector3.new(-0.8 + index * 0.7, 2.0, -14 + index * 0.35), Color3.fromRGB(103, 230, 203), Enum.Material.Glass, cart, false)
	end
	-- The rails run through the processional path. Keep the cart as readable scenery
	-- without letting its bed and sides wall off the route to the gate.
	for _, item in cart:GetDescendants() do
		if item:IsA("BasePart") then
			item.CanCollide = false
		end
	end
end

-- ------------------------------------------------------------------ crystals
local function crystal_cluster(
	parent: Instance,
	name: string,
	at: Vector3,
	color: Color3,
	scale: number,
	lighted: boolean
)
	local model = Instance.new("Model")
	model.Name = name
	model.Parent = parent
	local base = make_part("CrystalBase", Vector3.new(4.2 * scale, 0.8, 4.2 * scale), at + Vector3.new(0, 0.4, 0), ROCK_DARK, Enum.Material.Rock, model, true)
	base.CanCollide = false
	for index = 1, 5 do
		local height = (2.4 + index * 0.75) * scale
		local shard = make_part(
			string.format("CrystalShard_%02d", index),
			Vector3.new((0.45 + (index % 2) * 0.25) * scale, height, (0.45 + (index % 3) * 0.12) * scale),
			at + Vector3.new(math.sin(index * 2.4) * 1.2 * scale, 0.7 + height / 2, math.cos(index * 1.8) * 1.2 * scale),
			color,
			Enum.Material.Glass,
			model,
			false
		)
		shard.CFrame = shard.CFrame * CFrame.Angles(math.rad((index % 3) * 5), math.rad(index * 29), math.rad((index % 2 * 2 - 1) * 12))
	end
	local heart = make_part("CrystalHeart", Vector3.new(0.6, 2.2, 0.6), at + Vector3.new(0, 2.4, 0), color, Enum.Material.Neon, model, false)
	if lighted then
		local light = Instance.new("PointLight")
		light.Range = 14
		light.Brightness = 1.2
		light.Color = color
		light.Parent = heart
		local sparkles = Instance.new("ParticleEmitter")
		sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		sparkles.Rate = 3
		sparkles.Lifetime = NumberRange.new(0.6, 1.3)
		sparkles.Speed = NumberRange.new(0.2, 0.8)
		sparkles.Size = NumberSequence.new(0.25)
		sparkles.LightEmission = 1
		sparkles.Color = ColorSequence.new(color)
		sparkles.Parent = heart
	end
end

local function build_crystal_dressing(world: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "CrystalDressing"
	folder.Parent = world
	crystal_cluster(folder, "MintOutcropWest", Vector3.new(-34, 0, 12), Color3.fromRGB(82, 235, 205), 1.0, true)
	crystal_cluster(folder, "AmberOutcropEast", Vector3.new(34, 0, -26), Color3.fromRGB(255, 193, 91), 1.1, true)
	crystal_cluster(folder, "VioletOutcropNW", Vector3.new(-32, 0, -34), Color3.fromRGB(174, 135, 255), 0.9, false)
	crystal_cluster(folder, "BlueOutcropSE", Vector3.new(32, 0, 12), Color3.fromRGB(92, 161, 255), 0.8, false)
	crystal_cluster(folder, "MintOutcropSouth", Vector3.new(-18, 0, 30), Color3.fromRGB(82, 235, 205), 0.7, false)
	crystal_cluster(folder, "AmberOutcropSouth", Vector3.new(18, 0, 30), Color3.fromRGB(255, 193, 91), 0.75, false)
	crystal_cluster(folder, "GateCrystalWest", Vector3.new(-16, 0, -38), Color3.fromRGB(135, 245, 220), 0.8, true)
	crystal_cluster(folder, "GateCrystalEast", Vector3.new(16, 0, -38), Color3.fromRGB(135, 180, 255), 0.8, false)
end

-- ------------------------------------------------------------------ sign
local function build_sign(world: Instance)
	local folder = Instance.new("Folder")
	folder.Name = "Signage"
	folder.Parent = world
	local board = make_part(
		"MineSignBoard",
		Vector3.new(19, 4.4, 0.55),
		Vector3.new(0, 14.7, -40.5),
		Color3.fromRGB(34, 38, 49),
		Enum.Material.Wood,
		folder,
		false
	)
	board.CanCollide = false
	make_part("SignPostL", Vector3.new(0.55, 3.4, 0.55), Vector3.new(-7, 12.8, -40.5), TIMBER, Enum.Material.Wood, folder, false)
	make_part("SignPostR", Vector3.new(0.55, 3.4, 0.55), Vector3.new(7, 12.8, -40.5), TIMBER, Enum.Material.Wood, folder, false)

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "MineTitle"
	billboard.Size = UDim2.fromScale(30, 8)
	billboard.StudsOffset = Vector3.new(0, 0.5, 0)
	billboard.AlwaysOnTop = false
	billboard.MaxDistance = 180
	billboard.Parent = board

	local title = Instance.new("TextLabel")
	title.Size = UDim2.fromScale(1, 0.58)
	title.BackgroundTransparency = 1
	title.Font = Enum.Font.GothamBlack
	title.Text = "HIDDEN GEMS"
	title.TextColor3 = Color3.fromRGB(255, 212, 104)
	title.TextScaled = true
	title.Parent = billboard

	local subtitle = Instance.new("TextLabel")
	subtitle.Position = UDim2.fromScale(0, 0.58)
	subtitle.Size = UDim2.fromScale(1, 0.3)
	subtitle.BackgroundTransparency = 1
	subtitle.Font = Enum.Font.GothamBold
	subtitle.Text = "AMBERDEEP CRYSTAL MINE"
	subtitle.TextColor3 = Color3.fromRGB(126, 234, 215)
	subtitle.TextScaled = true
	subtitle.Parent = billboard

	local signLight = Instance.new("PointLight")
	signLight.Range = 10
	signLight.Brightness = 0.7
	signLight.Color = Color3.fromRGB(255, 205, 128)
	signLight.Parent = board
end

-- ------------------------------------------------------------------ entry
function WorldMap.build(world: Instance): BuiltMap
	local templates = load_templates()

	local quarry = Instance.new("Folder")
	quarry.Name = "Quarry"
	quarry.Parent = world

	build_floor(quarry, templates)
	build_walls(quarry, templates)
	build_forest_ring(quarry, templates)
	build_torches(quarry, templates)
	build_tunnel(quarry, templates)
	build_camp(quarry, templates)
	build_surface_rails(quarry)
	build_crystal_dressing(quarry)
	build_sign(quarry)

	local pickaxeSpec = SceneryAssets.by_key("Pickaxe")
	local pickaxe = templates.Pickaxe
	if pickaxe then
		world:SetAttribute("PickaxeAssetId", pickaxeSpec and pickaxeSpec.assetId or 0)
	else
		warn("[map] pickaxe mesh unavailable; the Part fallback will be used")
	end
	return { templates = templates, pickaxe = pickaxe }
end

return WorldMap
