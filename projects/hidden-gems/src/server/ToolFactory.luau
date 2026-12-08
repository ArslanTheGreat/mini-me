--!strict
-- Server-owned utility Tools. They are deliberately readable primitive builds: no new
-- uploaded mesh is required, and the physical Handle still gives Roblox a valid grip.
-- Boot owns the Activated/Deactivated behavior; this module only constructs the object.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ToolCatalog = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("ToolCatalog"))

local ToolFactory = {}

local function part(
	name: string,
	size: Vector3,
	position: Vector3,
	color: Color3,
	material: Enum.Material,
	parent: Instance
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = position
	item.Color = color
	item.Material = material
	item.Anchored = false
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.Massless = true
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = parent
	return item
end

local function light(parent: BasePart, color: Color3, range: number, brightness: number, shadows: boolean?)
	local item = Instance.new("PointLight")
	item.Color = color
	item.Range = range
	item.Brightness = brightness
	item.Shadows = shadows == true
	item.Parent = parent
	return item
end

local function weld(parent: Instance, first: BasePart, second: BasePart)
	local joint = Instance.new("WeldConstraint")
	joint.Part0 = first
	joint.Part1 = second
	joint.Parent = parent
end

local function make_handle(tool: Tool): Part
	local handle = part("Handle", Vector3.new(0.34, 2.2, 0.34), Vector3.zero, Color3.fromRGB(30, 36, 46), Enum.Material.Metal, tool)
	handle.CanCollide = false
	handle.Massless = false
	return handle
end

local function drill(tool: Tool, handle: Part, _spec: ToolCatalog.ToolSpec)
	local body = part("DrillBody", Vector3.new(1.8, 1.5, 1.2), Vector3.new(0, 1.15, 0.2), Color3.fromRGB(30, 41, 59), Enum.Material.Metal, tool)
	local collar = part("DrillCollar", Vector3.new(1.4, 0.45, 0.9), Vector3.new(0, 0.35, 0.2), Color3.fromRGB(71, 85, 105), Enum.Material.DiamondPlate, tool)
	local bit = part("DrillBit", Vector3.new(0.5, 2.6, 0.5), Vector3.new(0, -0.95, 0.2), Color3.fromRGB(226, 232, 240), Enum.Material.DiamondPlate, tool)
	bit.CFrame = bit.CFrame * CFrame.Angles(0, 0, math.rad(45))
	local cell = part("HeatCell", Vector3.new(0.35, 0.8, 0.35), Vector3.new(0.8, 1.35, 0.75), Color3.fromRGB(6, 182, 212), Enum.Material.Neon, tool)
	light(cell, Color3.fromRGB(6, 182, 212), 6, 1.2)
	weld(tool, handle, body)
	weld(tool, handle, collar)
	weld(tool, handle, bit)
	weld(tool, handle, cell)
	tool.Grip = CFrame.new(0, -0.3, 0.1) * CFrame.Angles(math.rad(-8), 0, math.rad(-12))
	tool:SetAttribute("DrillHeat", 0)
end

local function scanner(tool: Tool, handle: Part, spec: ToolCatalog.ToolSpec)
	local dish = part("ScannerDish", Vector3.new(1.8, 0.22, 1.8), Vector3.new(0, 1.1, 0.2), Color3.fromRGB(18, 52, 66), Enum.Material.Metal, tool)
	dish.Shape = Enum.PartType.Cylinder
	dish.CFrame = dish.CFrame * CFrame.Angles(0, 0, math.rad(90))
	local antenna = part("ScannerAntenna", Vector3.new(0.16, 2.8, 0.16), Vector3.new(0, 1.9, 0.2), Color3.fromRGB(94, 234, 212), Enum.Material.Neon, tool)
	local tip = part("ScannerTip", Vector3.new(0.6, 0.6, 0.6), Vector3.new(0, 3.2, 0.2), Color3.fromRGB(94, 234, 212), Enum.Material.Neon, tool)
	tip.Shape = Enum.PartType.Ball
	light(tip, Color3.fromRGB(94, 234, 212), 10, 1.5)
	weld(tool, handle, dish)
	weld(tool, handle, antenna)
	weld(tool, handle, tip)
	tool.Grip = CFrame.new(0, -0.4, 0.1) * CFrame.Angles(math.rad(-12), 0, math.rad(-8))
	tool:SetAttribute("ScannerRange", spec.areaOfEffect)
end

local function charge(tool: Tool, handle: Part, spec: ToolCatalog.ToolSpec)
	for index = 1, 3 do
		local canister = part(
			string.format("ChargeCanister_%02d", index),
			Vector3.new(0.55, 1.3, 0.55),
			Vector3.new((index - 2) * 0.65, 1.2, 0.1),
			Color3.fromRGB(196, 52, 42),
			Enum.Material.Metal,
			tool
		)
		canister.CFrame = canister.CFrame * CFrame.Angles(0, 0, math.rad((index - 2) * 8))
		weld(tool, handle, canister)
	end
	local timer = part("ChargeTimer", Vector3.new(0.6, 0.25, 0.4), Vector3.new(0, 2.0, 0.1), Color3.fromRGB(255, 196, 84), Enum.Material.Neon, tool)
	weld(tool, handle, timer)
	light(timer, Color3.fromRGB(255, 160, 64), 8, 1.2)
	tool.Grip = CFrame.new(0, -0.25, 0.15) * CFrame.Angles(math.rad(-10), 0, math.rad(10))
	tool:SetAttribute("BlastRadius", spec.areaOfEffect)
end

local function grapple(tool: Tool, handle: Part, spec: ToolCatalog.ToolSpec)
	local barrel = part("GrappleBarrel", Vector3.new(0.9, 2.4, 0.9), Vector3.new(0, 1.2, 0.1), Color3.fromRGB(64, 78, 92), Enum.Material.Metal, tool)
	barrel.CFrame = barrel.CFrame * CFrame.Angles(0, 0, math.rad(90))
	local spool = part("GrappleSpool", Vector3.new(1.2, 0.5, 1.2), Vector3.new(0, 0.8, 0.7), Color3.fromRGB(142, 152, 160), Enum.Material.DiamondPlate, tool)
	spool.Shape = Enum.PartType.Cylinder
	spool.CFrame = spool.CFrame * CFrame.Angles(0, 0, math.rad(90))
	local hook = part("GrappleHook", Vector3.new(0.3, 1.0, 0.3), Vector3.new(0, 2.7, 0.1), Color3.fromRGB(255, 214, 110), Enum.Material.Metal, tool)
	weld(tool, handle, barrel)
	weld(tool, handle, spool)
	weld(tool, handle, hook)
	light(hook, Color3.fromRGB(255, 214, 110), 8, 0.8)
	tool.Grip = CFrame.new(0, -0.35, 0.1) * CFrame.Angles(math.rad(-16), 0, math.rad(-6))
	tool:SetAttribute("GrappleRange", spec.areaOfEffect)
end

local function lantern(tool: Tool, handle: Part, spec: ToolCatalog.ToolSpec)
	local cage = part("LanternCage", Vector3.new(1.3, 1.7, 1.3), Vector3.new(0, 1.0, 0.1), Color3.fromRGB(36, 44, 54), Enum.Material.Metal, tool)
	local glass = part("LanternGlass", Vector3.new(0.9, 1.2, 0.9), Vector3.new(0, 1.0, 0.1), Color3.fromRGB(255, 198, 108), Enum.Material.Neon, tool)
	glass.Transparency = 0.25
	local cap = part("LanternCap", Vector3.new(1.5, 0.25, 1.5), Vector3.new(0, 1.95, 0.1), Color3.fromRGB(72, 78, 86), Enum.Material.Metal, tool)
	weld(tool, handle, cage)
	weld(tool, handle, glass)
	weld(tool, handle, cap)
	light(glass, Color3.fromRGB(255, 196, 108), spec.areaOfEffect, 2.2, true)
	tool.Grip = CFrame.new(0, -0.2, 0.1) * CFrame.Angles(math.rad(-10), 0, math.rad(-4))
end

local function flare(tool: Tool, handle: Part, spec: ToolCatalog.ToolSpec)
	local tube = part("FlareTube", Vector3.new(1.3, 1.0, 1.3), Vector3.new(0, 1.1, 0.2), Color3.fromRGB(108, 52, 36), Enum.Material.Metal, tool)
	tube.Shape = Enum.PartType.Cylinder
	tube.CFrame = tube.CFrame * CFrame.Angles(0, 0, math.rad(90))
	local muzzle = part("FlareMuzzle", Vector3.new(0.9, 0.5, 0.9), Vector3.new(0, 1.1, 0.95), Color3.fromRGB(255, 106, 62), Enum.Material.Neon, tool)
	weld(tool, handle, tube)
	weld(tool, handle, muzzle)
	light(muzzle, Color3.fromRGB(255, 96, 54), spec.areaOfEffect, 1.4)
	tool.Grip = CFrame.new(0, -0.1, 0.2) * CFrame.Angles(math.rad(-8), 0, math.rad(8))
end

local BUILDERS: { [string]: (Tool, Part, ToolCatalog.ToolSpec) -> () } = {
	drill = drill,
	scanner = scanner,
	charge = charge,
	grapple = grapple,
	lantern = lantern,
	flare = flare,
}

function ToolFactory.create(id: string): Tool?
	local spec = ToolCatalog.by_id(id)
	local builder = BUILDERS[id]
	if not spec or not builder then
		return nil
	end
	local tool = Instance.new("Tool")
	tool.Name = spec.name
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = spec.description
	tool:SetAttribute("ToolId", id)
	tool:SetAttribute("ToolKind", spec.kind)
	tool:SetAttribute("UnlockLevel", spec.unlockLevel)
	local handle = make_handle(tool)
	builder(tool, handle, spec)
	return tool
end

return ToolFactory
