--!strict
-- Builds the one server-owned pickaxe Tool. Kept out of Boot so the published place can
-- require and inspect the real Tool construction without a live Player.
local Pickaxe = {}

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

function Pickaxe.new(): Tool
	local tool = Instance.new("Tool")
	tool.Name = "Pickaxe"
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = "Click to mine a glowing vein"
	tool.Grip = CFrame.new(0, -0.8, 0) * CFrame.Angles(math.rad(90), 0, math.rad(18))

	local handle = make_part(
		Vector3.new(0.32, 2.4, 0.32),
		Vector3.zero,
		Color3.fromRGB(110, 76, 48),
		Enum.Material.Wood,
		tool
	)
	handle.Name = "Handle"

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

	return tool
end

return Pickaxe
