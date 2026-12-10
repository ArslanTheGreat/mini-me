-- ServerScriptService/BetaServer/ItemVisuals  [ModuleScript]  enabled=True
-- Visual models for equipped items. Every size and colour comes from Config.equipment;
-- this file only places parts and welds them to the character.
-- Made in Abyss look: worn wood, brass, bone, one soft underglow.

local ReplicatedStorage = game:GetService('ReplicatedStorage')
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

-- A curved slab of dark carved wood, brass rails, bone caps, a little ornament
-- at the nose, and a warm glow under the deck. 11 parts.
function ItemVisuals.board()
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

	local light = Instance.new('PointLight')
	light.Name = 'Underglow'
	light.Color = spec.glow
	light.Range = spec.glowRange
	light.Brightness = spec.glowBrightness
	light.Shadows = false
	light.Parent = glowPart

	piece(model, 'Ornament', spec.ornament,
		CFrame.new(w / 2 - spec.ornament.X / 2, rise + spec.ornament.Y / 2 + h * 0.1, 0), spec.trim, Enum.Material.CorrodedMetal)

	for _, sign in ipairs({ 1, -1 }) do
		piece(model, 'Horn', spec.hornSize,
			CFrame.new(w / 2 - spec.hornSize.X, rise + spec.hornSize.Y * 0.4, sign * spec.ornament.Z * 0.36) * CFrame.Angles(0, 0, math.rad(-spec.hornTilt)),
			spec.bone, Enum.Material.Limestone)
	end

	return model
end

function ItemVisuals.attachBoard(character)
	local root = character:FindFirstChild('HumanoidRootPart')
	if not root then
		return nil
	end
	local model = ItemVisuals.board()
	model:PivotTo(root.CFrame * CFrame.new(0, -E.board.drop, 0))
	model.Parent = character
	weldAll(model)
	weldTo(model.PrimaryPart, root)
	return model
end

-- A hand-made pick: worn wooden shaft, wrapped grip, dull metal head, brass collar.
-- 6 parts.
function ItemVisuals.pick()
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

function ItemVisuals.attachPick(character)
	local hand = character:FindFirstChild('RightHand') or character:FindFirstChild('Right Arm')
	if not hand then
		return nil
	end
	local spec = E.pickView
	local model = ItemVisuals.pick()

	-- Grip sits in the hand; the head rises above the fist.
	model:PivotTo(CFrame.new(hand.Position) * spec.holdRotation * CFrame.new(0, spec.gripLift, 0))
	model.Parent = character
	weldAll(model)
	weldTo(model.PrimaryPart, hand)
	return model
end

return ItemVisuals