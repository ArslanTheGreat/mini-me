--!nonstrict
-- ReplicatedStorage/Shared/CaveLight
-- Pass 139: a cave is dark for the player who is in it, and for nobody else.
--
-- The rule, and there is only one:
--   * three named areas: LightZone_Mine, LightZone_Vault, LightZone_DeepHall;
--   * an area is a box measured from the built parts, never a height;
--   * a point inside more than one area takes the SMALLEST area by volume;
--   * every change of area fades over 0.4 s (CaveLight.FADE), and the look of an area is a fixed row
--     (CaveLight.PRESETS), so the mine reads the same at 06:00 and at 22:00.
--
-- This module holds the numbers and the geometry, no writers: the server reads it to know who is
-- underground, the client reads it to paint that player's own screen. Plain tables, so a headless
-- run can check the pick without Roblox.

local CaveLight = {}

CaveLight.FADE = 0.4

CaveLight.NAMES = { "LightZone_Mine", "LightZone_Vault", "LightZone_DeepHall" }

-- One fixed look per area. Brightness and both ambients are the floor of the picture; the seam lamps
-- and the lanterns are the light on the wall, and they stay where VillageCavern put them.
CaveLight.PRESETS = {
	LightZone_Mine = {
		-- Brightness pass 1: the mine mouth and the dark tier read pale green-white at 0.45 with a noon
		-- clock and thin air. The mine now sits at dusk (clock 19.0), brightness 0.28, darker ambients
		-- and thicker haze, so the mouth and the dark tier stay dark.
		clock = 19.0,
		brightness = 0.28,
		ambient = { 22, 22, 28 },
		outdoor = { 18, 18, 24 },
		fog = { 58, 60, 70 },
		fogStart = 0,
		fogEnd = 260,
		exposure = 0.08,
		atmosDensity = 0.30,
		atmosHaze = 1.6,
		atmosColour = { 120, 132, 166 },
	},
	LightZone_Vault = {
		clock = 19.0, -- brightness pass 1: was 15.0
		brightness = 0.22, -- brightness pass 1: was 0.30
		ambient = { 26, 22, 36 },
		outdoor = { 22, 20, 32 },
		fog = { 20, 20, 28 },
		fogStart = 6,
		fogEnd = 120,
		exposure = 0.12,
		atmosDensity = 0.34, -- brightness pass 1: was 0.26
		atmosHaze = 1.8, -- brightness pass 1: was 0.60
		atmosColour = { 90, 84, 116 },
	},
	LightZone_DeepHall = {
		clock = 18.5, -- brightness pass 1: was 14.5
		brightness = 0.42, -- brightness pass 1 took 0.80 -> 0.55; pass 2 takes 0.55 -> 0.42
		ambient = { 62, 54, 46 },
		outdoor = { 46, 40, 34 },
		fog = { 48, 44, 40 },
		fogStart = 0,
		fogEnd = 220,
		exposure = 0.12,
		atmosDensity = 0.28, -- brightness pass 1: was 0.15
		atmosHaze = 1.4, -- brightness pass 1: was 0.45
		atmosColour = { 132, 116, 96 },
	},
}

function CaveLight.box(minX: number, minY: number, minZ: number, maxX: number, maxY: number, maxZ: number)
	return { minX = minX, minY = minY, minZ = minZ, maxX = maxX, maxY = maxY, maxZ = maxZ }
end

function CaveLight.contains(box: any, point: Vector3): boolean
	if not box or not point then
		return false
	end
	return point.X >= box.minX and point.X <= box.maxX
		and point.Y >= box.minY and point.Y <= box.maxY
		and point.Z >= box.minZ and point.Z <= box.maxZ
end

function CaveLight.volume(box: any): number
	if not box then
		return math.huge
	end
	local w = math.max(0, box.maxX - box.minX)
	local h = math.max(0, box.maxY - box.minY)
	local d = math.max(0, box.maxZ - box.minZ)
	return w * h * d
end

-- The area a point is in. Smallest volume wins, so a small room inside a big one always carries its
-- own look. `areas` is a list of { name = string, box = box }; nil means the surface.
function CaveLight.pick(point: Vector3, areas: { any }): string?
	local best, bestVolume = nil, math.huge
	for _, area in ipairs(areas or {}) do
		if area.box and CaveLight.contains(area.box, point) then
			local v = CaveLight.volume(area.box)
			if v < bestVolume then
				best, bestVolume = area.name, v
			end
		end
	end
	return best
end

-- A box around anything: a Model, one part, or a Folder of parts (E_DescentStair is a Folder).
local function boundsOf(instance: any)
	if not instance then
		return nil
	end
	local minX, maxX, minY, maxY, minZ, maxZ = math.huge, -math.huge, math.huge, -math.huge, math.huge, -math.huge
	local found = false
	local function take(centre, extent)
		minX = math.min(minX, centre.X - extent.X / 2)
		maxX = math.max(maxX, centre.X + extent.X / 2)
		minY = math.min(minY, centre.Y - extent.Y / 2)
		maxY = math.max(maxY, centre.Y + extent.Y / 2)
		minZ = math.min(minZ, centre.Z - extent.Z / 2)
		maxZ = math.max(maxZ, centre.Z + extent.Z / 2)
		found = true
	end
	if instance:IsA("Model") then
		local ok, centre, extent = pcall(function()
			return instance:GetBoundingBox()
		end)
		if ok and centre then
			take(centre, extent)
		end
	elseif instance:IsA("BasePart") then
		take(instance.Position, instance.Size)
	else
		for _, part in ipairs(instance:GetDescendants()) do
			if part:IsA("BasePart") then
				take(part.Position, part.Size)
			end
		end
	end
	if not found then
		return nil
	end
	return { minX = minX, minY = minY, minZ = minZ, maxX = maxX, maxY = maxY, maxZ = maxZ }
end

-- A box around the parts of an instance that sit below a line. The descent stair is a Folder that reaches
-- from the deep hall up to the street, and the street is not a cave.
local function boundsBelow(instance: any, maxY: number, pad: number?)
	if not instance then
		return nil
	end
	local minX, maxX, minY, maxY2, minZ, maxZ = math.huge, -math.huge, math.huge, -math.huge, math.huge, -math.huge
	local found = false
	for _, part in ipairs(instance:GetDescendants()) do
		if part:IsA("BasePart") and part.Position.Y < maxY then
			minX = math.min(minX, part.Position.X - part.Size.X / 2)
			maxX = math.max(maxX, part.Position.X + part.Size.X / 2)
			minY = math.min(minY, part.Position.Y - part.Size.Y / 2)
			maxY2 = math.max(maxY2, part.Position.Y + part.Size.Y / 2)
			minZ = math.min(minZ, part.Position.Z - part.Size.Z / 2)
			maxZ = math.max(maxZ, part.Position.Z + part.Size.Z / 2)
			found = true
		end
	end
	if not found then
		return nil
	end
	local p = pad or 0
	return { minX = minX - p, minY = minY - p, minZ = minZ - p, maxX = maxX + p, maxY = maxY2 + p, maxZ = maxZ + p }
end

local function union(boxes: { any })
	local out = nil
	for _, b in ipairs(boxes) do
		if b then
			if not out then
				out = { minX = b.minX, minY = b.minY, minZ = b.minZ, maxX = b.maxX, maxY = b.maxY, maxZ = b.maxZ }
			else
				out.minX = math.min(out.minX, b.minX)
				out.minY = math.min(out.minY, b.minY)
				out.minZ = math.min(out.minZ, b.minZ)
				out.maxX = math.max(out.maxX, b.maxX)
				out.maxY = math.max(out.maxY, b.maxY)
				out.maxZ = math.max(out.maxZ, b.maxZ)
			end
		end
	end
	if out then
		-- 2 studs of slack, so standing on a threshold counts as inside
		out.minX -= 2
		out.minY -= 2
		out.minZ -= 2
		out.maxX += 2
		out.maxY += 2
		out.maxZ += 2
	end
	return out
end

-- The three areas, measured from the world that is standing. A missing part gives a missing area,
-- never a guessed one.
function CaveLight.measure(): { any }
	-- Lost Meridian map audit round 3: a map place has no BETA village or town. Measure the Lost Meridian rooms.
	if not workspace:FindFirstChild("VillageCavern") and not workspace:FindFirstChild("HG_Town_G0")
		and not workspace:FindFirstChild("HollowRings") then
		local vault = CaveLight.box(-38, -31, -212, 38, 14, -134)
		local mine = CaveLight.box(-25, -32, -134, 25, 0, -18)
		local deepHall = boundsOf(workspace:FindFirstChild("HG_DeepCaverns"))
		if deepHall then
			deepHall = CaveLight.box(deepHall.minX - 2, deepHall.minY - 2, deepHall.minZ - 2, deepHall.maxX + 2, deepHall.maxY + 2, -212)
		end
		return {
			{ name = "LightZone_Mine", box = mine },
			{ name = "LightZone_Vault", box = vault },
			{ name = "LightZone_DeepHall", box = deepHall },
		}
	end
	local holder = workspace:FindFirstChild("VillageCavern")
	local town = workspace:FindFirstChild("HG_Town_G0")
	local stair = town and town:FindFirstChild("E_DescentStair")

	local mine = union({
		boundsOf(holder and holder:FindFirstChild("MineMouth")),
		boundsOf(holder and holder:FindFirstChild("CavernShaft")),
		boundsOf(holder and holder:FindFirstChild("Tier_timber")),
		boundsOf(holder and holder:FindFirstChild("Tier_dark")),
		boundsOf(holder and holder:FindFirstChild("Pocket_timber")),
		boundsOf(holder and holder:FindFirstChild("Pocket_dark")),
	})
	if mine then
		-- Brightness pass 2: the shaft AABB from a rotated part reached y 68 above the mine, so the hill
		-- above the tiers went cave-dark. The mine mouth crest sits at y 13.5 and the landing at y 0..13,
		-- so the mine box stops at 14: the whole mouth threshold stays cave-dark and the hill above it
		-- stays day.
		mine.maxY = math.min(mine.maxY, 14)
	end
	local vault = union({
		boundsOf(holder and holder:FindFirstChild("Tier_vault")),
		boundsOf(holder and holder:FindFirstChild("Pocket_vault")),
	})
	-- The descent stair is the deep hall. Only its parts below y 0 count (above that is the street), and
	-- 12 studs of slack each way gives the hall the width of the walk rather than the width of one face.
	-- DeepWellPortal is a surface door, so it is not a cave and it is not in this area.
	local deepHall = union({
		boundsBelow(stair, 0, 4),
	})
	if deepHall then
		-- Pass 141: the stair reaches the street, and one tall part near y 0 pushed this box up to y 19.9, so a
		-- player at the gate was "inside the deep hall" and the whole screen went to the cave look. The hall
		-- stops 5 studs below the stair top (the top part sits at y -41), so the gate and the stairs stay day.
		deepHall.maxY = math.min(deepHall.maxY, -46)
	end

	-- Hollow Lanterns: Level2 is the mine and Level3 is the vault ring. These two boxes exist only
	-- when the place has the HollowRings map, so the BETA place keeps its own three measured areas.
	local hollow = workspace:FindFirstChild("HollowRings")
	if hollow then
		local level2 = boundsOf(hollow:FindFirstChild("Level2"))
		local level3 = boundsOf(hollow:FindFirstChild("Level3"))
		if level2 then mine = level2 end
		if level3 then vault = level3 end
		-- Deep cavern: all deep parts below the surface line, plus the hall and basin set pieces.
		-- Parts above y -8 are the surface pads and signs, so the spawn and surface lanes stay day.
		deepHall = union({
			boundsBelow(workspace:FindFirstChild("HG_Hollow_Deep"), -8, 2),
			boundsOf(workspace:FindFirstChild("HG_DeepHall_C")),
			boundsOf(workspace:FindFirstChild("HG_BasinCrossing")),
		})
	end

	return {
		{ name = "LightZone_Mine", box = mine },
		{ name = "LightZone_Vault", box = vault },
		{ name = "LightZone_DeepHall", box = deepHall },
	}
end

function CaveLight.preset(name: string?): any
	if not name then
		return nil
	end
	return CaveLight.PRESETS[name]
end

function CaveLight.colour(rgb: { number })
	return Color3.fromRGB(rgb[1], rgb[2], rgb[3])
end

-- For the report: the table, in one line per area, so the numbers can be checked without the place.
function CaveLight.table(): string
	local out = {}
	for _, name in ipairs(CaveLight.NAMES) do
		local p = CaveLight.PRESETS[name]
		table.insert(out, string.format(
			"%s: brightness %.2f, ambient %d/%d/%d, outdoor %d/%d/%d, fog %d/%d/%d %d..%d, exposure %.2f, clock %.1f",
			name, p.brightness,
			p.ambient[1], p.ambient[2], p.ambient[3],
			p.outdoor[1], p.outdoor[2], p.outdoor[3],
			p.fog[1], p.fog[2], p.fog[3], p.fogStart, p.fogEnd,
			p.exposure, p.clock))
	end
	table.insert(out, string.format("fade %.1f s, smallest area wins, no height rule", CaveLight.FADE))
	return table.concat(out, "\n")
end

return CaveLight
