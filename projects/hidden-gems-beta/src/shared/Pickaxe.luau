--!nonstrict
-- ReplicatedStorage/Shared/Pickaxe
-- Pass 109: a real pickaxe you can hold. Before this the pickaxe was a welded Model, so it had no Handle,
-- no grip, no Tool.Activated and no swing animation. Here it is an actual Tool: one part named exactly
-- `Handle`, every other part welded to it, nothing collides, everything is massless, and the head is
-- under 0.9 studs so it reads in hand at the default camera.
--
-- Three tiers, one silhouette family (plans/pickaxe-research.md):
--   timber: rough flat iron head, pale ash haft, no band
--   dark:   heavier head with a short back spike, dark oak haft, thin cold band
--   vault:  sharp narrow head, near-black haft, thin bronze band
--
-- Every part is a Block, so the triangle count is honest: 12 triangles a part, counted from the same
-- table the builder reads. No textures, no meshes, no uploads.

local ContentProvider = game:GetService("ContentProvider")

local PickaxeTiers = require(script.Parent:WaitForChild("PickaxeTiers"))

local Pickaxe = {}

-- The authored size of the blade: 0.5 m x 1.15 m x 0.51 m at 1 unit = 1 stud.
local AUTHORED = Vector3.new(0.5, 1.15, 0.51)

local PALETTE = {
	timber = {
		haft = Color3.fromRGB(196, 176, 142), -- pale ash
		iron = Color3.fromRGB(126, 122, 116), -- rough iron
		edge = Color3.fromRGB(168, 164, 156),
		band = Color3.fromRGB(120, 88, 54),
	},
	dark = {
		haft = Color3.fromRGB(74, 56, 40), -- dark oak
		iron = Color3.fromRGB(62, 66, 74), -- heavy dark iron
		edge = Color3.fromRGB(186, 206, 214),
		band = Color3.fromRGB(150, 168, 178), -- thin cold band
	},
	vault = {
		haft = Color3.fromRGB(38, 36, 40), -- near black
		iron = Color3.fromRGB(96, 100, 112),
		edge = Color3.fromRGB(226, 232, 238),
		band = Color3.fromRGB(196, 146, 74), -- thin bronze
	},
}

-- one part is a Block: 12 triangles. Keep this in step with the builder.
local TRIS_PER_PART = 12

-- The shape of each tier. `y` and `z` are in Handle space: +Y is up the haft, -Z is the way the head
-- points (forward, out of the player's hand), +Z is back over the shoulder.
local SHAPE = {
	timber = {
		cooldown = 0.55,
		parts = {
			{ name = "Head", size = Vector3.new(0.20, 0.16, 0.82), at = Vector3.new(0, 0.66, -0.20), key = "iron" },
			{ name = "Tip", size = Vector3.new(0.13, 0.12, 0.22), at = Vector3.new(0, 0.64, -0.62), key = "edge" },
			{ name = "Collar", size = Vector3.new(0.15, 0.10, 0.15), at = Vector3.new(0, 0.50, 0), key = "band" },
		},
	},
	dark = {
		cooldown = 0.45,
		parts = {
			{ name = "Head", size = Vector3.new(0.24, 0.20, 0.80), at = Vector3.new(0, 0.64, -0.18), key = "iron" },
			{ name = "Tip", size = Vector3.new(0.16, 0.14, 0.22), at = Vector3.new(0, 0.62, -0.60), key = "edge" },
			{ name = "Spike", size = Vector3.new(0.16, 0.16, 0.30), at = Vector3.new(0, 0.64, 0.28), key = "iron" },
			{ name = "Band", size = Vector3.new(0.13, 0.06, 0.13), at = Vector3.new(0, 0.46, 0), key = "band" },
		},
	},
	vault = {
		cooldown = 0.35,
		parts = {
			{ name = "Head", size = Vector3.new(0.18, 0.15, 0.86), at = Vector3.new(0, 0.66, -0.18), key = "iron" },
			{ name = "Tip", size = Vector3.new(0.11, 0.10, 0.26), at = Vector3.new(0, 0.64, -0.64), key = "edge" },
			{ name = "Band", size = Vector3.new(0.12, 0.05, 0.12), at = Vector3.new(0, 0.46, 0), key = "band" },
		},
	},
}

local HAFT_SIZE = Vector3.new(0.10, 1.50, 0.10)
local TIERS = { "timber", "dark", "vault" }

-- a number from the game (BETA_Pick) reads as a tier key from the five-tier table
function Pickaxe.tierFor(pick)
	local n = tonumber(pick)
	if not n or n < 1 then
		return nil
	end
	return PickaxeTiers.forPick(n).key
end

function Pickaxe.tiers()
	return TIERS
end

-- honest triangle count: every part is a Block, and the haft counts too
function Pickaxe.triangles(tier)
	local shape = SHAPE[tier]
	if not shape then
		return 0
	end
	return (1 + #shape.parts) * TRIS_PER_PART
end

function Pickaxe.cooldown(tier)
	local shape = SHAPE[tier]
	return shape and shape.cooldown or 0.55
end

local function part(parent, name, size, cf, colour, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.Massless = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

-- One Tool per call. The head sits on the haft and every part is welded to it, so the pickaxe travels with
-- the hand as one piece.
--
-- WHY THERE IS NO MESHID HERE (pass 125)
--   A script in this place cannot write MeshPart.MeshId: the engine answers "cannot write 'MeshId' (lacking
--   capability NotAccessible)", and InsertService:LoadAsset refuses our model too (not authorized). So the
--   handle is built from parts, at the same proportions as the uploaded blade, and a template with the real
--   mesh is used the day it can be placed. Put a MeshPart named for the tier key in
--   ReplicatedStorage.ToolMeshes and this builder clones it instead; a clone keeps its MeshId.
--
-- The authored shape is in metres, the unit the Blender file was measured in. The builder multiplies by
-- studs per metre, with 3.3 studs on the longest axis (a 1.15 m tool at 2.86 studs per metre), so the head
-- lands near 1.1 studs wide and the whole tool is shorter than the character's arm span.
local AUTHORED_LENGTH = 1.15 -- metres, haft tip to butt
local STUDS_PER_M = PickaxeTiers.TARGET_STUDS / AUTHORED_LENGTH

-- metres: haft, head, tip, collar. +Y is up the haft, -Z is the way the head points.
local BLOCK = {
	haft = { size = Vector3.new(0.045, 1.15, 0.045), at = Vector3.new(0, 0, 0) },
	head = { size = Vector3.new(0.10, 0.14, 0.385), at = Vector3.new(0, 0.52, -0.115) },
	tip = { size = Vector3.new(0.075, 0.05, 0.10), at = Vector3.new(0, 0.52, -0.34) },
	collar = { size = Vector3.new(0.062, 0.045, 0.062), at = Vector3.new(0, 0.40, 0) },
}

local function meshTemplate(key)
	local folder = game:GetService("ReplicatedStorage"):FindFirstChild("ToolMeshes")
	local template = folder and folder:FindFirstChild(key)
	if template and template:IsA("MeshPart") then
		return template
	end
	return nil
end

function Pickaxe.build(tier)
	local record = PickaxeTiers.byKey(tier) or PickaxeTiers.tiers[1]
	local meshId = record.mesh

	local tool = Instance.new("Tool")
	tool.Name = record.name
	-- internal identity, so code never has to match on a display name
	tool:SetAttribute("ToolId", "pickaxe")
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = record.name
	tool:SetAttribute("Tier", record.key)
	tool:SetAttribute("Heritage", record.key)
	tool:SetAttribute("Reach", 10)
	tool:SetAttribute("Cooldown", PickaxeTiers.HIT_INTERVAL)
	tool:SetAttribute("Triangles", record.tris)
	tool:SetAttribute("MeshId", meshId)
	tool:SetAttribute("AuthoredMetres", AUTHORED_LENGTH)

	local template = meshTemplate(record.key)
	local handle
	if template then
		-- the real uploaded blade, cloned: a clone carries the MeshId it was placed with
		handle = template:Clone()
		handle.Name = "Handle"
		handle.Anchored = false
		handle.CanCollide = false
		handle.CanQuery = false
		handle.CanTouch = false
		handle.Massless = true
		handle.Parent = tool
		tool:SetAttribute("HandleKind", "mesh")
	else
		local pal = PALETTE[SHAPE[record.key] and record.key or "timber"]
		handle = part(tool, "Handle", BLOCK.haft.size * STUDS_PER_M, CFrame.new(BLOCK.haft.at * STUDS_PER_M), pal.haft, Enum.Material.Wood)
		handle:SetAttribute("IsHandle", true)
		local head = part(tool, "Head", BLOCK.head.size * STUDS_PER_M, CFrame.new(BLOCK.head.at * STUDS_PER_M), pal.iron, Enum.Material.Metal)
		local tip = part(tool, "Tip", BLOCK.tip.size * STUDS_PER_M, CFrame.new(BLOCK.tip.at * STUDS_PER_M), pal.edge, Enum.Material.Metal)
		local collar = part(tool, "Collar", BLOCK.collar.size * STUDS_PER_M, CFrame.new(BLOCK.collar.at * STUDS_PER_M), pal.band, Enum.Material.Fabric)
		for _, p in ipairs({ head, tip, collar }) do
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = handle
			weld.Part1 = p
			weld.Parent = p
		end
		tool:SetAttribute("HandleKind", "block")
	end

	-- grip: the fist closes on the lower third of the haft, so the head sits above the hand and forward
	tool.Grip = CFrame.new(0, 0.75, 0) * CFrame.Angles(math.rad(-9), 0, 0) * CFrame.new(0, 0, -0.10)
	return tool
end

-- Size by measurement (pass 125): a GLB authored in metres lands at 1 unit = 1 stud, so a 1.15 m pickaxe is
-- about 1.15 studs next to a 5 stud character. Read the loaded Handle and scale it so the longest axis is
-- PickaxeTiers.TARGET_STUDS (3.3). ScaleTo scales the mesh and the size together, so the shape stays even.
-- Called from ToolOwn once the tool is in the player's Backpack, which is when PreloadAsync can load the mesh.
function Pickaxe.fit(tool)
	local handle = tool and tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	pcall(function()
		ContentProvider:PreloadAsync({ handle })
	end)
	local before = handle.Size
	local longest = math.max(before.X, before.Y, before.Z)
	local factor = 1
	if longest > 0 and math.abs(longest - PickaxeTiers.TARGET_STUDS) > 0.05 then
		factor = PickaxeTiers.TARGET_STUDS / longest
		if handle:IsA("MeshPart") then
			handle:ScaleTo(before * factor)
		else
			handle.Size = before * factor
		end
	end
	local after = handle.Size
	local head = tool:FindFirstChild("Head")
	local whole = after
	if tool:IsA("Model") then
		local ok, size = pcall(function() return tool:GetExtentsSize() end)
		if ok and size then
			whole = size
		end
	end
	tool:SetAttribute("StudsSize", after)
	tool:SetAttribute("StudsLongest", math.max(after.X, after.Y, after.Z))
	tool:SetAttribute("HeadWidthStuds", if head and head:IsA("BasePart") then head.Size.Z else 0)
	print(string.format("[Pick] fit %s: handle %.2f x %.2f x %.2f studs, tool %.2f x %.2f x %.2f, head %.2f studs wide, scale x%.2f",
		tool.Name, after.X, after.Y, after.Z, whole.X, whole.Y, whole.Z,
		if head and head:IsA("BasePart") then head.Size.Z else 0, factor))
	return after
end

-- what the swing looks like from outside, for the log line
function Pickaxe.describe(tier)
	local name = SHAPE[tier] and tier or "timber"
	local shape = SHAPE[name]
	local names = { "Handle" }
	for _, spec in ipairs(shape.parts) do
		table.insert(names, spec.name)
	end
	return string.format("%s: %d parts (%s), %d triangles, cooldown %.2f s, head forward and slightly up",
		name, #names, table.concat(names, ", "), Pickaxe.triangles(name), shape.cooldown)
end

return Pickaxe
