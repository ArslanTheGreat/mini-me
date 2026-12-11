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

local Pickaxe = {}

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

-- a number from the game (BETA_Pick) reads as a tier name
function Pickaxe.tierFor(pick)
	local n = tonumber(pick)
	if not n or n < 1 then
		return nil
	end
	if n >= 4 then
		return "vault"
	elseif n >= 2 then
		return "dark"
	end
	return "timber"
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

-- One Tool per call. The Handle is the haft and is the Grip part, so the head travels with the hand.
function Pickaxe.build(tier)
	local name = SHAPE[tier] and tier or "timber"
	local pal = PALETTE[name]
	local shape = SHAPE[name]

	local tool = Instance.new("Tool")
	tool.Name = "HG_Pickaxe"
	tool.RequiresHandle = true
	tool.CanBeDropped = false
	tool.ToolTip = string.format("%s pickaxe", name)
	tool:SetAttribute("Tier", name)
	tool:SetAttribute("Heritage", name)
	tool:SetAttribute("Reach", 10)
	tool:SetAttribute("Cooldown", shape.cooldown)
	tool:SetAttribute("Triangles", Pickaxe.triangles(name))

	-- the haft: this is the one part named exactly Handle
	local handle = part(tool, "Handle", HAFT_SIZE, CFrame.new(0, 0, 0), pal.haft, Enum.Material.Wood)
	handle:SetAttribute("IsHandle", true)

	for _, spec in ipairs(shape.parts) do
		local p = part(tool, spec.name, spec.size, CFrame.new(spec.at), pal[spec.key],
			if spec.name == "Head" or spec.name == "Spike" then Enum.Material.Metal else Enum.Material.SmoothPlastic)
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = handle
		weld.Part1 = p
		weld.Parent = p
	end

	-- grip: the handle sits just under the fist, and a small X tilt lifts the head so it points forward
	-- and slightly up rather than dead flat.
	tool.Grip = CFrame.new(0, -0.18, 0) * CFrame.Angles(math.rad(-9), 0, 0)

	-- Roblox's own legacy swing. No upload: the default tool controller plays the built-in slash when a
	-- tool carries a StringValue named toolanim with the value Slash.
	local anim = Instance.new("StringValue")
	anim.Name = "toolanim"
	anim.Value = "Slash"
	anim.Parent = tool

	return tool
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
