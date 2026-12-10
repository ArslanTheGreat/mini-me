--!strict
-- The Endless Descent: a deep mine shaft in the quarry courtyard.
--
-- A stone collar around a round hole, a timber headframe and a lit landing mark the
-- entrance. Eight floors are cut below it, each a ring-shaped room around the same
-- open shaft. The floor ring leaves a hole in the middle, so a player who walks off
-- the inner lip falls to the next floor; every floor also has a lift pad for the way
-- down and a return pad for the way up. Floor 8 ends at a sealed plug with a sign, so
-- the promise of more floors is visible but not a hole into nothing.
--
-- The geometry is primitives only: no new asset id, no upload, and the server keeps
-- authority over every fall and lift transition.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local DescentPlan = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("DescentPlan"))

export type Options = {
	notify: ((Player, string) -> ())?,
}

export type Build = {
	folder: Folder,
	veins: { Vector3 },
	floors: number,
	depth: number,
	mouth: Vector3,
	blocks: number,
}

local ROCK = Color3.fromRGB(52, 54, 62)
local ROCK_DARK = Color3.fromRGB(30, 32, 38)
local ROCK_MID = Color3.fromRGB(66, 68, 78)
local ROCK_LIGHT = Color3.fromRGB(88, 90, 100)
local TIMBER = Color3.fromRGB(86, 60, 40)
local TIMBER_LIGHT = Color3.fromRGB(126, 92, 58)
local LANTERN = Color3.fromRGB(255, 206, 130)
local IRON = Color3.fromRGB(44, 46, 52)

local function part(
	name: string,
	size: Vector3,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance,
	collide: boolean?
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = at
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = if collide == nil then true else collide
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function folder(parent: Instance, name: string): Folder
	local item = Instance.new("Folder")
	item.Name = name
	item.Parent = parent
	return item
end

local function ring(
	parent: Instance,
	name: string,
	at: Vector3,
	inner: number,
	outer: number,
	height: number,
	color: Color3,
	material: Enum.Material,
	segments: number
)
	local mid = (inner + outer) / 2
	local span = math.rad(180 / segments)
	local width = 2 * mid * math.tan(span) + 0.5
	for index = 1, segments do
		local angle = (index - 1) * math.rad(360 / segments)
		local item = part(
			string.format("%s_%02d", name, index),
			Vector3.new(width, height, outer - inner + 0.2),
			at + Vector3.new(math.sin(angle) * mid, 0, math.cos(angle) * mid),
			color,
			material,
			parent
		)
		item.CFrame = CFrame.new(item.Position) * CFrame.Angles(0, angle, 0)
	end
end

local function tube(parent: Instance, at: Vector3, radius: number, height: number, color: Color3, segments: number)
	-- Keep the inner face outside the hole: a tube built at the hole radius intrudes into
	-- the opening and clips a falling character.
	local mid = radius + 2.1
	local span = math.rad(180 / segments)
	local width = 2 * mid * math.tan(span) + 0.4
	for index = 1, segments do
		local angle = (index - 1) * math.rad(360 / segments)
		local item = part(
			string.format("ShaftWall_%02d", index),
			Vector3.new(width, height, 3),
			at + Vector3.new(math.sin(angle) * mid, 0, math.cos(angle) * mid),
			color,
			Enum.Material.Rock,
			parent
		)
		item.CFrame = CFrame.new(item.Position) * CFrame.Angles(0, angle, 0)
	end
end

local function lantern(parent: Instance, at: Vector3): Part
	part("LanternPost", Vector3.new(0.7, 6.4, 0.7), at + Vector3.new(0, 3.2, 0), IRON, Enum.Material.Metal, parent)
	local bulb = part(
		"LanternGlass",
		Vector3.new(1.5, 1.9, 1.5),
		at + Vector3.new(0, 7.2, 0),
		LANTERN,
		Enum.Material.Neon,
		parent,
		false
	)
	bulb.Shape = Enum.PartType.Ball
	part("LanternCap", Vector3.new(1.9, 0.5, 1.9), at + Vector3.new(0, 8.2, 0), IRON, Enum.Material.Metal, parent)
	local light = Instance.new("PointLight")
	light.Range = 30
	light.Brightness = 2.2
	light.Color = LANTERN
	light.Parent = bulb
	return bulb
end

local function sign_board(parent: Instance, at: Vector3, title: string, line: string, width: number): Part
	local board = part("FloorSign", Vector3.new(width, 3.4, 0.5), at, TIMBER_LIGHT, Enum.Material.WoodPlanks, parent, false)
	local gui = Instance.new("SurfaceGui")
	gui.Name = "SignFace"
	gui.Face = Enum.NormalId.Front
	gui.CanvasSize = Vector2.new(width * 60, 204)
	gui.Parent = board
	local header = Instance.new("TextLabel")
	header.Size = UDim2.fromScale(1, 0.58)
	header.BackgroundTransparency = 1
	header.Font = Enum.Font.GothamBlack
	header.TextScaled = true
	header.TextColor3 = Color3.fromRGB(255, 226, 168)
	header.Text = title
	header.Parent = gui
	local lower = Instance.new("TextLabel")
	lower.Position = UDim2.fromScale(0, 0.6)
	lower.Size = UDim2.fromScale(1, 0.38)
	lower.BackgroundTransparency = 1
	lower.Font = Enum.Font.Gotham
	lower.TextScaled = true
	lower.TextColor3 = Color3.fromRGB(214, 190, 150)
	lower.Text = line
	lower.Parent = gui
	return board
end

local function build_mouth(parent: Instance, mouth: Vector3, accent: { number }): (Folder, Vector3)
	local root = folder(parent, "Mouth")
	local at = Vector3.new(mouth.x, mouth.y, mouth.z)
	local accentColor = Color3.fromRGB(accent[1], accent[2], accent[3])

	-- Stone collar: two low rings so the lip reads from a distance without closing the hole.
	ring(root, "CollarOuter", at + Vector3.new(0, 0.6, 0), 10.4, 13.2, 1.2, ROCK_MID, Enum.Material.Slate, 20)
	ring(root, "CollarInner", at + Vector3.new(0, 0.2, 0), 8.6, 10.5, 0.8, ROCK_DARK, Enum.Material.Rock, 20)
	ring(root, "CollarGlow", at + Vector3.new(0, 1.25, 0), 9.4, 9.8, 0.25, accentColor, Enum.Material.Neon, 24)

	-- Timber headframe: four posts, two cross beams and a winch over the hole.
	local posts = {
		Vector3.new(9.4, 0, 9.4),
		Vector3.new(-9.4, 0, 9.4),
		Vector3.new(-9.4, 0, -9.4),
		Vector3.new(9.4, 0, -9.4),
	}
	for index, offset in posts do
		local post = part(
			string.format("HeadframePost_%d", index),
			Vector3.new(1.4, 15, 1.4),
			at + offset + Vector3.new(0, 7.5, 0),
			TIMBER,
			Enum.Material.Wood,
			root
		)
		post.CFrame = post.CFrame * CFrame.Angles(0, math.rad(45), 0)
	end
	part("HeadframeBeamA", Vector3.new(19.6, 1.2, 1.2), at + Vector3.new(0, 15, 0), TIMBER_LIGHT, Enum.Material.Wood, root)
	part("HeadframeBeamB", Vector3.new(1.2, 1.2, 19.6), at + Vector3.new(0, 15, 0), TIMBER_LIGHT, Enum.Material.Wood, root)
	-- A cylinder's axis is X, so the drum lies across the hole without a rotation. A Z
	-- rotation here would stand it on end and thread a 56-stud column through the mouth.
	local drum = part("WinchDrum", Vector3.new(16, 3.4, 3.4), at + Vector3.new(0, 12.8, 0), IRON, Enum.Material.Metal, root)
	drum.Shape = Enum.PartType.Cylinder
	part("WinchRope", Vector3.new(0.35, 12.4, 0.35), at + Vector3.new(0, 6.4, 0), Color3.fromRGB(120, 108, 88), Enum.Material.Fabric, root, false)

	-- Two lanterns and a warning totem on the approach side.
	lantern(root, at + Vector3.new(13.2, 0, 12.2))
	lantern(root, at + Vector3.new(-13.2, 0, 12.2))
	local totem = part("WarningTotem", Vector3.new(1.4, 9, 1.4), at + Vector3.new(0, 4.5, 13.6), TIMBER, Enum.Material.Wood, root)
	totem.CFrame = totem.CFrame * CFrame.Angles(0, math.rad(45), 0)
	local board = sign_board(
		root,
		at + Vector3.new(0, 11.4, 13.9),
		"THE ENDLESS DESCENT",
		"the shaft keeps going",
		16
	)
	board.CFrame = board.CFrame * CFrame.Angles(0, math.rad(180), 0)

	-- Approach plate with the descend prompt.
	local plate = part("DescentPlate", Vector3.new(9, 0.5, 6), at + Vector3.new(0, 0.3, 17), ROCK_LIGHT, Enum.Material.Slate, root)
	plate:SetAttribute("DescentEntrance", true)
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "DESCEND"
	prompt.ObjectText = "The Endless Descent"
	prompt.MaxActivationDistance = 14
	prompt.HoldDuration = 0
	prompt.RequiresLineOfSight = false
	prompt.Parent = plate

	return root, at + Vector3.new(0, 0.8, 17)
end

local function pad(
	parent: Instance,
	name: string,
	at: Vector3,
	size: number,
	color: Color3,
	action: string,
	object: string
): (Part, ProximityPrompt)
	-- A flat disc (0.5 thick, `size` across) that sits on the floor surface. The earlier
	-- (size, 0.5, size) size made a thin vertical rod buried in the floor, which hid the
	-- prompt and left players with only the fall to use.
	local plate = part(name, Vector3.new(0.5, size, size), at + Vector3.new(0, 0.95, 0), color, Enum.Material.Neon, parent)
	plate.Shape = Enum.PartType.Cylinder
	plate.CFrame = CFrame.new(plate.Position) * CFrame.Angles(0, 0, math.rad(90))
	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = action
	prompt.ObjectText = object
	prompt.MaxActivationDistance = 12
	prompt.HoldDuration = 0.2
	prompt.RequiresLineOfSight = false
	prompt.Parent = plate
	return plate, prompt
end

local function teleport(player: Player, target: Vector3, label: string, opts: Options)
	local character = player.Character
	if not character then
		return
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	character:PivotTo(CFrame.new(target + Vector3.new(0, 4.5, 0)))
	if opts.notify then
		opts.notify(player, label)
	end
end

local function guard(player: Player): boolean
	local now = os.clock()
	local last = player:GetAttribute("DescentUseAt")
	if typeof(last) == "number" and now - last < 1.2 then
		return false
	end
	player:SetAttribute("DescentUseAt", now)
	return true
end

function build(parent: Instance, opts: Options?): Build
	local options: Options = opts or {}
	local descent = Instance.new("Folder")
	descent.Name = "EndlessDescent"
	descent:SetAttribute("Endless", true)
	descent:SetAttribute("Floors", DescentPlan.authored())
	descent.Parent = parent

	local mouth = DescentPlan.mouth()
	local mouthModel, surfaceLanding = build_mouth(descent, mouth, DescentPlan.floors()[1].accent)
	local mouthPlate = mouthModel:FindFirstChild("DescentPlate")
	local veins: { Vector3 } = {}

	for _, floor in DescentPlan.floors() do
		local room = folder(descent, string.format("Floor_%02d", floor.index))
		room:SetAttribute("FloorNumber", floor.index)
		room:SetAttribute("Depth", floor.depth)
		room:SetAttribute("Tier", floor.tier)
		room:SetAttribute("FloorName", floor.name)

		local pivot = Vector3.new(mouth.x, floor.y, mouth.z)
		local accent = Color3.fromRGB(floor.accent[1], floor.accent[2], floor.accent[3])
		ring(room, "FloorRing", pivot, DescentPlan.hole_radius(), floor.radius, 1.4, ROCK, Enum.Material.Slate, 12)
		ring(room, "CeilingRing", pivot + Vector3.new(0, 24, 0), DescentPlan.hole_radius() + 2.4, floor.radius + 0.8, 1.6, ROCK_DARK, Enum.Material.Rock, 12)
		ring(room, "WallBase", pivot + Vector3.new(0, 0.6, 0), floor.radius, floor.radius + 2.2, 1.4, ROCK_DARK, Enum.Material.Rock, 20)

		-- Outer wall: 20 stone panels, plus a continuous neon seam at chest height.
		local wallRadius = floor.radius + 1.2
		local wallSpan = math.rad(9)
		local wallWidth = 2 * wallRadius * math.tan(wallSpan) + 0.4
		for index = 1, 20 do
			local angle = (index - 1) * math.rad(18)
			local wall = part(
				string.format("Wall_%02d", index),
				Vector3.new(wallWidth, 26, 2),
				pivot + Vector3.new(math.sin(angle) * wallRadius, 13, math.cos(angle) * wallRadius),
				if index % 3 == 0 then ROCK_MID else ROCK,
				Enum.Material.Rock,
				room
			)
			wall.CFrame = CFrame.new(wall.Position) * CFrame.Angles(0, angle, 0)
		end
		ring(room, "WallSeam", pivot + Vector3.new(0, 7, 0), wallRadius - 0.4, wallRadius - 0.1, 0.3, accent, Enum.Material.Neon, 24)

		-- The shaft tube between this floor and the next, so the hole reads as one long drop.
		-- The tube runs from this floor's top to the next floor's top, so its opening is
		-- flush with the hole and never forms a collar. The plan owns both heights.
		local top = DescentPlan.floor_top(floor.index)
		local bottom = DescentPlan.tube_bottom(floor.index)
		tube(room, pivot + Vector3.new(0, (top + bottom) / 2 - floor.y, 0), DescentPlan.hole_radius(), top - bottom, ROCK_DARK, 8)
		ring(room, "HoleLip", pivot + Vector3.new(0, 0.35, 0), DescentPlan.hole_radius() - 0.1, DescentPlan.hole_radius() + 0.9, 0.3, accent, Enum.Material.Neon, 24)
		if floor.index == DescentPlan.authored() then
			local plug = part(
				"SealedPlug",
				Vector3.new(DescentPlan.hole_radius() * 2, 1.2, DescentPlan.hole_radius() * 2),
				pivot + Vector3.new(0, -24, 0),
				ROCK_DARK,
				Enum.Material.Rock,
				room
			)
			plug.Shape = Enum.PartType.Cylinder
			plug.CFrame = CFrame.new(plug.Position) * CFrame.Angles(0, 0, math.rad(90))
			sign_board(
				room,
				pivot + Vector3.new(0, 3.2, 8.4),
				"SEALED",
				"the next cut is still being made",
				9
			)
		end

		-- Lanterns, rock teeth and two hanging stalactites give each floor its own light.
		lantern(room, pivot + Vector3.new(0, 0, floor.radius * 0.72))
		lantern(room, pivot + Vector3.new(0, 0, -floor.radius * 0.72))
		for index = 1, 6 do
			local angle = math.rad(index * 60 + 12)
			local reach = floor.radius * 0.88
			local tall = 2.4 + math.abs(math.sin(index * 1.7 + floor.index)) * 4.2
			part(
				string.format("RockTooth_%02d", index),
				Vector3.new(2.6, tall, 2.6),
				pivot + Vector3.new(math.sin(angle) * reach, tall / 2, math.cos(angle) * reach),
				ROCK_LIGHT,
				Enum.Material.Rock,
				room
			)
		end
		for index = 1, 4 do
			local angle = math.rad(index * 90 + 30)
			local reach = floor.radius * 0.7
			part(
				string.format("Stalactite_%02d", index),
				Vector3.new(1.6, 5.4, 1.6),
				pivot + Vector3.new(math.sin(angle) * reach, 20.8, math.cos(angle) * reach),
				ROCK_DARK,
				Enum.Material.Rock,
				room,
				false
			)
		end

		-- Floor sign on a post next to the landing.
		local landing = Vector3.new(floor.landing.x, floor.y, floor.landing.z)
		local postAt = landing + Vector3.new(0, 3.2, 3.6)
		part("SignPost", Vector3.new(0.5, 6.4, 0.5), landing + Vector3.new(0, 3.2, 3.6), TIMBER, Enum.Material.Wood, room)
		sign_board(
			room,
			postAt + Vector3.new(0, 3.6, 0),
			string.format("FLOOR %02d · %s", floor.index, string.upper(floor.name)),
			string.format("depth %d · %s", floor.depth, string.upper(floor.tier)),
			13
		)

		-- Lift pads: deeper, and back to the surface.
		local deeperPad = landing + Vector3.new(3.4, 0, -1.2)
		local deeperPlate, deeperPrompt = pad(
			room,
			"DeeperLift",
			deeperPad,
			6,
			accent,
			if floor.index < DescentPlan.authored() then "DEEPER" else "SEALED",
			string.format("Floor %02d lift", floor.index)
		)
		deeperPlate:SetAttribute("DescentLift", true)
		deeperPrompt.Triggered:Connect(function(player: Player)
			if not guard(player) then
				return
			end
			if floor.index >= DescentPlan.authored() then
				if options.notify then
					options.notify(player, "The next floor is still being cut. The shaft waits.")
				end
				return
			end
			local nextFloor = DescentPlan.floor_for_index(floor.index + 1)
			teleport(
				player,
				Vector3.new(nextFloor.landing.x, nextFloor.landing.y, nextFloor.landing.z),
				string.format("Floor %02d · %s", nextFloor.index, nextFloor.name),
				options
			)
			player:SetAttribute("DescentFloor", nextFloor.index)
		end)

		local upPad = landing + Vector3.new(-3.4, 0, -1.2)
		local upPlate, upPrompt = pad(room, "SurfaceLift", upPad, 4.4, TIMBER_LIGHT, "SURFACE", "Return lift")
		upPlate:SetAttribute("DescentLift", true)
		upPrompt.Triggered:Connect(function(player: Player)
			if not guard(player) then
				return
			end
			teleport(player, surfaceLanding, "Back at the quarry rim.", options)
			player:SetAttribute("DescentFloor", 0)
		end)

		-- The open hole: touch the invisible catch plate under the lip and land one floor down.
		local catch = part(
			"FallCatch",
			Vector3.new(DescentPlan.hole_radius() * 2.2, 3, DescentPlan.hole_radius() * 2.2),
			pivot + Vector3.new(0, -1.6, 0),
			Color3.new(1, 1, 1),
			Enum.Material.SmoothPlastic,
			room,
			false
		)
		catch.Transparency = 1
		catch.CanTouch = true
		local falling: { [Humanoid]: boolean } = {}
		catch.Touched:Connect(function(hit: BasePart)
			local character = hit.Parent
			local humanoid = character and character:FindFirstChildOfClass("Humanoid")
			if not humanoid or falling[humanoid] then
				return
			end
			local player = game:GetService("Players"):GetPlayerFromCharacter(character)
			if not player then
				return
			end
			falling[humanoid] = true
			task.delay(0.5, function()
				falling[humanoid] = nil
			end)
			if floor.index >= DescentPlan.authored() then
				teleport(player, Vector3.new(floor.landing.x, floor.landing.y, floor.landing.z), "The sealed floor holds you.", options)
				return
			end
			local nextFloor = DescentPlan.floor_for_index(floor.index + 1)
			teleport(
				player,
				Vector3.new(nextFloor.landing.x, nextFloor.landing.y, nextFloor.landing.z),
				string.format("You fall to floor %02d · %s", nextFloor.index, nextFloor.name),
				options
			)
			player:SetAttribute("DescentFloor", nextFloor.index)
		end)

		for _, at in floor.veinSpots do
			table.insert(veins, Vector3.new(at.x, at.y, at.z))
		end
	end

	-- The Abyss fills one water column from y=-2 down to y=-1080 under the whole map, so
	-- the shaft would be flooded and a player would swim instead of stand. Carve the
	-- rooms and the shaft dry after the water exists; Terrain water is static, so the
	-- cut stays open. This runs after AbyssWorld in the boot order.
	local terrain = workspace:FindFirstChildOfClass("Terrain")
	if terrain then
		for _, floor in DescentPlan.floors() do
			terrain:FillBlock(
				CFrame.new(mouth.x, floor.y + 11, mouth.z),
				Vector3.new(floor.radius * 2 + 4, 34, floor.radius * 2 + 4),
				Enum.Material.Air
			)
		end
		local bottom = math.abs(DescentPlan.depth_for_index(DescentPlan.authored())) + 30
		terrain:FillBlock(
			CFrame.new(mouth.x, -bottom / 2 + 6, mouth.z),
			Vector3.new(DescentPlan.hole_radius() * 2 + 3, bottom, DescentPlan.hole_radius() * 2 + 3),
			Enum.Material.Air
		)
		descent:SetAttribute("Dry", true)
	end

	-- A jump into the mouth counts as entering floor 1. Without this catch the player
	-- falls past floor 1's open ring and lands one floor lower, which looks like a bug.
	local mouthCatch = part(
		"MouthCatch",
		Vector3.new(DescentPlan.mouth_radius() * 1.7, 3.5, DescentPlan.mouth_radius() * 1.7),
		Vector3.new(mouth.x, mouth.y + 1.4, mouth.z),
		Color3.new(1, 1, 1),
		Enum.Material.SmoothPlastic,
		descent,
		false
	)
	mouthCatch.Transparency = 1
	mouthCatch.CanTouch = true
	local mouthFalling: { [Humanoid]: boolean } = {}
	mouthCatch.Touched:Connect(function(hit: BasePart)
		local character = hit.Parent
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if not humanoid or mouthFalling[humanoid] then
			return
		end
		local player = game:GetService("Players"):GetPlayerFromCharacter(character)
		if not player then
			return
		end
		mouthFalling[humanoid] = true
		task.delay(0.5, function()
			mouthFalling[humanoid] = nil
		end)
		local first = DescentPlan.floor_for_index(1)
		teleport(
			player,
			Vector3.new(first.landing.x, first.landing.y, first.landing.z),
			"You drop into the shaft — floor 01 · " .. first.name,
			options
		)
		player:SetAttribute("DescentFloor", 1)
	end)

	if mouthPlate and mouthPlate:IsA("BasePart") then
		local prompt = mouthPlate:FindFirstChildOfClass("ProximityPrompt")
		if prompt then
			prompt.Triggered:Connect(function(player: Player)
				if not guard(player) then
					return
				end
				local first = DescentPlan.floor_for_index(1)
				teleport(player, Vector3.new(first.landing.x, first.landing.y, first.landing.z), "Floor 01 · " .. first.name, options)
				player:SetAttribute("DescentFloor", 1)
			end)
		end
	end

	descent:SetAttribute("Depth", DescentPlan.depth_for_index(DescentPlan.authored()))
	descent:SetAttribute("VeinCount", #veins)
	descent:SetAttribute("MouthX", mouth.x)
	descent:SetAttribute("MouthZ", mouth.z)

	local blocks = 0
	for _, item in descent:GetDescendants() do
		if item:IsA("BasePart") then
			blocks += 1
		end
	end

	return {
		folder = descent,
		veins = veins,
		floors = DescentPlan.authored(),
		depth = DescentPlan.depth_for_index(DescentPlan.authored()),
		mouth = Vector3.new(mouth.x, mouth.y, mouth.z),
		blocks = blocks,
	}
end

return { build = build }
