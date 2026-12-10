--!strict
-- Ground dressing for Crown Isle and the archipelago.
--
-- Every part this module makes is flat, anchored and non-colliding, so it can never
-- block a walk, a hit or a raycast: it only lifts colour off the ground. That is what
-- turns one flat disc of grass into grass with tone variation, worn dirt and a soft
-- edge into the beach. Nothing here is saved, scored or networked, and it adds no
-- reward logic, so the existing mining authority is untouched.
--
-- Cost is kept low on purpose: flat cylinders and thin rim boxes only, with shadows
-- off, so a mobile client sees a handful of extra draw calls per island.

local TAU = math.pi * 2

export type Rect = { x: number, z: number, w: number, d: number }

export type Skin = {
	id: string,
	parent: Instance,
	center: Vector3,
	inner: number,
	outer: number,
	tones: { Color3 },
	material: Enum.Material,
	seed: number,
	count: number?,
	avoid: { Vector3 }?,
	avoidRadius: number?,
	rects: { Rect }?,
	lift: number?,
	rim: boolean?,
	rimTone: Color3?,
}

local FloorDress = {}

local function flat(
	name: string,
	radius: number,
	height: number,
	at: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Shape = Enum.PartType.Cylinder
	item.Size = Vector3.new(height, radius * 2, radius * 2)
	item.CFrame = CFrame.new(at) * CFrame.Angles(0, 0, math.rad(90))
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = false
	item.CanTouch = false
	item.CanQuery = false
	item.CastShadow = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function inside_rect(x: number, z: number, rect: Rect, pad: number): boolean
	return x > rect.x - rect.w / 2 - pad
		and x < rect.x + rect.w / 2 + pad
		and z > rect.z - rect.d / 2 - pad
		and z < rect.z + rect.d / 2 + pad
end

local function clear(
	x: number,
	z: number,
	radius: number,
	avoid: { Vector3 },
	avoidRadius: number,
	rects: { Rect }
): boolean
	for _, point in avoid do
		local dx = x - point.X
		local dz = z - point.Z
		if dx * dx + dz * dz < (radius + avoidRadius) * (radius + avoidRadius) then
			return false
		end
	end
	for _, rect in rects do
		if inside_rect(x, z, rect, radius * 0.5) then
			return false
		end
	end
	return true
end

-- Grass tone variation, worn dirt and a soft rim blend for one disc or one annulus.
-- `inner` above zero dresses a terrace ring while leaving the crater of Crown Isle
-- alone; `outer` is the walking radius of that surface.
function FloorDress.skin(spec: Skin): number
	local rng = Random.new(spec.seed)
	local avoid = spec.avoid or {}
	local rects = spec.rects or {}
	local avoidRadius = spec.avoidRadius or 34
	local tones = spec.tones
	local count = spec.count or 18
	local lift = spec.lift or 0.06
	local family = spec.id .. "_Tone"
	local placed = 0

	for index = 1, count do
		local angle = rng:NextNumber(0, TAU)
		local span = math.max(2, spec.outer - spec.inner)
		local distance = spec.inner + rng:NextNumber(span * 0.08, span * 0.94)
		local radius = rng:NextNumber(6, 16) * math.clamp(span / 120, 0.6, 1.8)
		local x = spec.center.X + math.cos(angle) * distance
		local z = spec.center.Z + math.sin(angle) * distance
		if clear(x, z, radius, avoid, avoidRadius, rects) then
			local tone = tones[(index % #tones) + 1]
			local patch = flat(
				string.format("%s_%02d", family, index),
				radius,
				0.1,
				Vector3.new(x, spec.center.Y + lift + index * 0.004, z),
				tone,
				spec.material,
				spec.parent
			)
			patch.Transparency = 0
			patch.CFrame = patch.CFrame * CFrame.Angles(0, rng:NextNumber(0, TAU), 0)
			placed += 1
		end
	end

	if spec.rim and spec.rimTone then
		-- Eighteen flat wedges that fade the grass into the sand. They are half
		-- transparent, so the ground reads as a gradient instead of a painted ring.
		local segments = 18
		local mid = spec.outer - 4
		local width = 2 * mid * math.tan(math.pi / segments) * 1.6
		for index = 1, segments do
			local angle = (index - 1) * TAU / segments
			local item = Instance.new("Part")
			item.Name = string.format("%s_Rim_%02d", spec.id, index)
			item.Size = Vector3.new(width, 0.12, 11)
			item.Color = spec.rimTone
			item.Material = spec.material
			item.Transparency = 0.34
			item.Anchored = true
			item.CanCollide = false
			item.CanTouch = false
			item.CanQuery = false
			item.CastShadow = false
			item.TopSurface = Enum.SurfaceType.Smooth
			item.BottomSurface = Enum.SurfaceType.Smooth
			item.CFrame = CFrame.new(
				spec.center.X + math.cos(angle) * mid,
				spec.center.Y + lift * 0.5,
				spec.center.Z + math.sin(angle) * mid
			) * CFrame.Angles(0, -angle + math.pi / 2, 0)
			item.Parent = spec.parent
			placed += 1
		end
	end

	return placed
end

-- A darker slab under a building footprint. Flat and non-colliding, so it only
-- darkens the join between the plinth and the ground.
function FloorDress.contact(
	name: string,
	parent: Instance,
	at: Vector3,
	width: number,
	depth: number,
	tone: Color3
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = Vector3.new(width, 0.08, depth)
	item.CFrame = CFrame.new(at) * CFrame.Angles(0, 0, 0)
	item.Color = tone
	item.Material = Enum.Material.Slate
	item.Transparency = 0.15
	item.Anchored = true
	item.CanCollide = false
	item.CanTouch = false
	item.CanQuery = false
	item.CastShadow = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

-- Lighter and darker versions of a biome floor, for the tone patches. The contrast is
-- deliberately wide: the reference clips lift floor colour in big readable steps, not
-- in a gradient, and a wide step survives a mobile screen in daylight.
function FloorDress.tones(base: Color3, earth: Color3?): { Color3 }
	return {
		base:Lerp(Color3.new(1, 1, 1), 0.24),
		base:Lerp(Color3.new(0, 0, 0), 0.2),
		base:Lerp(Color3.new(1, 1, 1), 0.42),
		earth or base:Lerp(Color3.new(0, 0, 0), 0.3),
	}
end

return FloorDress
