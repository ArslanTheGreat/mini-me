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
local PickaxeTiers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeTiers"))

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
	-- Pass 53 round 09: a malformed tool cooldown must fall back before callers read it.
	if type(shape) == "table" and (type(shape.cooldown) ~= "number" or shape.cooldown ~= shape.cooldown or math.abs(shape.cooldown) == math.huge or shape.cooldown <= 0) then
		shape.cooldown = 1
	end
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
	-- Pass 53 round 10: a malformed tool reach must fall back before callers read it.
	if type(shape) == "table" and (type(shape.reach) ~= "number" or shape.reach ~= shape.reach or math.abs(shape.reach) == math.huge or shape.reach <= 0) then
		shape.reach = 6
	end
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

local LOOK_MATERIALS = {
	Wood = Enum.Material.Wood,
	Metal = Enum.Material.Metal,
	Slate = Enum.Material.Slate,
	Fabric = Enum.Material.Fabric,
	SmoothPlastic = Enum.Material.SmoothPlastic,
}

local function lookMaterial(name, fallback)
	if type(name) == "string" and LOOK_MATERIALS[name] then
		return LOOK_MATERIALS[name]
	end
	return fallback or Enum.Material.SmoothPlastic
end

local function lookColor(rgb, fallback)
	if type(rgb) == "table" and type(rgb[1]) == "number" and type(rgb[2]) == "number" and type(rgb[3]) == "number" then
		-- Pass 53 round 12: non-finite look colour channels must not reach Color3.fromRGB.
		if rgb[1] ~= rgb[1] or rgb[2] ~= rgb[2] or rgb[3] ~= rgb[3]
			or math.abs(rgb[1]) == math.huge or math.abs(rgb[2]) == math.huge or math.abs(rgb[3]) == math.huge then
			return fallback or Color3.fromRGB(150, 150, 150)
		end
		return Color3.fromRGB(math.clamp(rgb[1], 0, 255), math.clamp(rgb[2], 0, 255), math.clamp(rgb[3], 0, 255))
	end
	return fallback or Color3.fromRGB(150, 150, 150)
end

-- Tier look pass: tint the mesh and add three low-poly trim blocks (grip wrap, head collar, pommel cap).
-- The trim is sized for the fitted handle, so it lines up after Pickaxe.fit scales the mesh to TARGET_STUDS.
local function applyPickaxeLook(tool, tier)
	if typeof(tool) ~= "Instance" or not tool:IsA("Tool") then
		return
	end
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return
	end
	local tierKey = tool:GetAttribute("Tier")
	if type(tierKey) ~= "string" then
		tierKey = tier
	end
	local look = PickaxeTiers.lookFor(tierKey)
	if not look then
		return
	end
	local tint = lookColor(look.tint, Color3.fromRGB(150, 150, 150))
	local trim = lookColor(look.trim, Color3.fromRGB(110, 110, 110))
	local wrap = lookColor(look.wrap, Color3.fromRGB(80, 70, 60))
	local material = lookMaterial(look.material, Enum.Material.SmoothPlastic)
	local trimMaterial = lookMaterial(look.trimMaterial, Enum.Material.Metal)
	local wrapMaterial = lookMaterial(look.wrapMaterial, Enum.Material.Fabric)
	for _, child in ipairs(tool:GetChildren()) do
		if child:IsA("BasePart") and string.sub(child.Name, 1, 8) == "HG_Look_" then
			child:Destroy()
		end
	end
	handle.Color = tint
	if look.flat == true then
		for _, child in ipairs(handle:GetChildren()) do
			if child:IsA("SurfaceAppearance") then
				child:Destroy()
			end
		end
		handle.Material = material
	else
		local appearance = handle:FindFirstChildOfClass("SurfaceAppearance")
		if appearance then
			appearance.Color = tint
		else
			handle.Material = material
		end
	end
	local head = tool:FindFirstChild("Head")
	if head and head:IsA("BasePart") then
		head.Color = tint
		head.Material = material
	end
	local size = handle.Size
	-- Pass 53 round 13: a malformed handle size must not reach the look trim math.
	if typeof(size) ~= "Vector3" then
		return
	end
	local longest = math.max(size.X, size.Y, size.Z)
	if longest ~= longest or math.abs(longest) == math.huge or longest <= 0 then
		return
	end
	local target = tonumber(PickaxeTiers.TARGET_STUDS) or 3.3
	local scale = 1
	if target > 0 and math.abs(longest - target) > 0.05 then
		scale = target / longest
	end
	local finalSize = size * scale
	local shaft = math.max(0.12, math.min(finalSize.Y, finalSize.Z))
	local gripX = (tonumber(Pickaxe.GRIP_FROM_CENTRE) or 0.3833) * finalSize.X
	local buttX = finalSize.X * 0.5
	local headX = -finalSize.X * 0.5
	local function trimPart(name, partSize, offset, colour, mat)
		local p = Instance.new("Part")
		p.Name = name
		p.Size = partSize
		p.CFrame = handle.CFrame * offset
		p.Color = colour
		p.Material = mat
		p.Anchored = false
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = true
		p.Massless = true
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p.Parent = tool
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = handle
		weld.Part1 = p
		weld.Parent = p
		return p
	end
	trimPart("HG_Look_Wrap", Vector3.new(0.24, shaft * 1.32, shaft * 1.32), CFrame.new(gripX, 0, 0), wrap, wrapMaterial)
	trimPart("HG_Look_Collar", Vector3.new(0.22, shaft * 1.55, shaft * 1.55), CFrame.new(headX + finalSize.X * 0.38, 0, 0), trim, trimMaterial)
	trimPart("HG_Look_Pommel", Vector3.new(0.20, shaft * 1.45, shaft * 1.45), CFrame.new(buttX - 0.10, 0, 0), trim, trimMaterial)
	tool:SetAttribute("LookTier", tierKey)
	tool:SetAttribute("LookTrimParts", 3)
	tool:SetAttribute("LookFlat", look.flat == true)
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
		applyPickaxeLook(tool, tier)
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
		-- Pass 53 round 14: a malformed part spec must not reach the builder.
		if type(spec) ~= "table" or type(spec.name) ~= "string" or typeof(spec.size) ~= "Vector3" or typeof(spec.at) ~= "Vector3" then
			continue
		end
		local p = part(tool, spec.name, spec.size, CFrame.new(spec.at), PALETTE[spec.key], spec.material, spec.shape, spec.rot)
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = handle
		weld.Part1 = p
		weld.Parent = p
	end

	-- Pass 53 round 15: a malformed grip CFrame must not reach the Tool.
	if typeof(shape.grip) ~= "CFrame" then
		shape.grip = CFrame.new(0, 0, 0)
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
	-- Pass 53 round 16: malformed tier parts must not break the describe walk.
	if type(shape.tiers[tierName]) ~= "table" then
		shape.tiers[tierName] = {}
	end
	local names = { "Handle" }
	for _, spec in ipairs(shape.tiers[tierName]) do
		-- Pass 53 round 16: a malformed tier part spec must not be indexed for its name.
		if type(spec) ~= "table" or type(spec.name) ~= "string" then
			continue
		end
		table.insert(names, spec.name)
	end
	-- Pass 53 round 17: malformed tool cooldown or reach must fall back before the description format.
	if type(shape.cooldown) ~= "number" or shape.cooldown ~= shape.cooldown or math.abs(shape.cooldown) == math.huge or shape.cooldown <= 0 then
		shape.cooldown = 1
	end
	if type(shape.reach) ~= "number" or shape.reach ~= shape.reach or math.abs(shape.reach) == math.huge or shape.reach <= 0 then
		shape.reach = 6
	end
	return string.format("%s %s: %d parts (%s), %d triangles, cooldown %.2f s, reach %d",
		tierName, id, #names, table.concat(names, ", "), Tools.triangles(id, tierName), shape.cooldown, shape.reach)
end

return Tools
