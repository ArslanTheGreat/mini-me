--!strict
-- ServerScriptService/BetaServer/VillageCavern
-- The cavern under Ore winding tower 1. It does not own the mining loop: every seam is a node
-- with the same attributes the place's own MiningService reads, and its prompts call
-- MiningService._hit, so rolls, saves and the pick gate stay where they already are.

local Cavern = {}

Cavern.ENTRY = Vector3.new(4360, 0, 872)
Cavern.RESET_SECONDS = 900
local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared:WaitForChild("Config"))
local Economy = Config.economy
local Players = game:GetService("Players")
local landingHooked = false

Cavern.DUST_PER_SEAM = Economy.shardsPerSeam
Cavern.DUST_BY_TIER = Economy.shardsPerTier

type Tier = {
	id: string,
	label: string,
	floor: number,
	z0: number,
	z1: number,
	width: number,
	height: number,
	rock: Color3,
	rockMaterial: Enum.Material,
	seams: number,
	pocketSeams: number,
	lanterns: boolean,
	kind: string,
	pick: number,
	regrow: number,
	seamColor: Color3,
	glowRange: number,
	glowBrightness: number,
	fillBrightness: number,
	gradeBand: { number },
}

-- One row per tier. Depth, ore, light and size all live here.
Cavern.TIERS = {
	{
		id = "timber",
		label = "Timber workings",
		floor = -34,
		z0 = 900,
		z1 = 960,
		width = 30,
		height = 16,
		rock = Color3.fromRGB(104, 108, 112),
		rockMaterial = Enum.Material.Slate,
		seams = 8,
		pocketSeams = 5,
		lanterns = true,
		kind = "tier1",
		pick = 1,
		regrow = 45,
		-- pass light-mood: the timber seam crystal stays bright, but its lamp is a soft blue, not near-white,
		-- so the cut face and the entry wall next to it sit in shade instead of blowing out.
		seamColor = Color3.fromRGB(170, 182, 188),
		glowRange = 16,
		glowBrightness = 0.9, -- brightness pass 1: was 1.1 at range 20
		fillBrightness = 0.70,
		gradeBand = { 1, 2 },
	},
	{
		id = "dark",
		label = "Dark basalt",
		floor = -76,
		z0 = 1000,
		z1 = 1060,
		width = 30,
		height = 18,
		rock = Color3.fromRGB(78, 80, 88),
		rockMaterial = Enum.Material.Slate,
		seams = 10,
		pocketSeams = 6,
		lanterns = false,
		kind = "seam",
		pick = 2,
		regrow = 75,
		-- Brightness pass 2: the green seam colour (138, 206, 120) tinted every dark-tier wall green.
		-- A soft sage-grey keeps the seams readable and lets the walls read neutral dark.
		seamColor = Color3.fromRGB(168, 178, 172),
		glowRange = 14,
		-- Pass 139: one lamp rule for the whole cluster. All sixteen dark seams take this one value; a lamp
		-- higher than the vault's blew the wall out instead of showing the cut face.
		-- Brightness pass 1: 1.5 at range 22 still washed the dark tier walls green-white, so the dark tier
		-- lamp is now 0.8 at range 14; the seam crystal itself stays bright.
		glowBrightness = 0.8,
		fillBrightness = 0.65, -- pass 139: was 0.50, and the tunnel floor did not read between the lamps
		gradeBand = { 2, 4 },
	},
	{
		id = "vault",
		label = "The vault",
		floor = -118,
		z0 = 1100,
		z1 = 1180,
		width = 36,
		height = 26,
		rock = Color3.fromRGB(58, 60, 66),
		rockMaterial = Enum.Material.Rock,
		seams = 12,
		pocketSeams = 8,
		lanterns = true,
		kind = "tier2",
		pick = 3,
		regrow = 60,
		seamColor = Color3.fromRGB(176, 132, 242),
		glowRange = 16,
		glowBrightness = 1.0, -- brightness pass 1: was 1.5 at range 22
		fillBrightness = 0.50,
		gradeBand = { 3, 5 },
	},
}

local WOOD = Color3.fromRGB(92, 64, 44)
local PLANK = Color3.fromRGB(120, 92, 64)
local STONE = Color3.fromRGB(142, 136, 122)
local IRON = Color3.fromRGB(120, 122, 126)
local DARK = Color3.fromRGB(34, 34, 38)

-- The drift. The Wellmouth's own underground mass (Promenade_Bedrock, PromenadeOuter_Bedrock and
-- the Wellmouth cliff, all solid from y 10 down to -420) fills the volume the shaft is cut
-- through. A character placed inside a solid part is pushed out of it, and that push was the
-- slide to the floor edge. Those parts go into their own collision group, which the player does
-- not collide with. Nothing is moved, deleted, re-coloured or resized; only their collision
-- group changes, and they are the buried mass, not any surface a player walks on.
local function clearBedrock(): number
	local SURFACE_CLIFF_TOP = -12
	local PROTECTED_CLIFF_PARENTS: { [string]: boolean } = {
		HG_CliffFoundations = true,
		HG_RimGeology = true,
	}
	local function buriedMass(d: BasePart): boolean
		local name = string.lower(d.Name)
		local isBedrock = string.find(name, "bedrock", 1, true) ~= nil
		local isCliff = string.find(name, "cliff", 1, true) ~= nil
		if not isBedrock and not isCliff then
			return false
		end
		if isCliff then
			if d.Position.Y >= SURFACE_CLIFF_TOP then
				return false
			end
			local p: Instance? = d.Parent
			while p do
				if PROTECTED_CLIFF_PARENTS[p.Name] then
					return false
				end
				p = p.Parent
			end
		end
		return true
	end
	local PhysicsService = game:GetService("PhysicsService")
	pcall(function()
		PhysicsService:RegisterCollisionGroup("CavernSolid")
	end)
	pcall(function()
		PhysicsService:CollisionGroupSetCollidable("CavernSolid", "Default", false)
	end)
	local count = 0
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and buriedMass(d) then
			local c = d.Position
			if math.abs(c.X - Cavern.ENTRY.X) < 420 and math.abs(c.Z - 1020) < 420 then
				d.CollisionGroup = "CavernSolid"
				if not d:FindFirstChildOfClass("PathfindingModifier") then
					local nav = Instance.new("PathfindingModifier")
					nav.Label = "Cavern"
					nav.PassThrough = true
					nav.Parent = d
				end
				count += 1
			end
		end
	end
	return count
end

local rng = Random.new(28122026)

-- Palette pass. Light and post effects only: the Wellmouth parts are not moved, changed or deleted.
-- Saturation rises about 25 percent, contrast and bloom lift the rims, and dusk gives the
-- terrace warm side light so the mouth stands out against the rock.
local function applyPalette()
	-- Pass 135: this pass used to write the clock, the brightness and both ambients at boot, which is one of
	-- the writers that fought the day/night cycle. It now owns only the post effects; the light belongs to
	-- DayCycle (surface) and ZoneLight (the workings).
	local Lighting = game:GetService("Lighting")
	if not Lighting:FindFirstChild("GemGradePost") then
		local grade = Instance.new("Folder")
		grade.Name = "GemGradePost"
		grade.Parent = Lighting
		local cc = Instance.new("ColorCorrectionEffect")
		cc.Name = "GemGrade"
		cc.Saturation = 0.10
		cc.Contrast = 0.12
		cc.Brightness = -0.04
		cc.TintColor = Color3.fromRGB(236, 224, 206)
		cc.Parent = grade
		local bloom = Instance.new("BloomEffect")
		bloom.Name = "GemGrade"
		bloom.Intensity = 0.16
		bloom.Size = 18
		bloom.Threshold = 1.75
		bloom.Parent = grade
		local atmo = Instance.new("Atmosphere")
		atmo.Name = "GemGradeAir"
		atmo.Density = 0.24
		atmo.Haze = 0.70
		atmo.Glare = 0.06
		atmo.Color = Color3.fromRGB(158, 140, 124)
		atmo.Decay = Color3.fromRGB(62, 50, 44)
		atmo.Parent = Lighting
	end
end

local function part(
	parent: Instance,
	name: string,
	size: Vector3,
	cf: CFrame,
	color: Color3,
	material: Enum.Material,
	extra: { [string]: any }?
): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if extra then
		local target: any = p
		for key, value in pairs(extra) do
			target[key] = value
		end
	end
	if p.Transparency > 0.05 then
		p.CastShadow = false
	end
	p.Parent = parent
	return p
end

-- A real stair: every step is a box whose top face sits exactly on the walking line, so the
-- flight lands flush on the tier floor and a humanoid can always follow it.
local function stairs(parent: Instance, name: string, x: number, zA: number, yA: number, zB: number, yB: number, width: number, color: Color3, material: Enum.Material, roofed: boolean?, fixedSteps: number?)
	local drop = yA - yB
	local run = zB - zA
	-- A flight that must land on a set tread uses fixedSteps; the tier stairs keep the 1.5 rise rule.
	local count = fixedSteps or math.max(2, math.ceil(math.abs(drop) / 1.5))
	local stepRun = run / count
	local rise = drop / count
	for i = 1, count do
		local topY = yA - rise * i
		local z = zA + stepRun * (i - 0.5)
		part(parent, "Step", Vector3.new(width, 1.8, math.abs(stepRun) + 0.6), CFrame.new(x, topY - 0.9, z), color, material)
	end
	-- guide walls follow the flight in any direction, including a switchback that runs north
	local length = math.sqrt(run * run + drop * drop)
	local cf = CFrame.lookAt(
		Vector3.new(x, (yA + yB) / 2, (zA + zB) / 2),
		Vector3.new(x, (yA + yB) / 2 + drop, (zA + zB) / 2 + run)
	)
	for _, side in ipairs({ -1, 1 }) do
		part(parent, name .. " wall", Vector3.new(1.4, 14, length), cf * CFrame.new(side * (width / 2 + 0.7), 6.2, 0), color, material)
	end
	if roofed ~= false then
		part(parent, name .. " roof", Vector3.new(width + 3, 1.4, length), cf * CFrame.new(0, 12.6, 0), color, material)
	end
	-- timber hand rail on the right wall
	part(parent, name .. " handrail", Vector3.new(0.5, 0.5, length), cf * CFrame.new(width / 2 - 0.4, 3.4, 0), WOOD, Enum.Material.Wood)
end

-- The street over the mouth is a place part, HG_TownFloorPatch_South: 145 x 2 x 53, top 0.00, z 852..905.
-- It lay straight across the entry stair and sealed the mine: at z 884 the step top is -0.50 and the slab
-- is solid from -2.00 to 0.00 (measured pass 132). One channel is opened through it, 12 wide at
-- x 4354..4366 from z 866 to 905, and the rest of the street is left exactly as it stands.
local function openMouth(): number
	local laneMinX, laneMaxX = Cavern.ENTRY.X - 6, Cavern.ENTRY.X + 6
	local laneMinZ, laneMaxZ = Cavern.ENTRY.Z - 6, Cavern.TIERS[1].z0 + 18
	local cut = 0
	local targets = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.CanCollide then
			table.insert(targets, d)
		end
	end
	for _, d in ipairs(targets) do
		local pos, half, cf = d.Position, d.Size / 2, d.CFrame
		-- Rotated PromenadeRamp crossing risers need their real world extents; the old size-only test
		-- missed the diagonal slabs and left them standing in the entry stair.
		local ex = math.abs(cf.XVector.X) * half.X + math.abs(cf.YVector.X) * half.Y + math.abs(cf.ZVector.X) * half.Z
		local ez = math.abs(cf.XVector.Z) * half.X + math.abs(cf.YVector.Z) * half.Y + math.abs(cf.ZVector.Z) * half.Z
		local minX, maxX = pos.X - ex, pos.X + ex
		local minZ, maxZ = pos.Z - ez, pos.Z + ez
		-- the street slab (top 0.00) and the low solid riser of the place's PromenadeRamp crossing
		-- (top 0.07 at z 894.86, plus the diagonal slabs that cut the stair down to y -12). Neither the
		-- treads nor the step nose above 0.40 are touched, so the ramp the town walks on keeps its surface.
		local cuttable = pos.Y + half.Y <= 0.2 or (pos.Y - half.Y < 0.5 and pos.Y + half.Y > -3)
		if cuttable and d.CollisionGroup ~= "CavernSolid" and maxX > laneMinX and minX < laneMaxX and maxZ > laneMinZ and minZ < laneMaxZ then
			local parent, name = d.Parent, d.Name
			local rotatedRiser = name == "Solid riser" and (math.abs(cf.XVector.Y) > 0.001 or math.abs(cf.ZVector.Y) > 0.001 or math.abs(cf.XVector.X) < 0.999)
			if rotatedRiser then
				-- Cut the riser in its own frame across the 12-stud lane, so the diagonal slab outside the
				-- stair keeps its shape, rotation, colour and material.
				local hx = half.X
				local sMin, sMax = -hx, hx
				local function span(origin: number, dir: number, lo: number, hi: number)
					if math.abs(dir) < 0.000001 then
						if origin < lo or origin > hi then
							sMin, sMax = 1, -1
						end
						return
					end
					local a, b = (lo - origin) / dir, (hi - origin) / dir
					if a > b then
						a, b = b, a
					end
					sMin = math.max(sMin, a)
					sMax = math.min(sMax, b)
				end
				span(pos.X, cf.XVector.X, laneMinX, laneMaxX)
				span(pos.Z, cf.XVector.Z, laneMinZ, laneMaxZ)
				local cutMin, cutMax = 1, 0
				if sMin <= sMax then
					cutMin = math.max(-hx, sMin - 2.2)
					cutMax = math.min(hx, sMax + 2.2)
				end
				if cutMax - cutMin > 0.05 then
					local pieces: { { any } } = {
						{ name, -hx, cutMin },
						{ name .. "_2", cutMax, hx },
					}
					for index, piece in ipairs(pieces) do
						local width = piece[3] - piece[2]
						if width > 0.05 then
							local p = Instance.new("Part")
							p.Name = piece[1]
							p.Anchored = true
							p.Size = Vector3.new(width, d.Size.Y, d.Size.Z)
							p.CFrame = cf * CFrame.new((piece[2] + piece[3]) / 2, 0, 0)
							p.Color = d.Color
							p.Material = d.Material
							p.Transparency = d.Transparency
							p.CanCollide = true
							p.CanQuery = d.CanQuery
							p.CanTouch = d.CanTouch
							p.CastShadow = d.CastShadow and d.Transparency <= 0.05 and d.Transparency <= 0.05
							p.CollisionGroup = d.CollisionGroup
							p.Parent = parent
						end
					end
					d:Destroy()
					cut += 1
				end
			elseif math.abs(cf.XVector.Y) < 0.001 and math.abs(cf.ZVector.Y) < 0.001 and math.abs(cf.XVector.X) > 0.999 then
				local boxes = {
					{ minX, math.min(laneMinX, maxX), minZ, maxZ },
					{ math.max(laneMaxX, minX), maxX, minZ, maxZ },
					{ math.max(laneMinX, minX), math.min(laneMaxX, maxX), minZ, math.min(laneMinZ, maxZ) },
					{ math.max(laneMinX, minX), math.min(laneMaxX, maxX), math.max(laneMaxZ, minZ), maxZ },
				}
				for index, box in ipairs(boxes) do
					local w = box[2] - box[1]
					local len = box[4] - box[3]
					if w > 0.05 and len > 0.05 then
						local p = Instance.new("Part")
						p.Name = if index == 1 then name else string.format("%s_%d", name, index)
						p.Anchored = true
						p.Size = Vector3.new(w, d.Size.Y, len)
						p.CFrame = CFrame.new((box[1] + box[2]) / 2, pos.Y, (box[3] + box[4]) / 2)
						p.Color = d.Color
						p.Material = d.Material
						p.Transparency = d.Transparency
						p.CanCollide = true
						p.CanQuery = d.CanQuery
						p.CanTouch = d.CanTouch
						p.CastShadow = d.CastShadow and d.Transparency <= 0.05 and d.Transparency <= 0.05
						p.CollisionGroup = d.CollisionGroup
						p.Parent = parent
					end
				end
				d:Destroy()
				cut += 1
			end
		end
	end
	return cut
end

local function lantern(parent: Instance, cf: CFrame)
	local bulb = part(parent, "Lantern", Vector3.new(0.8, 1.2, 0.8), cf, Color3.fromRGB(195, 146, 82), Enum.Material.Glass, { Transparency = 0.15, CanCollide = false, CanQuery = false, CanTouch = false })
	local light = Instance.new("PointLight")
	light.Range = 18 -- brightness pass 1: was 22
	light.Brightness = 0.8 -- brightness pass 1: was 1.0
	light.Color = Color3.fromRGB(195, 150, 100)
	light.Shadows = false
	light.Parent = bulb
	part(parent, "Lantern cage", Vector3.new(1.2, 0.3, 1.2), cf * CFrame.new(0, 0.85, 0), IRON, Enum.Material.CorrodedMetal, { CanCollide = false, CanQuery = false, CanTouch = false })
end

-- The seam look is the same on every tier: a pale cut face turned to the open side, the rock shards
-- behind it, glow in three cracks and a core proud of the face. Only the tint changes per tier.
-- The one lamp of the cluster rides on that core, so the rule costs no part.
-- The grade of a seam is a real number the core it drops carries, not a label. The band comes from the
-- tier row (timber I-II, dark II-IV, vault III-V) and a pocket seam is one step richer. 52 seams, so the
-- numeral gives the player a reason to pick which wall to walk to.
local function seamGrade(tier: Tier, pocket: boolean): number
	local band = tier.gradeBand
	local low, high = band[1], band[2]
	if pocket then
		low = math.min(5, low + 1)
		high = math.min(5, high + 1)
	end
	return math.clamp(math.floor(rng:NextNumber(low, high + 0.999)), 1, 5)
end

-- One line over the core: the grade numeral, in the tier tint, readable at 45 studs. It sits on the core,
-- so the thing that shows the grade is also the thing the pick hits.
local function gradeTag(model: Model, core: BasePart, grade: number, tint: Color3)
	local tag = Instance.new("BillboardGui")
	tag.Name = "GradeTag"
	tag.Size = UDim2.fromOffset(54, 54)
	tag.StudsOffsetWorldSpace = Vector3.new(0, 2.2, 0)
	tag.AlwaysOnTop = false
	tag.MaxDistance = 45
	tag.Parent = core
	local text = Instance.new("TextLabel")
	text.Name = "Grade"
	text.Size = UDim2.fromScale(1, 1)
	text.BackgroundTransparency = 1
	text.Font = Enum.Font.GothamBlack
	text.TextScaled = true
	text.TextColor3 = tint:Lerp(Color3.fromRGB(255, 255, 255), 0.55)
	text.TextStrokeColor3 = Color3.fromRGB(12, 12, 16)
	text.TextStrokeTransparency = 0.25
	text.Text = Config.gradeNames[math.clamp(grade, 1, #Config.gradeNames)]
	text.Parent = tag
end

local function seam(parent: Instance, tier: Tier, index: number, cf: CFrame, pocket: boolean?)
	local model = Instance.new("Model")
	model.Name = string.format("Seam_%s_%d", tier.id, index)

	-- Pass 139: 0.45, not 0.62. A near-white face under a 2.6 lamp washed out to one pale block; a face
	-- midway to white keeps the cut reading as stone and lets the bright crack lines carry the eye.
	local pale = tier.seamColor:Lerp(Color3.fromRGB(72, 74, 80), 0.70)
	local face = part(model, "Cut face", Vector3.new(4.6, 4.2, 0.7), cf * CFrame.new(0, 1.5, 1.05), pale, Enum.Material.Slate)
	face.CanCollide = false
	face.CanQuery = false
	face.CanTouch = false

	for k = 1, 6 do
		local shard = Instance.new(if k % 2 == 0 then "WedgePart" else "Part")
		local shardPart: any = shard
		shardPart.Size = Vector3.new(rng:NextNumber(1.2, 2.4), rng:NextNumber(3.4, 6.4), rng:NextNumber(1.2, 2.4))
					shardPart.Anchored = true
			shardPart.Material = if k % 2 == 0 then Enum.Material.Glass else tier.rockMaterial
			shardPart.Color = if k % 2 == 0 then tier.seamColor else tier.rock
			shardPart.Transparency = if k % 2 == 0 then 0.2 else 0.05
			shardPart.CanCollide = false
			shardPart.CanQuery = false
			shardPart.CanTouch = false
			shardPart.CastShadow = false
			shardPart.CFrame = cf
				* CFrame.new(rng:NextNumber(-1.6, 1.6), rng:NextNumber(0.4, 2.6), rng:NextNumber(-1.6, 1.6))
				* CFrame.Angles(math.rad(rng:NextNumber(-24, 24)), math.rad(rng:NextNumber(0, 360)), math.rad(rng:NextNumber(-24, 24)))
			shardPart.Name = "Shard" .. k
			shardPart.Parent = model
	end

	-- glow in the cracks: three thin neon strips set into the face, in the tier tint
	for i = 1, 3 do
		local crack = part(
			model,
			"Crack glow",
			Vector3.new(3.4 - i * 0.35, 0.16, 0.14),
			cf * CFrame.new(if i % 2 == 0 then 0.35 else -0.35, 0.55 + i * 0.95, 1.44) * CFrame.Angles(0, 0, math.rad(-18 + i * 15)),
			tier.seamColor,
			Enum.Material.Neon,
			{ Transparency = 0.05 }
		)
		crack.CanCollide = false
		crack.CanQuery = false
		crack.CanTouch = false
		crack.CastShadow = false
	end

	-- the core sits proud of the face and carries the cluster's one light
	local core = part(model, "Core", Vector3.new(1.1, 2.6, 1.1), cf * CFrame.new(0, 1.5, 1.5), tier.seamColor, Enum.Material.Neon, { Transparency = 0.1, CanCollide = false, CanQuery = false, CanTouch = false })
	model.PrimaryPart = core
	local light = Instance.new("PointLight")
	light.Name = "Glow"
	light.Color = tier.seamColor
	light.Range = tier.glowRange
	light.Brightness = tier.glowBrightness
	light.Shadows = false
	light.Parent = core

	-- a bright outline so the seam is a readable game object from the far end of the tier
	local rim = Instance.new("Highlight")
	rim.Name = "Rim"
	rim.FillTransparency = 1
	rim.OutlineTransparency = 0.05
	rim.OutlineColor = Color3.fromRGB(
		math.min(255, math.floor(tier.seamColor.R * 255 + 70)),
		math.min(255, math.floor(tier.seamColor.G * 255 + 70)),
		math.min(255, math.floor(tier.seamColor.B * 255 + 70))
	)
	rim.Parent = model
	rim.Enabled = false

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Mine"
	prompt.ObjectText = tier.label .. " seam"
	prompt.HoldDuration = 0
	prompt.MaxActivationDistance = 12
	prompt.RequiresLineOfSight = false
	prompt.Parent = model

	model:SetAttribute("Kind", tier.kind)
	model:SetAttribute("Hits", 3)
	model:SetAttribute("Regrow", tier.regrow)
	model:SetAttribute("Pick", tier.pick)
	model:SetAttribute("Spent", false)
	model:SetAttribute("Linked", 1)
	model:SetAttribute("SeamTier", tier.id)
	model:SetAttribute("Cavern", true)
	model:SetAttribute("FaceTint", pale)
	model:SetAttribute("FloorY", tier.floor)
	model:SetAttribute("BreakTint", tier.rock:Lerp(tier.seamColor, 0.45))
	model:SetAttribute("LampBright", tier.glowBrightness)
	local grade = seamGrade(tier, pocket == true)
	model:SetAttribute("Grade", grade)
	model:SetAttribute("GradeName", Config.gradeNames[math.clamp(grade, 1, #Config.gradeNames)])
	gradeTag(model, core, grade, tier.seamColor)
	model.Parent = parent
	return model
end

local function pocket(parent: Instance, tier: Tier)
	local length = tier.z1 - tier.z0
	local zc = tier.z0 + length * 0.5
	local room = Instance.new("Model")
	room.Name = "Pocket_" .. tier.id
	room:SetAttribute("PocketClosed", true)

	local x = Cavern.ENTRY.X - (tier.width / 2 + 12)
	local y = tier.floor
	local cf = CFrame.new(x, y, zc)

	part(room, "Floor", Vector3.new(24, 2, 24), cf * CFrame.new(0, -1, 0), STONE, Enum.Material.Cobblestone)
	part(room, "Ceiling", Vector3.new(24, 2, 24), cf * CFrame.new(0, 13, 0), tier.rock, tier.rockMaterial)
	part(room, "West wall", Vector3.new(2, 14, 24), cf * CFrame.new(-12, 6, 0), tier.rock, tier.rockMaterial)
	part(room, "North wall", Vector3.new(24, 14, 2), cf * CFrame.new(0, 6, -12), tier.rock, tier.rockMaterial)
	part(room, "South wall", Vector3.new(24, 14, 2), cf * CFrame.new(0, 6, 12), tier.rock, tier.rockMaterial)
	part(room, "East wall", Vector3.new(2, 14, 24), cf * CFrame.new(12, 6, 0), tier.rock, tier.rockMaterial)

	local wall = part(room, "PocketWall", Vector3.new(2, 14, 14), cf * CFrame.new(11.6, 6, 0), tier.rock, tier.rockMaterial)
	wall:SetAttribute("PocketWall", true)
	for _, extra in ipairs({ 1, -1 }) do
		part(room, "Pocket jamb", Vector3.new(2.4, 15, 2.4), cf * CFrame.new(11.6, 6.5, extra * 8), PLANK, Enum.Material.WoodPlanks)
	end

	for i = 1, tier.pocketSeams do
		local z = zc - 9 + (i - 1) * (18 / math.max(1, tier.pocketSeams - 1))
		local seamModel = seam(room, tier, 100 + i, CFrame.new(x - 9.5, y + 3.2, z) * CFrame.Angles(0, math.rad(90), 0), true)
		-- a pocket seam sits behind PocketWall, so the HUD counts only what a player can reach
		seamModel:SetAttribute("Pocket", tier.id)
	end

	room.Parent = parent
	return room
end

local function buildMouth(parent: Instance, ledgeY: number, floorY: number)
	local mouth = Instance.new("Model")
	mouth.Name = "MineMouth"
	local x = Cavern.ENTRY.X
	local z = Cavern.ENTRY.Z
	local base = ledgeY

	-- worked stone courses either side of the opening, staggered like laid blocks
	for row = 0, 3 do
		for col = -3, 3 do
			if math.abs(col) > 1 or row > 2 then
				local offset = if row % 2 == 0 then 0 else 3
				part(
					mouth,
					"Stone course",
					Vector3.new(6.2, 2.4, 2.6),
					CFrame.new(x + col * 6.4 + offset, base + 1.2 + row * 2.45, z),
					STONE,
					Enum.Material.Limestone
				)
			end
		end
	end

	-- chipped lintel: one long block with a short block wedged under its end
	part(mouth, "Chipped lintel", Vector3.new(15, 2.2, 3.2), CFrame.new(x, base + 10.9, z) * CFrame.Angles(0, 0, math.rad(-1.6)), STONE, Enum.Material.Limestone)
	part(mouth, "Lintel chip", Vector3.new(4.2, 1.4, 3.0), CFrame.new(x - 6.2, base + 9.2, z) * CFrame.Angles(0, 0, math.rad(6)), STONE, Enum.Material.Sandstone)

	for _, side in ipairs({ -1, 1 }) do
		part(mouth, "Portal post", Vector3.new(1.8, 12, 2.4), CFrame.new(x + side * 6.6, base + 5.4, z), WOOD, Enum.Material.Wood)
		part(mouth, "Post brace", Vector3.new(0.9, 6, 0.9), CFrame.new(x + side * 8.2, base + 3.2, z - 1.6) * CFrame.Angles(math.rad(18), 0, 0), WOOD, Enum.Material.Wood)
	end

	-- the opening itself: a dark reveal you walk into, then the stair
	part(mouth, "Shaft reveal", Vector3.new(11.2, 10.4, 6), CFrame.new(x, base + 5.2, z + 3), DARK, Enum.Material.Slate, { Transparency = 0.55, CanCollide = false })
	-- the sill is the stone at the mouth floor, flush with the deck, so it is a kerb and not a step
	part(mouth, "Sill", Vector3.new(11.2, 0.6, 3), CFrame.new(x, floorY - 0.3, z + 1.2), STONE, Enum.Material.Cobblestone)

	-- The mouth must read as a game object from the terrace 100 studs away: a warm crest over the
	-- opening, two banner poles, and an outline that survives the dusk light.
	local crest = part(mouth, "Crest", Vector3.new(8.6, 2.4, 0.6), CFrame.new(x, base + 13.4, z - 1.5), Color3.fromRGB(185, 148, 84), Enum.Material.Glass)
	local crestLight = Instance.new("PointLight")
	crestLight.Range = 24 -- brightness pass 1: was 40
	crestLight.Brightness = 0.8 -- brightness pass 1: was 1.2
	crestLight.Color = Color3.fromRGB(185, 148, 90)
	crestLight.Shadows = false
	crestLight.Parent = crest
	for _, side in ipairs({ -1, 1 }) do
		part(mouth, "Banner pole", Vector3.new(0.6, 18, 0.6), CFrame.new(x + side * 8.4, base + 9, z - 1.8), WOOD, Enum.Material.Wood)
		part(mouth, "Banner cloth", Vector3.new(4.6, 9, 0.25), CFrame.new(x + side * 6, base + 12.6, z - 1.8), Color3.fromRGB(150, 44, 38), Enum.Material.Fabric)
	end
	-- Walk-around pass: a ground sign at the mouth. The only MINE text used to be the high beam
	-- cap billboard 160 studs up, so nobody saw a sign at the opening.
	local sign = part(mouth, "Mine sign", Vector3.new(5.2, 2.2, 0.3), CFrame.new(x, base + 7.0, z - 2.2), Color3.fromRGB(58, 44, 34), Enum.Material.WoodPlanks, { CanCollide = false })
	local signGui = Instance.new("SurfaceGui")
	signGui.Face = Enum.NormalId.Front
	signGui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	signGui.PixelsPerStud = 40
	signGui.MaxDistance = 140
	signGui.Parent = sign
	local signText = Instance.new("TextLabel")
	signText.BackgroundTransparency = 1
	signText.Size = UDim2.fromScale(1, 1)
	signText.Font = Enum.Font.GothamBlack
	signText.TextScaled = true
	signText.TextColor3 = Color3.fromRGB(236, 220, 188)
	signText.TextStrokeTransparency = 0.4
	signText.Text = "MINE"
	signText.Parent = signGui

	local mouthRim = Instance.new("Highlight")
	mouthRim.Name = "Rim"
	mouthRim.FillColor = Color3.fromRGB(255, 190, 120)
	mouthRim.FillTransparency = 0.88
	mouthRim.OutlineColor = Color3.fromRGB(255, 206, 140)
	mouthRim.OutlineTransparency = 0.1
	mouthRim.Parent = mouth


	return mouth
end

local function buildTier(parent: Instance, tier: Tier, ledgeY: number)
	local model = Instance.new("Model")
	model.Name = "Tier_" .. tier.id
	local x = Cavern.ENTRY.X
	local length = tier.z1 - tier.z0
	local zc = (tier.z0 + tier.z1) / 2
	local y = tier.floor
	local w = tier.width
	local h = tier.height

	part(model, "Floor", Vector3.new(w, 2, length), CFrame.new(x, y - 1, zc), STONE, Enum.Material.Cobblestone)
	-- Pass 139: one slab across the whole width. Two half slabs at x +-9.5 left an 8-stud slot down the
	-- middle of every tier, and the sun came through it: the tunnel read as pale daylight, the cut faces
	-- washed out, and the lamps had nothing to do.
	if tier.id == "timber" then
		-- The entry stair crosses this ceiling at z 900..936. Leave a 12-wide stairwell opening so the
		-- ceiling does not seal the stair at head height; the rest of the timber ceiling stays solid.
		local openHalf = 6
		local openEnd = tier.z0 + 36
		local sideWidth = (w + 2.4 - openHalf * 2) / 2
		local rockMat = tier.rockMaterial
		part(model, "Ceiling", Vector3.new(sideWidth, 3, length), CFrame.new(x - openHalf - sideWidth / 2, y + h, zc), tier.rock, rockMat)
		part(model, "Ceiling_2", Vector3.new(sideWidth, 3, length), CFrame.new(x + openHalf + sideWidth / 2, y + h, zc), tier.rock, rockMat)
		part(model, "Ceiling_3", Vector3.new(openHalf * 2, 3, tier.z1 - openEnd), CFrame.new(x, y + h, (openEnd + tier.z1) / 2), tier.rock, rockMat)
	else
		part(model, "Ceiling", Vector3.new(w + 2.4, 3, length), CFrame.new(x, y + h, zc), tier.rock, tier.rockMaterial)
	end
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Wall", Vector3.new(2.4, h, length), CFrame.new(x + side * (w / 2 + 1.2), y + h / 2, zc), tier.rock, tier.rockMaterial)
	end
	if tier.id == Cavern.TIERS[#Cavern.TIERS].id then
		part(model, "End wall", Vector3.new(w + 3, h, 2.4), CFrame.new(x, y + h / 2, tier.z1 + 1.2), tier.rock, tier.rockMaterial)
	else
		-- doorway the next ramp leaves through
		for _, side in ipairs({ -1, 1 }) do
			part(model, "Door jamb", Vector3.new((w - 12) / 2 + 1, h, 2.4), CFrame.new(x + side * (w / 2 - (w - 12) / 4 + 0.5), y + h / 2, tier.z1 + 1.2), tier.rock, tier.rockMaterial)
		end
		part(model, "Door head", Vector3.new(w + 3, h - 12, 2.4), CFrame.new(x, y + 12 + (h - 12) / 2, tier.z1 + 1.2), tier.rock, tier.rockMaterial)
		-- rail the shaft edge: two rails and a post every 4 studs, gap only at the stair mouth
		local railZ = tier.z1 + 2.4
		for _, side in ipairs({ -1, 1 }) do
			local len = (w - 12) / 2
			local cx = x + side * (6 + len / 2)
			part(model, "Shaft rail", Vector3.new(len, 0.35, 0.35), CFrame.new(cx, y + 3.4, railZ), WOOD, Enum.Material.Wood)
			part(model, "Shaft rail", Vector3.new(len, 0.35, 0.35), CFrame.new(cx, y + 1.8, railZ), WOOD, Enum.Material.Wood)
			local steps = math.max(1, math.floor((len - 2) / 4))
			for k = 0, steps do
				local px = cx - len / 2 + 1 + k * ((len - 2) / steps)
				part(model, "Shaft post", Vector3.new(0.45, 3.6, 0.45), CFrame.new(px, y + 1.8, railZ), WOOD, Enum.Material.Wood)
			end
		end
	end

	-- timber frames every 12 studs; the same framing reads on every tier
	for z = tier.z0 + 6, tier.z1 - 4, 12 do
		for _, side in ipairs({ -1, 1 }) do
			part(model, "Post", Vector3.new(0.9, h - 1, 0.9), CFrame.new(x + side * (w / 2 - 0.6), y + h / 2 - 0.5, z), WOOD, Enum.Material.Wood)
		end
		part(model, "Cross beam", Vector3.new(w - 0.5, 0.9, 0.9), CFrame.new(x, y + h - 1.2, z), WOOD, Enum.Material.Wood)
	end

	if tier.lanterns then
		for z = tier.z0 + 10, tier.z1 - 6, 12 do
			for _, side in ipairs({ -1, 1 }) do
				lantern(model, CFrame.new(x + side * (w / 2 - 1.6), y + h - 3.4, z))
			end
		end
	end

	-- fill so the rock texture reads. Tier 1 is amber, tier 2 a cold blue-white and brighter.
	local fill = Instance.new("PointLight")
	fill.Range = math.min(28, math.max(w, length) + 14)
	fill.Color = if tier.id == "timber"
		then Color3.fromRGB(200, 146, 88)
		elseif tier.id == "dark" then Color3.fromRGB(150, 170, 205)
		else Color3.fromRGB(200, 168, 132)
	fill.Brightness = tier.fillBrightness
	fill.Shadows = false
	fill.Parent = part(model, "Fill", Vector3.new(0.4, 0.4, 0.4), CFrame.new(x, y + h - 2.2, zc), Color3.fromRGB(120, 116, 110), Enum.Material.SmoothPlastic, { Transparency = 1, CanCollide = false })

	if tier.id == "timber" then
		local railX = w / 2 - 5
		for _, side in ipairs({ -1, 1 }) do
			part(model, "Rail", Vector3.new(0.35, 0.35, length - 8), CFrame.new(x + side * railX, y + 0.7, zc), IRON, Enum.Material.Metal, { CanCollide = false, CanQuery = false, CanTouch = false })
		end
		for z = tier.z0 + 6, tier.z1 - 6, 4 do
			part(model, "Sleeper", Vector3.new(11, 0.3, 1), CFrame.new(x, y + 0.15, z), PLANK, Enum.Material.WoodPlanks, { CanCollide = false, CanQuery = false, CanTouch = false })
		end
		local cart = Instance.new("Model")
		cart.Name = "Mine cart"
		part(cart, "Bed", Vector3.new(8, 0.5, 4.4), CFrame.new(x, y + 1.5, tier.z0 + 20), IRON, Enum.Material.CorrodedMetal)
		for _, sx in ipairs({ -1, 1 }) do
			for _, sz in ipairs({ -1, 1 }) do
				local wheel = Instance.new("Part")
				wheel.Shape = Enum.PartType.Cylinder
				wheel.Size = Vector3.new(0.4, 1.4, 1.4)
				wheel.CFrame = CFrame.new(x + sx * 3, y + 1, tier.z0 + 20 + sz * 1.8) * CFrame.Angles(0, 0, math.rad(90))
				wheel.Color = DARK
				wheel.Material = Enum.Material.Metal
				wheel.Anchored = true
				wheel.Parent = cart
			end
		end
		for _, side in ipairs({ -1, 1 }) do
			part(cart, "Side", Vector3.new(8, 3.2, 0.4), CFrame.new(x, y + 3.2, tier.z0 + 20 + side * 2.2), IRON, Enum.Material.CorrodedMetal)
		end
		part(cart, "Ore heap", Vector3.new(6.4, 1.6, 3.4), CFrame.new(x, y + 2.4, tier.z0 + 20), tier.seamColor, Enum.Material.Slate, { Transparency = 0.1, CanCollide = false, CanQuery = false, CanTouch = false })
		cart.Parent = model
	end

	if tier.id == "vault" then
		for _, side in ipairs({ -1, 1 }) do
			part(model, "Buttress", Vector3.new(5, h, 6), CFrame.new(x + side * (w / 2 - 3), y + h / 2, tier.z0 + 16), tier.rock, tier.rockMaterial)
			part(model, "Buttress", Vector3.new(5, h, 6), CFrame.new(x + side * (w / 2 - 3), y + h / 2, tier.z1 - 16), tier.rock, tier.rockMaterial)
		end
		-- the boss arena floor: a marked stage lit from below in deep violet
		local stageZ = zc + 6
		-- the stage is stone now: a slate slab, a lighter inset, and only a thin violet rim so it
		-- still reads as a marked arena without turning the floor into a purple rug
		part(model, "Arena floor", Vector3.new(24, 0.6, 24), CFrame.new(x, y + 0.3, stageZ), Color3.fromRGB(112, 116, 122), Enum.Material.Slate)
		part(model, "Arena inset", Vector3.new(20, 0.62, 20), CFrame.new(x, y + 0.32, stageZ), Color3.fromRGB(132, 136, 142), Enum.Material.Cobblestone, { CanCollide = false, CanQuery = false, CanTouch = false })
		for _, edge in ipairs({ -1, 1 }) do
			part(model, "Arena rim", Vector3.new(24, 0.66, 0.5), CFrame.new(x, y + 0.34, stageZ + edge * 12), Color3.fromRGB(110, 92, 160), Enum.Material.Glass, { Transparency = 0.55, CanCollide = false, CanQuery = false, CanTouch = false })
			part(model, "Arena rim", Vector3.new(0.5, 0.66, 24), CFrame.new(x + edge * 12, y + 0.34, stageZ), Color3.fromRGB(110, 92, 160), Enum.Material.Glass, { Transparency = 0.55, CanCollide = false, CanQuery = false, CanTouch = false })
		end
		local stageLight = Instance.new("PointLight")
		stageLight.Range = 28
		stageLight.Brightness = 0.35
		stageLight.Color = Color3.fromRGB(190, 170, 255)
		stageLight.Shadows = false
		stageLight.Parent = model:FindFirstChild("Arena floor")
		for _, side in ipairs({ -1, 1 }) do
			part(model, "Brazier", Vector3.new(1.6, 5, 1.6), CFrame.new(x + side * 14, y + 2.5, stageZ + 14), IRON, Enum.Material.CorrodedMetal)
			local bowl = part(model, "Brazier bowl", Vector3.new(3.4, 1, 3.4), CFrame.new(x + side * 14, y + 5.4, stageZ + 14), Color3.fromRGB(190, 100, 55), Enum.Material.Glass)
			local fire = Instance.new("PointLight")
			fire.Range = 28
			fire.Brightness = 0.9
			fire.Color = Color3.fromRGB(190, 105, 60)
			fire.Shadows = false
			fire.Parent = bowl
			local m = Instance.new("Fire")
			m.Size = 6
			m.Heat = 8
			m.Parent = bowl
		end
	end

	local seamSpots: { CFrame } = {}
	for i = 1, tier.seams do
		local side = if i % 2 == 0 then 1 else -1
		local z = tier.z0 + 10 + (i - 1) * ((length - 20) / math.max(1, tier.seams - 1))
		table.insert(seamSpots, CFrame.new(x + side * (w / 2 - 2.6), y + 3.4, z) * CFrame.Angles(0, math.rad(if side > 0 then -90 else 90), 0))
	end

	model:SetAttribute("TierId", tier.id)
	model:SetAttribute("FloorY", tier.floor)
	model:SetAttribute("EntranceZ", tier.z0)
	model:SetAttribute("ChamberX", x)
	model:SetAttribute("ChamberZ", zc)
	model:SetAttribute("LightLevel", if tier.lanterns then 1 else 0.12)
	model:SetAttribute("RockFamily", tier.rockMaterial.Name)
	model.Parent = parent

	return model, seamSpots
end


-- Three outcrops on the Wellmouth rock, close to the spawn, so the first seam is a short walk.
local function surfaceSeams(holder: Instance, nodes: Instance, MiningService: any): number
	-- the Wellmouth plaza spawn is the one a new player starts on: HG_Spawn, never the ledge
	local origin = Vector3.new(4000, 0, 812)
	local town = workspace:FindFirstChild("HG_Wellmouth_G0")
	if town then
		local props = town:FindFirstChild("HG_Wellmouth_G9_Props")
		local spawn = props and props:FindFirstChild("HG_Spawn")
		if spawn and spawn:IsA("BasePart") then
			origin = spawn.Position
		end
	end
	local def = Cavern.TIERS[1]
	local placed = 0
	for i = 1, 3 do
		local angle = math.rad((i - 1) * 120 + 24)
		local radius = 13 + i
		local x = origin.X + math.cos(angle) * radius
		local z = origin.Z + math.sin(angle) * radius
		local params = RaycastParams.new()
		params.FilterDescendantsInstances = { holder }
		params.FilterType = Enum.RaycastFilterType.Exclude
		local hit = workspace:Raycast(Vector3.new(x, origin.Y + 80, z), Vector3.new(0, -160, 0), params)
		local ground = if hit and hit.Normal.Y > 0.55 then hit.Position else Vector3.new(x, origin.Y + 1, z)
		if hit ~= nil or ground.Y > -1000 then
			local seamModel = seam(holder, def, 200 + i, CFrame.new(ground + Vector3.new(0, 3.4, 0)))
			-- the whole seam box stays above the floor, and its root rock fills the gap down to the ground
			seamModel:SetAttribute("FloorY", ground.Y)
			part(seamModel, "Base rock", Vector3.new(5.4, 2, 5.4), CFrame.new(ground.X, ground.Y + 1, ground.Z), def.rock, def.rockMaterial, { CanCollide = false, CanQuery = false, CanTouch = false })
			-- the very first seam a player meets takes three hits, not four
			seamModel:SetAttribute("Hits", 3)
			seamModel.Name = "VillageOutcrop_" .. i
			seamModel:SetAttribute("Cavern", true)
			seamModel:SetAttribute("Surface", true)
			seamModel:SetAttribute("SeamTier", "village")
			seamModel.Parent = nodes
			local prompt = seamModel:FindFirstChildWhichIsA("ProximityPrompt")
			if prompt then
				prompt.Triggered:Connect(function(player: Player)
					MiningService._hit(player, seamModel)
				end)
			end
			placed += 1
		end
	end
	return placed
end

-- Our own timber bridge from the street over the rim to the mouth. Nothing of the Wellmouth is moved.
local function walkway(parent: Instance, x: number, zA: number, zB: number, y: number, width: number)
	local run = zB - zA
	local zc = (zA + zB) / 2
	part(parent, "Walkway deck", Vector3.new(width, 0.6, run), CFrame.new(x, y - 0.3, zc), PLANK, Enum.Material.WoodPlanks)
	for i = 0, math.floor(run / 3) do
		local z = zA + i * 3
		part(parent, "Walkway plank", Vector3.new(width, 0.18, 2.7), CFrame.new(x, y + 0.05, z), PLANK, Enum.Material.WoodPlanks)
	end
	for _, side in ipairs({ -1, 1 }) do
		local railX = x + side * (width / 2 - 0.3)
		if side == -1 then
			-- Walk-around pass: the west rail ran unbroken zA..zB and blocked the trail onto the deck
			-- at z 866. Leave a 4-stud opening on the west side so the trail joins the walkway.
			local gap = 4
			local half = (run - gap) / 2
			part(parent, "Walkway rail", Vector3.new(0.4, 0.4, half), CFrame.new(railX, y + 3.6, zA + half / 2), WOOD, Enum.Material.Wood)
			part(parent, "Walkway rail", Vector3.new(0.4, 0.4, half), CFrame.new(railX, y + 3.6, zB - half / 2), WOOD, Enum.Material.Wood)
		else
			part(parent, "Walkway rail", Vector3.new(0.4, 0.4, run), CFrame.new(railX, y + 3.6, zc), WOOD, Enum.Material.Wood)
		end
		for i = 0, math.floor(run / 4) do
			local z = zA + i * 4
			local inGap = side == -1 and z > zc - 2 and z < zc + 2
			if not inGap then
				part(parent, "Walkway post", Vector3.new(0.5, 3.8, 0.5), CFrame.new(railX, y + 1.9, z), WOOD, Enum.Material.Wood)
			end
		end
		-- beams under the deck, because the deck hangs past the rim
		part(parent, "Walkway beam", Vector3.new(0.6, 0.8, run), CFrame.new(x + side * (width / 2 - 1.2), y - 1, zc), WOOD, Enum.Material.Wood)
	end
	part(parent, "Walkway support", Vector3.new(width + 1, 1, 1), CFrame.new(x, y - 1.4, zB - 1), WOOD, Enum.Material.Wood)
end

-- One lamp rule per cluster. Every seam keeps exactly one PointLight, on its core, at the value its
-- tier row gives, so a player at 6 studs sees the cut face on any tier. Any other light inside a seam
-- is switched off. No part is made and nothing is deleted.
function Cavern.lightSeams(holder: Instance?): (number, number)
	local root = holder or workspace:FindFirstChild("VillageCavern")
	local byTier = {}
	for _, tier in ipairs(Cavern.TIERS) do
		byTier[tier.id] = tier
	end
	byTier.village = Cavern.TIERS[1]
	local list = {}
	for _, parent in ipairs({ root, workspace:FindFirstChild("BETA_Nodes") }) do
		if typeof(parent) == "Instance" then
			for _, d in ipairs(parent:GetDescendants()) do
				if d:IsA("Model") and d:GetAttribute("Cavern") then
					table.insert(list, d)
				end
			end
		end
	end
	local set, extras = 0, 0
	for _, m in ipairs(list) do
		local tier = byTier[tostring(m:GetAttribute("SeamTier"))] or Cavern.TIERS[1]
		local core = m:FindFirstChild("Core")
		local lamp = core and core:FindFirstChild("Glow")
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("PointLight") and d ~= lamp and d.Enabled then
				d.Enabled = false
				extras += 1
			end
		end
		-- Brightness pass 3: the seam crystal body itself is recoloured with its tier (the dark tier
		-- crystal was baked green 138,206,120 in the saved place while the lamp was already sage).
		for _, d in ipairs(m:GetDescendants()) do
			if d:IsA("BasePart") and (d.Name == "Core" or d.Name == "Crack glow" or string.sub(d.Name, 1, 5) == "Shard") then
				d.Color = tier.seamColor
			end
		end
		if lamp and lamp:IsA("PointLight") then
			lamp.Enabled = true
			lamp.Color = tier.seamColor
			lamp.Range = tier.glowRange
			lamp.Brightness = if m:GetAttribute("Spent") then 0.2 else tier.glowBrightness
			m:SetAttribute("LampBright", tier.glowBrightness)
			set += 1
		end
	end
	return set, extras
end

-- A lamp inside rock lights nothing and can never be reached, so it is taken out, not switched off.
-- The rule is the light itself, not a coordinate: a lamp with no floor under it for 60 studs and no
-- solid part within 9 studs of it is hanging in nothing, and the host goes. In the workings that is the
-- dead `HG_Town_G0.E_DescentStair.LanternPost` family - one at (3980.5, -105.5, 613.8) inside the stair
-- and one at (3980.1, -0.1, 697.8) in open air at the head of it. Every real lantern in the mine and the
-- vault has a floor or a beam within reach, so the rule leaves them alone.
function Cavern.clearBuriedLanterns(): number
	local gone = 0
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("PointLight") and d.Parent and d.Parent:IsA("BasePart") then
			local host = d.Parent :: BasePart
			local at = host.Position
			local inWorkings = at.X > 3900 and at.X < 4420 and at.Z > 580 and at.Z < 1200 and at.Y < 40
			if inWorkings then
				-- never count the lamp's own post as the floor under it
				params.FilterDescendantsInstances = { host }
				local floorHit = workspace:Raycast(at, Vector3.new(0, -60, 0), params)
				local invisible = host.Transparency >= 0.99
				local dark = (not d.Enabled) or d.Brightness <= 0
				if floorHit == nil or (invisible and dark) then
					host:Destroy()
					gone += 1
				end
			end
		end
	end
	return gone
end

-- Raycast the Wellmouth ledge, never a hardcoded height.
local function ledgeHeight(): number
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { workspace:FindFirstChild("VillageCavern") :: any }
	local hit = workspace:Raycast(Vector3.new(Cavern.ENTRY.X, 160, Cavern.ENTRY.Z), Vector3.new(0, -260, 0), params)
	return if hit then hit.Position.Y else Cavern.ENTRY.Y
end

local started = false

function Cavern.start()
	-- Map places have no BETA village. Skip the BETA paint, look, light, clutter and zone passes,
	-- and start only Guidance and TravelDoors (plus the Deep Well on the Lost Meridian Tide Vault).
	local mapInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
	local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
	if mapKey and mapKey:IsA("StringValue") and mapKey.Value ~= "BETA" then
		local started = {}
		for _, name in ipairs({ "Guidance", "TravelDoors", "MoodLight" }) do
			pcall(function()
				local mod = require(script.Parent:WaitForChild(name))
				if type(mod) == "table" and type(mod.start) == "function" then
					mod.start()
					table.insert(started, name)
				end
			end)
		end
		if mapKey.Value == "LostMeridian" then
			pcall(function()
				local DeepWell = require(script.Parent:WaitForChild("DeepWell"))
				DeepWell.PORTAL = Vector3.new(-22, -30.1, -171)
				DeepWell.start()
				table.insert(started, "DeepWell")
			end)
		end
		print(string.format("[VillageCavern] %s map place: BETA village build skipped; started %s", tostring(mapKey.Value), table.concat(started, ",")))
		return nil
	end
	if started then
		return
	end
	started = true
	local existing = workspace:FindFirstChild("VillageCavern")
	if existing then existing:Destroy() end
	-- Pass 3 round 9: saved wallet and bag counters reach the player before the first spawn and every
	-- spawn after it, not only after the first add or spend.
	pcall(function()
		local Wallet = require(script.Parent:WaitForChild("Wallet"))
		Wallet.start()
	end)
	-- Pass 4 loose end: bind Save.flush to server shutdown once, so refused saves retry before close.
	pcall(function()
		local Save = require(script.Parent:WaitForChild("Save"))
		if type(Save) == "table" and type(Save.bindShutdown) == "function" then
			Save.bindShutdown()
		end
	end)
	-- Pass 5 round 5: Landing rules (tiers, fall damage, death count and the health flash) start for
	-- every player here and everyone who joins after. Landing.start watches each character itself
	-- and is idempotent per player, so one hook is enough.
	if not landingHooked then
		local okLanding, Landing = pcall(function()
			return require(Shared:WaitForChild("Landing"))
		end)
		if okLanding and type(Landing) == "table" and type(Landing.start) == "function" then
			landingHooked = true
			local function watchLanding(player: Player)
				task.spawn(function()
					local ok, err = pcall(function()
						Landing.start(player)
					end)
					if not ok then
						warn("[Landing] start failed for " .. player.Name .. ": " .. tostring(err))
					end
				end)
			end
			for _, player in ipairs(Players:GetPlayers()) do
				watchLanding(player)
			end
			Players.PlayerAdded:Connect(watchLanding)
		else
			warn("[Landing] shared module did not load: " .. tostring(Landing))
		end
	end
	applyPalette()

	local ledgeY = ledgeHeight()
	local holder = Instance.new("Folder")
	holder.Name = "VillageCavern"
	holder:SetAttribute("EntryX", Cavern.ENTRY.X)
	holder:SetAttribute("EntryZ", Cavern.ENTRY.Z)
	holder:SetAttribute("LedgeY", ledgeY)
	holder:SetAttribute("TierCount", #Cavern.TIERS)
	holder:SetAttribute("ResetSeconds", Cavern.RESET_SECONDS)
	holder:SetAttribute("ResetAt", os.time() + Cavern.RESET_SECONDS)

	-- The mouth floor is the street's own height, 0.10 (raycast, never a guess). A floor at 3.00 was asked
	-- for, but the street under it is 0.00 and the whole mouth frame hangs over the lane: stone courses
	-- 7.45, banners 8.20, chipped lintel 9.90. At 3.00 the headroom under the lowest stone is 4.45, under the
	-- 7.3 rule. At 0.10 it is 7.35, and the deck meets the street with a 0.10 kerb, no stairs.
	local mouthY = ledgeY
	holder:SetAttribute("MouthY", mouthY)
	local mouthModel = buildMouth(holder, ledgeY, mouthY)
	mouthModel.Parent = holder
	-- one flat deck from the walkway to the first step, 11 long so it meets the deck at 871
	part(mouthModel, "Landing", Vector3.new(12, 0.8, 11), CFrame.new(Cavern.ENTRY.X, mouthY - 0.4, Cavern.ENTRY.Z + 3.5), STONE, Enum.Material.Cobblestone)
	-- Above the walk, under the chipped lintel: at y 5.90..7.30 it stood at head height over the mouth floor
	-- and a walk north stopped on it at z 872.77 (measured pass 132). Now 10.50..11.90, 7.50 of headroom.
	local mouthLamp = part(mouthModel, "Mouth lamp", Vector3.new(1.4, 1.4, 1.4), CFrame.new(Cavern.ENTRY.X, mouthY + 8.2, Cavern.ENTRY.Z + 3.5), Color3.fromRGB(185, 146, 96), Enum.Material.Glass)
	local ml = Instance.new("PointLight")
	ml.Range = 24 -- brightness pass 1: was 34
	ml.Brightness = 0.8 -- brightness pass 1: was 1.1
	ml.Color = Color3.fromRGB(185, 146, 96)
	ml.Shadows = false
	ml.Parent = mouthLamp
	walkway(holder, Cavern.ENTRY.X, Cavern.ENTRY.Z - 12, Cavern.ENTRY.Z - 1, mouthY, 10)

	local shaft = Instance.new("Model")
	shaft.Name = "CavernShaft"
	shaft.Parent = holder
	shaft:SetAttribute("TopY", ledgeY)
	shaft:SetAttribute("ShaftTop", Cavern.ENTRY - Vector3.new(0, Cavern.ENTRY.Y - ledgeY, 0))

	-- entry stair: 18 steps at 2.00 run from the mouth floor at (4360, 0.10, 881) to y -18.00 at z 917
	-- (1.01 rise), then 14 steps at 1.14 rise / 2.00 run to the timber floor at (4360, -34.00, 945).
	stairs(shaft, "Entry stair", Cavern.ENTRY.X, Cavern.ENTRY.Z + 9, mouthY, Cavern.ENTRY.Z + 45, -18, 12, STONE, Enum.Material.Cobblestone, false, 18)
	stairs(shaft, "Entry stair low", Cavern.ENTRY.X, Cavern.ENTRY.Z + 45, -18, Cavern.ENTRY.Z + 73, Cavern.TIERS[1].floor, 12, STONE, Enum.Material.Cobblestone, false, 14)
	for i = 2, #Cavern.TIERS do
		local above = Cavern.TIERS[i - 1]
		local tier = Cavern.TIERS[i]
		stairs(shaft, "Stair " .. tier.id, Cavern.ENTRY.X, above.z1 - 2, above.floor, tier.z0, tier.floor, 12, STONE, Enum.Material.Cobblestone, false)
	end

	-- Round 13: warm lanterns on the long stairs so no step is more than 22 studs from a light.
	for _, stop in ipairs({ { -40, 964 }, { -55, 979 }, { -70, 994 }, { -86, 1068 }, { -102, 1084 } }) do
		local lamp = part(shaft, "Shaft lantern", Vector3.new(0.8, 1.0, 0.8), CFrame.new(Cavern.ENTRY.X + 5.5, stop[1] + 5, stop[2]), Color3.fromRGB(185, 148, 92), Enum.Material.Glass)
		lamp.Anchored = true
		lamp.CanCollide = false
		lamp.CanQuery = false
		lamp.CanTouch = false
		lamp.CastShadow = false
		local glow = Instance.new("PointLight")
		glow.Name = "ShaftGlow"
		glow.Range = 22
		glow.Brightness = 0.9
		glow.Color = Color3.fromRGB(185, 148, 96)
		glow.Shadows = false
		glow.Parent = lamp
	end

	local cleared = clearBedrock()
	holder:SetAttribute("BedrockCleared", cleared)
	local opened = openMouth()
	holder:SetAttribute("MouthOpened", opened)

	-- Warm window glow at night: a small PointLight inside existing window panes only. No
	-- Wellmouth part is moved, resized, deleted or recoloured, and the count stays under 60.
	local function lightWindows(limit: number): number
		local windows = {}
		for _, d in ipairs(workspace:GetDescendants()) do
			if d:IsA("BasePart") and d.Name == "Window light" then
				table.insert(windows, d)
			end
		end
		table.sort(windows, function(a: BasePart, b: BasePart)
			return (a.Position - Cavern.ENTRY).Magnitude < (b.Position - Cavern.ENTRY).Magnitude
		end)
		local placed = 0
		for i = 1, math.min(limit, #windows) do
			local pane = windows[i]
			if #pane:GetChildren() == 0 then
				local light = Instance.new("PointLight")
				light.Name = "WindowGlow"
				light.Color = Color3.fromRGB(255, 186, 112)
				light.Range = 11
				light.Brightness = 0.55
				light.Shadows = false
				light.Parent = pane
				placed += 1
			end
		end
		return placed
	end
	local windowLights = lightWindows(54)
	holder:SetAttribute("WindowLights", windowLights)
	-- Round 7: this function builds the whole mine in one go. Without a yield the Studio boot thread
	-- hit its execution-time limit here and aborted Boot before VillageCavern or GirlCards could finish.
	-- Yield between the heavy stages so each resumption stays short and boot is deterministic.
	task.wait()

	local nodes = workspace:FindFirstChild("BETA_Nodes")
	local oldNodes = {}
	if nodes then
		for _, c in ipairs(nodes:GetChildren()) do
			oldNodes[c] = true
		end
	end
	local MiningService = require(script.Parent:WaitForChild("MiningService"))
	-- Start one regrow loop before the seams below are built; regrow reads the folder children each second.
	MiningService.start()
	local built = 0

	for _, tier in ipairs(Cavern.TIERS) do
		local model, spots = buildTier(holder, tier, ledgeY)
		task.wait()
		for i, cf in ipairs(spots) do
			local seamModel = seam(model, tier, i, cf)
			if nodes then
				seamModel.Parent = nodes
				built += 1
				local prompt = seamModel:FindFirstChildWhichIsA("ProximityPrompt")
				if prompt then
					prompt.Triggered:Connect(function(player: Player)
						MiningService._hit(player, seamModel)
					end)
				end
			end
		end
		local room = pocket(model, tier)
		if nodes then
			for _, seamModel in ipairs(room:GetChildren()) do
				if seamModel:IsA("Model") then
					seamModel.Parent = nodes
					built += 1
					local prompt = seamModel:FindFirstChildWhichIsA("ProximityPrompt")
					if prompt then
						prompt.Triggered:Connect(function(player: Player)
							MiningService._hit(player, seamModel)
						end)
					end
				end
			end
		end
		task.wait()
	end

	-- the rock spur the mine lives in: our walls, our rock, nothing of the Wellmouth
	local spur = Instance.new("Model")
	spur.Name = "RockSpur"
	local sx = Cavern.ENTRY.X
	local z0 = Cavern.ENTRY.Z - 6
	local z1 = Cavern.TIERS[#Cavern.TIERS].z1 + 14
	local zc = (z0 + z1) / 2
	local depth = 6 - (-160)
	-- half width follows the widest chamber plus its pocket room, so no room pokes out of the rock
	local spurHalf = 44
	for _, side in ipairs({ -1, 1 }) do
		part(spur, "Spur wall", Vector3.new(4, depth, z1 - z0), CFrame.new(sx + side * spurHalf, 6 - depth / 2, zc), Color3.fromRGB(104, 108, 112), Enum.Material.Slate)
	end
	part(spur, "Spur back", Vector3.new(spurHalf * 2 + 4, depth, 4), CFrame.new(sx, 6 - depth / 2, z1), Color3.fromRGB(104, 108, 112), Enum.Material.Slate)
	for _, side in ipairs({ -1, 1 }) do
		local seg = part(spur, "Spur face", Vector3.new(spurHalf - 12, 6, 4), CFrame.new(sx + side * (spurHalf / 2 + 4), 3, z0), Color3.fromRGB(104, 108, 112), Enum.Material.Slate)
		local mod = Instance.new("PathfindingModifier")
		mod.Label = "Wall"
		mod.PassThrough = false
		mod.Parent = seg
	end
	-- The lid over the mine. One hole is cut through it over the entry stair: x 4354..4366 (sx-6..sx+6),
	-- z 866..886, the full 2.4 thickness (5.80..8.20). The mouth floor is 0.10, so a head at 5.10 just clears
	-- the 5.80 lid, but the rule is 7.3: the hole gives open sky over the mouth and the first five steps.
	-- At z 886 the floor is -5.93 and the headroom under the lid is 11.73 studs.
	local holeHalf = 6
	local holeZ1 = z0 + 20
	local lidColour = Color3.fromRGB(104, 108, 112)
	local function lid(name: string, width: number, cx: number, zA: number, zB: number)
		local seg = part(spur, name, Vector3.new(width, 2.4, zB - zA), CFrame.new(cx, 7, (zA + zB) / 2), lidColour, Enum.Material.Slate)
		local mod = Instance.new("PathfindingModifier")
		mod.Label = "Wall"
		mod.PassThrough = false
		mod.Parent = seg
		return seg
	end
	local sideWidth = spurHalf + 2 - holeHalf
	lid("Spur top left", sideWidth, sx - holeHalf - sideWidth / 2, z0, z1)
	lid("Spur top right", sideWidth, sx + holeHalf + sideWidth / 2, z0, z1)
	lid("Spur top north", holeHalf * 2, sx, holeZ1, z1)
	holder:SetAttribute("LidHole", Vector3.new(holeHalf * 2, 2.4, holeZ1 - z0))
	for i = 1, 8 do
		local boulder = Instance.new("Part")
		boulder.Shape = Enum.PartType.Ball
		boulder.Size = Vector3.new(rng:NextNumber(4, 8), rng:NextNumber(4, 8), rng:NextNumber(4, 8))
		boulder.CFrame = CFrame.new(sx + rng:NextNumber(-38, 38), -5, z0 - rng:NextNumber(1, 5))
		boulder.Color = Color3.fromRGB(96, 100, 104)
		boulder.Material = Enum.Material.Rock
		boulder.Anchored = true
		boulder.Parent = spur
	end
	for i = 1, 6 do
		local w = rng:NextNumber(6, 14)
		local d = rng:NextNumber(4, 8)
		local mx = sx + rng:NextNumber(-38, 38)
		local mz = z0 + rng:NextNumber(2, 40)
		-- no moss floating over the cut: push any patch that reaches the lane past the hole
		if math.abs(mx - sx) - w / 2 < holeHalf and mz < holeZ1 + 3 then
			mz = holeZ1 + 3 + (mz - z0)
		end
		part(spur, "Moss", Vector3.new(w, 0.6, d), CFrame.new(mx, 8.2, mz), Color3.fromRGB(90, 130, 70), Enum.Material.Grass)
	end
	spur.Parent = holder
	task.wait()

	if nodes then
		built += surfaceSeams(holder, nodes, MiningService)
	end

	holder.Parent = workspace
	holder:SetAttribute("SeamCount", built)
	holder:SetAttribute("LedgeY", ledgeY)
	task.wait()

	-- Shards. Every break pays once, on the server, through DeepWell. The client only counts
	-- what the server already gave it.
	local DeepWell = nil
	pcall(function()
		DeepWell = require(script.Parent:WaitForChild("DeepWell"))
	end)
	if DeepWell then
		DeepWell.start()
		-- MiningService awards the player who actually completed the seam.
	end
	-- Tall beams over the mine mouth and the well, plus a quest marker at the spawn: the doors are
	-- 366 studs away, so the player needs something to see from the plaza.
	do
		local beacon = Instance.new("Model")
		beacon.Name = "Wayfinding"
		-- These are the two sighting beams the spawn board points at: "Beam mine" (violet, the mine) and
		-- "Beam well" (turquoise, the deep well). At 0.15 transparency with a 1.2 light and a solid neon cap
		-- they blew out to a white bar over the spawn deck in the owner's frame, so they are turned down to
		-- read as light: 0.62 see-through, a 0.5 light, and a cap that glows instead of a slab.
					local function beam(name: string, x: number, y: number, z: number, colour: Color3)
			local pillar = part(beacon, name, Vector3.new(4.2, 170, 4.2), CFrame.new(x, y + 80, z), colour, Enum.Material.SmoothPlastic, { Transparency = 0.62, CanCollide = false })
			local glow = Instance.new("PointLight")
			glow.Range = 28
			glow.Brightness = 0.5
			glow.Color = colour
			glow.Parent = pillar
			local cap = part(beacon, name .. " cap", Vector3.new(7, 7, 7), CFrame.new(x, y + 168, z), colour, Enum.Material.Glass, { Transparency = 0.70, CanCollide = false })
			-- the sun washes the neon beam out, so the name is written on it too
			local label = Instance.new("BillboardGui")
			label.Size = UDim2.fromOffset(320, 90)
			label.StudsOffset = Vector3.new(0, 8, 0)
			label.AlwaysOnTop = false
			label.MaxDistance = 1200
			label.Parent = cap
			local text = Instance.new("TextLabel")
			text.Size = UDim2.fromScale(1, 1)
			text.BackgroundTransparency = 1
			text.Font = Enum.Font.GothamBlack
			text.TextScaled = true
			text.TextColor3 = Color3.fromRGB(255, 250, 240)
			text.TextStrokeTransparency = 0.2
			text.Text = (name:gsub("Beam ", "")):upper()
			text.Parent = label
			local capLight = Instance.new("PointLight")
			capLight.Range = 28
			capLight.Brightness = 0.6
			capLight.Color = colour
			capLight.Parent = cap
			return pillar
		end
		beam("Beam mine", Cavern.ENTRY.X, ledgeY, Cavern.ENTRY.Z, Color3.fromRGB(128, 52, 214))
		beam("Beam well", 4195, 3, 782, Color3.fromRGB(14, 146, 168))
		-- the first quest marker, on the plaza spawn
		local townSpawn = workspace:FindFirstChild("HG_Wellmouth_G0")
		local props = townSpawn and townSpawn:FindFirstChild("HG_Wellmouth_G9_Props")
		local sp = props and props:FindFirstChild("HG_Spawn")
		local spawn = if sp and sp:IsA("BasePart") then sp else nil
		local spawnX = if spawn then spawn.Position.X else 4000
		local sy = if spawn then spawn.Position.Y else 0
		local sz = if spawn then spawn.Position.Z else 812
		local board = part(beacon, "Quest marker", Vector3.new(11, 4.4, 0.4), CFrame.new(spawnX, sy + 9.5, sz - 4), Color3.fromRGB(160, 152, 136), Enum.Material.SmoothPlastic, { CanCollide = false })
		for _, face in ipairs({ Enum.NormalId.Back, Enum.NormalId.Front }) do
			local gui = Instance.new("SurfaceGui")
			gui.Name = "QuestText"
			gui.Face = face
			gui.CanvasSize = Vector2.new(550, 220)
			gui.Parent = board
			local title = Instance.new("TextLabel")
			title.Size = UDim2.fromScale(1, 0.42)
			title.BackgroundTransparency = 1
			title.Font = Enum.Font.GothamBlack
			title.TextScaled = true
			title.TextColor3 = Color3.fromRGB(40, 34, 30)
			title.Text = "FOLLOW THE BEAMS"
			title.Parent = gui
			local line = Instance.new("TextLabel")
			line.Position = UDim2.fromScale(0, 0.44)
			line.Size = UDim2.fromScale(1, 0.5)
			line.BackgroundTransparency = 1
			line.Font = Enum.Font.GothamBold
			line.TextScaled = true
			line.TextColor3 = Color3.fromRGB(120, 86, 160)
			line.Text = "VIOLET: MINE    TURQUOISE: DEEP WELL"
			line.Parent = gui
		end
		part(beacon, "Quest post", Vector3.new(0.7, 8, 0.7), CFrame.new(spawnX, sy + 4, sz - 4), Color3.fromRGB(180, 140, 84), Enum.Material.WoodPlanks, { CanCollide = false })
		beacon.Parent = holder
	end

	-- The toy look pass runs last, so our mine, portal, girls and seams exist and are skipped.
	task.wait()
	pcall(function()
		local ToyPalette = require(script.Parent:WaitForChild("ToyPalette"))
		ToyPalette.apply()
		print("[ToyPalette] interactable rims=" .. tostring(ToyPalette.rimInteractables()))
	end)
	task.wait()
	pcall(function()
		local MineLife = require(script.Parent:WaitForChild("MineLife"))
		MineLife.start(Cavern, nodes)
		-- Pass 109/111: every player tool is a real Tool, and ToolOwn is the only owner of them.
		local ok, err = pcall(function()
			local ToolOwn = require(script.Parent:WaitForChild("ToolOwn"))
			ToolOwn.start()
		end)
		if not ok then
			print("[ToolOwn] did not start: " .. tostring(err))
		end
		local okUse, errUse = pcall(function()
			local ToolUse = require(script.Parent:WaitForChild("ToolUse"))
			ToolUse.start()
		end)
		if not okUse then
			print("[ToolUse] did not start: " .. tostring(errUse))
		end
	end)
	task.wait()
	pcall(function()
		local BibleSweep = require(script.Parent:WaitForChild("BibleSweep"))
		BibleSweep.start()
		pcall(function()
			local TownFolk = require(script.Parent:WaitForChild("TownFolk"))
			TownFolk.start()
		end)
	end)
	-- Guidance runs last: it needs the Wellmouth people and the quest board to hang its prompts on.
	task.wait()
	pcall(function()
		local Guidance = require(script.Parent:WaitForChild("Guidance"))
		Guidance.start()
	end)
	task.wait()
	pcall(function()
		local SeamRush = require(script.Parent:WaitForChild("SeamRush"))
					SeamRush.start(Cavern)
	end)
	task.wait()
	pcall(function()
		local Claim = require(script.Parent:WaitForChild("Claim"))
		Claim.start()
	end)
	task.wait()
	pcall(function()
		local GirlGear = require(script.Parent:WaitForChild("GirlGear"))
		GirlGear.start()
	end)
	task.wait()
	pcall(function()
		local CuttingHouse = require(script.Parent:WaitForChild("CuttingHouse"))
		CuttingHouse.start()
	end)
	-- pass 60: the shapes. Gnarled trees, slab rock, ridge and brace detail, then an audit.
	task.wait()
	pcall(function()
		local RusticForms = require(script.Parent:WaitForChild("RusticForms"))
		RusticForms.start()
	end)
	-- pass 62: the last default balls, then the Great Tree climb
	task.wait()
	pcall(function()
		local RusticShapes = require(script.Parent:WaitForChild("RusticShapes"))
		RusticShapes.start()
	end)
	task.wait()
	pcall(function()
		local GreatTreeRoute = require(script.Parent:WaitForChild("GreatTreeRoute"))
		GreatTreeRoute.start()
	end)
	-- pass 63: the last stragglers, the climb joins, then the light rig
	task.wait()
	pcall(function()
		local RusticFinish = require(script.Parent:WaitForChild("RusticFinish"))
		RusticFinish.start()
	end)
	task.wait()
	pcall(function()
		local CreatureShells = require(script.Parent:WaitForChild("CreatureShells"))
		CreatureShells.start()
		local CreatureLife = require(script.Parent:WaitForChild("CreatureLife"))
		CreatureLife.start()
	end)
	task.wait()
	-- Pass 146: the map ore nodes (W02, W03) and the one talk box. OreNodes adopts a map's six graded nodes
	-- and gives each its letter; in BETA there is no such folder and it says so.
	pcall(function()
		local OreNodes = require(script.Parent:WaitForChild("OreNodes"))
		workspace:SetAttribute("HG_OreReport", #OreNodes.start())
	end)
	task.wait()
	pcall(function()
		local NpcTalk = require(script.Parent:WaitForChild("NpcTalk"))
		NpcTalk.start()
	end)
	task.wait()
	pcall(function()
		local CastRigs = require(script.Parent:WaitForChild("CastRigs"))
		CastRigs.start()
	end)
	task.wait()
	pcall(function()
		local VaultDress = require(script.Parent:WaitForChild("VaultDress"))
		VaultDress.start()
	end)
	task.wait()
	pcall(function()
		local VaultSurfaces = require(script.Parent:WaitForChild("VaultSurfaces"))
		VaultSurfaces.start()
	end)
	task.wait()
	pcall(function()
		local VaultFix = require(script.Parent:WaitForChild("VaultFix"))
		VaultFix.start()
	end)
	task.wait()
	pcall(function()
		local FindGround = require(script.Parent:WaitForChild("FindGround"))
		FindGround.start()
	end)
	task.wait()
	pcall(function()
		local MineMap = require(script.Parent:WaitForChild("MineMap"))
		MineMap.start()
	end)
	task.wait()
	pcall(function()
		local Clutter = require(script.Parent:WaitForChild("Clutter"))
		Clutter.start()
	end)
	task.wait()
	pcall(function()
		local AreaLight = require(script.Parent:WaitForChild("AreaLight"))
		AreaLight.start()
	end)
	-- pass 119: the two travel doors by the quest board. They only read Save and TeleportService.
	task.wait()
	pcall(function()
		local TravelDoors = require(script.Parent:WaitForChild("TravelDoors"))
		TravelDoors.start()
	end)
	-- walk-around pass 3: Ring Gate of the Deep prompts (surface <-> Gloaming Reach).
	task.wait()
	pcall(function()
		local DeepGates = require(script.Parent:WaitForChild("DeepGates"))
		DeepGates.start()
	end)
	-- pass 59: the gem girls are cards now.
	task.wait()
	pcall(function()
		local GirlCards = require(script.Parent:WaitForChild("GirlCards"))
		GirlCards.start()
	end)
	-- pass 148: the ultimates. The contract lives in Shared/Ultimate; this carries it out, after the cards
	-- so the active girl's family is already known.
	task.wait()
	pcall(function()
		local GirlUltimate = require(script.Parent:WaitForChild("GirlUltimate"))
		GirlUltimate.start()
	end)
	-- pass 58: the whole map. Four batches, after the look so the town is already in the palette.
	task.wait()
	pcall(function()
		local WorldPaint = require(script.Parent:WaitForChild("WorldPaint"))
		WorldPaint.start()
	end)
	-- pass 57: the cast. The folk and the creatures get the palette and a second motion.
	task.wait()
	pcall(function()
		local TownDresser = require(script.Parent:WaitForChild("TownDresser"))
		TownDresser.start()
	end)
	task.wait()
	pcall(function()
		local CreatureSkin = require(script.Parent:WaitForChild("CreatureSkin"))
		CreatureSkin.start()
	end)
	-- pass 55: the look. Runs last so it paints and lights the finished town.
	task.wait()
	pcall(function()
		local RusticLook = require(script.Parent:WaitForChild("RusticLook"))
		RusticLook.start()
		-- pass 63: the look pass sets its own dusk values, so the area rig is applied again after it
		local okLight, AreaLight = pcall(function()
			return require(script.Parent:WaitForChild("AreaLight"))
		end)
		if okLight then
			AreaLight.start()
			print("[Light] reapplied after the look pass, the rig owns the baseline")
		end
	end)
	-- pass 17: the mood pass. Caps every map light and tones every white surface; gems, shards and
	-- effects keep their glow. Runs after the look pass so it sees the finished town.
	task.wait()
	pcall(function()
		local MoodLight = require(script.Parent:WaitForChild("MoodLight"))
		MoodLight.start()
	end)
	-- Pass 17: the seam break faces stay matte stone; the tier's core and crack lines carry the glow.
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and d.Name == "Cut face" and d.Parent and d.Parent:GetAttribute("Cavern") then
			d.Material = Enum.Material.Slate
			local tint = d.Parent:GetAttribute("FaceTint")
			if typeof(tint) == "Color3" then
				d.Color = tint
			end
		end
	end
	-- The lamp rule runs once the whole mine stands, then again after the passes that walk it later.
	local lamps, extras = Cavern.lightSeams(holder)
	local buried = Cavern.clearBuriedLanterns()
	print(string.format("[Cavern] seam lamps: %d set by the tier rule, %d extra lights off, %d buried lanterns taken out", lamps, extras, buried))
	task.delay(12, function()
		if holder.Parent then
			local again, more = Cavern.lightSeams(holder)
			if more > 0 then
				print(string.format("[Cavern] seam lamps again after the late passes: %d set, %d extras off", again, more))
			end
		end
	end)
	-- the air of the mine: dust, settle and hum, driven by one loop
	pcall(function()
		local MineAir = require(script.Parent:WaitForChild("MineAir"))
		MineAir.start()
	end)
	-- Pass 135: the dark zones. One fixed preset per zone, applied by the server only while a player is inside.
	local okZone, errZone = pcall(function()
		local ZoneLight = require(script.Parent:WaitForChild("ZoneLight"))
		ZoneLight.start()
	end)
	if not okZone then
		print("[VillageCavern] ZoneLight did not start: " .. tostring(errZone))
	end
	-- Round 7: Boot clears the old BETA_Nodes children right after this function returns.
	-- Hold the new seam models outside the folder for that cleanup, then put them back.
	if nodes then
		local stash = Instance.new("Folder")
		stash.Name = "SeamStash"
		stash.Parent = holder
		for _, c in ipairs(nodes:GetChildren()) do
			if not oldNodes[c] then
				c.Parent = stash
			end
		end
		task.defer(function()
			if nodes and nodes.Parent then
				for _, c in ipairs(stash:GetChildren()) do
					c.Parent = nodes
				end
			end
			if stash.Parent then
				stash:Destroy()
			end
		end)
	end
	print(string.format("[VillageCavern] tiers=%d seams=%d ledgeY=%.1f", #Cavern.TIERS, built, ledgeY))
	return holder
end

-- Widen the pocket: lift the wall and brighten its seams for everyone.
function Cavern.open_pocket(holder: Instance, tierId: string): boolean
	if typeof(holder) ~= "Instance" or type(tierId) ~= "string" then
		return false
	end
	local tierModel = holder:FindFirstChild("Tier_" .. tierId)
	local room = tierModel and tierModel:FindFirstChild("Pocket_" .. tierId)
	if not room or room:GetAttribute("PocketClosed") == false then
		return false
	end
	room:SetAttribute("PocketClosed", false)
	local wall = room:FindFirstChild("PocketWall")
	if wall and wall:IsA("BasePart") then
		wall.Transparency = 1
		wall.CanCollide = false
		wall.CastShadow = false
	end
	for _, child in ipairs(room:GetChildren()) do
		local glow = child:FindFirstChild("Core")
		local light = glow and glow:FindFirstChild("Glow")
		if light and light:IsA("PointLight") then
			light.Range = math.max(light.Range, 30)
			light.Brightness = math.max(light.Brightness, 1.3)
		end
	end
	return true
end

local function setSpent(model: Instance, spent: boolean)
	model:SetAttribute("Spent", spent)
	for _, child in ipairs(model:GetChildren()) do
		if child:IsA("BasePart") and child.Name ~= "Core" and child.Name ~= "Cut face" and child.Name ~= "Crack glow" then
			child.Transparency = if spent then 0.8 else if child.Name:find("Shard") then 0.2 else 0.05
			child.CanCollide = false
		end
	end
	-- The cut face is the break face: pale while the seam holds, the tier's own rock once it breaks.
	local face = model:FindFirstChild("Cut face")
	if face and face:IsA("BasePart") then
					local tint = if spent then (model:GetAttribute("BreakTint") :: Color3?) else (model:GetAttribute("FaceTint") :: Color3?)
			face.Color = tint or face.Color
		face.Transparency = if spent then 0.3 else 0
	end
	for _, child in ipairs(model:GetChildren()) do
		if child:IsA("BasePart") and child.Name == "Crack glow" then
			child.Transparency = if spent then 0.9 else 0.12
		end
	end
	for _, child in ipairs(model:GetChildren()) do
		if child:IsA("BasePart") and child.Name == "Core" then
			child.Transparency = if spent then 0.85 else 0.1
		end
	end
	local light = model:FindFirstChild("Core") and (model:FindFirstChild("Core") :: BasePart):FindFirstChild("Glow")
	if light and light:IsA("PointLight") then
		local base = model:GetAttribute("LampBright")
		light.Brightness = if spent then 0.2 elseif type(base) == "number" then base else math.max(light.Brightness, 1)
	end
	local prompt = model:FindFirstChildWhichIsA("ProximityPrompt")
	if prompt then
		prompt.Enabled = not spent
		prompt.ActionText = if spent then "Spent" else "Mine"
	end
end

-- Put every seam back. Returns how many seam models were restored.
function Cavern.reset(holder: Instance): number
	if typeof(holder) ~= "Instance" then
		return 0
	end
	local restored = 0
	local folder = workspace:FindFirstChild("BETA_Nodes")
	local list: { Instance } = {}
	if folder then
		for _, child in ipairs(folder:GetChildren()) do
			table.insert(list, child)
		end
	end
	for _, child in ipairs(list) do
		if child:GetAttribute("Cavern") then
			setSpent(child, false)
			restored += 1
		end
	end
	for _, tier in ipairs(Cavern.TIERS) do
		local model = holder:FindFirstChild("Tier_" .. tier.id)
		local room = model and model:FindFirstChild("Pocket_" .. tier.id)
		if room then
			room:SetAttribute("PocketClosed", true)
			local wall = room:FindFirstChild("PocketWall")
			if wall and wall:IsA("BasePart") then
				wall.Transparency = 0
				wall.CanCollide = true
			end
		end
	end
	holder:SetAttribute("ResetAt", os.time() + Cavern.RESET_SECONDS)
	return restored
end

function Cavern.tier(id: string): Tier?
	for _, tier in ipairs(Cavern.TIERS) do
		if tier.id == id then
			return tier
		end
	end
	return nil
end

return Cavern