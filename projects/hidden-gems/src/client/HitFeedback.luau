--!strict
-- Hit feel is cosmetic and client-local. The server sends the authoritative hit result;
-- this module adds hit-stop-length camera punch, a material-coloured flash and an impact
-- glyph without changing damage, drops or rewards.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Juice = require(Shared:WaitForChild("Juice"))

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
local activeShake = false
local freezeToken = 0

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

-- A true server-side world pause is not safe in a shared Roblox server, so the local
-- hit-stop holds the camera lens for the authored 18-34 ms. This is the client-side
-- freeze that makes a hit read as impact rather than only as a flash; it yields to a
-- cutscene, which owns the camera itself.
local function freeze_camera(duration: number): ()
	local camera = workspace.CurrentCamera
	if not camera or camera.CameraType == Enum.CameraType.Scriptable then
		return
	end
	if player:GetAttribute("CutsceneActive") == true then
		return
	end
	freezeToken += 1
	local token = freezeToken
	local previousType = camera.CameraType
	camera.CameraType = Enum.CameraType.Scriptable
	task.delay(duration, function()
		if token ~= freezeToken or not camera.Parent then
			return
		end
		if camera.CameraType == Enum.CameraType.Scriptable and player:GetAttribute("CutsceneActive") ~= true then
			camera.CameraType = previousType
		end
	end)
end

local function shake_camera(amplitude: number, duration: number, frequency: number)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid or player:GetAttribute("CutsceneActive") == true then
		return
	end
	if activeShake then
		return
	end
	activeShake = true
	local start = os.clock()
	local connectionShake: RBXScriptConnection
	connectionShake = RunService.RenderStepped:Connect(function()
		local elapsed = os.clock() - start
		if elapsed >= duration or not humanoid.Parent then
			humanoid.CameraOffset = Vector3.zero
			connectionShake:Disconnect()
			activeShake = false
			return
		end
		local falloff = 1 - elapsed / duration
		local phase = os.clock() * frequency
		humanoid.CameraOffset = Vector3.new(
			math.sin(phase * 1.7) * amplitude * falloff,
			math.cos(phase * 2.1) * amplitude * 0.7 * falloff,
			math.sin(phase * 2.9) * amplitude * 0.35 * falloff
		)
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
	freeze_camera(hitstop)
	fade_flash(color, hitstop)
	shake_camera(math.clamp(amplitude * 0.045, 0.015, 0.09), shake.duration, shake.frequency)
	impact_glyph(Vector3.new(x, y, z), power, material, rarity)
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
end

return HitFeedback
