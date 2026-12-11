--!nonstrict
-- ReplicatedStorage/Shared/Chibi
-- Pass 105: every chibi is built from her own row in Roster. One function, three or four hair shapes,
-- one cloth shape, one prop, and a face that does the cute work: big eyes set low, lashes, one highlight,
-- two blush bands, no nose. Two heads tall, about 2.05 studs. No Humanoid anywhere: the parts are welded
-- to one root, so a chibi cannot get stuck, fall or die.
--
-- Build to these numbers (chibi proportion guides):
--   total 2.05 studs, head 0.95, body 1.10
--   eyes one third of the head tall, set low, gap 0.8 eye widths
--   arms and legs short and fat, mitten hands, tiny feet

local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))

local Chibi = {}

Chibi.HEIGHT = 2.05
Chibi.HEAD = 0.95

local WHITE = Color3.fromRGB(250, 248, 244)
local INK = Color3.fromRGB(30, 26, 30)
local LASH = Color3.fromRGB(46, 36, 34)
local BLUSH = Color3.fromRGB(226, 138, 132)
local MOUTH = Color3.fromRGB(120, 66, 60)

local IRIS = {
	Ember = Color3.fromRGB(198, 104, 62),
	Tide = Color3.fromRGB(96, 148, 168),
	Verdant = Color3.fromRGB(112, 156, 92),
	Gale = Color3.fromRGB(168, 168, 152),
	Umbra = Color3.fromRGB(140, 112, 168),
	Radiant = Color3.fromRGB(214, 176, 96),
}

local function part(parent, name, size, colour, cf, shape, material)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = true
	p.Massless = true
	p.CFrame = cf
	if shape then
		p.Shape = shape
	end
	p.Parent = parent
	return p
end

-- ---------------------------------------------------------------- the face
-- The face sits on -Z, the front. Every feature is placed on the sphere itself: for a point dx, dy from the
-- head centre, the surface z is sqrt(r^2 - dx^2 - dy^2), so nothing floats off the skull.
local function face(model, centre, headSize, girl)
	local r = headSize / 2
	local function onFace(dx, dy, out)
		local inside = r * r - dx * dx - dy * dy
		local z = -math.sqrt(math.max(inside, 0)) - (out or 0.01)
		return CFrame.new(centre.X + dx, centre.Y + dy, centre.Z + z)
	end
	local eyeH = headSize * 0.34 -- a third of the head, set low
	local eyeW = eyeH * 0.86
	local gap = eyeW * 0.8
	local offset = (gap + eyeW) * 0.5
	local eyeDy = -headSize * 0.10
	for _, s in ipairs({ -1, 1 }) do
		local dx = s * offset
		-- white, coloured iris, black pupil, one big highlight
		part(model, "Chibi eye white", Vector3.new(eyeW, eyeH, eyeH * 0.34), WHITE,
			onFace(dx, eyeDy, 0.01), Enum.PartType.Ball)
		part(model, "Chibi iris", Vector3.new(eyeW * 0.64, eyeH * 0.70, eyeH * 0.18),
			IRIS[girl.family] or IRIS.Verdant, onFace(dx, eyeDy - eyeH * 0.03, 0.045), Enum.PartType.Ball)
		part(model, "Chibi pupil", Vector3.new(eyeW * 0.30, eyeH * 0.34, eyeH * 0.10), INK,
			onFace(dx, eyeDy - eyeH * 0.03, 0.065), Enum.PartType.Ball)
		part(model, "Chibi eye shine", Vector3.new(eyeW * 0.24, eyeH * 0.22, eyeH * 0.08), WHITE,
			onFace(dx - s * eyeW * 0.14, eyeDy + eyeH * 0.16, 0.085), Enum.PartType.Ball, Enum.Material.Neon)
		-- one clean lash shape, a thin bar sitting on the top lid, tilted out
		part(model, "Chibi lash", Vector3.new(eyeW * 1.16, eyeH * 0.13, eyeH * 0.12), LASH,
			onFace(dx, eyeDy + eyeH * 0.46, 0.03) * CFrame.Angles(0, 0, math.rad(s * 7)))
		-- one soft blush band on the cheek, lower and further out than the eye
		part(model, "Chibi blush", Vector3.new(headSize * 0.26, headSize * 0.085, headSize * 0.05), BLUSH,
			onFace(s * headSize * 0.30, eyeDy - headSize * 0.16, 0.02) * CFrame.Angles(0, math.rad(s * 20), 0),
			Enum.PartType.Ball)
	end
	-- mouth: a short line, just under the eyes. No nose at all.
	part(model, "Chibi mouth", Vector3.new(eyeW * 0.58, eyeH * 0.16, eyeH * 0.10), MOUTH,
		onFace(0, eyeDy - headSize * 0.20, 0.03), Enum.PartType.Ball)
end

-- ---------------------------------------------------------------- the hair
local function hair(model, centre, headSize, girl)
	local r = headSize / 2
	local c = girl.hair
	local style = girl.style or "bob"
	-- crown: always the same cap, then her style on top of it
	part(model, "Chibi hair cap", Vector3.new(headSize * 1.04, headSize * 0.62, headSize * 1.04), c,
		CFrame.new(centre.X, centre.Y + headSize * 0.30, centre.Z - 0.02), Enum.PartType.Ball)
	-- fringe: one soft band across the brow, cut lower over the middle
	part(model, "Chibi fringe", Vector3.new(headSize * 1.02, headSize * 0.34, headSize * 0.62), c,
		CFrame.new(centre.X, centre.Y + headSize * 0.30, centre.Z - r * 0.42) * CFrame.Angles(math.rad(-8), 0, 0),
		Enum.PartType.Ball)
	part(model, "Chibi fringe tuft", Vector3.new(headSize * 0.34, headSize * 0.20, headSize * 0.30), c,
		CFrame.new(centre.X - headSize * 0.22, centre.Y + headSize * 0.20, centre.Z - r * 0.78) * CFrame.Angles(math.rad(-14), 0, math.rad(10)),
		Enum.PartType.Ball)
	if style == "long" then
		part(model, "Chibi hair back", Vector3.new(headSize * 0.92, headSize * 1.5, headSize * 0.5), c,
			CFrame.new(centre.X, centre.Y - headSize * 0.36, centre.Z - r * 0.52), Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.18, headSize * 0.7, headSize * 0.16), c,
			CFrame.new(centre.X + r * 0.86, centre.Y - headSize * 0.18, centre.Z + 0.02) * CFrame.Angles(0, 0, math.rad(-8)),
			Enum.PartType.Ball)
	elseif style == "braid" then
		part(model, "Chibi braid", Vector3.new(headSize * 0.28, headSize * 1.05, headSize * 0.28), c,
			CFrame.new(centre.X + r * 0.72, centre.Y - headSize * 0.48, centre.Z - r * 0.30) * CFrame.Angles(math.rad(6), 0, math.rad(-6)),
			Enum.PartType.Ball)
		part(model, "Chibi braid tie", Vector3.new(headSize * 0.20, headSize * 0.10, headSize * 0.20), girl.familyColour,
			CFrame.new(centre.X + r * 0.74, centre.Y - headSize * 0.92, centre.Z - r * 0.32), Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.16, headSize * 0.62, headSize * 0.14), c,
			CFrame.new(centre.X - r * 0.80, centre.Y - headSize * 0.20, centre.Z - r * 0.10), Enum.PartType.Ball)
	elseif style == "tied" then
		part(model, "Chibi ponytail", Vector3.new(headSize * 0.34, headSize * 0.88, headSize * 0.34), c,
			CFrame.new(centre.X, centre.Y - headSize * 0.10, centre.Z - r * 1.02) * CFrame.Angles(math.rad(22), 0, 0),
			Enum.PartType.Ball)
		part(model, "Chibi hair tie", Vector3.new(headSize * 0.26, headSize * 0.12, headSize * 0.26), girl.familyColour,
			CFrame.new(centre.X, centre.Y + headSize * 0.16, centre.Z - r * 0.92), Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.15, headSize * 0.55, headSize * 0.14), c,
			CFrame.new(centre.X + r * 0.82, centre.Y - headSize * 0.10, centre.Z + r * 0.20), Enum.PartType.Ball)
	elseif style == "short" then
		part(model, "Chibi hair side", Vector3.new(headSize * 0.24, headSize * 0.36, headSize * 0.7), c,
			CFrame.new(centre.X - r * 0.92, centre.Y + headSize * 0.02, centre.Z - 0.02), Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.14, headSize * 0.34, headSize * 0.14), c,
			CFrame.new(centre.X + r * 0.90, centre.Y + headSize * 0.06, centre.Z + 0.02), Enum.PartType.Ball)
	else -- bob: a side panel each way, and one lock that breaks the outline
		for _, s in ipairs({ -1, 1 }) do
			part(model, "Chibi hair side", Vector3.new(headSize * 0.24, headSize * 0.66, headSize * 0.8), c,
				CFrame.new(centre.X + s * r * 0.92, centre.Y - headSize * 0.14, centre.Z - 0.03), Enum.PartType.Ball)
		end
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.16, headSize * 0.46, headSize * 0.15), c,
			CFrame.new(centre.X - r * 0.98, centre.Y - headSize * 0.34, centre.Z + r * 0.16), Enum.PartType.Ball)
	end
end

-- ---------------------------------------------------------------- the prop
local function prop(model, handCf, girl)
	local role = girl.role or "cutter"
	local wood = Color3.fromRGB(120, 92, 64)
	local metal = Color3.fromRGB(150, 152, 156)
	local at = handCf * CFrame.new(0, -0.10, 0.06)
	if role == "cutter" then
		part(model, "Chibi prop handle", Vector3.new(0.05, 0.30, 0.05), wood, at * CFrame.Angles(math.rad(14), 0, 0))
		part(model, "Chibi prop head", Vector3.new(0.22, 0.07, 0.07), metal, at * CFrame.new(0, 0.16, 0), Enum.PartType.Block)
	elseif role == "hauler" then
		part(model, "Chibi prop sack", Vector3.new(0.24, 0.24, 0.20), girl.familyColour, at * CFrame.new(0, -0.06, 0), Enum.PartType.Ball)
	elseif role == "guard" then
		part(model, "Chibi prop shield", Vector3.new(0.28, 0.34, 0.05), girl.cloth, at * CFrame.new(0, 0.02, 0.05))
		part(model, "Chibi prop shield trim", Vector3.new(0.30, 0.05, 0.06), girl.familyColour, at * CFrame.new(0, 0.18, 0.05))
	elseif role == "healer" then
		part(model, "Chibi prop bandage", Vector3.new(0.16, 0.16, 0.14), Color3.fromRGB(232, 224, 208), at, Enum.PartType.Cylinder)
		part(model, "Chibi prop bandage tie", Vector3.new(0.17, 0.04, 0.15), girl.familyColour, at * CFrame.new(0, 0.02, 0))
	elseif role == "scout" then
		part(model, "Chibi prop spyglass", Vector3.new(0.22, 0.07, 0.07), metal, at * CFrame.Angles(0, 0, math.rad(90)))
		part(model, "Chibi prop spyglass band", Vector3.new(0.04, 0.09, 0.09), girl.familyColour, at * CFrame.new(0.04, 0, 0))
	else -- light-bearer
		part(model, "Chibi prop lantern", Vector3.new(0.14, 0.18, 0.14), Color3.fromRGB(232, 196, 120), at, Enum.PartType.Ball, Enum.Material.Neon)
		local light = Instance.new("PointLight")
		light.Range = 4
		light.Brightness = 0.4
		light.Color = Color3.fromRGB(255, 214, 150)
		light.Parent = model:FindFirstChild("Chibi prop lantern")
	end
end

-- light or dark version of a colour, for the collar and the edges
local function lighten(c, amount)
	return Color3.new(
		math.clamp(c.R + amount, 0, 1),
		math.clamp(c.G + amount, 0, 1),
		math.clamp(c.B + amount, 0, 1)
	)
end

-- ---------------------------------------------------------------- the whole chibi
-- cf is the ground point under her feet, looking down her front (-Z is front)
function Chibi.build(parent, girl, cf, scale, anchored)
	local s = scale or 1
	local model = Instance.new("Model")
	model.Name = "Chibi_" .. girl.id
	model:SetAttribute("HG_Chibi", girl.id)

	local root = part(model, "Chibi root", Vector3.new(0.2, 0.2, 0.2), INK, cf * CFrame.new(0, 1.0 * s, 0))
	root.Transparency = 1
	model.PrimaryPart = root

	local skin = girl.skin
	local cloth = girl.cloth
	local trim = girl.familyColour or Color3.fromRGB(186, 146, 84)
	local headSize = Chibi.HEAD * s
	local bodyTop = 1.10 * s -- body runs from the feet to here, and the head sits on it

	-- legs and tiny feet, short and fat
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Chibi leg", Vector3.new(0.30 * s, 0.34 * s, 0.32 * s), skin,
			cf * CFrame.new(side * 0.19 * s, 0.40 * s, 0), Enum.PartType.Ball)
		part(model, "Chibi foot", Vector3.new(0.32 * s, 0.16 * s, 0.40 * s), Color3.fromRGB(72, 60, 52),
			cf * CFrame.new(side * 0.19 * s, 0.08 * s, 0.06 * s), Enum.PartType.Ball)
	end
	-- plush torso, round
	part(model, "Chibi body", Vector3.new(0.86 * s, 0.80 * s, 0.70 * s), cloth,
		cf * CFrame.new(0, 0.80 * s, 0), Enum.PartType.Ball)
	-- one big cloth shape over it
	part(model, "Chibi skirt", Vector3.new(0.92 * s, 0.36 * s, 0.76 * s), cloth,
		cf * CFrame.new(0, 0.50 * s, 0), Enum.PartType.Ball)
	-- high collar, and a thin trim in her family colour
	part(model, "Chibi collar", Vector3.new(0.60 * s, 0.16 * s, 0.54 * s), lighten(cloth, 0.18),
		cf * CFrame.new(0, bodyTop - 0.04 * s, 0), Enum.PartType.Ball)
	part(model, "Chibi trim", Vector3.new(0.64 * s, 0.05 * s, 0.58 * s), trim,
		cf * CFrame.new(0, bodyTop - 0.14 * s, 0), Enum.PartType.Ball)
	-- short fat arms and mitten hands, no fingers, no elbows
	local hands = {}
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Chibi arm", Vector3.new(0.24 * s, 0.46 * s, 0.26 * s), cloth,
			cf * CFrame.new(side * 0.50 * s, 0.82 * s, 0), Enum.PartType.Ball)
		local hand = part(model, "Chibi hand", Vector3.new(0.28 * s, 0.28 * s, 0.28 * s), skin,
			cf * CFrame.new(side * 0.52 * s, 0.58 * s, 0.02 * s), Enum.PartType.Ball)
		hands[side] = hand
	end
	-- head, as wide as it is tall, no neck, sitting on the body
	local headCentre = Vector3.new(cf.X, cf.Y + bodyTop + headSize * 0.5 - 0.02 * s, cf.Z)
	local headCF = CFrame.new(headCentre) * (cf - cf.Position)
	part(model, "Chibi head", Vector3.new(headSize, headSize, headSize), skin, headCF, Enum.PartType.Ball)
	face(model, headCentre, headSize, girl)
	hair(model, headCentre, headSize, girl)
	prop(model, hands[1].CFrame, girl)

	model.Parent = parent
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and d ~= root then
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = root
			weld.Part1 = d
			weld.Parent = d
			d.Anchored = anchored == true
		end
	end
	root.Anchored = anchored == true
	model:SetAttribute("HG_Build", string.format("%s/%s/%s/%s", girl.hairName, girl.style, girl.clothName, girl.role))
	return model
end

Chibi.lighten = lighten

-- a slow bob and a slight lean, driven on the client, so she reads alive without a Humanoid
function Chibi.animate(model, seed)
	local root = model.PrimaryPart
	if not root then
		return nil
	end
	local base = root.CFrame
	local phase = (seed or 0) * 0.7
	local t0 = os.clock()
	local conn
	conn = RunService.Heartbeat:Connect(function()
		if not model.Parent or model.PrimaryPart ~= root then
			conn:Disconnect()
			return
		end
		local t = os.clock() - t0
		local bob = math.sin(t * 2.1 + phase) * 0.035
		local lean = math.sin(t * 1.3 + phase) * 0.02
		root.CFrame = base * CFrame.new(0, bob, 0) * CFrame.Angles(math.rad(2), 0, math.rad(lean * 57.3))
		if (t % 6) < 0.05 then
			base = base -- keep the base steady, the bob is relative to it
		end
	end)
	return conn
end

return Chibi
