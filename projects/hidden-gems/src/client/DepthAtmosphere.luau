--!strict
-- Depth is a local mood, not a global property: two players on different Cinder tiers
-- must see different fog without fighting over Lighting. The server publishes the
-- zone and depth tier; this module only reads them and eases local Lighting.
--
-- Critical rule: outside Cinder this module is a complete no-op. The server's DayNight
-- system owns the surface Lighting, and a client heartbeat must never overwrite it.

local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local DayCycle = require(Shared:WaitForChild("DayCycle"))
local Deepworks = require(Shared:WaitForChild("Deepworks"))

local player = Players.LocalPlayer

local DepthAtmosphere = {}

local depthGui = Instance.new("ScreenGui")
depthGui.Name = "HiddenGemsDepthHUD"
depthGui.ResetOnSpawn = false
depthGui.DisplayOrder = 24
depthGui.Parent = player:WaitForChild("PlayerGui")
local depthPill = Instance.new("Frame")
depthPill.AnchorPoint = Vector2.new(0.5, 0)
depthPill.Position = UDim2.new(0.5, 0, 0, 54)
depthPill.Size = UDim2.fromOffset(284, 28)
depthPill.BackgroundColor3 = Color3.fromRGB(8, 12, 20)
depthPill.BackgroundTransparency = 0.15
depthPill.BorderSizePixel = 0
depthPill.Visible = false
depthPill.Parent = depthGui
local depthCorner = Instance.new("UICorner")
depthCorner.CornerRadius = UDim.new(0, 8)
depthCorner.Parent = depthPill
local depthStroke = Instance.new("UIStroke")
depthStroke.Color = Color3.fromRGB(255, 148, 84)
depthStroke.Transparency = 0.45
depthStroke.Thickness = 1
depthStroke.Parent = depthPill
local depthLabel = Instance.new("TextLabel")
depthLabel.BackgroundTransparency = 1
depthLabel.Size = UDim2.fromScale(1, 1)
depthLabel.Font = Enum.Font.GothamBold
depthLabel.Text = "CINDER DESCENT · EMBER SHELF · −40 m"
depthLabel.TextColor3 = Color3.fromRGB(255, 208, 146)
depthLabel.TextSize = 10
depthLabel.Parent = depthPill

-- Every surface property this module can touch is captured together at the transition
-- into Cinder. No Lighting or Atmosphere is created or changed at module load: outside
-- Cinder this client module must not add an Atmosphere or write Lighting, because DayNight
-- owns the surface. If the server already made an Atmosphere, the depth pass reuses that
-- instance locally instead of stacking a second atmosphere on top of it.
local base = {
	ambient = Lighting.Ambient,
	outdoorAmbient = Lighting.OutdoorAmbient,
	fogColor = Lighting.FogColor,
	fogEnd = Lighting.FogEnd,
	brightness = Lighting.Brightness,
	colorShiftTop = Lighting.ColorShift_Top,
	atmosphereDensity = 0,
	atmosphereColor = Color3.fromRGB(158, 186, 212),
	atmosphereDecay = Color3.fromRGB(82, 96, 120),
}

local atmosphere: Atmosphere? = nil
local ownsAtmosphere = false
local currentLevel = 0
local active = false
local started = false

local function color_from(values: { number }): Color3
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
		created.Name = "HiddenGemsDepthAtmosphere"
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

local function target_level(): number
	if player:GetAttribute("Zone") ~= "cinder" then
		return 0
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local y = if root and root:IsA("BasePart") then root.Position.Y else 0
	return Deepworks.depth_level(y)
end

local function capture_surface(): ()
	local current = atmosphere
	base.ambient = Lighting.Ambient
	base.outdoorAmbient = Lighting.OutdoorAmbient
	base.fogColor = Lighting.FogColor
	base.fogEnd = Lighting.FogEnd
	base.brightness = Lighting.Brightness
	base.colorShiftTop = Lighting.ColorShift_Top
	base.atmosphereDensity = if current then current.Density else 0
	base.atmosphereColor = if current then current.Color else Color3.fromRGB(158, 186, 212)
	base.atmosphereDecay = if current then current.Decay else Color3.fromRGB(82, 96, 120)
end

local function surface_sample(): DayCycle.Sample?
	local phase = Lighting:GetAttribute("DayPhase")
	if typeof(phase) ~= "number" then
		return nil
	end
	return DayCycle.sample(phase)
end

local function restore(): ()
	-- A stop before the first descent must not touch the surface at all.
	local current = atmosphere
	if not active and not current then
		return
	end
	-- Prefer the live DayNight curve when the server has published one. A captured base
	-- from several minutes ago would flash an old sunrise on the quarry before the next
	-- server tick corrects it.
	local sample = surface_sample()
	if sample then
		Lighting.Ambient = color_from(sample.ambient)
		Lighting.OutdoorAmbient = color_from(sample.outdoorAmbient)
		Lighting.FogColor = color_from(sample.fogColor)
		Lighting.FogEnd = sample.fogEnd
		Lighting.Brightness = sample.brightness
		Lighting.ColorShift_Top = Color3.fromRGB(0, 0, 0)
		if current then
			current.Density = sample.atmosphereDensity
			current.Color = color_from(sample.atmosphereColor)
			current.Decay = color_from(sample.atmosphereDecay)
		end
	else
		Lighting.Ambient = base.ambient
		Lighting.OutdoorAmbient = base.outdoorAmbient
		Lighting.FogColor = base.fogColor
		Lighting.FogEnd = base.fogEnd
		Lighting.Brightness = base.brightness
		Lighting.ColorShift_Top = base.colorShiftTop
		if current then
			current.Density = base.atmosphereDensity
			current.Color = base.atmosphereColor
			current.Decay = base.atmosphereDecay
		end
	end
	if ownsAtmosphere and current then
		current:Destroy()
		atmosphere = nil
		ownsAtmosphere = false
	end
	active = false
end

local function apply(alpha: number, level: number): ()
	local current = atmosphere
	if not current then
		return
	end
	local target = Deepworks.atmosphere(level)
	Lighting.Ambient = Lighting.Ambient:Lerp(color_from(target.ambient), alpha)
	Lighting.OutdoorAmbient = Lighting.OutdoorAmbient:Lerp(color_from(target.outdoorAmbient), alpha)
	Lighting.FogColor = Lighting.FogColor:Lerp(color_from(target.fogColor), alpha)
	Lighting.FogEnd += (target.fogEnd - Lighting.FogEnd) * alpha
	Lighting.Brightness += (target.brightness - Lighting.Brightness) * alpha
	Lighting.ColorShift_Top = Lighting.ColorShift_Top:Lerp(color_from(target.fogColor), alpha * 0.45)
	current.Density += (target.density - current.Density) * alpha
	current.Color = current.Color:Lerp(color_from(target.fogColor), alpha)
end

function DepthAtmosphere.start()
	if started then
		return
	end
	started = true
	RunService.Heartbeat:Connect(function()
		local zone = player:GetAttribute("Zone")
		depthPill.Visible = zone == "cinder"
		if zone ~= "cinder" then
			if active or currentLevel ~= 0 then
				currentLevel = 0
				restore()
			end
			return
		end
		if not active then
			ensure_atmosphere()
			capture_surface()
			active = true
		end
		local level = target_level()
		currentLevel = level
		-- A generous ease keeps the descent feeling like a change in pressure rather
		-- than a hard cut when the character crosses a depth band.
		apply(0.035, currentLevel)
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		local y = if root and root:IsA("BasePart") then root.Position.Y else 0
		local tier = Deepworks.tier_for_depth(y)
		depthLabel.Text = string.format(
			"CINDER DESCENT · %s · %d m",
			if tier then string.upper(tier.name) else "DESCENDING",
			math.max(0, math.floor(-y))
		)
	end)
	player:GetAttributeChangedSignal("Zone"):Connect(function()
		if player:GetAttribute("Zone") ~= "cinder" then
			currentLevel = 0
			restore()
		end
	end)
end

function DepthAtmosphere.stop()
	started = false
	restore()
end

return DepthAtmosphere
