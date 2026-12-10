--!strict
-- Server-owned pickaxe factory for the five original Blender tiers. A Roblox GLB with
-- six materials imports as several MeshParts; this module collects the whole imported
-- model, scales it to the shared 3.9-stud contract and welds every part to the invisible
-- Tool handle. Headless/asset-failure fallback: if a mesh fails, the tier still gets a
-- lofted, tapered crescent built from ~20 small primitives, never the old block.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ToolCatalog = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("ToolCatalog"))

local MODEL_LENGTH = 3.9
local HANDLE_BOTTOM = -2.28
-- The head is 1.3 studs above the grip. A shallow tilt hid it above the camera, so the
-- player only ever saw a shaft; this angle brings the forged head into the lower right of
-- the frame while the hand stays on the wrap.
local GRIP_TILT = CFrame.Angles(math.rad(-34), math.rad(6), math.rad(-8))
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
	-- A 3.28-stud wrapped shaft: the hand sits at -0.35, the head at +1.32 and the
	-- butt cap at -2.24. The cylinder axis is X, so the CFrame turns it onto Y.
	local handle = make_part(
		Vector3.new(3.28, 0.23, 0.23),
		Vector3.new(0, -0.64, 0),
		Color3.fromRGB(92, 64, 42),
		Enum.Material.Wood,
		parent
	)
	handle.Name = "Handle"
	handle.Shape = Enum.PartType.Cylinder
	handle.CFrame = CFrame.new(0, -0.64, 0) * CFrame.Angles(0, 0, math.rad(90))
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

-- Roblox can drop the GLB material colours on import, which turned the old pickaxe into
-- one grey slab. Paint the imported parts from the tier palette. The material names are the
-- first source of truth; if the importer renames every MeshPart, the shape fallback finds
-- the handle by its thin cross-section, the body by its volume, the edge by the next volume
-- and the core by its small front offset.
local function paint_mesh(parts: { BasePart }, tier: ToolCatalog.PickaxeTier): ()
	local body = Color3.fromRGB(tier.color[1], tier.color[2], tier.color[3])
	local edge = body:Lerp(Color3.new(1, 1, 1), 0.45)
	local wrap = Color3.fromRGB(92, 64, 42)
	local accent = Color3.fromRGB(198, 154, 85)
	local core = Color3.fromRGB(tier.core[1], tier.core[2], tier.core[3])

	local handlePart: BasePart? = nil
	local bodyPart: BasePart? = nil
	local edgePart: BasePart? = nil
	local corePart: BasePart? = nil

	for _, part in parts do
		local name = string.lower(part.Name)
		if string.find(name, "wrap") or string.find(name, "handle") then
			handlePart = part
		elseif string.find(name, "core") then
			corePart = part
		elseif string.find(name, "edge") then
			edgePart = part
		elseif string.find(name, "body") or string.find(name, "blade") then
			bodyPart = part
		end
	end

	-- The importer can rename every MeshPart. Fill only the missing roles by shape.
	-- The Blender export carries six materials. When the importer keeps those colours the
	-- mesh is already correct, and repainting by volume would flatten the palette (the grip
	-- sleeve is the biggest volume). Only paint a mesh that arrived nearly monochrome.
	local palette: { [string]: boolean } = {}
	local distinct = 0
	for _, part in parts do
		local key = tostring(part.Color)
		if not palette[key] then
			palette[key] = true
			distinct += 1
		end
	end
	local needs_paint = distinct < 3

	if not handlePart then
		local best = math.huge
		for _, part in parts do
			local cross = part.Size.X * part.Size.Z
			if part.Size.Y > 2.5 and cross < best then
				best = cross
				handlePart = part
			end
		end
	end
	if not needs_paint then
		-- Keep the authored gem glow even when the palette is preserved.
		if corePart then
			corePart.Material = Enum.Material.Neon
		end
		return
	end
	if not bodyPart then
		for _, part in parts do
			if part ~= handlePart and (not bodyPart or part.Size.X * part.Size.Y * part.Size.Z > bodyPart.Size.X * bodyPart.Size.Y * bodyPart.Size.Z) then
				bodyPart = part
			end
		end
	end
	if not edgePart then
		for _, part in parts do
			if part ~= handlePart and part ~= bodyPart and (not edgePart or part.Size.X * part.Size.Y * part.Size.Z > edgePart.Size.X * edgePart.Size.Y * edgePart.Size.Z) then
				edgePart = part
			end
		end
	end
	if not corePart then
		for _, part in parts do
			if part ~= handlePart and part ~= bodyPart and part ~= edgePart and part.Size.Magnitude < 0.5 and part.Position.Y > 0.8 and math.abs(part.Position.Z) > 0.15 then
				corePart = part
			end
		end
	end

	if handlePart then
		handlePart.Color = wrap
		handlePart.Material = Enum.Material.Fabric
	end
	if bodyPart then
		bodyPart.Color = body
		bodyPart.Material = Enum.Material.Metal
	end
	if edgePart then
		edgePart.Color = edge
		edgePart.Material = Enum.Material.Metal
	end
	if corePart then
		corePart.Color = core
		corePart.Material = Enum.Material.Neon
	end
	for _, part in parts do
		if part ~= handlePart and part ~= bodyPart and part ~= edgePart and part ~= corePart then
			part.Color = accent
			part.Material = Enum.Material.Metal
		end
	end
end

local function attach_mesh(
	tool: Tool,
	handle: Part,
	template: Model,
	tier: ToolCatalog.PickaxeTier
): BasePart?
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
		-- Put the mesh bottom at the shared handle-bottom landmark. The mesh is authored
		-- with the grip at -0.35 and the bottom at -2.28, so the hand lands on the wrap.
		body:PivotTo(handle.CFrame)
		local bounds, boundsSize = body:GetBoundingBox()
		local bottom = bounds.Y - boundsSize.Y / 2
		body:PivotTo(bounds + Vector3.new(0, HANDLE_BOTTOM - bottom, 0))
	end)
	if not ok then
		warn("[pickaxe] mesh placement failed: " .. tostring(err))
		body:Destroy()
		return nil
	end
	paint_mesh(parts, tier)
	handle.Transparency = 1
	for _, item in parts do
		if item.Parent then
			weld(tool, handle, item)
		end
	end
	tool:SetAttribute("MeshPickaxe", true)
	tool:SetAttribute("MeshPartCount", #parts)
	-- The edge sits at the head centre; the body includes the butt cap, so its bounding
	-- box centre is low. Name the highest large part Head for the light and trail, and the
	-- largest volume BladeBody for the tier colour.
	table.sort(parts, function(a: BasePart, b: BasePart): boolean
		return a.Position.Y > b.Position.Y
	end)
	parts[1].Name = "Head"
	local bodyPart = parts[1]
	for _, part in parts do
		if part.Size.X * part.Size.Y * part.Size.Z > bodyPart.Size.X * bodyPart.Size.Y * bodyPart.Size.Z then
			bodyPart = part
		end
	end
	if bodyPart ~= parts[1] then
		bodyPart.Name = "BladeBody"
	end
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
-- one neon core on the seam side of the collar. The bands stay narrower than the head
-- collar so the wooden shaft still reads between them (R-002).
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
	local coreY = if tier.id == "void" then 1.34 else 0.95
	local coreZ = if tier.id == "void" then -0.30 else -0.28
	local core = make_part(
		Vector3.new(coreSize, coreSize, coreSize),
		Vector3.new(0, coreY, coreZ),
		Color3.fromRGB(tier.core[1], tier.core[2], tier.core[3]),
		Enum.Material.Neon,
		tool
	)
	core.Name = "Core"
	core.Shape = Enum.PartType.Ball
	weld(tool, handle, core)
end

local function blade_segment(
	tool: Tool,
	handle: Part,
	name: string,
	size: Vector3,
	position: Vector3,
	pitch: number,
	color: Color3,
	material: Enum.Material
): Part
	local part = make_part(size, position, color, material, tool)
	part.Name = name
	part.CFrame *= CFrame.Angles(pitch, 0, 0)
	weld(tool, handle, part)
	return part
end

-- The fallback is a lofted crescent: sixteen overlapping, tapering segments follow the
-- same curve as the Blender pick, so a failed asset never shows the old fist of boxes.
-- It is deliberately a little shorter than the mesh so the head never floats above the
-- hand if the asset path is unavailable.
local PICK_SEGMENTS = 16

local function fallback(tool: Tool, handle: Part, tier: ToolCatalog.PickaxeTier): BasePart
	local color = Color3.fromRGB(tier.color[1], tier.color[2], tier.color[3])
	local edge = color:Lerp(Color3.new(1, 1, 1), 0.45)
	local accent = Color3.fromRGB(198, 154, 85)
	local head: BasePart? = nil

	-- The pick: a forward arc from the socket to a thin tip. The section thins in every
	-- axis as t grows, and each segment turns with the tangent, so the silhouette curves.
	for index = 1, PICK_SEGMENTS do
		local t = (index - 1) / (PICK_SEGMENTS - 1)
		local z = -0.10 - 1.02 * t
		local y = 1.30 + 0.16 * math.sin(math.pi * t) - 0.14 * t * t
		local width = 0.26 - 0.20 * t
		local height = 0.40 - 0.32 * t
		local part = blade_segment(
			tool,
			handle,
			if index == PICK_SEGMENTS then "Head" else "PickSeg_" .. index,
			Vector3.new(width, height, 0.16),
			Vector3.new(0, y, z),
			math.rad(-30 * t + 12),
			if t > 0.72 then edge else color,
			Enum.Material.Metal
		)
		if index == PICK_SEGMENTS then
			head = part
		end
	end

	-- The adze: four short, flat segments on +Z, so the back reads as a chisel, not a box.
	for index = 1, 4 do
		local t = (index - 1) / 3
		blade_segment(
			tool,
			handle,
			"Adze_" .. index,
			Vector3.new(0.22 - 0.06 * t, 0.34 - 0.06 * t, 0.17),
			Vector3.new(0, 1.30 - 0.04 * t, 0.14 + 0.13 * index),
			math.rad(4 + 6 * t),
			if t > 0.6 then edge else color,
			Enum.Material.Metal
		)
	end

	local collar = make_part(Vector3.new(0.40, 0.18, 0.40), Vector3.new(0, 1.04, 0), accent, Enum.Material.Metal, tool)
	collar.Name = "Collar"
	weld(tool, handle, collar)
	local butt = make_part(Vector3.new(0.30, 0.14, 0.30), Vector3.new(0, -2.22, 0), color, Enum.Material.Metal, tool)
	butt.Name = "ButtCap"
	weld(tool, handle, butt)
	local buttRing = make_part(Vector3.new(0.32, 0.05, 0.32), Vector3.new(0, -2.10, 0), accent, Enum.Material.Metal, tool)
	buttRing.Name = "ButtRing"
	weld(tool, handle, buttRing)
	-- A leather sleeve under the hand, so the wrap reads over the shaft, not instead of it.
	local sleeve = make_part(Vector3.new(0.26, 1.44, 0.26), Vector3.new(0, -0.80, 0), Color3.fromRGB(88, 60, 40), Enum.Material.Fabric, tool)
	sleeve.Name = "GripWrap"
	weld(tool, handle, sleeve)
	if tier.id == "steel" then
		for side = -1, 1, 2 do
			local cheek = make_part(Vector3.new(0.06, 0.26, 0.18), Vector3.new(side * 0.28, 1.32, 0), edge, Enum.Material.DiamondPlate, tool)
			cheek.Name = "Cheek"
			weld(tool, handle, cheek)
		end
	elseif tier.id == "titanium" then
		blade_segment(tool, handle, "BackSpike", Vector3.new(0.3, 0.2, 0.4), Vector3.new(0, 1.28, 0.68), math.rad(18), edge, Enum.Material.Metal)
	elseif tier.id == "obsidian" then
		for side = -1, 1, 2 do
			local jaw = make_part(Vector3.new(0.07, 0.18, 0.34), Vector3.new(side * 0.28, 1.24, 0), accent, Enum.Material.Metal, tool)
			jaw.Name = "BrassJaw"
			weld(tool, handle, jaw)
		end
	elseif tier.id == "void" then
		local split = make_part(Vector3.new(0.18, 0.12, 0.2), Vector3.new(0, 1.55, 0), Color3.fromRGB(19, 26, 42), Enum.Material.Neon, tool)
		split.Name = "VoidNotch"
		weld(tool, handle, split)
	end
	dress(tool, handle, tier)
	return head or collar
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
	-- The GLB is built upright along Y with the pick point at -Z (forward). The grip
	-- tilts the head ahead of the hand and keeps the blade in the swing plane.
	tool.Grip = CFrame.new(0, -0.35, 0.05) * GRIP_TILT

	local handle = make_handle(tool)
	local meshHead = if mesh_template then attach_mesh(tool, handle, mesh_template, tier) else nil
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
