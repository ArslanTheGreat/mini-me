--!strict
-- Server-owned pickaxe factory for the five original Blender tiers. A Roblox GLB with
-- five materials imports as five MeshParts; this module collects the whole imported model,
-- scales it to the shared 3.9-stud contract and welds every part to the invisible Tool
-- handle. Headless/asset-failure fallback: if a mesh fails, the tier still gets a distinct
-- primitive silhouette; the old one-size block pickaxe is no longer the only fallback.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ToolCatalog = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("ToolCatalog"))

local MODEL_LENGTH = 3.9
local Pickaxe = {}
Pickaxe.MODEL_LENGTH = MODEL_LENGTH

local function make_part(
	size: Vector3,
	position: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance
): Part
	local part = Instance.new("Part")
	part.Size = size
	part.Position = position
	part.Color = color
	part.Material = material
	part.Anchored = false
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Massless = true
	part.Parent = parent
	return part
end

local function make_handle(parent: Instance): Part
	local handle = make_part(Vector3.new(0.3, 2.6, 0.3), Vector3.zero, Color3.fromRGB(92, 64, 42), Enum.Material.Wood, parent)
	handle.Name = "Handle"
	handle.Massless = false
	return handle
end

local function weld(parent: Instance, first: BasePart, second: BasePart): WeldConstraint
	local joint = Instance.new("WeldConstraint")
	joint.Name = "MeshWeld"
	joint.Part0 = first
	joint.Part1 = second
	joint.Parent = parent
	return joint
end

local function attach_mesh(tool: Tool, handle: Part, template: Model): BasePart?
	local body = template:Clone()
	body.Name = "MeshBody"
	for _, item in body:GetDescendants() do
		if item:IsA("BasePart") then
			item.Anchored = false
			item.CanCollide = false
			item.CanQuery = false
			item.CanTouch = false
			item.Massless = true
		elseif item:IsA("LuaSourceContainer") or item:IsA("Script") then
			item:Destroy()
		end
	end
	local parts: { BasePart } = {}
	for _, item in body:GetDescendants() do
		if item:IsA("BasePart") then
			table.insert(parts, item)
		end
	end
	if #parts == 0 then
		body:Destroy()
		return nil
	end
	if not body.PrimaryPart then
		body.PrimaryPart = parts[1]
	end
	body.Parent = tool
	local ok, err = pcall(function()
		local extent = body:GetExtentsSize()
		local longest = math.max(extent.X, extent.Y, extent.Z)
		if longest > 0 then
			body:ScaleTo(MODEL_LENGTH / longest)
		end
		-- Put the mesh bottom at the shared handle-bottom landmark. This keeps the grip
		-- around the invisible handle instead of floating the tool around the wrist.
		body:PivotTo(handle.CFrame)
		local bounds, boundsSize = body:GetBoundingBox()
		local bottom = bounds.Y - boundsSize.Y / 2
		body:PivotTo(bounds + Vector3.new(0, -1.70 - bottom, 0))
	end)
	if not ok then
		warn("[pickaxe] mesh placement failed: " .. tostring(err))
		body:Destroy()
		return nil
	end
	handle.Transparency = 1
	for _, item in parts do
		if item.Parent then
			weld(tool, handle, item)
		end
	end
	tool:SetAttribute("MeshPickaxe", true)
	tool:SetAttribute("MeshPartCount", #parts)
	-- The first/largest imported part carries the light and motes. Name it Head so the
	-- existing PickaxeAnimator can attach its swing trail to the real Blender silhouette.
	table.sort(parts, function(a: BasePart, b: BasePart): boolean
		return a.Size.Magnitude > b.Size.Magnitude
	end)
	parts[1].Name = "Head"
	return parts[1]
end

local function decorate_head(tool: Tool, head: BasePart, level: number): ()
	head:SetAttribute("PickaxeLevel", level)
	local light = Instance.new("PointLight")
	light.Name = "PickaxeGlow"
	light.Range = 4 + level * 0.35
	light.Brightness = 0.18 + level * 0.035
	light.Color = Color3.fromRGB(255, 214, 110):Lerp(Color3.fromRGB(90, 225, 255), math.min(1, (level - 1) / 10))
	light.Parent = head
	local sparkle = Instance.new("ParticleEmitter")
	sparkle.Name = "PickaxeMotes"
	sparkle.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparkle.Rate = 0.8 + level * 0.25
	sparkle.Lifetime = NumberRange.new(0.25, 0.55)
	sparkle.Speed = NumberRange.new(0.1, 0.35)
	sparkle.Size = NumberSequence.new(0.12)
	sparkle.LightEmission = 1
	sparkle.Color = ColorSequence.new(light.Color)
	sparkle.Parent = head
end

-- Shared dress for the primitive fallback: three thin grip bands around the grip point and
-- one neon core at the collar. The bands stay narrower than the head collar so the wooden
-- shaft still reads between them (R-002). The core gives every tier the seam-side spark that
-- the key art shows (R-003); before this, only the Void-Forged tier had a core.
local function dress(tool: Tool, handle: Part, tier: ToolCatalog.PickaxeTier): ()
	for _, y in ToolCatalog.pickaxe_grip_bands() do
		local band = make_part(
			Vector3.new(0.34, 0.09, 0.34),
			Vector3.new(0, y, 0),
			Color3.fromRGB(59, 44, 34),
			Enum.Material.Fabric,
			tool
		)
		band.Name = "GripBand"
		weld(tool, handle, band)
	end
	local coreSize = ToolCatalog.pickaxe_core_size(tier.id)
	local core = make_part(
		Vector3.new(coreSize, coreSize, coreSize),
		Vector3.new(0, 0.95, 0.44),
		Color3.fromRGB(tier.core[1], tier.core[2], tier.core[3]),
		Enum.Material.Neon,
		tool
	)
	core.Name = "Core"
	core.Shape = Enum.PartType.Ball
	weld(tool, handle, core)
end

local function fallback(tool: Tool, handle: Part, tier: ToolCatalog.PickaxeTier): BasePart
	local color = Color3.fromRGB(tier.color[1], tier.color[2], tier.color[3])
	local head = make_part(Vector3.new(1.5, 0.45, 0.55), Vector3.new(0, 1.3, 0.2), color, Enum.Material.Metal, tool)
	head.Name = "Head"
	weld(tool, handle, head)
	local tipColor = if tier.id == "void" then Color3.fromRGB(168, 255, 249) else color
	if tier.id == "stone" then
		local tip = make_part(Vector3.new(0.72, 0.30, 0.46), Vector3.new(1.0, 1.28, 0.2), tipColor, Enum.Material.Metal, tool)
		tip.Name = "Tip"
		tip.CFrame *= CFrame.Angles(0, 0, math.rad(-12))
		weld(tool, handle, tip)
	elseif tier.id == "steel" then
		for side = -1, 1, 2 do
			local cheek = make_part(Vector3.new(0.22, 0.55, 0.5), Vector3.new(side * 0.38, 1.3, 0.2), Color3.fromRGB(72, 88, 100), Enum.Material.DiamondPlate, tool)
			cheek.Name = "Cheek"
			weld(tool, handle, cheek)
		end
	elseif tier.id == "titanium" then
		local spike = make_part(Vector3.new(0.8, 0.25, 0.4), Vector3.new(-1.0, 1.3, 0.2), tipColor, Enum.Material.Metal, tool)
		spike.Name = "BackSpike"
		spike.CFrame *= CFrame.Angles(0, 0, math.rad(18))
		weld(tool, handle, spike)
	elseif tier.id == "obsidian" then
		for side = -1, 1, 2 do
			local jaw = make_part(Vector3.new(0.3, 0.8, 0.6), Vector3.new(side * 0.55, 1.22, 0.2), Color3.fromRGB(198, 154, 85), Enum.Material.Metal, tool)
			jaw.Name = "BrassJaw"
			weld(tool, handle, jaw)
		end
	else
		head.Size = Vector3.new(1.8, 0.4, 0.55)
		head.CFrame = head.CFrame * CFrame.Angles(0, 0, math.rad(8))
	end
	dress(tool, handle, tier)
	return head
end

function Pickaxe.new(mesh_template: Model?, level: number?): Tool
	local tool = Instance.new("Tool")
	local pickaxeLevel = math.max(1, math.floor(level or 1))
	local tier = ToolCatalog.pickaxe_tier(pickaxeLevel)
	tool.Name = "Pickaxe"
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = string.format("%s — click a vein", tier.name)
	tool:SetAttribute("PickaxeLevel", pickaxeLevel)
	tool:SetAttribute("PickaxeTier", tier.name)
	tool:SetAttribute("PickaxeTierId", tier.id)
	-- The GLB is built upright along Y. Keep the handle close to vertical in the hand.
	tool.Grip = CFrame.new(0, -0.35, 0.05) * CFrame.Angles(math.rad(-14), 0, math.rad(-8))

	local handle = make_handle(tool)
	local meshHead = if mesh_template then attach_mesh(tool, handle, mesh_template) else nil
	if meshHead then
		decorate_head(tool, meshHead, pickaxeLevel)
		return tool
	end
	tool:SetAttribute("MeshPickaxe", false)
	local head = fallback(tool, handle, tier)
	decorate_head(tool, head, pickaxeLevel)
	return tool
end

return Pickaxe
