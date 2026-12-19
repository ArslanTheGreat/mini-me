-- Visual models for equipped items. Every size and colour comes from Config.equipment;
-- this file only places parts and welds them to the character.
-- Made in Abyss look: worn wood, brass, bone, one soft underglow.

local ReplicatedStorage = game:GetService('ReplicatedStorage')
local ServerStorage = game:GetService('ServerStorage')
local Config = require(ReplicatedStorage.Shared.Config)

local E = Config.equipment

local ItemVisuals = {}

local function piece(parent, name, size, cframe, color, material)
	local part = Instance.new('Part')
	part.Name = name
	part.Size = size
	part.CFrame = cframe
	part.Color = color
	part.Material = material
	part.Anchored = false
	part.CanCollide = false
	part.CanTouch = false
	part.CanQuery = false
	part.Massless = true
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Parent = parent
	return part
end

-- Mesh item: one imported MeshPart is the whole item. A running script cannot set
-- MeshId, so each item clones the MeshPart kept in ServerStorage.HG_VisualImports.
-- Visual only: no collision, no touch, no query, massless. Size comes from Config.
local function meshTemplate(item)
	if type(item) ~= "table" then
		return nil
	end
	local folder = ServerStorage:FindFirstChild('HG_VisualImports')
	local model = folder and item.meshName and folder:FindFirstChild(item.meshName)
	local found = model and model:FindFirstChild(item.meshName, true)
	if found and found:IsA('MeshPart') then
		return found
	end
	return nil
end

local function meshPart(parent, name, item)
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or type(item) ~= "table" then
		return nil
	end
	local source = meshTemplate(item)
	if not source then
		return nil
	end
	local part = source:Clone()
	part.Name = name
	part.Size = item.meshSize
	part.Material = item.meshMaterial or Enum.Material.Plastic
	part.Color = item.meshColor or Color3.new(1, 1, 1)
	part.Anchored = false
	part.CanCollide = false
	part.CanTouch = false
	part.CanQuery = false
	part.Massless = true
	part.Transparency = 0
	part.Parent = parent
	return part
end

local function weldTo(part, other)
	local weld = Instance.new('WeldConstraint')
	weld.Part0 = other
	weld.Part1 = part
	weld.Parent = part
end

local function weldAll(model)
	local primary = model.PrimaryPart
	for _, child in ipairs(model:GetChildren()) do
		if child:IsA('BasePart') and child ~= primary then
			weldTo(child, primary)
		end
	end
end

-- The warm light under the board. Both builds use it.
local function addUnderlight(glowPart, spec)
	local light = Instance.new('PointLight')
	light.Name = 'Underglow'
	light.Color = spec.glow
	light.Range = spec.glowRange
	light.Brightness = math.min(spec.glowBrightness, 1.5)
	light.Shadows = false
	light.Parent = glowPart
end

-- Mesh build: the imported board is the whole deck; the glow and its light still sit
-- under it. 2 parts.
function ItemVisuals.boardMesh(item)
	if type(item) ~= "table" then
		return nil
	end
	local spec = E.board
	local model = Instance.new('Model')
	model.Name = 'BETA_Hoverboard'

	local body = meshPart(model, 'Board', item)
	if not body then
		model:Destroy()
		return nil
	end
	model.PrimaryPart = body

	local glowY = -item.meshSize.Y / 2 - spec.glowWideSize.Y / 2 + 0.02
	local glowPart = piece(model, 'Glow', spec.glowWideSize, CFrame.new(0, glowY, 0), spec.glow, Enum.Material.Neon)
	glowPart.Transparency = spec.glowWideTransparency
	addUnderlight(glowPart, spec)

	return model
end

-- A curved slab of dark carved wood, brass rails, bone caps, a little ornament
-- at the nose, and a warm glow under the deck. Fallback build, 16 parts.
function ItemVisuals.board(item)
	if type(item) ~= "table" then
		item = nil
	end
	if item and item.mesh then
		local built = ItemVisuals.boardMesh(item)
		if built then
			return built
		end
	end
	local spec = E.board
	local w, h, d = spec.size.X, spec.size.Y, spec.size.Z
	local model = Instance.new('Model')
	model.Name = 'BETA_Hoverboard'

	local deckLen = w * spec.deckShare
	local endLen = (w - deckLen) / 2
	local angle = math.rad(spec.curve)
	local run = endLen * math.cos(angle)
	local rise = endLen * math.sin(angle)

	local deck = piece(model, 'Deck', Vector3.new(deckLen, h, d), CFrame.new(), spec.deck, Enum.Material.Wood)
	model.PrimaryPart = deck

	for _, sign in ipairs({ 1, -1 }) do
		local cf = CFrame.new(sign * (deckLen / 2 + run / 2), rise / 2, 0) * CFrame.Angles(0, 0, sign * angle)
		piece(model, if sign > 0 then 'Nose' else 'Tail', Vector3.new(endLen / math.cos(angle), h, d), cf, spec.deckEdge, Enum.Material.Wood)
		-- brass trim follows the lifted ends too
		for _, side in ipairs({ 1, -1 }) do
			piece(model, 'TrimEnd', Vector3.new(endLen / math.cos(angle), spec.trimHeight, spec.trimWidth),
				cf * CFrame.new(0, h * 0.15, side * (d / 2 - spec.trimWidth / 2)), spec.trim, Enum.Material.CorrodedMetal)
		end
	end

	for _, sign in ipairs({ 1, -1 }) do
		piece(model, 'Trim', Vector3.new(deckLen, spec.trimHeight, spec.trimWidth),
			CFrame.new(0, h * 0.15, sign * (d / 2 - spec.trimWidth / 2)), spec.trim, Enum.Material.CorrodedMetal)
	end

	for _, sign in ipairs({ 1, -1 }) do
		piece(model, 'Cap', Vector3.new(spec.capWidth, spec.trimHeight * 1.4, d * 0.94),
			CFrame.new(sign * (w / 2 - spec.capWidth / 2), rise + h * 0.1, 0), spec.bone, Enum.Material.Limestone)
	end

	local glowPart = piece(model, 'Glow', spec.glowSize, CFrame.new(0, -h * 0.62, 0), spec.glow, Enum.Material.Neon)
	glowPart.Transparency = spec.glowTransparency

	piece(model, 'Inlay', spec.inlay, CFrame.new(0, h * 0.5 + spec.inlay.Y * 0.5, 0), spec.inlayColor, Enum.Material.Wood)

	addUnderlight(glowPart, spec)

	piece(model, 'Ornament', spec.ornament,
		CFrame.new(w / 2 - spec.ornament.X / 2, rise + spec.ornament.Y / 2 + h * 0.1, 0), spec.trim, Enum.Material.CorrodedMetal)

	for _, sign in ipairs({ 1, -1 }) do
		piece(model, 'Horn', spec.hornSize,
			CFrame.new(w / 2 - spec.hornSize.X, rise + spec.hornSize.Y * 0.4, sign * spec.ornament.Z * 0.36) * CFrame.Angles(0, 0, math.rad(-spec.hornTilt)),
			spec.bone, Enum.Material.Limestone)
	end

	return model
end

function ItemVisuals.attachBoard(character, itemId)
	if typeof(character) ~= "Instance" then
		return nil
	end
	local root = character:FindFirstChild('HumanoidRootPart')
	if not root then
		return nil
	end
	local item = itemId and E.items[itemId]
	local model = ItemVisuals.board(item)
	local drop = (item and item.mesh and item.meshDrop) or E.board.drop
	model:PivotTo(root.CFrame * CFrame.new(0, -drop, 0))
	model.Parent = character
	weldAll(model)
	weldTo(model.PrimaryPart, root)
	return model
end

-- Mesh build: the imported pick is the whole item. 1 part.
function ItemVisuals.pickMesh(item)
	if type(item) ~= "table" then
		return nil
	end
	local model = Instance.new('Model')
	model.Name = 'BETA_Pick'
	local body = meshPart(model, 'Pick', item)
	if not body then
		model:Destroy()
		return nil
	end
	model.PrimaryPart = body
	return model
end

-- A hand-made pick: worn wooden shaft, wrapped grip, dull metal head, brass collar.
-- Fallback build, 7 parts.
function ItemVisuals.pick(item)
	if item and item.mesh then
		local built = ItemVisuals.pickMesh(item)
		if built then
			return built
		end
	end
	local spec = E.pickView
	local model = Instance.new('Model')
	model.Name = 'BETA_Pick'

	local sy = spec.shaft.Y
	local shaft = piece(model, 'Shaft', spec.shaft, CFrame.new(), spec.wood, Enum.Material.Wood)
	model.PrimaryPart = shaft

	piece(model, 'Grip', spec.wrap, CFrame.new(0, -sy / 2 + spec.wrap.Y / 2 + spec.wrap.Y * 0.25, 0), spec.wrapColor, Enum.Material.Fabric)
	piece(model, 'Ring', spec.ring, CFrame.new(0, -sy / 2 + spec.wrap.Y * 1.05, 0), spec.brass, Enum.Material.CorrodedMetal)
	piece(model, 'Collar', spec.collar, CFrame.new(0, sy / 2 - spec.collar.Y, 0), spec.brass, Enum.Material.CorrodedMetal)

	local headY = sy / 2 + spec.head.Y / 2
	piece(model, 'Head', spec.head, CFrame.new(0, headY, 0), spec.metal, Enum.Material.Metal)

	for _, sign in ipairs({ 1, -1 }) do
		piece(model, 'Tip', spec.tip,
			CFrame.new(sign * (spec.head.X / 2 + spec.tip.X / 2 - spec.tip.X * 0.15), headY - spec.tip.Y * 0.2, 0) * CFrame.Angles(0, 0, -sign * math.rad(spec.tipTilt)),
			spec.metal, Enum.Material.Metal)
	end

	return model
end

function ItemVisuals.attachPick(character, itemId)
	if typeof(character) ~= "Instance" then
		return nil
	end
	local hand = character:FindFirstChild('RightHand') or character:FindFirstChild('Right Arm')
	if not hand then
		return nil
	end
	local spec = E.pickView
	local model = ItemVisuals.pick(itemId and E.items[itemId])

	-- Line the tool up with the torso, not the world: the hand's animated angle must not
	-- decide which way the head points. Grip sits in the hand; the head rises above it.
	local root = character:FindFirstChild('HumanoidRootPart')
	local base = CFrame.new(hand.Position)
	if root then
		base = base * (root.CFrame - root.CFrame.Position)
	end
	model:PivotTo(base * spec.holdRotation * CFrame.new(0, spec.gripLift, 0))
	model.Parent = character
	weldAll(model)
	weldTo(model.PrimaryPart, hand)
	return model
end

return ItemVisuals