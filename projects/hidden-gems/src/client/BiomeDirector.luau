--!strict
-- Smooth zone grade. DayNight, DepthAtmosphere and AbyssAtmosphere keep their ownership
-- of fog, ambient and the sun; this module adds only its own colour correction, bloom,
-- an accent glow ring under the player and a low-rate ambient particle family.
--
-- Every value is cosmetic and client-local. Nothing here reads or writes a reward.

local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Showcase = require(Shared:WaitForChild("Showcase"))

local player = Players.LocalPlayer

local BiomeDirector = {}

local started = false
local grade: ColorCorrectionEffect? = nil
local bloom: BloomEffect? = nil
local ring: Model? = nil
local ringParts: { Part } = {}
local ringLight: PointLight? = nil
local ambient: Part? = nil
local emitter: ParticleEmitter? = nil
local current = Showcase.zone("neutral")
local target = Showcase.zone("neutral")
local targetKey = "neutral"
local connection: RBXScriptConnection? = nil

local TEXTURES: { [string]: string } = {
	mote = "rbxasset://textures/particles/sparkles_main.dds",
	ember = "rbxasset://textures/particles/fire_main.dds",
	bubble = "rbxasset://textures/particles/sparkles_main.dds",
}

local function color(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

local function make_effect(name: string): ColorCorrectionEffect
	local effect = Instance.new("ColorCorrectionEffect")
	effect.Name = name
	effect.Enabled = true
	effect.Parent = Lighting
	return effect
end

local function make_bloom(): BloomEffect
	local effect = Instance.new("BloomEffect")
	effect.Name = "HiddenGemsShowcaseBloom"
	effect.Enabled = true
	effect.Parent = Lighting
	return effect
end

-- A thin segmented ring reads as a painted lane guide. The old 8-stud neon disc
-- read as a solid pad and washed out the floor under the player.
local function make_ring(): Model
	local model = Instance.new("Model")
	model.Name = "HiddenGemsAccentRing"
	model.Parent = workspace
	ringParts = {}
	for index = 1, 24 do
		local angle = (index - 1) / 24 * math.pi * 2
		local part = Instance.new("Part")
		part.Name = "Segment"
		part.Size = Vector3.new(0.18, 0.05, 0.66)
		part.CFrame = CFrame.new(math.cos(angle) * 2.6, 0, math.sin(angle) * 2.6) * CFrame.Angles(0, -angle, 0)
		part.Material = Enum.Material.Neon
		part.Color = color(current.accent)
		part.Transparency = 0.15
		part.Anchored = true
		part.CanCollide = false
		part.CanQuery = false
		part.CanTouch = false
		part.CastShadow = false
		part.Parent = model
		table.insert(ringParts, part)
	end
	local lightAnchor = Instance.new("Part")
	lightAnchor.Name = "RingLight"
	lightAnchor.Size = Vector3.new(0.2, 0.2, 0.2)
	lightAnchor.Transparency = 1
	lightAnchor.Anchored = true
	lightAnchor.CanCollide = false
	lightAnchor.CanQuery = false
	lightAnchor.CanTouch = false
	lightAnchor.CastShadow = false
	lightAnchor.Parent = model
	ringLight = Instance.new("PointLight")
	ringLight.Color = color(current.accent)
	ringLight.Brightness = 1.1
	ringLight.Range = 9
	ringLight.Parent = lightAnchor
	return model
end

local function make_ambient(): (Part, ParticleEmitter)
	local part = Instance.new("Part")
	part.Name = "HiddenGemsAmbientMotes"
	part.Size = Vector3.new(0.1, 0.1, 0.1)
	part.Transparency = 1
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Parent = workspace
	local particles = Instance.new("ParticleEmitter")
	particles.Name = "ZoneMotes"
	particles.Texture = TEXTURES[current.particle]
	particles.Rate = current.particleRate
	particles.Lifetime = NumberRange.new(2.2, 4.2)
	particles.Speed = NumberRange.new(current.particleSpeed * 0.4, current.particleSpeed)
	particles.SpreadAngle = Vector2.new(70, 70)
	particles.Size = NumberSequence.new(0.16)
	particles.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.55),
		NumberSequenceKeypoint.new(0.7, 0.75),
		NumberSequenceKeypoint.new(1, 1),
	})
	particles.Color = ColorSequence.new(color(current.accent))
	particles.LightEmission = 0.7
	particles.LightInfluence = 0.2
	particles.Parent = part
	return part, particles
end

local function read_key(): string
	local territory = player:GetAttribute("Territory")
	local zone = player:GetAttribute("Zone")
	local abyss = player:GetAttribute("AbyssZone")
	local submerged = player:GetAttribute("Submerged") == true
	return Showcase.zone_for(
		if type(territory) == "string" then territory else nil,
		if type(zone) == "string" then zone else nil,
		if type(abyss) == "string" then abyss else nil,
		submerged
	)
end

local function apply(style: Showcase.Style, particles: boolean): ()
	if grade then
		grade.TintColor = color(style.tint)
		grade.Saturation = style.saturation
		grade.Contrast = style.contrast
		grade.Brightness = style.brightness
	end
	if bloom then
		bloom.Intensity = style.bloomIntensity
		bloom.Size = style.bloomSize
		bloom.Threshold = style.bloomThreshold
	end
	-- The ring only changes colour on a zone change. Writing 24 parts every frame
	-- was needless work for a static guide.
	if ring and particles then
		local accent = color(style.accent)
		for _, part in ringParts do
			part.Color = accent
			part.Transparency = 0.08 + (1 - style.glow) * 0.3
		end
		if ringLight then
			ringLight.Color = accent
		end
	end
	-- Emitter properties build a ColorSequence and a NumberRange. Do that on a zone
	-- change, not on every rendered frame.
	if particles and emitter then
		emitter.Color = ColorSequence.new(color(style.accent))
		emitter.Rate = style.particleRate
		emitter.Speed = NumberRange.new(style.particleSpeed * 0.4, style.particleSpeed)
		local texture = TEXTURES[style.particle]
		if texture and emitter.Texture ~= texture then
			emitter.Texture = texture
		end
	end
end

local function follow(): ()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local submerged = player:GetAttribute("Submerged") == true
	if not root or not root:IsA("BasePart") then
		if ring then
			ring:PivotTo(CFrame.new(0, -500, 0))
		end
		if ambient then
			ambient.Position = Vector3.new(0, -500, 0)
		end
		return
	end
	if ring then
		local y = root.Position.Y - 2.72
		ring:PivotTo(CFrame.new(root.Position.X, if submerged then y - 200 else y, root.Position.Z))
	end
	if ringLight then
		ringLight.Brightness = 0.95 + math.sin(os.clock() * 2.2) * 0.25
	end
	if ambient then
		ambient.Position = root.Position + Vector3.new(0, 6, 0)
	end
end

local function tick(delta: number): ()
	local key = read_key()
	local changed = key ~= targetKey
	if changed then
		targetKey = key
		target = Showcase.zone(key)
		Lighting:SetAttribute("ShowcaseZone", key)
	end
	local blend = 1 - math.exp(-delta * 2.6)
	current = Showcase.blend(current, target, blend)
	apply(current, changed)
	follow()
end

function BiomeDirector.start(): ()
	if started then
		return
	end
	started = true
	targetKey = read_key()
	current = Showcase.zone(targetKey)
	target = current
	grade = make_effect("HiddenGemsShowcaseGrade")
	bloom = make_bloom()
	ring = make_ring()
	local part, particles = make_ambient()
	ambient = part
	emitter = particles
	Lighting:SetAttribute("ShowcaseZone", targetKey)
	apply(current, true)
	connection = RunService.RenderStepped:Connect(tick)
end

function BiomeDirector.stop(): ()
	started = false
	if connection then
		connection:Disconnect()
		connection = nil
	end
	if grade then
		grade:Destroy()
		grade = nil
	end
	if bloom then
		bloom:Destroy()
		bloom = nil
	end
	if ring then
		ring:Destroy()
		ring = nil
		ringParts = {}
		ringLight = nil
	end
	if ambient then
		ambient:Destroy()
		ambient = nil
	end
	emitter = nil
end

function BiomeDirector.zone_key(): string
	return targetKey
end

return BiomeDirector
