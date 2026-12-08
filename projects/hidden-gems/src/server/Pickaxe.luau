--!strict
-- Builds the one server-owned pickaxe Tool. Kept out of Boot so the published place can
-- require and inspect the real Tool construction without a live Player.
--
-- Production uses the uploaded free CC0 KayKit pickaxe mesh. The module still builds a
-- readable Part fallback when the asset cannot be loaded, so a moderation or network failure
-- can never leave a player without a tool.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SceneryAssets = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SceneryAssets"))
local PICKAXE_ID = assert(SceneryAssets.by_key("Pickaxe")).assetId
local MODEL_LENGTH = 3.8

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
	part.Parent = parent
	return part
end

local function make_handle(parent: Instance): Part
	local handle = make_part(
		Vector3.new(0.3, 2.6, 0.3),
		Vector3.zero,
		Color3.fromRGB(110, 76, 48),
		Enum.Material.Wood,
		parent
	)
	handle.Name = "Handle"
	-- The uploaded mesh already contains its handle, so this one hides on success.
	-- The fallback block pickaxe keeps it visible instead of floating a head in the air.
	handle.Transparency = 0
	handle.Massless = false
	return handle
end

local function attach_mesh(tool: Tool, handle: Part, template: Model): boolean
	local source: MeshPart? = nil
	for _, item in template:GetDescendants() do
		if not source and item:IsA("MeshPart") then
			source = item
		end
	end
	if not source then
		return false
	end

	local mesh = source:Clone()
	mesh.Name = "Head"
	mesh:SetAttribute("KayKitAssetId", PICKAXE_ID)
	handle.Transparency = 1
	mesh.Anchored = false
	mesh.CanCollide = false
	mesh.CanQuery = false
	mesh.CanTouch = false
	mesh.Massless = true
	mesh.Transparency = 0

	local extents = mesh.Size
	local longest = math.max(extents.X, extents.Y, extents.Z)
	if longest <= 0 then
		mesh:Destroy()
		return false
	end
	-- The pickaxe GLB is upright along Y with its head at the top. Scale it to a
	-- readable MODEL_LENGTH-stud tool and lower the mesh so its handle bottom wraps
	-- the invisible Tool handle instead of floating around the wrist.
	local scale = MODEL_LENGTH / longest
	mesh.Size = extents * scale
	mesh.CFrame = handle.CFrame * CFrame.new(0, 0.85, 0)
	mesh.Parent = tool

	tool:SetAttribute("MeshPickaxe", true)
	local weld = Instance.new("WeldConstraint")
	weld.Name = "MeshWeld"
	weld.Part0 = handle
	weld.Part1 = mesh
	weld.Parent = tool
	return true
end

local function decorate_head(tool: Tool, head: BasePart, level: number): ()
	head:SetAttribute("PickaxeLevel", level)

	-- A small owner-visible glow reads as an upgrade without another uploaded asset.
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

function Pickaxe.new(mesh_template: Model?, level: number?): Tool
	local tool = Instance.new("Tool")
	local pickaxeLevel = math.max(1, math.floor(level or 1))
	tool.Name = "Pickaxe"
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = "Click to swing at a crystal vein"
	tool:SetAttribute("PickaxeLevel", pickaxeLevel)
	-- The GLB is built upright along Y. Keep the handle close to vertical in the hand:
	-- the old 82-degree X rotation laid it almost horizontal across the character.
	tool.Grip = CFrame.new(0, -0.35, 0.05) * CFrame.Angles(math.rad(-14), 0, math.rad(-8))

	local handle = make_handle(tool)

	if mesh_template and attach_mesh(tool, handle, mesh_template) then
		local head = tool:FindFirstChild("Head")
		if head and head:IsA("BasePart") then
			decorate_head(tool, head, pickaxeLevel)
		end
		return tool
	end
	tool:SetAttribute("MeshPickaxe", false)

	-- Headless/asset-failure fallback: the old readable block pickaxe.
	local head = make_part(
		Vector3.new(1.5, 0.45, 0.55),
		Vector3.new(0, 1.3, 0.2),
		Color3.fromRGB(170, 190, 205),
		Enum.Material.Metal,
		tool
	)
	head.Name = "Head"

	local weld = Instance.new("WeldConstraint")
	weld.Part0 = handle
	weld.Part1 = head
	weld.Parent = tool
	decorate_head(tool, head, pickaxeLevel)

	return tool
end

return Pickaxe
