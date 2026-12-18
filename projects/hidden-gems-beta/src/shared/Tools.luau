--!nonstrict
-- ReplicatedStorage/Shared/Tools
-- Pass 111: every progression tool is now a real Tool with the same structure as the pickaxe, because the
-- pickaxe failed for two passes as a welded Model (no Handle, no grip, no Tool.Activated, no swing).
--
-- One shape family, one build path:
--   * a real Tool named HG_Tool_<id>
--   * exactly one part named `Handle`, everything else welded to it with a WeldConstraint
--   * CanCollide off, Massless on, RequiresHandle true, CanBeDropped false
--   * every part is a Block, so the triangle count is honest at 12 a part, and every tool stays under 600
--   * flat Color3 colours only: no textures, no MeshParts, no uploads
--   * a StringValue named exactly `toolanim` with Value "Slash", Roblox's own legacy swing
--   * attributes: ToolId, Cooldown, Reach, Triangles, and Tier where a tier exists
--
-- The pickaxe keeps its own builder so nothing about pass 109 regresses; this module only wraps it.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Pickaxe = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Pickaxe"))

local Tools = {}

Tools.IDS = { "pickaxe", "sack", "lantern", "spyglass", "shield", "bandage" }

local TRIS_PER_PART = 12
-- A Roblox Cylinder part is 96 triangles, not 12. Pass 112: the shield face is a real disc, so its count
-- must be the real one and not a rounded guess.
local TRIS_CYLINDER = 96
local function trisOf(spec)
	-- Pass 51 round 14: a non-table part spec must not be indexed for its shape.
	if type(spec) ~= "table" then
		return TRIS_PER_PART
	end
	if spec and spec.shape == Enum.PartType.Cylinder then
		return TRIS_CYLINDER
	end
	return TRIS_PER_PART
end

local PALETTE = {
	canvas = Color3.fromRGB(196, 176, 142),
	canvasDark = Color3.fromRGB(150, 130, 100),
	rope = Color3.fromRGB(120, 96, 62),
	brass = Color3.fromRGB(176, 140, 70),
	brassDark = Color3.fromRGB(126, 96, 46),
	glass = Color3.fromRGB(226, 176, 92),
	wood = Color3.fromRGB(104, 78, 52),
	woodDark = Color3.fromRGB(72, 54, 36),
	iron = Color3.fromRGB(112, 110, 106),
	ironLight = Color3.fromRGB(166, 164, 158),
	cloth = Color3.fromRGB(238, 232, 220),
	clothTie = Color3.fromRGB(186, 146, 84),
	strap = Color3.fromRGB(92, 70, 46),
}

-- `at` and `size` are in Handle space: +Y up out of the fist, -Z the way the tool points.
-- `grip` puts the fist on the Handle and aims the business end forward.
-- A Cylinder part lies along X. Turned a quarter about Y, its axis runs along Z, so the shield is a disc
-- that faces the same way as the rest of the tool.
local DISC = CFrame.Angles(0, math.rad(90), 0)

local SHAPE = {
	sack = {
		cooldown = 1.20,
		reach = 6,
		grip = CFrame.new(0, -0.10, 0),
		handle = { size = Vector3.new(0.12, 0.34, 0.12), key = "strap", material = Enum.Material.Fabric },
		tiers = {
			timber = {
				{ name = "Body", size = Vector3.new(0.52, 0.62, 0.40), at = Vector3.new(0, -0.34, 0.02), key = "canvas", material = Enum.Material.Fabric },
				{ name = "Mouth", size = Vector3.new(0.34, 0.14, 0.28), at = Vector3.new(0, -0.02, 0.02), key = "canvasDark", material = Enum.Material.Fabric },
				{ name = "Rope", size = Vector3.new(0.36, 0.07, 0.30), at = Vector3.new(0, -0.10, 0.02), key = "rope", material = Enum.Material.Fabric },
			},
			vault = {
				{ name = "Body", size = Vector3.new(0.62, 0.72, 0.48), at = Vector3.new(0, -0.38, 0.02), key = "canvas", material = Enum.Material.Fabric },
				{ name = "Mouth", size = Vector3.new(0.40, 0.16, 0.32), at = Vector3.new(0, -0.02, 0.02), key = "canvasDark", material = Enum.Material.Fabric },
				{ name = "Rope", size = Vector3.new(0.42, 0.08, 0.34), at = Vector3.new(0, -0.10, 0.02), key = "rope", material = Enum.Material.Fabric },
				{ name = "Patch", size = Vector3.new(0.22, 0.20, 0.04), at = Vector3.new(0.14, -0.40, -0.20), key = "canvasDark", material = Enum.Material.Fabric },
			},
		},
	},
	lantern = {
		cooldown = 8.00,
		reach = 6,
		grip = CFrame.new(0, 0, 0),
		handle = { size = Vector3.new(0.16, 0.14, 0.06), key = "brass", material = Enum.Material.Metal },
		tiers = {
			timber = {
				{ name = "Top", size = Vector3.new(0.26, 0.07, 0.26), at = Vector3.new(0, -0.12, 0), key = "brassDark", material = Enum.Material.Metal },
				{ name = "Glass", size = Vector3.new(0.19, 0.26, 0.19), at = Vector3.new(0, -0.29, 0), key = "glass", material = Enum.Material.Neon },
				{ name = "Base", size = Vector3.new(0.24, 0.07, 0.24), at = Vector3.new(0, -0.45, 0), key = "brass", material = Enum.Material.Metal },
			},
			vault = {
				{ name = "Top", size = Vector3.new(0.30, 0.08, 0.30), at = Vector3.new(0, -0.12, 0), key = "brassDark", material = Enum.Material.Metal },
				{ name = "Glass", size = Vector3.new(0.22, 0.30, 0.22), at = Vector3.new(0, -0.32, 0), key = "glass", material = Enum.Material.Neon },
				{ name = "Base", size = Vector3.new(0.28, 0.08, 0.28), at = Vector3.new(0, -0.50, 0), key = "brass", material = Enum.Material.Metal },
				{ name = "Hood", size = Vector3.new(0.32, 0.05, 0.32), at = Vector3.new(0, -0.04, 0), key = "brass", material = Enum.Material.Metal },
			},
		},
	},
	spyglass = {
		cooldown = 6.00,
		reach = 6,
		grip = CFrame.new(0, 0, 0),
		handle = { size = Vector3.new(0.13, 0.13, 0.52), key = "brassDark", material = Enum.Material.Metal },
		tiers = {
			timber = {
				{ name = "Ring", size = Vector3.new(0.17, 0.17, 0.05), at = Vector3.new(0, 0, -0.24), key = "brass", material = Enum.Material.Metal },
				{ name = "Lens", size = Vector3.new(0.12, 0.12, 0.03), at = Vector3.new(0, 0, -0.27), key = "glass", material = Enum.Material.SmoothPlastic },
				{ name = "Eye", size = Vector3.new(0.10, 0.10, 0.04), at = Vector3.new(0, 0, 0.27), key = "iron", material = Enum.Material.Metal },
			},
			vault = {
				{ name = "Ring", size = Vector3.new(0.18, 0.18, 0.05), at = Vector3.new(0, 0, -0.30), key = "brass", material = Enum.Material.Metal },
				{ name = "Lens", size = Vector3.new(0.13, 0.13, 0.03), at = Vector3.new(0, 0, -0.33), key = "glass", material = Enum.Material.SmoothPlastic },
				{ name = "Ring2", size = Vector3.new(0.16, 0.16, 0.04), at = Vector3.new(0, 0, -0.14), key = "brassDark", material = Enum.Material.Metal },
				{ name = "Eye", size = Vector3.new(0.10, 0.10, 0.04), at = Vector3.new(0, 0, 0.30), key = "iron", material = Enum.Material.Metal },
			},
		},
	},
	shield = {
		cooldown = 2.00,
		reach = 6,
		grip = CFrame.new(0, 0, 0),
		handle = { size = Vector3.new(0.09, 0.28, 0.09), key = "woodDark", material = Enum.Material.Wood },
		tiers = {
			timber = {
				{ name = "Rim", size = Vector3.new(0.08, 0.88, 0.88), at = Vector3.new(0, 0, -0.09), key = "iron", material = Enum.Material.Metal, shape = Enum.PartType.Cylinder, rot = DISC },
				{ name = "Face", size = Vector3.new(0.10, 0.78, 0.78), at = Vector3.new(0, 0, -0.10), key = "wood", material = Enum.Material.Wood, shape = Enum.PartType.Cylinder, rot = DISC },
				{ name = "Boss", size = Vector3.new(0.06, 0.18, 0.18), at = Vector3.new(0, 0, -0.16), key = "ironLight", material = Enum.Material.Metal, shape = Enum.PartType.Cylinder, rot = DISC },
			},
			vault = {
				{ name = "Rim", size = Vector3.new(0.09, 1.02, 1.02), at = Vector3.new(0, 0, -0.10), key = "iron", material = Enum.Material.Metal, shape = Enum.PartType.Cylinder, rot = DISC },
				{ name = "Face", size = Vector3.new(0.11, 0.92, 0.92), at = Vector3.new(0, 0, -0.11), key = "wood", material = Enum.Material.Wood, shape = Enum.PartType.Cylinder, rot = DISC },
				{ name = "Boss", size = Vector3.new(0.07, 0.20, 0.20), at = Vector3.new(0, 0, -0.18), key = "ironLight", material = Enum.Material.Metal, shape = Enum.PartType.Cylinder, rot = DISC },
			},
		},
	},
	bandage = {
		cooldown = 8.00,
		reach = 6,
		grip = CFrame.new(0, 0, 0),
		handle = { size = Vector3.new(0.14, 0.14, 0.14), key = "cloth", material = Enum.Material.Fabric },
		tiers = {
			timber = {
				{ name = "Roll", size = Vector3.new(0.28, 0.20, 0.28), at = Vector3.new(0, 0, 0), key = "cloth", material = Enum.Material.Fabric },
				{ name = "Tie", size = Vector3.new(0.31, 0.05, 0.31), at = Vector3.new(0, 0, 0), key = "clothTie", material = Enum.Material.Fabric },
				{ name = "Tail", size = Vector3.new(0.10, 0.02, 0.32), at = Vector3.new(0.16, -0.09, -0.14), key = "cloth", material = Enum.Material.Fabric },
			},
		},
	},
}

-- one part is a Block: 12 triangles. Keep this in step with the builder.
function Tools.triangles(id, tier)
	-- Pass 28 round 3: a non-string id must not index SHAPE with a NaN or table key.
	if type(id) ~= "string" then
		return 0
	end
	if id == "pickaxe" then
		return Pickaxe.triangles(tier or "timber")
	end
	local shape = SHAPE[id]
	if not shape then
		return 0
	end
	-- Pass 50 round 17: a non-table shape.tiers must not be indexed.
	if type(shape.tiers) ~= "table" then
		return 0
	end
	-- Pass 25 round 5: a non-string tier must not index shape.tiers with a NaN key.
	local tierKey = if type(tier) == "string" then tier else "timber"
	local parts = shape.tiers[tierKey] or shape.tiers.timber
	if not parts then
		return 0
	end
	-- Pass 51 round 15: a non-table tier parts row must not be walked with ipairs.
	if type(parts) ~= "table" then
		return 0
	end
	local total = TRIS_PER_PART
	for _, spec in ipairs(parts) do
		total = total + trisOf(spec)
	end
	return total
end

function Tools.cooldown(id, tier)
	-- Pass 28 round 4: a non-string id must not index SHAPE with a NaN or table key.
	if type(id) ~= "string" then
		return 1
	end
	if id == "pickaxe" then
		return Pickaxe.cooldown(tier or "timber")
	end
	local shape = SHAPE[id]
	return shape and shape.cooldown or 1
end

function Tools.reach(id)
	-- Pass 28 round 5: a non-string id must not index SHAPE with a NaN or table key.
	if type(id) ~= "string" then
		return 6
	end
	if id == "pickaxe" then
		-- Pass 26 round 11: the tool reach matches the 13-stud reach Pickaxe.build and PickaxeHit use.
		return 13
	end
	local shape = SHAPE[id]
	return shape and shape.reach or 6
end

local function part(parent, name, size, cf, colour, material, shape, rot)
	local p = Instance.new("Part")
	if shape then
		p.Shape = shape
	end
	if rot then
		p.CFrame = cf * rot
	end
	p.Name = name
	p.Size = size
	if not rot then
		p.CFrame = cf
	end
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

-- One Tool per call, same contract as the pickaxe.
function Tools.build(id, tier)
	-- Pass 28 round 6: a non-string id must not index SHAPE with a NaN or table key.
	if type(id) ~= "string" then
		print("[Tools] no such tool: " .. tostring(id))
		return nil
	end
	if id == "pickaxe" then
		local tool = Pickaxe.build(tier)
		if not tool then
			-- pass 154: Pickaxe.build builds the mesh tool or the part fallback, so this line means something
			-- else went wrong; it names the fault instead of leaving the player with nothing.
			print("[Tools] Pickaxe.build returned no tool, so no pickaxe was built")
			return nil
		end
		tool:SetAttribute("ToolId", "pickaxe")
		return tool
	end
	local shape = SHAPE[id]
	if not shape then
		print(string.format("[Tools] no such tool: %s", tostring(id)))
		return nil
	end
	-- Pass 51 round 16: a non-table shape.tiers must not be indexed while building.
	if type(shape.tiers) ~= "table" then
		print(string.format("[Tools] no tiers for tool: %s", tostring(id)))
		return nil
	end
	-- Pass 25 round 4: a non-string tier must not index shape.tiers with a NaN key.
	local tierKey = if type(tier) == "string" then tier else "timber"
	local tierName = (tierKey and shape.tiers[tierKey]) and tierKey or "timber"
	local parts = shape.tiers[tierName]
	-- Pass 52 round 14: a non-table tier parts row must not be walked by the builder.
	if type(parts) ~= "table" then
		print(string.format("[Tools] no parts for tool: %s", tostring(id)))
		return nil
	end

	local tool = Instance.new("Tool")
	tool.Name = "HG_Tool_" .. id
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = string.format("%s %s", tierName, id)
	tool:SetAttribute("ToolId", id)
	tool:SetAttribute("Tier", tierName)
	tool:SetAttribute("Reach", shape.reach)
	tool:SetAttribute("Cooldown", shape.cooldown)
	tool:SetAttribute("Triangles", Tools.triangles(id, tierName))

	-- Pass 52 round 15: a malformed shape.handle must not error the handle build.
	if type(shape.handle) ~= "table" or typeof(shape.handle.size) ~= "Vector3" or type(shape.handle.key) ~= "string" then
		print(string.format("[Tools] no handle for tool: %s", tostring(id)))
		tool:Destroy()
		return nil
	end
	local handle = part(tool, "Handle", shape.handle.size, CFrame.new(0, 0, 0), PALETTE[shape.handle.key], shape.handle.material)
	handle:SetAttribute("IsHandle", true)

	for _, spec in ipairs(parts) do
		local p = part(tool, spec.name, spec.size, CFrame.new(spec.at), PALETTE[spec.key], spec.material, spec.shape, spec.rot)
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = handle
		weld.Part1 = p
		weld.Parent = p
	end

	tool.Grip = shape.grip

	local anim = Instance.new("StringValue")
	anim.Name = "toolanim"
	anim.Value = "Slash"
	anim.Parent = tool

	return tool
end

function Tools.describe(id, tier)
	-- Pass 28 round 7: a non-string id must not index SHAPE with a NaN or table key.
	if type(id) ~= "string" then
		return "unknown tool " .. tostring(id)
	end
	if id == "pickaxe" then
		return Pickaxe.describe(tier)
	end
	local shape = SHAPE[id]
	if not shape then
		return "unknown tool " .. tostring(id)
	end
	-- Pass 52 round 16: a non-table shape.tiers must not be indexed by describe.
	if type(shape.tiers) ~= "table" then
		return "unknown tool " .. tostring(id)
	end
	-- Pass 25 round 6: a non-string tier must not index shape.tiers with a NaN key.
	local tierKey = if type(tier) == "string" then tier else "timber"
	local tierName = shape.tiers[tierKey] and tierKey or "timber"
	local names = { "Handle" }
	for _, spec in ipairs(shape.tiers[tierName]) do
		table.insert(names, spec.name)
	end
	return string.format("%s %s: %d parts (%s), %d triangles, cooldown %.2f s, reach %d",
		tierName, id, #names, table.concat(names, ", "), Tools.triangles(id, tierName), shape.cooldown, shape.reach)
end

return Tools
