--!nonstrict
-- ReplicatedStorage/Shared/CardArt
-- Pass 61: the card is drawn from her roster row alone. Family wash, crest, portrait, name, role,
-- rarity gem, level and bond bar. Rarity reads at a glance from the frame weight and its ornament,
-- never from a new currency. One function draws all forty three, at any size.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))

local CardArt = {}

CardArt.byId = Roster.byId
CardArt.all = Roster.all

local INK = Color3.fromRGB(22, 18, 20)
local BRASS = Color3.fromRGB(186, 146, 84)
local PAPER = Color3.fromRGB(246, 240, 230)

local RARITY = {
	Rough = { stroke = 1.0, ink = Color3.fromRGB(92, 84, 72), word = "ROUGH", ornament = 0 },
	Polished = { stroke = 1.6, ink = Color3.fromRGB(150, 130, 96), word = "POLISHED", ornament = 1 },
	Lustrous = { stroke = 2.4, ink = Color3.fromRGB(196, 176, 120), word = "LUSTROUS", ornament = 2 },
	Radiant = { stroke = 3.2, ink = Color3.fromRGB(226, 196, 122), word = "RADIANT", ornament = 3 },
	Prism = { stroke = 4.2, ink = Color3.fromRGB(232, 226, 214), word = "PRISM", ornament = 4 },
}

CardArt.rarityInk = {}
for k, v in pairs(RARITY) do
	CardArt.rarityInk[k] = v.ink
end

local function frame(parent, name, pos, size, colour)
	local f = Instance.new("Frame")
	f.Name = name
	f.BackgroundColor3 = colour or INK
	f.BorderSizePixel = 0
	f.Position = pos
	f.Size = size
	f.Parent = parent
	return f
end

-- ---------------------------------------------------------------- crest
local function crest(parent, kind, colour, y)
	local box = frame(parent, "Crest", UDim2.fromScale(0.5, 0), UDim2.fromScale(0.17, 0.09), colour)
	box.AnchorPoint = Vector2.new(0.5, 0.5)
	box.Position = UDim2.new(0.5, 0, y or 0.12, 0)
	box.BackgroundTransparency = 0
	box.ZIndex = 4
	local parts = {}
	if kind == "flame" then
		parts = { { 0.5, 0.62, 0.3, 0.36 }, { 0.5, 0.38, 0.18, 0.22 } }
	elseif kind == "wave" then
		parts = { { 0.32, 0.5, 0.34, 0.14 }, { 0.64, 0.5, 0.34, 0.14 } }
	elseif kind == "leaf" then
		parts = { { 0.5, 0.5, 0.46, 0.26 } }
	elseif kind == "feather" then
		parts = { { 0.5, 0.5, 0.12, 0.52 }, { 0.36, 0.5, 0.3, 0.1 } }
	elseif kind == "moon" then
		parts = { { 0.5, 0.5, 0.42, 0.42 } }
	else
		parts = { { 0.5, 0.5, 0.34, 0.34 } }
	end
	for _, p in ipairs(parts) do
		local q = frame(box, "Crest part", UDim2.fromScale(p[1], p[2]), UDim2.fromScale(p[3], p[4]), INK)
		q.AnchorPoint = Vector2.new(0.5, 0.5)
		q.BackgroundTransparency = 0.85
		q.ZIndex = 5
	end
	if kind == "moon" then
		box.BackgroundTransparency = 0
		local cutout = frame(box, "Crest part", UDim2.fromScale(0.66, 0.42), UDim2.fromScale(0.34, 0.34), INK)
		cutout.AnchorPoint = Vector2.new(0.5, 0.5)
		cutout.ZIndex = 5
	end
	return box
end

-- ---------------------------------------------------------------- portrait
local function portrait(parent, g)
	local head = frame(parent, "Portrait", UDim2.fromScale(0.09, 0.26), UDim2.fromScale(0.82, 0.42), g.familyColour)
	head.BackgroundTransparency = 0
	head.ClipsDescendants = true
	local shade = Instance.new("UIGradient")
	shade.Color = ColorSequence.new(Color3.fromRGB(24, 20, 26), g.familyColour)
	shade.Rotation = 90
	shade.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.55), NumberSequenceKeypoint.new(1, 0.02) })
	shade.Parent = head

	-- shoulders and neck
	frame(head, "Shoulders", UDim2.fromScale(0.14, 0.76), UDim2.fromScale(0.72, 0.3), g.cloth)
	frame(head, "Collar", UDim2.fromScale(0.26, 0.71), UDim2.fromScale(0.48, 0.08), g.familyColour)

	-- hair behind
	local style = g.style or "bob"
	local back = frame(head, "Hair back", UDim2.fromScale(0.18, 0.1), UDim2.fromScale(0.64, 0.64), g.hair)
	back.BackgroundTransparency = 0
	if style == "long" or style == "braid" then
		back.Size = UDim2.fromScale(0.56, 0.74)
		back.Position = UDim2.fromScale(0.22, 0.12)
		if style == "braid" then
			frame(head, "Braid", UDim2.fromScale(0.72, 0.5), UDim2.fromScale(0.1, 0.42), g.hair)
		end
	end
	-- face
	local face = frame(head, "Face", UDim2.fromScale(0.26, 0.24), UDim2.fromScale(0.48, 0.48), g.skin)
	local faceCorner = Instance.new("UICorner")
	faceCorner.CornerRadius = UDim.new(0.5, 0)
	faceCorner.Parent = face
	-- fringe
	local fringe = frame(head, "Hair fringe", UDim2.fromScale(0.2, 0.16), UDim2.fromScale(0.6, 0.16), g.hair)
	fringe.Rotation = -3
	if style == "short" then
		fringe.Size = UDim2.fromScale(0.46, 0.12)
	elseif style == "tied" then
		frame(head, "Hair tie", UDim2.fromScale(0.74, 0.26), UDim2.fromScale(0.1, 0.1), g.familyColour)
	elseif style == "braid" then
		-- braid already drawn behind
	elseif style == "bob" then
		frame(head, "Hair side", UDim2.fromScale(0.2, 0.28), UDim2.fromScale(0.1, 0.34), g.hair)
		frame(head, "Hair side", UDim2.fromScale(0.7, 0.28), UDim2.fromScale(0.1, 0.34), g.hair)
	end
	-- eyes and brows
	local eyeY = 0.47
	for _, x in ipairs({ 0.38, 0.62 }) do
		local eye = frame(head, "Eye", UDim2.fromScale(x, eyeY), UDim2.fromScale(0.045, 0.055), Color3.fromRGB(34, 28, 30))
		eye.AnchorPoint = Vector2.new(0.5, 0.5)
		local brow = frame(head, "Brow", UDim2.fromScale(x, eyeY - 0.06), UDim2.fromScale(0.055, 0.014), g.hair)
		brow.AnchorPoint = Vector2.new(0.5, 0.5)
	end
	local mouth = frame(head, "Mouth", UDim2.fromScale(0.5, 0.58), UDim2.fromScale(0.09, 0.02), Color3.fromRGB(120, 74, 70))
	mouth.AnchorPoint = Vector2.new(0.5, 0.5)
	return head
end

-- ---------------------------------------------------------------- the card
function CardArt.draw(parent, g, opts)
	opts = opts or {}
	if not g then
		return nil
	end
	for _, c in ipairs(parent:GetChildren()) do
		if c:IsA("Frame") or c:IsA("TextLabel") then
			c:Destroy()
		end
	end
	local tier = RARITY[g.rarity] or RARITY.Rough
	local met = opts.met ~= false
	local bond = math.clamp(tonumber(opts.bond) or 0, 0, 1)

	local root = frame(parent, "Card", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), INK)
	root.BackgroundTransparency = 0.02
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.045, 0)
	corner.Parent = root
	local stroke = Instance.new("UIStroke")
	stroke.Color = tier.ink
	stroke.Thickness = tier.stroke
	stroke.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	stroke.Parent = root

	-- white inner hairline for the top tiers, so the frame has weight
	if tier.ornament >= 3 then
		local inner = Instance.new("UIStroke")
		inner.Color = Color3.fromRGB(246, 240, 230)
		inner.Thickness = 1
		inner.Transparency = 0.45
		inner.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
		inner.Parent = root
		frame(parent, "Inset", UDim2.fromScale(0.035, 0.03), UDim2.fromScale(0.93, 0.94), tier.ink).BackgroundTransparency = 1
	end

	-- corner ornament for the top two tiers
	if tier.ornament >= 3 then
		for _, pos in ipairs({ { 0.06, 0.045 }, { 0.94, 0.045 }, { 0.06, 0.955 }, { 0.94, 0.955 } }) do
			local d = frame(root, "Ornament", UDim2.fromScale(pos[1], pos[2]), UDim2.fromScale(0.055, 0.032), tier.ink)
			d.AnchorPoint = Vector2.new(0.5, 0.5)
			d.Rotation = 45
			d.ZIndex = 6
		end
	end
	if tier.ornament == 4 then
		-- a second band, so a Prism card is a different object from a Radiant one
		local band = frame(root, "Prism band", UDim2.fromScale(0.5, 0.028), UDim2.fromScale(0.5, 0.006), Color3.fromRGB(232, 226, 214))
		band.AnchorPoint = Vector2.new(0.5, 0.5)
		band.ZIndex = 6
	end

	-- top strip: crest, rarity gem, level
	local strip = frame(root, "Top", UDim2.fromScale(0, 0), UDim2.fromScale(1, 0.2), INK)
	strip.BackgroundTransparency = 1
	strip.ZIndex = 3
	crest(strip, g.crest, g.familyColour, 0.5)

	local gem = frame(strip, "Rarity gem", UDim2.fromScale(0.845, 0.42), UDim2.fromScale(0.13, 0.2), tier.ink)
	gem.AnchorPoint = Vector2.new(0.5, 0.5)
	gem.Rotation = 45
	gem.ZIndex = 4
	local gemCore = frame(strip, "Rarity core", UDim2.fromScale(0.845, 0.42), UDim2.fromScale(0.05, 0.08), g.familyColour)
	gemCore.AnchorPoint = Vector2.new(0.5, 0.5)
	gemCore.Rotation = 45
	gemCore.ZIndex = 5

	local rarityWord = Instance.new("TextLabel")
	rarityWord.Name = "Rarity"
	rarityWord.BackgroundTransparency = 1
	rarityWord.Position = UDim2.fromScale(0.12, 0.22)
	rarityWord.Size = UDim2.fromScale(0.5, 0.38)
	rarityWord.Font = Enum.Font.GothamBold
	rarityWord.TextSize = 9
	rarityWord.TextScaled = true
	rarityWord.TextXAlignment = Enum.TextXAlignment.Left
	rarityWord.TextColor3 = tier.ink
	rarityWord.Text = tier.word
	rarityWord.ZIndex = 4
	rarityWord.Parent = strip

	local level = Instance.new("TextLabel")
	level.Name = "Level"
	level.BackgroundTransparency = 1
	level.AnchorPoint = Vector2.new(1, 0.5)
	level.Position = UDim2.fromScale(0.72, 0.42)
	level.Size = UDim2.fromScale(0.16, 0.34)
	level.Font = Enum.Font.GothamBold
	level.TextScaled = true
	level.TextXAlignment = Enum.TextXAlignment.Right
	level.TextColor3 = PAPER
	level.Text = "LV " .. tostring(g.level or 1)
	level.ZIndex = 4
	level.Parent = strip

	if g.rarity == "Prism" then
		strip.BackgroundTransparency = 0
		strip.BackgroundColor3 = Color3.fromRGB(236, 230, 218)
		rarityWord.TextColor3 = INK
		level.TextColor3 = INK
	end

	portrait(root, g)

	-- name plate
	local namePlate = frame(root, "Name plate", UDim2.fromScale(0, 0.7), UDim2.fromScale(1, 0.3), INK)
	namePlate.BackgroundTransparency = 0.12
	namePlate.ZIndex = 3
	local nameLabel = Instance.new("TextLabel")
	nameLabel.Name = "Name"
	nameLabel.BackgroundTransparency = 1
	nameLabel.Position = UDim2.fromScale(0.06, 0.06)
	nameLabel.Size = UDim2.fromScale(0.88, 0.34)
	nameLabel.Font = Enum.Font.GothamBold
	nameLabel.TextScaled = true
	nameLabel.TextColor3 = PAPER
	nameLabel.TextXAlignment = Enum.TextXAlignment.Left
	nameLabel.Text = g.name
	nameLabel.ZIndex = 4
	nameLabel.Parent = namePlate

	local roleLabel = Instance.new("TextLabel")
	roleLabel.Name = "Role"
	roleLabel.BackgroundTransparency = 1
	roleLabel.Position = UDim2.fromScale(0.06, 0.4)
	roleLabel.Size = UDim2.fromScale(0.88, 0.2)
	roleLabel.Font = Enum.Font.Gotham
	roleLabel.TextScaled = true
	roleLabel.TextColor3 = g.familyColour
	roleLabel.TextXAlignment = Enum.TextXAlignment.Left
	roleLabel.Text = string.upper(g.family or "") .. "  " .. string.upper(g.role or "")
	roleLabel.ZIndex = 4
	roleLabel.Parent = namePlate

	-- bond bar
	local barBack = frame(namePlate, "Bond", UDim2.fromScale(0.06, 0.74), UDim2.fromScale(0.88, 0.1), Color3.fromRGB(60, 52, 50))
	barBack.ZIndex = 4
	local fill = frame(barBack, "Fill", UDim2.fromScale(0, 0), UDim2.fromScale(bond, 1), g.familyColour)
	fill.ZIndex = 5
	local heart = Instance.new("TextLabel")
	heart.Name = "Heart"
	heart.BackgroundTransparency = 1
	heart.Position = UDim2.fromScale(0.06, 0.86)
	heart.Size = UDim2.fromScale(0.6, 0.1)
	heart.Font = Enum.Font.Gotham
	heart.TextScaled = true
	heart.TextXAlignment = Enum.TextXAlignment.Left
	heart.TextColor3 = Color3.fromRGB(150, 138, 126)
	heart.Text = string.format("bond %d", math.floor(bond * 100))
	heart.ZIndex = 5
	heart.Parent = namePlate

	-- un met: dark, quiet, and still a card
	if not met then
		local veil = frame(root, "Not met", UDim2.fromScale(0, 0), UDim2.fromScale(1, 1), Color3.fromRGB(12, 10, 14))
		veil.BackgroundTransparency = 0.45
		veil.ZIndex = 7
		local tag = Instance.new("TextLabel")
		tag.Name = "Tag"
		tag.BackgroundTransparency = 1
		tag.AnchorPoint = Vector2.new(0.5, 0.5)
		tag.Position = UDim2.fromScale(0.5, 0.52)
		tag.Size = UDim2.fromScale(0.8, 0.14)
		tag.Font = Enum.Font.GothamBold
		tag.TextScaled = true
		tag.TextColor3 = Color3.fromRGB(196, 186, 172)
		tag.Text = "NOT MET"
		tag.ZIndex = 8
		tag.Parent = veil
		local where = Instance.new("TextLabel")
		where.Name = "Where"
		where.BackgroundTransparency = 1
		where.AnchorPoint = Vector2.new(0.5, 0.5)
		where.Position = UDim2.fromScale(0.5, 0.62)
		where.Size = UDim2.fromScale(0.82, 0.1)
		where.Font = Enum.Font.Gotham
		where.TextScaled = true
		where.TextColor3 = Color3.fromRGB(140, 130, 120)
		where.Text = g.zoneName or ""
		where.ZIndex = 8
		where.Parent = veil
	end

	return root
end

return CardArt
