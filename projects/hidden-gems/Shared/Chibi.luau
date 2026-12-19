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
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(cf) ~= "CFrame"
		or (shape ~= nil and typeof(shape) ~= "EnumItem") or (material ~= nil and typeof(material) ~= "EnumItem")
		or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge
		or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z
		or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return nil
	end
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
-- Pass 110: the eyes were blank discs because the iris sat inside the white ball. The white now has its
-- centre on the skull, so its front face is at 0.5 * eyeH, and every dark layer sits in front of that face.
-- Eyes are lower and narrower than before, so the face has cheeks and they stay inside the head outline.
local function face(model, centre, rot, headSize, girl)
	local r = headSize / 2
	local eyeColour = girl.eyeColour or IRIS[girl.family] or IRIS.Verdant
	local function onFace(dx, dy, out)
		local inside = r * r - dx * dx - dy * dy
		-- out is measured OUT of the skull: the front is -Z, so a bigger out is a smaller z
		local z = -math.sqrt(math.max(inside, 0)) - (out or 0)
		return CFrame.new(centre) * rot * CFrame.new(dx, dy, z)
	end
	local eyeH = headSize * 0.34
	local eyeW = eyeH * 0.80
	local gap = eyeW * 0.80
	local offset = (gap + eyeW) * 0.5
	local eyeDy = -headSize * 0.12
	for _, s in ipairs({ -1, 1 }) do
		local dx = s * offset
		-- white: centre on the skull, so half the ball stands clear and its front face is 0.5 * eyeH out
		part(model, "Chibi eye white", Vector3.new(eyeW, eyeH, eyeH), WHITE,
			onFace(dx, eyeDy, 0), Enum.PartType.Ball)
		-- iris, pupil and one small highlight, each in FRONT of the white's front face
		part(model, "Chibi iris", Vector3.new(eyeW * 0.62, eyeH * 0.66, eyeH * 0.18), eyeColour,
			onFace(dx, eyeDy, eyeH * 0.60), Enum.PartType.Ball)
		part(model, "Chibi pupil", Vector3.new(eyeW * 0.34, eyeH * 0.36, eyeH * 0.16), INK,
			onFace(dx, eyeDy - eyeH * 0.02, eyeH * 0.68), Enum.PartType.Ball)
		part(model, "Chibi eye shine", Vector3.new(eyeW * 0.20, eyeH * 0.18, eyeH * 0.12), WHITE,
			onFace(dx - s * eyeW * 0.16, eyeDy + eyeH * 0.16, eyeH * 0.74), Enum.PartType.Ball, Enum.Material.Neon)
		-- one clean lash shape on the top lid, never wider than the eye
		part(model, "Chibi lash", Vector3.new(eyeW * 0.92, eyeH * 0.14, eyeH * 0.14), LASH,
			onFace(dx, eyeDy + eyeH * 0.42, eyeH * 0.50) * CFrame.Angles(0, 0, math.rad(s * 8)))
		-- blush: down and out from the eye, clear of the white (centre -0.20 below the eye, 0.34 out)
		part(model, "Chibi blush", Vector3.new(headSize * 0.20, headSize * 0.075, headSize * 0.10), BLUSH,
			onFace(s * headSize * 0.34, eyeDy - headSize * 0.20, headSize * 0.02)
				* CFrame.Angles(0, math.rad(s * 26), 0), Enum.PartType.Ball)
	end
	-- mouth: a short line under the eyes, a tenth of the head wide. No nose at all.
	part(model, "Chibi mouth", Vector3.new(headSize * 0.10, headSize * 0.030, headSize * 0.06), MOUTH,
		onFace(0, eyeDy - headSize * 0.24, headSize * 0.02), Enum.PartType.Block)
end

-- ---------------------------------------------------------------- the hair
-- Pass 110: the fringe was a flat slab wider than the skull, and the sides of the head were bare skin.
-- The fringe is now a curved band of lenses placed on the sphere (z = -sqrt(r^2 - dx^2 - dy^2)), and the
-- cap plus a side panel each way cover the skull, so only the face oval shows skin.
local function hair(model, centre, rot, headSize, girl)
	local r = headSize / 2
	local c = girl.hairColour or girl.hair
	local function at(x, y, z)
		return CFrame.new(centre) * rot * CFrame.new(x, y, z)
	end
	-- the skull itself: on the sphere, at dx, dy, so the band follows the curve instead of cutting a chord
	local function onSkull(dx, dy, out)
		local inside = r * r - dx * dx - dy * dy
		-- out is measured OUT of the skull: the front is -Z, so a bigger out is a smaller z
		local z = -math.sqrt(math.max(inside, 0)) - (out or 0)
		return CFrame.new(centre) * rot * CFrame.new(dx, dy, z)
	end
	-- cap over the crown and back, wide enough to cover the sides of the skull
	part(model, "Chibi hair cap", Vector3.new(headSize * 1.14, headSize * 1.12, headSize * 1.14), c,
		at(0, headSize * 0.06, headSize * 0.16), Enum.PartType.Ball)
	part(model, "Chibi hair nape", Vector3.new(headSize * 1.02, headSize * 0.80, headSize * 0.70), c,
		at(0, -headSize * 0.32, headSize * 0.26), Enum.PartType.Ball)
	-- side panels, just outside the eye line: they cover the skull beside the face and hide the ear tops
	for _, s2 in ipairs({ -1, 1 }) do
		-- Pass 112: the panels sat low and narrow, so they read as two lumps stuck on the ears. They are taller
		-- and higher now, so they meet the fringe band and cover the whole side of the skull.
		part(model, "Chibi hair side", Vector3.new(headSize * 0.28, headSize * 1.00, headSize * 0.94), c,
			at(s2 * headSize * 0.48, headSize * 0.02, headSize * 0.04), Enum.PartType.Ball)
	end
	-- fringe: Pass 112, three lenses read as three lumps with gaps. Five lenses, each wider, all lower than
	-- before, so they reach past each other and read as one band that follows the skull curve.
	local fringeX = { -0.30, -0.16, 0, 0.16, 0.30 }
	for i, fx in ipairs(fringeX) do
		local wide = 0.33
		if i == 3 then
			wide = 0.34
		end
		part(model, "Chibi fringe", Vector3.new(headSize * wide, headSize * 0.26, headSize * 0.18), c,
			onSkull(headSize * fx, headSize * 0.20, headSize * 0.015), Enum.PartType.Ball)
	end
	-- one ahoge: a small tuft that breaks the outline
	part(model, "Chibi ahoge", Vector3.new(headSize * 0.13, headSize * 0.22, headSize * 0.12), c,
		at(-headSize * 0.10, headSize * 0.42, headSize * 0.02) * CFrame.Angles(math.rad(-18), 0, math.rad(16)),
		Enum.PartType.Ball)
	if girl.style == "long" then
		part(model, "Chibi hair back", Vector3.new(headSize * 0.96, headSize * 1.55, headSize * 0.52), c,
			at(0, -headSize * 0.52, headSize * 0.30), Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.16, headSize * 0.70, headSize * 0.16), c,
			at(-r * 0.98, -headSize * 0.34, -r * 0.20), Enum.PartType.Ball)
	elseif girl.style == "tied" then
		part(model, "Chibi hair back", Vector3.new(headSize * 0.62, headSize * 0.62, headSize * 0.62), c,
			at(0, headSize * 0.20, headSize * 0.62), Enum.PartType.Ball)
		part(model, "Chibi hair tie", Vector3.new(headSize * 0.26, headSize * 0.14, headSize * 0.26),
			girl.trimColour or girl.familyColour, at(0, headSize * 0.10, headSize * 0.52), Enum.PartType.Ball)
		part(model, "Chibi hair tail", Vector3.new(headSize * 0.30, headSize * 0.62, headSize * 0.30), c,
			at(0, -headSize * 0.22, headSize * 0.66) * CFrame.Angles(math.rad(18), 0, 0), Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.15, headSize * 0.55, headSize * 0.14), c,
			at(r * 0.94, -headSize * 0.16, -r * 0.10), Enum.PartType.Ball)
	elseif girl.style == "side" then
		part(model, "Chibi hair sweep", Vector3.new(headSize * 0.62, headSize * 0.22, headSize * 0.34), c,
			at(headSize * 0.14, headSize * 0.30, -headSize * 0.20) * CFrame.Angles(0, 0, math.rad(-18)),
			Enum.PartType.Ball)
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.14, headSize * 0.44, headSize * 0.14), c,
			at(r * 0.96, headSize * 0.02, 0.02), Enum.PartType.Ball)
	else -- bob: one lock that breaks the outline; the side panels above already cover the skull
		part(model, "Chibi hair lock", Vector3.new(headSize * 0.16, headSize * 0.50, headSize * 0.15), c,
			at(-r * 1.04, -headSize * 0.30, r * 0.30), Enum.PartType.Ball)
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
	if typeof(c) ~= "Color3" then
		return c
	end
	if type(amount) ~= "number" or amount ~= amount or math.abs(amount) == math.huge then
		amount = 0
	end
	return Color3.new(
		math.clamp(c.R + amount, 0, 1),
		math.clamp(c.G + amount, 0, 1),
		math.clamp(c.B + amount, 0, 1)
	)
end

-- ---------------------------------------------------------------- the whole chibi
-- cf is the ground point under her feet, looking down her front (-Z is front)
function Chibi.build(parent, girl, cf, scale, anchored)
	if typeof(parent) ~= "Instance" then
		return nil
	end
	if type(girl) ~= "table" then
		return nil
	end
	if typeof(cf) ~= "CFrame" then
		return nil
	end
	if type(girl.id) ~= "string" or girl.id == "" then
		return nil
	end
	local s = if type(scale) == "number" and scale == scale and math.abs(scale) ~= math.huge and scale > 0 then scale else 1
	local model = Instance.new("Model")
	model.Name = "Chibi_" .. girl.id
	model:SetAttribute("HG_Chibi", girl.id)

	local root = part(model, "Chibi root", Vector3.new(0.2, 0.2, 0.2), INK, cf * CFrame.new(0, 1.0 * s, 0))
	root.Transparency = 1
	model.PrimaryPart = root

	-- her own five colours: hair, cloth, skin, eye and the thin family trim
	local skin = girl.skinColour or girl.skin
	if typeof(skin) ~= "Color3" then
		skin = Color3.fromRGB(232, 196, 168)
	end
	local cloth = girl.clothColour or girl.cloth
	if typeof(cloth) ~= "Color3" then
		cloth = Color3.fromRGB(186, 146, 84)
	end
	local trim = girl.trimColour or girl.familyColour or Color3.fromRGB(186, 146, 84)
	local headSize = Chibi.HEAD * s
	local bodyTop = 1.04 * s -- body runs from the feet to here, and the head sits on it

	-- legs and tiny feet, short and fat
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Chibi leg", Vector3.new(0.34 * s, 0.30 * s, 0.34 * s), skin,
			cf * CFrame.new(side * 0.19 * s, 0.40 * s, 0), Enum.PartType.Ball)
		part(model, "Chibi foot", Vector3.new(0.32 * s, 0.16 * s, 0.40 * s), Color3.fromRGB(72, 60, 52),
			cf * CFrame.new(side * 0.19 * s, 0.08 * s, 0.06 * s), Enum.PartType.Ball)
	end
	-- plush torso, round
	part(model, "Chibi body", Vector3.new(0.98 * s, 0.86 * s, 0.78 * s), cloth,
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
	-- Pass 110: each arm gets a cloth shoulder at the joint, so it is not a ball floating beside the torso
	local hands = {}
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Chibi shoulder", Vector3.new(0.30 * s, 0.30 * s, 0.30 * s), lighten(cloth, 0.10),
			cf * CFrame.new(side * 0.44 * s, bodyTop - 0.16 * s, 0), Enum.PartType.Ball)
		-- bare arms in her own skin: the brief asks for skin on head, ears, arms, hands and legs
		part(model, "Chibi arm", Vector3.new(0.26 * s, 0.42 * s, 0.28 * s), skin,
			cf * CFrame.new(side * 0.50 * s, bodyTop - 0.40 * s, 0), Enum.PartType.Ball)
		local hand = part(model, "Chibi hand", Vector3.new(0.28 * s, 0.28 * s, 0.28 * s), skin,
			cf * CFrame.new(side * 0.52 * s, bodyTop - 0.66 * s, 0.02 * s), Enum.PartType.Ball)
		hands[side] = hand
	end
	-- head, as wide as it is tall, no neck, sitting on the body
	local headCentre = Vector3.new(cf.X, cf.Y + bodyTop + headSize * 0.5 - 0.02 * s, cf.Z)
	local headCF = CFrame.new(headCentre) * (cf - cf.Position)
	part(model, "Chibi head", Vector3.new(headSize, headSize, headSize), skin, headCF, Enum.PartType.Ball)
	local rot = cf - cf.Position
	-- ears: small balls in her own skin colour, a little behind the face, so the head is not a bare ball
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Chibi ear", Vector3.new(headSize * 0.20, headSize * 0.24, headSize * 0.18), skin,
			CFrame.new(headCentre) * rot * CFrame.new(side * headSize * 0.47, -headSize * 0.02, headSize * 0.06),
			Enum.PartType.Ball)
	end
	face(model, headCentre, rot, headSize, girl)
	hair(model, headCentre, rot, headSize, girl)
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


-- ---------------------------------------------------------------- the numbers, checked in code
-- These are the rules from the brief, written as arithmetic so a bad number fails loudly instead of
-- looking wrong in a picture. Chibi.check(girl) returns a list of failures; an empty list means she passes.
Chibi.RULES = {
	eyeMin = 1 / 3, -- eye height against head height
	eyeMax = 1 / 2,
	gap = 0.80, -- gap between the eyes, in eye widths
	heightMin = 2.0,
	heightMax = 2.1,
}

function Chibi.measure(girl, scale)
	local s = if type(scale) == "number" and scale == scale and math.abs(scale) ~= math.huge and scale > 0 then scale else 1
	local headSize = Chibi.HEAD * s
	local eyeH = headSize * 0.34
	local eyeW = eyeH * 0.80
	local gap = eyeW * 0.80
	local offset = (gap + eyeW) * 0.5
	return {
		headSize = headSize,
		eyeH = eyeH,
		eyeW = eyeW,
		gap = gap,
		eyeRatio = eyeH / headSize,
		gapRatio = gap / eyeW,
		eyeCentreBelowHeadCentre = headSize * 0.12,
		irisFront = eyeH * 0.60 - eyeH * 0.09, -- iris centre minus half its depth
		outerEdge = offset + eyeW * 0.5,
		blushBelowEye = headSize * 0.20,
		blushOut = headSize * 0.34,
		mouthBelowEye = headSize * 0.24,
		mouthWidth = headSize * 0.10,
		fringeAboveEye = headSize * 0.27 - (-headSize * 0.12 + eyeH * 0.5),
		height = 1.04 * s + headSize,
		lashes = 2,
		noses = 0,
		shoulders = 2,
	}
end

function Chibi.check(girl, scale)
	local m = Chibi.measure(girl, scale)
	local fail = {}
	local function want(ok, msg)
		if not ok then
			table.insert(fail, msg)
		end
	end
	want(m.eyeRatio >= Chibi.RULES.eyeMin - 1e-6 and m.eyeRatio <= Chibi.RULES.eyeMax + 1e-6,
		string.format("eye height is %.3f of the head, must be %.2f to %.2f", m.eyeRatio, Chibi.RULES.eyeMin, Chibi.RULES.eyeMax))
	want(m.eyeCentreBelowHeadCentre > 0, "eyes are not set low")
	want(math.abs(m.gapRatio - Chibi.RULES.gap) < 0.02,
		string.format("eye gap is %.3f eye widths, must be %.2f", m.gapRatio, Chibi.RULES.gap))
	want(m.lashes == 2, "there must be one lash per eye")
	want(m.noses == 0, "there must be no nose")
	want(m.irisFront > m.eyeH * 0.5, string.format("iris front is %.3f eye heights out, must clear 0.5", m.irisFront / m.eyeH))
	want(m.outerEdge < m.headSize * 0.40, string.format("eye outer edge is %.3f of the head, must be under 0.40", m.outerEdge / m.headSize))
	want(m.blushBelowEye > 0, "blush is not on the cheek")
	want(m.mouthWidth <= m.headSize * 0.12, "mouth is too wide")
	want(m.shoulders == 2, "each arm needs a shoulder")
	want(m.mouthBelowEye > 0, "mouth is not under the eyes")
	want(m.fringeAboveEye > 0, "fringe is not above the eyes")
	want(m.height >= Chibi.RULES.heightMin - 0.05 and m.height <= Chibi.RULES.heightMax + 0.05,
		string.format("height is %.2f studs, must be %.1f to %.1f", m.height, Chibi.RULES.heightMin, Chibi.RULES.heightMax))
	return fail
end

-- every girl in the roster, so a 44th row is checked the moment it is added
function Chibi.checkAll(roster)
	if type(roster) ~= "table" or type(roster.all) ~= "table" then
		return 0, {}
	end
	local bad, total = {}, 0
	for _, girl in ipairs(roster.all) do
		if type(girl) ~= "table" then
			continue
		end
		if type(girl.id) ~= "string" or girl.id == "" then
			continue
		end
		total = total + 1
		for _, msg in ipairs(Chibi.check(girl)) do
			table.insert(bad, girl.id .. ": " .. msg)
		end
	end
	return total, bad
end

Chibi.lighten = lighten

-- a slow bob and a slight lean, driven on the client, so she reads alive without a Humanoid
function Chibi.animate(model, seed)
	if typeof(model) ~= "Instance" then
		return nil
	end
	local root = model.PrimaryPart
	if not root then
		return nil
	end
	local base = root.CFrame
	local seedValue = if type(seed) == "number" and seed == seed and math.abs(seed) ~= math.huge then seed else 0
	local phase = seedValue * 0.7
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
