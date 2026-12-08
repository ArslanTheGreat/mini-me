--!strict
-- Shared map-building helpers for the two expedition territories.
-- The quarry owns its own older helpers; this module keeps the new maps small and
-- consistent without touching the published map layer.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SceneryAssets = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SceneryAssets"))

local MapKit = {}

export type TemplateMap = { [string]: Model }
export type Placement = {
	key: string,
	at: Vector3,
	yaw: number?,
	collide: boolean?,
	target: number?,
}

function MapKit.part(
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
	-- Decorative shards must not intercept the mining line-of-sight ray: only solid
	-- geometry should be able to stand between a player and a vein.
	item.CanQuery = collide ~= false
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

function MapKit.prepare(model: Model, collide: boolean)
	model:SetAttribute("Licence", "CC0-1.0")
	for _, item in model:GetDescendants() do
		if item:IsA("BasePart") then
			item.Anchored = true
			item.CanCollide = collide
			item.CanQuery = collide
			item.CanTouch = false
			item.CastShadow = true
		elseif item:IsA("ProximityPrompt") or item:IsA("Script") or item:IsA("LocalScript") then
			item:Destroy()
		end
	end
end

function MapKit.place(
	parent: Instance,
	templates: TemplateMap,
	placement: Placement
): Model?
	local spec = SceneryAssets.by_key(placement.key)
	local template = templates[placement.key]
	if not spec or not template then
		return nil
	end
	local model = template:Clone()
	model.Name = placement.key
	model:SetAttribute("SceneryKey", placement.key)
	model:SetAttribute("KayKitAssetId", spec.assetId)
	MapKit.prepare(model, placement.collide == true)

	local extent = model:GetExtentsSize()
	local longest = math.max(extent.X, math.max(extent.Y, extent.Z))
	local wanted = placement.target or spec.targetSize
	if longest > 0 then
		local scaled = pcall(function()
			model:ScaleTo(wanted / longest)
		end)
		if not scaled then
			warn(string.format("[map] could not scale %s", model.Name))
		end
	end

	model:PivotTo(CFrame.new(placement.at) * CFrame.Angles(0, placement.yaw or 0, 0))
	local bounds, size = model:GetBoundingBox()
	model:PivotTo(
		model:GetPivot()
			+ Vector3.new(
				placement.at.X - bounds.X,
				placement.at.Y - (bounds.Y - size.Y / 2),
				placement.at.Z - bounds.Z
			)
	)
	model.Parent = parent
	return model
end

function MapKit.first_part(model: Instance): BasePart?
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

-- A fire plus a coloured point light. The expedition maps use it for braziers and for
-- the cold blue lamps of the cavern.
function MapKit.glow(model: Instance, lightRange: number, color: Color3, warmth: Color3?)
	local part = MapKit.first_part(model)
	if not part then
		return
	end
	local fire = Instance.new("Fire")
	fire.Name = "MapFire"
	fire.Size = 3
	fire.Heat = 1.1
	fire.Color = color
	fire.SecondaryColor = warmth or color
	fire.Parent = part

	local light = Instance.new("PointLight")
	light.Name = "MapLight"
	light.Range = lightRange
	light.Brightness = 1.5
	light.Color = color
	light.Shadows = true
	light.Parent = part
end

function MapKit.crystal(
	parent: Instance,
	name: string,
	at: Vector3,
	color: Color3,
	scale: number,
	lighted: boolean,
	shardCount: number?
): Model
	local model = Instance.new("Model")
	model.Name = name
	model.Parent = parent
	local count = shardCount or 5
	for index = 1, count do
		local height = (2.4 + index * 0.7) * scale
		local shard = MapKit.part(
			string.format("Shard_%02d", index),
			Vector3.new((0.5 + (index % 2) * 0.28) * scale, height, (0.45 + (index % 3) * 0.14) * scale),
			at + Vector3.new(math.sin(index * 2.4) * 1.3 * scale, 0.4 + height / 2, math.cos(index * 1.8) * 1.3 * scale),
			color,
			Enum.Material.Glass,
			model,
			false
		)
		shard.CFrame = shard.CFrame
			* CFrame.Angles(math.rad((index % 3) * 5), math.rad(index * 29), math.rad((index % 2 * 2 - 1) * 12))
	end
	local heart = MapKit.part(
		"CrystalHeart",
		Vector3.new(0.6, 2.2, 0.6),
		at + Vector3.new(0, 2.3 * scale, 0),
		color,
		Enum.Material.Neon,
		model,
		false
	)
	if lighted then
		local light = Instance.new("PointLight")
		light.Range = 16 * scale
		light.Brightness = 1.3
		light.Color = color
		light.Parent = heart
		local sparkles = Instance.new("ParticleEmitter")
		sparkles.Texture = "rbxasset://textures/particles/sparkles_main.dds"
		sparkles.Rate = 4
		sparkles.Lifetime = NumberRange.new(0.6, 1.4)
		sparkles.Speed = NumberRange.new(0.2, 0.9)
		sparkles.Size = NumberSequence.new(0.3)
		sparkles.LightEmission = 1
		sparkles.Color = ColorSequence.new(color)
		sparkles.Parent = heart
	end
	return model
end

-- A stone arch built from blocks, used for ruined gateways and the expedition frames.
function MapKit.arch(
	parent: Instance,
	name: string,
	at: Vector3,
	yaw: number,
	width: number,
	height: number,
	color: Color3
): Model
	local model = Instance.new("Model")
	model.Name = name
	model.Parent = parent
	local base = CFrame.new(at) * CFrame.Angles(0, yaw, 0)
	local postWidth = 1.8
	local posts = {
		{ offset = -width / 2, verse = 1 },
		{ offset = width / 2, verse = 2 },
	}
	for _, post in posts do
		local stone = MapKit.part(
			string.format("Post_%d", post.verse),
			Vector3.new(postWidth, height, postWidth),
			at,
			color,
			Enum.Material.Rock,
			model
		)
		stone.CFrame = base * CFrame.new(post.offset, height / 2, 0)
	end
	local lintel = MapKit.part(
		"Lintel",
		Vector3.new(width + postWidth, 1.4, postWidth),
		at,
		color,
		Enum.Material.Rock,
		model
	)
	lintel.CFrame = base * CFrame.new(0, height, 0)
	return model
end

return MapKit
