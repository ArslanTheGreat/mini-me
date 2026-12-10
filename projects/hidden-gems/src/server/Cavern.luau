--!strict
-- Cavern: the mine under the hub, in three tiers, all data-driven. A tier is a row in TIERS:
-- rock family, ore table, seam density, light level, depth and pocket size. Adding a tier is a
-- row, not new code. Each tier is a corridor of tunnel cells with a hidden pocket behind a wall
-- that only digging opens, and the whole cavern collapses and reopens on a shared timer.

local Cavern = {}

export type Ore = { id: string, weight: number }

export type Tier = {
	id: string,
	name: string,
	depth: number,
	length: number,
	width: number,
	height: number,
	rock: Color3,
	rockMaterial: Enum.Material,
	light: number,
	lanterns: boolean,
	seams: number,
	pocketSeams: number,
	offTier: number,
	ore: { Ore },
}

-- Ore ids are the collection ids the rest of the game already uses.
Cavern.TIERS = {
	{
		id = "timber",
		name = "Timber Works",
		depth = 34,
		length = 132,
		width = 18,
		height = 14,
		rock = Color3.fromRGB(198, 190, 176),
		rockMaterial = Enum.Material.Limestone,
		light = 1,
		lanterns = true,
		seams = 8,
		pocketSeams = 5,
		offTier = 0.05,
		ore = {
			{ id = "mica", weight = 52 },
			{ id = "sable", weight = 28 },
			{ id = "cinder", weight = 14 },
			{ id = "halcyon", weight = 6 },
		},
	},
	{
		id = "dark",
		name = "Dark Drift",
		depth = 76,
		length = 148,
		width = 16,
		height = 13,
		rock = Color3.fromRGB(64, 66, 72),
		rockMaterial = Enum.Material.Basalt,
		light = 0.12,
		lanterns = false,
		seams = 10,
		pocketSeams = 6,
		offTier = 0.06,
		ore = {
			{ id = "sable", weight = 34 },
			{ id = "cinder", weight = 30 },
			{ id = "halcyon", weight = 24 },
			{ id = "auric", weight = 12 },
		},
	},
	{
		id = "vault",
		name = "Ember Vault",
		depth = 118,
		length = 96,
		width = 84,
		height = 30,
		rock = Color3.fromRGB(24, 22, 26),
		rockMaterial = Enum.Material.Basalt,
		light = 0.55,
		lanterns = false,
		seams = 12,
		pocketSeams = 8,
		offTier = 0.08,
		ore = {
			{ id = "cinder", weight = 26 },
			{ id = "halcyon", weight = 28 },
			{ id = "auric", weight = 30 },
		},
	},
}

Cavern.RESET_SECONDS = 900
Cavern.MOUTH_OFFSET = Vector3.new(0, 0, 0)

local function piece(parent: Instance, name: string, size: Vector3, cframe: CFrame, color: Color3, material: Enum.Material, collide: boolean): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.CFrame = cframe
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = collide
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function seam(parent: Instance, tier: Tier, index: number, at: Vector3, pocket: boolean)
	local group = Instance.new("Folder")
	group.Name = string.format("Seam_%s_%02d", tier.id, index)
	group.Parent = parent
	local base = piece(group, "Base", Vector3.new(5.2, 1.1, 5.2), CFrame.new(at) + Vector3.new(0, -0.5, 0), Color3.fromRGB(92, 86, 80), Enum.Material.Slate, true)
	base.CanQuery = false
	-- Faceted core: a rotated octagonal centre with a glow, so a seam never reads as a box.
	local core = piece(group, "Core", Vector3.new(2.6, 4.6, 2.6), CFrame.new(at + Vector3.new(0, 2.2, 0)) * CFrame.Angles(0, math.rad(22.5 * index), 0), tier.rock, Enum.Material.Glass, false)
	core.CanQuery = false
	core:SetAttribute("SeamTier", tier.id)
	core:SetAttribute("SeamPocket", pocket)
	core:SetAttribute("HitsRemaining", 4)
	local glow = piece(group, "Glow", Vector3.new(0.9, 1.6, 0.9), CFrame.new(at + Vector3.new(0, 2.4, 0)), tier.rock, Enum.Material.Neon, false)
	glow.CanQuery = false
	glow.CanCollide = false
	local light = Instance.new("PointLight")
	light.Color = tier.rock
	light.Brightness = if tier.lanterns then 1.4 else 2.6
	light.Range = if tier.lanterns then 16 else 22
	light.Parent = glow
	for _, name in { "ShardLeft", "ShardRight" } do
		local side = if name == "ShardLeft" then -1 else 1
		local shard = piece(group, name, Vector3.new(1.1, 2.4, 1.1), CFrame.new(at + Vector3.new(side * 1.6, 1.2, 0)) * CFrame.Angles(0, 0, math.rad(side * 14)), tier.rock, Enum.Material.Glass, false)
		shard.CanQuery = false
	end
end

local function frameTimber(parent: Instance, at: Vector3, width: number, height: number)
	for _, side in { -1, 1 } do
		piece(parent, "TimberPost", Vector3.new(0.9, height, 0.9), CFrame.new(at + Vector3.new(side * (width / 2 - 0.6), height / 2, 0)), Color3.fromRGB(96, 68, 44), Enum.Material.WoodPlanks, false)
	end
	piece(parent, "TimberCap", Vector3.new(width, 0.9, 1.1), CFrame.new(at + Vector3.new(0, height - 0.4, 0)), Color3.fromRGB(96, 68, 44), Enum.Material.WoodPlanks, false)
end

local function lantern(parent: Instance, at: Vector3)
	local body = piece(parent, "Lantern", Vector3.new(0.8, 1.2, 0.8), CFrame.new(at), Color3.fromRGB(255, 206, 128), Enum.Material.Neon, false)
	body.CanQuery = false
	body.CanCollide = false
	local light = Instance.new("PointLight")
	light.Color = Color3.fromRGB(255, 208, 140)
	light.Brightness = 1.6
	light.Range = 26
	light.Parent = body
end

local function pocket(parent: Instance, tier: Tier, at: Vector3, size: Vector3)
	local room = Instance.new("Folder")
	room.Name = "Pocket_" .. tier.id
	room.Parent = parent
	-- Four walls and a ceiling around a small chamber; the near wall is the one you dig through.
	piece(room, "PocketFloor", Vector3.new(size.X, 2, size.Z), CFrame.new(at + Vector3.new(0, -1, 0)), tier.rock, tier.rockMaterial, true)
	piece(room, "PocketCeiling", Vector3.new(size.X, 2, size.Z), CFrame.new(at + Vector3.new(0, size.Y + 1, 0)), tier.rock, tier.rockMaterial, true)
	piece(room, "PocketBack", Vector3.new(size.X, size.Y, 2), CFrame.new(at + Vector3.new(0, size.Y / 2, -size.Z / 2)), tier.rock, tier.rockMaterial, true)
	for _, side in { -1, 1 } do
		piece(room, "PocketSide", Vector3.new(2, size.Y, size.Z), CFrame.new(at + Vector3.new(side * size.X / 2, size.Y / 2, 0)), tier.rock, tier.rockMaterial, true)
	end
	local wall = piece(room, "PocketWall", Vector3.new(size.X, size.Y, 2.4), CFrame.new(at + Vector3.new(0, size.Y / 2, size.Z / 2)), tier.rock, tier.rockMaterial, true)
	wall:SetAttribute("PocketWall", tier.id)
	wall:SetAttribute("HitsRemaining", 6)
	room:SetAttribute("PocketClosed", true)
	for index = 1, tier.pocketSeams do
		local angle = (index / tier.pocketSeams) * math.pi * 2
		local spot = at + Vector3.new(math.cos(angle) * (size.X / 2 - 7), 0.6, math.sin(angle) * (size.Z / 2 - 7))
		seam(room, tier, 100 + index, spot, true)
	end
end

local function buildTier(parent: Instance, tier: Tier, from: Vector3): { number }
	local folder = Instance.new("Folder")
	folder.Name = "Tier_" .. tier.id
	folder.Parent = parent
	local floorY = from.Y - tier.depth
	local startAt = Vector3.new(from.X, floorY, from.Z)
	local endAt = if tier.id == "vault"
		then Vector3.new(from.X, floorY, from.Z - tier.length)
		else Vector3.new(from.X + tier.length, floorY, from.Z)
	local center = (startAt + endAt) / 2
	-- Floor, ceiling and two walls, all in the tier's own rock.
	piece(folder, "Floor", Vector3.new(math.abs(endAt.X - startAt.X) + tier.width, 2, tier.width + 20), CFrame.new(center + Vector3.new(0, -1, 0)), tier.rock, tier.rockMaterial, true)
	piece(folder, "Ceiling", Vector3.new(math.abs(endAt.X - startAt.X) + tier.width, 2, tier.width + 20), CFrame.new(center + Vector3.new(0, tier.height, 0)), tier.rock, tier.rockMaterial, true)
	for _, side in { -1, 1 } do
		local wall = piece(folder, "Wall", Vector3.new(math.abs(endAt.X - startAt.X) + tier.width, tier.height, 2), CFrame.new(center + Vector3.new(0, tier.height / 2, side * (tier.width / 2 + 9))), tier.rock, tier.rockMaterial, true)
		wall.CanQuery = false
	end
	-- Timber framing every 12 studs, lanterns only where the tier is lit.
	local steps = math.floor(tier.length / 12)
	for index = 0, steps do
		local at = if tier.id == "vault" then startAt + Vector3.new(0, 0, -index * 12) else startAt + Vector3.new(index * 12, 0, 0)
		frameTimber(folder, at, tier.width, tier.height - 2)
		if tier.lanterns and index % 2 == 0 then
			lantern(folder, at + Vector3.new(0, tier.height - 3, tier.width / 2 - 1))
		end
	end
	-- Rails and one cart, laid on sleepers.
	local railLength = tier.length - 8
	local railCenter = if tier.id == "vault" then startAt + Vector3.new(0, 0.2, -railLength / 2) else startAt + Vector3.new(railLength / 2, 0.2, 0)
	for _, side in { -1, 1 } do
		local rail = piece(folder, "Rail", Vector3.new(if tier.id == "vault" then 0.4 else railLength, 0.25, if tier.id == "vault" then railLength else 0.4), CFrame.new(railCenter + Vector3.new(side * 1.4, 0, 0)), Color3.fromRGB(120, 122, 128), Enum.Material.Metal, false)
		rail.CanQuery = false
	end
	for index = 0, math.floor(railLength / 6) do
		local at = if tier.id == "vault" then railCenter + Vector3.new(0, 0, -railLength / 2 + index * 6) else railCenter + Vector3.new(-railLength / 2 + index * 6, 0, 0)
		piece(folder, "Sleeper", Vector3.new(5.2, 0.35, 1.1), CFrame.new(at + Vector3.new(0, -0.15, 0)), Color3.fromRGB(72, 58, 44), Enum.Material.WoodPlanks, false).CanQuery = false
	end
	local cart = Instance.new("Model")
	cart.Name = "MineCart"
	cart.Parent = folder
	local body = piece(cart, "CartBody", Vector3.new(4.6, 2.6, 3.4), CFrame.new(railCenter + Vector3.new(0, 2.2, 0)), Color3.fromRGB(84, 86, 92), Enum.Material.Metal, true)
	body:SetAttribute("MineCart", tier.id)
	-- Seams in the walls, spread down the corridor.
	for index = 1, tier.seams do
		local t = index / (tier.seams + 1)
		local along = if tier.id == "vault" then startAt + Vector3.new((t - 0.5) * tier.width, 0, -t * tier.length) else startAt + Vector3.new(t * tier.length, 0, 0)
		local side = if index % 2 == 0 then 1 else -1
		local at = along + Vector3.new(0, 0.6, side * (tier.width / 2 - 1))
		seam(folder, tier, index, at, false)
	end
	folder:SetAttribute("TierId", tier.id)
	folder:SetAttribute("LightLevel", tier.light)
	folder:SetAttribute("RockFamily", tier.rockMaterial.Name)
	folder:SetAttribute("Depth", tier.depth)
	pocket(folder, tier, endAt + Vector3.new(0, 0.6, if tier.id == "vault" then -6 else 6), Vector3.new(40, 14, 40))
	return { floorY = floorY, startX = startAt.X, startZ = startAt.Z, endX = endAt.X, endZ = endAt.Z }
end

-- A shaft from the hub floor to each tier: a stone collar, a timber headframe and a stepped ramp.
local function buildShaft(parent: Instance, hubAnchor: Vector3, tiers: { Tier })
	local shaft = Instance.new("Folder")
	shaft.Name = "CavernShaft"
	shaft.Parent = parent
	local top = hubAnchor + Vector3.new(0, 0.5, 12)
	local collar = piece(shaft, "StoneCollar", Vector3.new(18, 2, 18), CFrame.new(top) + Vector3.new(0, -1, 0), Color3.fromRGB(150, 146, 138), Enum.Material.Cobblestone, false)
	collar.CanQuery = false
	for _, side in { -1, 1 } do
		piece(shaft, "HeadframePost", Vector3.new(1.1, 12, 1.1), CFrame.new(top + Vector3.new(side * 7, 6, 7)), Color3.fromRGB(96, 68, 44), Enum.Material.WoodPlanks, false)
	end
	piece(shaft, "HeadframeBeam", Vector3.new(16, 1.1, 1.1), CFrame.new(top + Vector3.new(0, 12, 7)), Color3.fromRGB(96, 68, 44), Enum.Material.WoodPlanks, false)
	lantern(shaft, top + Vector3.new(0, 4, 7))
	-- The hole: a dark stone ring you step into, with a ramp going down and away from the hub.
	local previous = top
	for index, tier in tiers do
		local target = Vector3.new(top.X, top.Y - tier.depth, top.Z + index * 6)
		local mid = (previous + target) / 2
		local span = (target - previous)
		local ramp = piece(shaft, "Ramp_" .. tier.id, Vector3.new(14, 1.2, span.Magnitude), CFrame.lookAt(mid, target), Color3.fromRGB(120, 116, 108), Enum.Material.Cobblestone, true)
		ramp.CanQuery = false
		for step = 1, 8 do
			local at = previous + span * (step / 9) + Vector3.new(0, 0.6, 0)
			lantern(shaft, at + Vector3.new(6, 0, 0))
		end
		previous = target
	end
	shaft:SetAttribute("ShaftTop", top)
end

function Cavern.build(parent: Instance, hubAnchor: Vector3): Folder
	local root = Instance.new("Folder")
	root.Name = "Cavern"
	root.Parent = parent
	buildShaft(root, hubAnchor, Cavern.TIERS)
	local summaries = {}
	for _, tier in Cavern.TIERS do
		local summary = buildTier(root, tier, hubAnchor + Vector3.new(0, 0.5, 12))
		summaries[tier.id] = summary
		root:SetAttribute("Floor_" .. tier.id, summary.floorY)
	end
	root:SetAttribute("TierCount", #Cavern.TIERS)
	root:SetAttribute("ResetSeconds", Cavern.RESET_SECONDS)
	root:SetAttribute("ResetAt", os.time() + Cavern.RESET_SECONDS)
	return root
end

-- Digging the pocket wall opens the pocket: the seams behind it light up and the room is exposed.
function Cavern.open_pocket(cavern: Instance, tierId: string): boolean
	local tier = cavern:FindFirstChild("Tier_" .. tierId)
	local room = tier and tier:FindFirstChild("Pocket_" .. tierId)
	if not room then
		return false
	end
	local wall = room:FindFirstChild("PocketWall")
	if wall then
		wall:Destroy()
	end
	room:SetAttribute("PocketClosed", false)
	for _, seamGroup in room:GetChildren() do
		if seamGroup:IsA("Folder") and string.sub(seamGroup.Name, 1, 4) == "Seam" then
			local core = seamGroup:FindFirstChild("Core")
			local glow = seamGroup:FindFirstChild("Glow")
			if glow and glow:IsA("BasePart") then
				local light = glow:FindFirstChildOfClass("PointLight")
				if light then
					light.Brightness = 6
					light.Range = 40
				end
			end
			if core then
				core:SetAttribute("PocketOpen", true)
			end
		end
	end
	return true
end

-- Collapse and reopen: every seam and pocket wall in the cavern comes back.
function Cavern.reset(cavern: Instance): number
	local restored = 0
	for _, item in cavern:GetDescendants() do
		local hits = item:GetAttribute("HitsRemaining")
		if typeof(hits) == "number" then
			item:SetAttribute("HitsRemaining", if item:GetAttribute("PocketWall") then 6 else 4)
			if item:IsA("BasePart") then
				item.Transparency = 0
				item.CanCollide = true
			end
			restored += 1
		end
	end
	cavern:SetAttribute("ResetAt", os.time() + Cavern.RESET_SECONDS)
	return restored
end

function Cavern.start(cavern: Instance)
	task.spawn(function()
		while cavern.Parent do
			local resetAt = cavern:GetAttribute("ResetAt")
			if typeof(resetAt) == "number" and os.time() >= resetAt then
				Cavern.reset(cavern)
			end
			task.wait(5)
		end
	end)
end

function Cavern.tier(id: string): Tier?
	for _, tier in Cavern.TIERS do
		if tier.id == id then
			return tier
		end
	end
	return nil
end

return Cavern
