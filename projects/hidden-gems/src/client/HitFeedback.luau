--!strict
-- Hit feel is cosmetic and client-local. The server sends the authoritative hit result;
-- this module adds hit-stop-length camera punch, a material-coloured flash and an impact
-- glyph without changing damage, drops or rewards.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Juice = require(Shared:WaitForChild("Juice"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local ActionCamera = require(script.Parent:WaitForChild("ActionCamera"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local gui = Instance.new("ScreenGui")
gui.Name = "HiddenGemsHitFeedback"
gui.ResetOnSpawn = false
gui.DisplayOrder = 28
gui.IgnoreGuiInset = true
gui.Parent = playerGui

local flash = Instance.new("Frame")
flash.Name = "ImpactFlash"
flash.Size = UDim2.fromScale(1, 1)
flash.BackgroundColor3 = Color3.fromRGB(255, 240, 210)
flash.BackgroundTransparency = 1
flash.BorderSizePixel = 0
flash.ZIndex = 10
flash.Parent = gui
local flashGradient = Instance.new("UIGradient")
flashGradient.Color = ColorSequence.new({
	ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 248, 220)),
	ColorSequenceKeypoint.new(0.18, Color3.fromRGB(255, 180, 100)),
	ColorSequenceKeypoint.new(0.5, Color3.fromRGB(20, 30, 44)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(4, 7, 12)),
})
flashGradient.Rotation = 90
flashGradient.Transparency = NumberSequence.new({
	NumberSequenceKeypoint.new(0, 0.35),
	NumberSequenceKeypoint.new(0.28, 0.92),
	NumberSequenceKeypoint.new(1, 1),
})
flashGradient.Parent = flash

local HitFeedback = {}
local lastSerial = ""
local connection: RBXScriptConnection? = nil
-- Live strike sounds, so stopping the module mid-run cannot leave one playing forever.
local sounds: { Sound } = {}

local function material_color(material: string): Color3
	local cue = Juice.material_cue(material)
	if cue == "Glass" then
		return Color3.fromRGB(130, 238, 255)
	elseif cue == "Metal" then
		return Color3.fromRGB(255, 228, 150)
	elseif cue == "VolcanicGlass" then
		return Color3.fromRGB(255, 108, 70)
	end
	return Color3.fromRGB(246, 210, 160)
end

-- One short light per strike, in the material colour, gone in a quarter second. It is
-- local, so a busy vein costs the server nothing and every player sees their own flash.
local function strike_light(anchor: BasePart, color: Color3, power: number, rarity: string): ()
	local light = Instance.new("PointLight")
	light.Name = "StrikeLight"
	light.Color = color
	light.Brightness = math.clamp(1.6 + power * 0.35, 1.6, 4.2)
	light.Range = math.clamp(10 + power * 1.2, 10, 26)
	light.Shadows = false
	light.Parent = anchor
	local life = Juice.light_lifetime(rarity)
	TweenService:Create(light, TweenInfo.new(life, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Brightness = 0 }):Play()
	task.delay(life + 0.02, function()
		if light.Parent then
			light:Destroy()
		end
	end)
end

-- A short material sound at the strike point, pitched per hit from the strike serial so
-- a run of swings does not sound like one sample on loop.
local function strike_sound(anchor: BasePart, serial: number, power: number): ()
	local cue = SoundAssets.cue("PickaxeImpact")
	local sound = Instance.new("Sound")
	sound.Name = "StrikeSound"
	sound.SoundId = cue.id
	sound.Volume = math.clamp(cue.volume * (0.75 + power * 0.08), 0.15, 1)
	sound.PlaybackSpeed = Juice.pitch(serial * 7 + 3)
	sound.RollOffMaxDistance = cue.maxDistance or 48
	sound.RollOffMode = Enum.RollOffMode.InverseTapered
	sound.Parent = anchor
	sound:Play()
	table.insert(sounds, sound)
	task.delay(2.5, function()
		if sound.Parent then
			sound:Destroy()
		end
	end)
end

local function impact_glyph(position: Vector3, power: number, material: string, rarity: string)
	local anchor = Instance.new("Part")
	anchor.Name = "HitFeedbackAnchor"
	anchor.Size = Vector3.new(0.1, 0.1, 0.1)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.Position = position
	anchor.Parent = workspace
	-- A real spark burst at the hit point, not only on the pickaxe head. The anchor is
	-- transparent and short-lived; the particles carry the material colour.
	local sparks = Instance.new("ParticleEmitter")
	sparks.Name = "HitSparks"
	sparks.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	sparks.Rate = 0
	sparks.Lifetime = NumberRange.new(0.18, 0.24)
	sparks.Speed = NumberRange.new(6, 12)
	sparks.SpreadAngle = Vector2.new(60, 60)
	sparks.Size = NumberSequence.new(0.14)
	sparks.LightEmission = 1
	sparks.Color = ColorSequence.new(material_color(material))
	sparks.Parent = anchor
	sparks:Emit(14)
	local billboard = Instance.new("BillboardGui")
	billboard.Name = "HitFeedback"
	billboard.Size = UDim2.fromOffset(118, 46)
	billboard.StudsOffset = Vector3.new(0, 3.2, 0)
	billboard.AlwaysOnTop = true
	billboard.MaxDistance = 65
	billboard.Parent = anchor
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBlack
	label.Text = string.format("%s  %.1fx", string.upper(material), power)
	label.TextColor3 = material_color(material)
	label.TextSize = if rarity == "Legendary" then 18 else 14
	label.TextStrokeColor3 = Color3.fromRGB(8, 12, 18)
	label.TextStrokeTransparency = 0.3
	label.Parent = billboard
	TweenService:Create(label, TweenInfo.new(0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Position = UDim2.fromOffset(0, -22),
		TextTransparency = 1,
	}):Play()
	task.delay(0.26, function()
		anchor:Destroy()
	end)
end

local function fade_flash(color: Color3, duration: number)
	flash.BackgroundColor3 = color
	flashGradient.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, color:Lerp(Color3.new(1, 1, 1), 0.25)),
		ColorSequenceKeypoint.new(0.2, color),
		ColorSequenceKeypoint.new(0.55, Color3.fromRGB(20, 30, 44)),
		ColorSequenceKeypoint.new(1, Color3.fromRGB(4, 7, 12)),
	})
	flash.BackgroundTransparency = 0.7
	TweenService:Create(flash, TweenInfo.new(math.max(0.12, duration), Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		BackgroundTransparency = 1,
	}):Play()
end

local function handle(event: string)
	local serial, powerText, material, rarity, xText, yText, zText, amplitudeText = string.match(
		event,
		"^(%d+)|([%d%.]+)|([^|]*)|([^|]*)|([%-%d%.]+)|([%-%d%.]+)|([%-%d%.]+)|([%d%.]+)$"
	)
	if not serial or serial == lastSerial then
		return
	end
	lastSerial = serial
	local power = tonumber(powerText) or 1
	local x = tonumber(xText) or 0
	local y = tonumber(yText) or 0
	local z = tonumber(zText) or 0
	local amplitude = tonumber(amplitudeText) or 0.2
	local color = material_color(material)
	local hitstop = Juice.hitstop(power)
	local shake = Juice.shake(power, rarity)
	ActionCamera.hitstop(hitstop)
	fade_flash(color, hitstop)
	ActionCamera.shake(math.clamp(amplitude * 0.045, 0.015, 0.09), shake.duration, shake.frequency)
	impact_glyph(Vector3.new(x, y, z), power, material, rarity)
	-- The light and the sound hang on the same short-lived anchor the sparks use, so a
	-- fast chain of hits cannot pile up parts in the world.
	local anchor = Instance.new("Part")
	anchor.Name = "StrikeAnchor"
	anchor.Size = Vector3.new(0.1, 0.1, 0.1)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.CastShadow = false
	anchor.Position = Vector3.new(x, y, z)
	anchor.Parent = workspace
	strike_light(anchor, color, power, rarity)
	strike_sound(anchor, tonumber(serial) or 0, power)
	task.delay(0.9, function()
		if anchor.Parent then
			anchor:Destroy()
		end
	end)
end

function HitFeedback.start()
	connection = player:GetAttributeChangedSignal("LastHitEvent"):Connect(function()
		local event = player:GetAttribute("LastHitEvent")
		if typeof(event) == "string" then
			handle(event)
		end
	end)
	local existing = player:GetAttribute("LastHitEvent")
	if typeof(existing) == "string" then
		handle(existing)
	end
end

function HitFeedback.stop()
	if connection then
		connection:Disconnect()
		connection = nil
	end
	for _, sound in sounds do
		if sound.Parent then
			sound:Destroy()
		end
	end
	sounds = {}
end

return HitFeedback
