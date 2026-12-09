--!strict
-- v58 local ocean grade. It runs only while the local character is below the waterline
-- and outside Cinder. The server's DayNight pass owns the surface; DepthAtmosphere owns
-- Cinder; this module owns the six marine bands and restores the captured surface values
-- as soon as the player climbs out.
--
-- Every value here is cosmetic and local. No reward, cooldown or survival number reads it.

local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Abyss = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Abyss"))
local player = Players.LocalPlayer

local AbyssAtmosphere = {}

type Target = {
	fog: { number },
	fogEnd: number,
	ambient: { number },
	outdoor: { number },
	brightness: number,
	density: number,
}

local TARGETS: { [string]: Target } = {
	reef = { fog = { 72, 178, 186 }, fogEnd = 420, ambient = { 88, 116, 120 }, outdoor = { 104, 138, 142 }, brightness = 1.45, density = 0.16 },
	kelp = { fog = { 26, 92, 82 }, fogEnd = 280, ambient = { 58, 86, 80 }, outdoor = { 70, 100, 92 }, brightness = 1.18, density = 0.26 },
	twilight = { fog = { 22, 34, 82 }, fogEnd = 190, ambient = { 38, 50, 88 }, outdoor = { 48, 62, 108 }, brightness = 0.92, density = 0.38 },
	ruins = { fog = { 30, 52, 68 }, fogEnd = 150, ambient = { 30, 44, 54 }, outdoor = { 38, 54, 68 }, brightness = 0.8, density = 0.48 },
	trench = { fog = { 10, 18, 44 }, fogEnd = 100, ambient = { 16, 24, 54 }, outdoor = { 20, 30, 68 }, brightness = 0.68, density = 0.6 },
	vent = { fog = { 34, 18, 26 }, fogEnd = 82, ambient = { 56, 30, 28 }, outdoor = { 68, 36, 32 }, brightness = 0.86, density = 0.68 },
}

local base = {
	ambient = Lighting.Ambient,
	outdoor = Lighting.OutdoorAmbient,
	fog = Lighting.FogColor,
	fogEnd = Lighting.FogEnd,
	brightness = Lighting.Brightness,
	shift = Lighting.ColorShift_Top,
	density = 0,
	color = Color3.fromRGB(158, 186, 212),
	decay = Color3.fromRGB(82, 96, 120),
}
local atmosphere: Atmosphere? = nil
local ownsAtmosphere = false
local active = false
local started = false

local function color(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

local function ensure_atmosphere(): Atmosphere
	local current = atmosphere
	if current and current.Parent then
		return current
	end
	local existing = Lighting:FindFirstChildOfClass("Atmosphere")
	if existing then
		atmosphere = existing
		ownsAtmosphere = false
	else
		local created = Instance.new("Atmosphere")
		created.Name = "HiddenGemsAbyssAtmosphere"
		created.Density = 0
		created.Offset = 0.1
		created.Color = Color3.fromRGB(158, 186, 212)
		created.Decay = Color3.fromRGB(82, 96, 120)
		created.Glare = 0.15
		created.Haze = 0.2
		created.Parent = Lighting
		atmosphere = created
		ownsAtmosphere = true
	end
	return atmosphere :: Atmosphere
end

local function capture(): ()
	base.ambient = Lighting.Ambient
	base.outdoor = Lighting.OutdoorAmbient
	base.fog = Lighting.FogColor
	base.fogEnd = Lighting.FogEnd
	base.brightness = Lighting.Brightness
	base.shift = Lighting.ColorShift_Top
	local current = ensure_atmosphere()
	base.density = current.Density
	base.color = current.Color
	base.decay = current.Decay
end

local function restore(): ()
	if not active then
		return
	end
	Lighting.Ambient = base.ambient
	Lighting.OutdoorAmbient = base.outdoor
	Lighting.FogColor = base.fog
	Lighting.FogEnd = base.fogEnd
	Lighting.Brightness = base.brightness
	Lighting.ColorShift_Top = base.shift
	local current = atmosphere
	if current then
		current.Density = base.density
		current.Color = base.color
		current.Decay = base.decay
		if ownsAtmosphere then
			current:Destroy()
			atmosphere = nil
			ownsAtmosphere = false
		end
	end
	active = false
end

local function target_for(zone: string): Target
	return TARGETS[zone] or TARGETS.trench
end

local function apply(target: Target): ()
	local current = atmosphere
	if not current then
		return
	end
	local alpha = 0.06
	Lighting.Ambient = Lighting.Ambient:Lerp(color(target.ambient), alpha)
	Lighting.OutdoorAmbient = Lighting.OutdoorAmbient:Lerp(color(target.outdoor), alpha)
	Lighting.FogColor = Lighting.FogColor:Lerp(color(target.fog), alpha)
	Lighting.FogEnd += (target.fogEnd - Lighting.FogEnd) * alpha
	Lighting.Brightness += (target.brightness - Lighting.Brightness) * alpha
	Lighting.ColorShift_Top = Lighting.ColorShift_Top:Lerp(color(target.fog), alpha * 0.35)
	current.Density += (target.density - current.Density) * alpha
	current.Color = current.Color:Lerp(color(target.fog), alpha)
end

local function root_y(): number
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root.Position.Y else 0
end

function AbyssAtmosphere.start(): ()
	if started then
		return
	end
	started = true
	RunService.Heartbeat:Connect(function()
		local y = root_y()
		local zone_id = player:GetAttribute("AbyssZone")
		local zone = if type(zone_id) == "string" and zone_id ~= "surface" then zone_id else nil
		local cinder = player:GetAttribute("Zone") == "cinder"
		local submerged = y < -2 or player:GetAttribute("Submerged") == true
		if cinder or not submerged then
			restore()
			return
		end
		if not active then
			ensure_atmosphere()
			capture()
			active = true
		end
		local depth = math.max(0, -y)
		local depthZone = Abyss.zone_at(-depth)
		local target = target_for(if depthZone then depthZone.id else (zone or "trench"))
		apply(target)
	end)
end

function AbyssAtmosphere.stop(): ()
	started = false
	restore()
end

return AbyssAtmosphere
