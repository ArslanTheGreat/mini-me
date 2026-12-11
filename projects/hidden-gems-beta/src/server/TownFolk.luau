--!nonstrict
-- ServerScriptService/BetaServer/TownFolk
-- The people of the town. Each one is built the way the Deep Well girls are built: anchored parts
-- in R6 proportions with a face, hair, a hat and a name, so they match the world and cost nothing
-- to run. They have no Humanoid, no seam attributes and no creature attributes, so the pickaxe
-- cannot target them and the creature counts never see them. One loop at 10 Hz drives all of them.

local RunService = game:GetService("RunService")
local Players = game:GetService("Players")

local TownFolk = {}

local SKIN = {
	Color3.fromRGB(232, 196, 168),
	Color3.fromRGB(198, 152, 116),
	Color3.fromRGB(150, 106, 74),
	Color3.fromRGB(112, 78, 56),
	Color3.fromRGB(244, 212, 188),
}

local HAIR = {
	Color3.fromRGB(56, 38, 28),
	Color3.fromRGB(96, 60, 36),
	Color3.fromRGB(140, 96, 58),
	Color3.fromRGB(34, 30, 34),
	Color3.fromRGB(178, 140, 96),
	Color3.fromRGB(112, 44, 36),
}

local CLOTH = {
	Color3.fromRGB(198, 84, 72),
	Color3.fromRGB(72, 104, 148),
	Color3.fromRGB(86, 128, 96),
	Color3.fromRGB(206, 158, 84),
	Color3.fromRGB(126, 92, 140),
	Color3.fromRGB(64, 70, 84),
	Color3.fromRGB(214, 206, 190),
}

local HAT_CLOTH = {
	Color3.fromRGB(60, 66, 82),
	Color3.fromRGB(150, 112, 68),
	Color3.fromRGB(190, 176, 150),
	Color3.fromRGB(96, 74, 58),
	Color3.fromRGB(70, 96, 88),
}

local FOLK = {
	{
		id = "shopkeeper",
		name = "Marlow",
		role = "shop",
		x = 4232,
		z = 791,
		face = Vector3.new(4200, 0, 780),
		skin = SKIN[1],
		hair = HAIR[2],
		hairStyle = "short",
		hat = "brim",
		hatColour = HAT_CLOTH[2],
		shirt = CLOTH[2],
		trousers = CLOTH[6],
		lines = { "Tools and lanterns, all of it good." },
	},
	{
		id = "queue_one",
		name = "Ida",
		role = "queue",
		x = 4222,
		z = 796,
		face = Vector3.new(4232, 0, 791),
		skin = SKIN[2],
		hair = HAIR[5],
		hairStyle = "bun",
		hat = "none",
		shirt = CLOTH[4],
		trousers = CLOTH[4],
		lines = { "I have been waiting all morning." },
	},
	{
		id = "queue_two",
		name = "Nell",
		role = "queue",
		x = 4222,
		z = 800,
		face = Vector3.new(4232, 0, 791),
		skin = SKIN[3],
		hair = HAIR[1],
		hairStyle = "braid",
		hat = "straw",
		hatColour = HAT_CLOTH[3],
		shirt = CLOTH[5],
		trousers = CLOTH[6],
		lines = { "One lantern is all I need." },
	},
	{
		id = "well_keeper",
		name = "Sedge",
		role = "well",
		x = 4188,
		z = 776,
		face = Vector3.new(4195, 0, 782),
		skin = SKIN[4],
		hair = HAIR[4],
		hairStyle = "short",
		hat = "hood",
		hatColour = HAT_CLOTH[5],
		shirt = CLOTH[3],
		trousers = CLOTH[6],
		lines = { "Dust wakes the Deep Well.", "Girls come out and fight beside you." },
	},
	{
		id = "smith",
		name = "Bram",
		role = "forge",
		x = 4180,
		z = 800,
		face = Vector3.new(4188, 0, 824),
		skin = SKIN[2],
		hair = HAIR[6],
		hairStyle = "short",
		hat = "cap",
		hatColour = HAT_CLOTH[1],
		shirt = CLOTH[6],
		trousers = CLOTH[6],
		lines = { "Cores for me, better picks for you." },
	},
	{
		id = "walker_one",
		name = "Toby",
		role = "walk",
		x = 4100,
		z = 800,
		face = Vector3.new(4100, 0, 780),
		skin = SKIN[5],
		hair = HAIR[3],
		hairStyle = "short",
		hat = "cap",
		hatColour = HAT_CLOTH[4],
		shirt = CLOTH[1],
		trousers = CLOTH[2],
		lines = { "Fine day for walking about." },
		loop = {
			Vector3.new(4100, 0, 800),
			Vector3.new(4140, 0, 800),
			Vector3.new(4140, 0, 770),
			Vector3.new(4100, 0, 770),
		},
	},
	{
		id = "walker_two",
		name = "Rowe",
		role = "walk",
		x = 4000,
		z = 800,
		face = Vector3.new(4000, 0, 780),
		skin = SKIN[1],
		hair = HAIR[6],
		hairStyle = "braid",
		hat = "straw",
		hatColour = HAT_CLOTH[2],
		shirt = CLOTH[3],
		trousers = CLOTH[4],
		lines = { "The falls are loud today." },
		loop = {
			Vector3.new(4000, 0, 806),
			Vector3.new(4060, 0, 806),
			Vector3.new(4060, 0, 782),
			Vector3.new(4000, 0, 782),
		},
	},
	{
		id = "sweeper",
		name = "Pip",
		role = "sweep",
		x = 4212,
		z = 806,
		face = Vector3.new(4232, 0, 795),
		skin = SKIN[3],
		hair = HAIR[5],
		hairStyle = "bun",
		hat = "none",
		shirt = CLOTH[4],
		trousers = CLOTH[3],
		lines = { "Somebody has to keep this street clean." },
	},
	{
		id = "sitter",
		name = "Ottilie",
		role = "sit",
		x = 4204,
		z = 790,
		face = Vector3.new(4195, 0, 782),
		skin = SKIN[5],
		hair = HAIR[3],
		hairStyle = "long",
		hat = "hood",
		hatColour = HAT_CLOTH[5],
		shirt = CLOTH[5],
		trousers = CLOTH[2],
		lines = { "Good spot to watch the well." },
	},
}

local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, colour: Color3, material: Enum.Material): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = material
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function faceGui(head: Part, accent: Color3)
	local gui = Instance.new("SurfaceGui")
	gui.Name = "Face"
	gui.Face = Enum.NormalId.Front
	gui.CanvasSize = Vector2.new(100, 100)
	gui.Parent = head
	for _, x in ipairs({ 0.3, 0.6 }) do
		local e = Instance.new("Frame")
		e.BackgroundColor3 = Color3.fromRGB(40, 30, 30)
		e.BorderSizePixel = 0
		e.Position = UDim2.fromScale(x, 0.38)
		e.Size = UDim2.fromScale(0.1, 0.13)
		e.Parent = gui
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(1, 0)
		c.Parent = e
	end
	local mouth = Instance.new("Frame")
	mouth.BackgroundColor3 = accent
	mouth.BorderSizePixel = 0
	mouth.Position = UDim2.fromScale(0.4, 0.64)
	mouth.Size = UDim2.fromScale(0.2, 0.05)
	mouth.Parent = gui
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(1, 0)
	c.Parent = mouth
end

local function namePlate(model: Model, name: string): Part
	local board = part(model, "NameBoard", Vector3.new(2.6, 0.56, 0.08), CFrame.new(0, 3.3, -1.02), Color3.fromRGB(38, 34, 32), Enum.Material.SmoothPlastic)
	board.CanCollide = false
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Name = "NameText"
		gui.Face = face
		gui.CanvasSize = Vector2.new(260, 62)
		gui.Parent = board
		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(1, 1)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamBold
		label.TextSize = 44
		label.TextColor3 = Color3.fromRGB(255, 250, 238)
		label.Text = name
		label.Parent = gui
	end
	return board
end

local function bubble(model: Model, lines: { string }): Part
	local board = part(model, "BubbleBoard", Vector3.new(3.9, 1.5, 0.1), CFrame.new(0, 4.6, -1.02), Color3.fromRGB(252, 248, 238), Enum.Material.SmoothPlastic)
	board.CanCollide = false
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Name = "BubbleText"
		gui.Face = face
		gui.CanvasSize = Vector2.new(390, 150)
		gui.Parent = board
		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(0.94, 0.86)
		label.Position = UDim2.fromScale(0.03, 0.07)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamMedium
		label.TextSize = 44
		label.TextWrapped = true
		label.TextColor3 = Color3.fromRGB(38, 32, 30)
		label.Text = table.concat(lines, "\n")
		label.Parent = label.Parent or gui
		label.Parent = gui
	end
	return board
end

local function hair(model: Model, style: string, colour: Color3, hat: string, hatColour: Color3)
	part(model, "Hair", Vector3.new(2.0, 0.9, 2.0), CFrame.new(0, 3.05, 0.05), colour, Enum.Material.Fabric)
	if style == "short" then
		part(model, "Hair back", Vector3.new(1.9, 1.0, 0.4), CFrame.new(0, 2.55, 0.95), colour, Enum.Material.Fabric)
	elseif style == "bun" then
		part(model, "Hair bun", Vector3.new(0.95, 0.95, 0.95), CFrame.new(0, 3.5, 0.8), colour, Enum.Material.Fabric)
	elseif style == "braid" then
		part(model, "Hair braid", Vector3.new(0.55, 1.9, 0.55), CFrame.new(0, 1.9, 1.05), colour, Enum.Material.Fabric)
	elseif style == "long" then
		part(model, "Hair back", Vector3.new(1.9, 2.1, 0.5), CFrame.new(0, 2.2, 0.95), colour, Enum.Material.Fabric)
	end
	if hat == "brim" then
		part(model, "Hat", Vector3.new(2.15, 0.55, 2.15), CFrame.new(0, 3.45, 0.05), hatColour, Enum.Material.Fabric)
		part(model, "Hat brim", Vector3.new(2.9, 0.16, 2.9), CFrame.new(0, 3.2, 0.05), HAT_CLOTH[2], Enum.Material.Fabric)
	elseif hat == "straw" then
		part(model, "Hat", Vector3.new(2.1, 0.5, 2.1), CFrame.new(0, 3.45, 0.05), hatColour, Enum.Material.Fabric)
		part(model, "Hat brim", Vector3.new(3.2, 0.14, 3.2), CFrame.new(0, 3.2, 0.05), HAT_CLOTH[3], Enum.Material.Fabric)
	elseif hat == "cap" then
		part(model, "Hat", Vector3.new(2.1, 0.6, 2.1), CFrame.new(0, 3.4, 0.05), hatColour, Enum.Material.Fabric)
		part(model, "Hat peak", Vector3.new(2.0, 0.16, 1.0), CFrame.new(0, 3.2, -1.25), HAT_CLOTH[1], Enum.Material.Fabric)
	elseif hat == "hood" then
		part(model, "Hood", Vector3.new(2.4, 1.4, 2.4), CFrame.new(0, 2.9, 0.25), hatColour, Enum.Material.Fabric)
	end
end

local function buildRig(cfg, floorY: number): (Model, { any })
	local model = Instance.new("Model")
	model.Name = "Folk_" .. cfg.id

	local root = part(model, "HumanoidRootPart", Vector3.new(2, 2, 1), CFrame.new(), Color3.new(0, 0, 1), Enum.Material.SmoothPlastic)
	root.Transparency = 1
	model.PrimaryPart = root

	for _, side in ipairs({ -1, 1 }) do
		local tag = if side < 0 then "Left" else "Right"
		part(model, tag .. "Leg", Vector3.new(1, 2, 1), CFrame.new(0.55 * side, -1.4, 0), cfg.trousers, Enum.Material.Fabric)
		part(model, tag .. "Boot", Vector3.new(1.05, 0.6, 1.35), CFrame.new(0.55 * side, -2.5, 0.15), Color3.fromRGB(52, 40, 32), Enum.Material.Leather)
		part(model, tag .. "Arm", Vector3.new(1, 2, 1), CFrame.new(1.5 * side, 0, 0), cfg.shirt, Enum.Material.Fabric)
		part(model, tag .. "Hand", Vector3.new(0.95, 0.75, 0.95), CFrame.new(1.5 * side, -1.25, 0), cfg.skin, Enum.Material.SmoothPlastic)
	end

	part(model, "Torso", Vector3.new(2, 2, 1), CFrame.new(), cfg.shirt, Enum.Material.Fabric)
	part(model, "Belt", Vector3.new(2.1, 0.35, 1.1), CFrame.new(0, -0.85, 0), Color3.fromRGB(70, 54, 40), Enum.Material.Leather)

	local head = part(model, "Head", Vector3.new(1.9, 1.9, 1.9), CFrame.new(0, 2.1, 0), cfg.skin, Enum.Material.SmoothPlastic)
	part(model, "Nose", Vector3.new(0.3, 0.3, 0.3), CFrame.new(0, 2.0, -0.95), cfg.skin, Enum.Material.SmoothPlastic)
	hair(model, cfg.hairStyle, cfg.hair, cfg.hat, cfg.hatColour or Color3.fromRGB(120, 110, 100))
	faceGui(head, cfg.shirt)
	local nameBoard = namePlate(model, cfg.name)
	local bubbleBoard = bubble(model, cfg.lines)

	-- boards are separate parts, so they are placed on the head every tick
	local boards = { { p = nameBoard, offset = CFrame.new(0, 1.85, -1.02) }, { p = bubbleBoard, offset = CFrame.new(0, 3.25, -1.02) } }

	-- hands on the job
	if cfg.role == "sweep" then
		part(model, "Broom handle", Vector3.new(0.2, 4.0, 0.2), CFrame.new(1.9, -0.4, -0.6) * CFrame.Angles(math.rad(32), 0, math.rad(-18)), Color3.fromRGB(160, 120, 78), Enum.Material.Wood)
		part(model, "Broom head", Vector3.new(1.1, 0.35, 0.5), CFrame.new(2.4, -2.3, -1.5), Color3.fromRGB(206, 176, 112), Enum.Material.Fabric)
	elseif cfg.role == "forge" then
		part(model, "Hammer handle", Vector3.new(0.22, 2.2, 0.22), CFrame.new(1.6, -0.8, -0.4) * CFrame.Angles(math.rad(-25), 0, 0), Color3.fromRGB(150, 110, 70), Enum.Material.Wood)
		part(model, "Hammer head", Vector3.new(0.75, 0.6, 1.2), CFrame.new(1.6, 0.3, -0.9), Color3.fromRGB(140, 146, 152), Enum.Material.Metal)
	elseif cfg.role == "shop" then
		part(model, "Apron", Vector3.new(1.7, 1.5, 1.08), CFrame.new(0, -0.4, 0), Color3.fromRGB(120, 92, 64), Enum.Material.Fabric)
	elseif cfg.role == "well" then
		part(model, "Lantern", Vector3.new(0.7, 0.9, 0.7), CFrame.new(-1.9, -1.6, -0.3), Color3.fromRGB(255, 200, 120), Enum.Material.Neon)
	end

	if cfg.role == "sit" then
		part(model, "Stool", Vector3.new(1.6, 1.0, 1.6), CFrame.new(0, -2.6, 0.2), Color3.fromRGB(150, 142, 128), Enum.Material.Slate)
	end

	model:SetAttribute("FolkId", cfg.id)
	model:SetAttribute("FolkName", cfg.name)
	model:SetAttribute("FolkRole", cfg.role)
	model:SetAttribute("FolkLine", table.concat(cfg.lines, " / "))
	return model, boards
end

local function floorAt(x: number, z: number, fromY: number): number?
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { workspace:FindFirstChild("TownFolk") }
	local hit = workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -60, 0), params)
	if hit then
		return hit.Position.Y
	end
	return nil
end

local function clearAt(x: number, y: number, z: number): boolean
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { workspace:FindFirstChild("TownFolk") }
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, y + 2.8, z), Vector3.new(2.4, 4.2, 2.4), params)
	return #parts == 0
end

local doors: { BasePart } = {}
local function cacheDoors()
	doors = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and (d.Name:find("Door") or d.Name:find("doorway")) then
			table.insert(doors, d)
		end
	end
	print(string.format("[Folk] %d doorways on record", #doors))
end

-- stand somewhere that is actually free: the intended spot, then a short ring around it
local function findSpot(x: number, z: number): (number, number)
	local ring = { { 0, 0 }, { 2.5, 0 }, { -2.5, 0 }, { 0, 2.5 }, { 0, -2.5 }, { 2.5, 2.5 }, { -2.5, 2.5 }, { 2.5, -2.5 }, { -2.5, -2.5 }, { 5, 0 }, { -5, 0 }, { 0, 5 }, { 0, -5 } }
	for _, off in ipairs(ring) do
		local cx, cz = x + off[1], z + off[2]
		local fy = floorAt(cx, cz, 20)
		if fy and clearAt(cx, fy, cz) then
			return cx, cz
		end
	end
	return x, z
end

local function nearestDoorway(pos: Vector3): (string, number)
	local best, bestDist = "none", 1e9
	for _, d in ipairs(doors) do
		local dist = (d.Position - pos).Magnitude
		if dist < bestDist then
			bestDist = dist
			best = d.Name
		end
	end
	return best, bestDist
end

-- ---------------------------------------------------------------- behaviour

local rng = Random.new(48)

local function start()
	local holder = workspace:FindFirstChild("TownFolk")
	if holder then
		holder:Destroy()
	end
	holder = Instance.new("Folder")
	holder.Name = "TownFolk"
	holder.Parent = workspace

	local people = {}
	local report = {}
	cacheDoors()

	for _, cfg in ipairs(FOLK) do
		if not cfg.loop then
			cfg.x, cfg.z = findSpot(cfg.x, cfg.z)
		end
		local floorY = floorAt(cfg.x, cfg.z, 20) or 0
		local model, boards = buildRig(cfg, floorY)
		model.Parent = holder

		local base = {}
		for _, p in ipairs(model:GetChildren()) do
			if p:IsA("BasePart") then
				base[p] = p.CFrame
			end
		end

		local head = model:FindFirstChild("Head")
		local pivot = CFrame.new(cfg.x, floorY + 3.0, cfg.z) * CFrame.Angles(0, 0, 0)
		pivot = CFrame.lookAt(pivot.Position, Vector3.new(cfg.face.X, floorY + 3.0, cfg.face.Z))
		model:PivotTo(pivot)

		local entry = {
			cfg = cfg,
			model = model,
			base = base,
			home = pivot,
			walk = cfg.loop ~= nil,
			waypoint = 2,
			pos = pivot.Position,
			bubbleBoard = model:FindFirstChild("BubbleBoard"),
			boards = boards,
			nameY = floorY,
		}
		table.insert(people, entry)

		local doorName, doorDist = nearestDoorway(pivot.Position)
		local clear = clearAt(cfg.x, floorY, cfg.z)
		local msg = string.format("[Folk] %s (%s) at %.0f,%.0f,%.0f floor %.0f clear %s nearest doorway %s %.0f studs", cfg.name, cfg.role, pivot.Position.X, pivot.Position.Y, pivot.Position.Z, floorY, tostring(clear), doorName, doorDist)
		print(msg)
		table.insert(report, msg)

		if cfg.loop then
			local path = {}
			for _, wp in ipairs(cfg.loop) do
				local y = floorAt(wp.X, wp.Z, 20)
				table.insert(path, string.format("%.0f,%.0f,%.0f", wp.X, y or 0, wp.Z))
			end
			local msg2 = string.format("[Folk] loop %s: %s", cfg.name, table.concat(path, " -> "))
			print(msg2)
			table.insert(report, msg2)
		end
	end

	print(string.format("[Folk] %d people built, %d parts", #people, #holder:GetDescendants()))

	local clock = 0
	local tick = 0

	RunService.Heartbeat:Connect(function(dt)
		clock += dt
		tick += dt
		if tick < 0.1 then
			return
		end
		tick = 0

		for _, person in ipairs(people) do
			local model = person.model
			if model.Parent then
				local near = nil
				local nearDist = 1e9
				for _, pl in ipairs(Players:GetPlayers()) do
					local ch = pl.Character
					local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
					if hrp then
						local dist = (hrp.Position - person.pos).Magnitude
						if dist < nearDist then
							nearDist = dist
							near = hrp.Position
						end
					end
				end
				-- walk the loop
				if person.walk and person.cfg.loop then
					local target = person.cfg.loop[person.waypoint]
					local ty = floorAt(target.X, target.Z, 20) or person.nameY
					local goal = Vector3.new(target.X, ty + 3.0, target.Z)
					local delta = goal - person.pos
					local step = 3.2 * 0.1
					if delta.Magnitude <= step then
						person.pos = goal
						print(string.format("[Folk] %s reached waypoint %d at %.0f,%.0f,%.0f", person.cfg.name, person.waypoint, goal.X, goal.Y, goal.Z))
						person.waypoint = person.waypoint % #person.cfg.loop + 1
					else
						person.pos = person.pos + delta.Unit * step
					end
				end

				local facing = person.home.LookVector
				if near and nearDist < 12 and not person.walk then
					facing = (Vector3.new(near.X, person.pos.Y, near.Z) - person.pos)
					if facing.Magnitude > 0.1 then
						facing = facing.Unit
					else
						facing = person.home.LookVector
					end
				elseif person.walk then
					local target = person.cfg.loop[person.waypoint]
					local d2 = Vector3.new(target.X, person.pos.Y, target.Z) - person.pos
					if d2.Magnitude > 0.1 then
						facing = d2.Unit
					end
				end

				local look = CFrame.lookAt(person.pos, person.pos + facing)
				local bobY = 0
				if person.cfg.role == "sit" then
					bobY = -1.5
				end
				model:PivotTo(look * CFrame.new(0, bobY, 0))

				-- pose: breathing, arm sway, walk cycle, sweep and forge work
				local t = clock
				local arms = { model:FindFirstChild("LeftArm"), model:FindFirstChild("RightArm") }
				local legs = { model:FindFirstChild("LeftLeg"), model:FindFirstChild("RightLeg") }
				local breath = math.sin(t * 1.5 + person.nameY) * 0.05
				for _, p in ipairs(arms) do
					if p then
						local side = if p == arms[1] then 1 else -1
						local angle = math.sin(t * 1.4 + side) * 0.06
						if person.walk then
							angle = math.sin(t * 5.6 + side * math.pi) * 0.45
						elseif person.cfg.role == "sweep" and side < 0 then
							angle = math.rad(24) + math.sin(t * 3.4) * math.rad(26)
						elseif person.cfg.role == "forge" and side < 0 then
							angle = math.rad(-30) + math.sin(t * 2.1) * math.rad(34)
						elseif person.cfg.role == "queue" then
							angle = math.sin(t * 0.9 + side) * 0.1
						elseif person.cfg.role == "well" then
							angle = math.rad(18) + math.sin(t * 1.1) * 0.08
						end
						local localCf = person.base[p]
						if localCf then
							p.CFrame = model:GetPivot() * localCf * CFrame.new(0, 1, 0) * CFrame.Angles(angle, 0, 0) * CFrame.new(0, -1, 0)
						end
					end
				end
				for _, p in ipairs(legs) do
					if p then
						local localCf = person.base[p]
						local side = if p == legs[1] then 1 else -1
						local angle = 0
						if person.walk then
							angle = math.sin(t * 5.6 + side * math.pi + math.pi) * 0.35
						elseif person.cfg.role == "sit" then
							angle = math.rad(84)
						end
						if localCf then
							p.CFrame = model:GetPivot() * localCf * CFrame.new(0, 1.4, 0) * CFrame.Angles(angle, 0, 0) * CFrame.new(0, -1.4, 0)
						end
					end
				end
				local head = model:FindFirstChild("Head")
				if head then
					head.CFrame = model:GetPivot() * person.base[head] * CFrame.new(0, breath, 0)
					for _, b in ipairs(person.boards) do
						if b.p.Parent then
							b.p.CFrame = head.CFrame * b.offset
						end
					end
				end

				-- the bubble when you are close
				local bb = person.bubbleBoard
				if bb then
					bb.Transparency = if nearDist < 11 then 0 else 1
				end
			end
		end
	end)

	return people
end

TownFolk.start = start
TownFolk.FOLK = FOLK
return TownFolk
