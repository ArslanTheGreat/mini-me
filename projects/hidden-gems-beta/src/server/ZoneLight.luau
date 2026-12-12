--!nonstrict
-- ServerScriptService/BetaServer/ZoneLight
-- Pass 135: one light for everyone.
--
-- Lighting is one object for the whole server, so a dark zone cannot be dark for one player only. When a
-- player is inside a dark zone the whole server takes that zone's fixed preset, and when the last player
-- leaves, the surface clock takes the light back. That is the price of one shared light, and it is the
-- price the owner asked for: nobody sees a different sky from anybody else.
--
-- The surface clock is DayCycle's alone. This module writes only the dark presets, and DayCycle stops
-- writing while HG_DarkZone is set. No client writes Lighting any more.

local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Zones = require(Shared:WaitForChild("Zones"))

local ZoneLight = {}

ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"
ZoneLight.STEP_SECONDS = 0.25

-- One fixed preset per dark zone. The clock never moves in any of them, so the mine reads the same at
-- 06:00, 12:00 and 22:00. The vault is tighter and darker than the tiers; the rest share one look.
local TIER = {
	clock = 19.0,
	brightness = 0.22,
	ambient = { 16, 16, 22 },
	outdoor = { 14, 16, 24 },
	fog = { 52, 54, 62 },
	fogStart = 0,
	fogEnd = 1200,
	exposure = 0,
	atmos = { density = 0.08, haze = 0.5, colour = { 120, 132, 166 } },
}

ZoneLight.PRESETS = {
	mine = TIER,
	cavern = TIER,
	hall = TIER,
	trail = TIER,
	deepwell = TIER,
	vault = {
		clock = 19.0,
		brightness = 1.1,
		ambient = { 20, 19, 22 },
		outdoor = { 20, 19, 22 },
		fog = { 14, 14, 18 },
		fogStart = 12,
		fogEnd = 90,
		exposure = 0,
		atmos = { density = 0.12, haze = 0.6, colour = { 90, 92, 104 } },
	},
}

local function colour(rgb)
	return Color3.fromRGB(rgb[1], rgb[2], rgb[3])
end

-- A box around anything: a Model, a single part, or a Folder full of parts (E_DescentStair is a Folder).
local function boundsOf(instance, pad)
	if not instance then
		return nil
	end
	local minX, maxX, minY, maxY, minZ, maxZ = math.huge, -math.huge, math.huge, -math.huge, math.huge, -math.huge
	local found = false
	local function take(centre, extent)
		minX = math.min(minX, centre.X - extent.X / 2)
		maxX = math.max(maxX, centre.X + extent.X / 2)
		minY = math.min(minY, centre.Y - extent.Y / 2)
		maxY = math.max(maxY, centre.Y + extent.Y / 2)
		minZ = math.min(minZ, centre.Z - extent.Z / 2)
		maxZ = math.max(maxZ, centre.Z + extent.Z / 2)
		found = true
	end
	if instance:IsA("Model") then
		local ok, centre, extent = pcall(function()
			return instance:GetBoundingBox()
		end)
		if ok and centre then
			take(centre, extent)
		end
	elseif instance:IsA("BasePart") then
		take(instance.Position, instance.Size)
	else
		for _, part in ipairs(instance:GetDescendants()) do
			if part:IsA("BasePart") then
				take(part.Position, part.Size)
			end
		end
	end
	if not found then
		return nil
	end
	local p = pad or 0
	return Zones.box(minX - p, minY - p, minZ - p, maxX + p, maxY + p, maxZ + p)
end

-- The volumes come from the built world, so a zone is where its parts are, never a guessed height.
local function buildVolumes()
	local out = {}
	local function add(name, volume)
		if volume then
			table.insert(out, { name = name, volume = volume })
		end
	end
	local cavern = workspace:FindFirstChild("VillageCavern")
	add("vault", boundsOf(cavern and cavern:FindFirstChild("Tier_vault"), 6))
	add("deepwell", boundsOf(workspace:FindFirstChild("DeepWellPortal"), 45))
	local town = workspace:FindFirstChild("HG_Town_G0")
	add("hall", boundsOf(town and town:FindFirstChild("E_DescentStair"), 6))
	add("trail", boundsOf(workspace:FindFirstChild("HG_DeepTrail") or workspace:FindFirstChild("DeepTrail"), 6))
	-- The mine and the cavern are measured from the built models, not from the built-in boxes: those are centred
	-- on the origin, and the workings stand at x 4360, z 900. The holder is a Folder, so the union comes from the
	-- Models inside it (the three tiers, the mouth, the walkway, the pockets).
	local holder = workspace:FindFirstChild("VillageCavern")
	local minX, maxX, minY, minZ, maxZ = math.huge, -math.huge, math.huge, math.huge, -math.huge
	local found = false
	if holder then
		for _, child in ipairs(holder:GetChildren()) do
			if child:IsA("Model") then
				local centre, extent = child:GetBoundingBox()
				minX = math.min(minX, centre.X - extent.X / 2)
				maxX = math.max(maxX, centre.X + extent.X / 2)
				minY = math.min(minY, centre.Y - extent.Y / 2)
				minZ = math.min(minZ, centre.Z - extent.Z / 2)
				maxZ = math.max(maxZ, centre.Z + extent.Z / 2)
				found = true
			end
		end
	end
	if found then
		add("cavern", Zones.box(minX, minY, minZ, maxX, Zones.CAVERN_Y, maxZ))
		add("mine", Zones.box(minX, Zones.CAVERN_Y, minZ, maxX, Zones.MOUTH_Y, maxZ))
	end
	return out
end

local volumes = {}
local writes = 0
local applied = nil

local function applyPreset(name)
	local preset = ZoneLight.PRESETS[name] or TIER
	local drift = math.abs(Lighting.ClockTime - preset.clock) > 0.01
		or math.abs(Lighting.Brightness - preset.brightness) > 0.01
		or math.abs(Lighting.Ambient.R * 255 - preset.ambient[1]) > 1
		or math.abs(Lighting.FogEnd - preset.fogEnd) > 0.5
	if not drift then
		return false
	end
	Lighting.ClockTime = preset.clock
	Lighting.Brightness = preset.brightness
	Lighting.Ambient = colour(preset.ambient)
	Lighting.OutdoorAmbient = colour(preset.outdoor)
	Lighting.FogColor = colour(preset.fog)
	Lighting.FogStart = preset.fogStart
	Lighting.FogEnd = preset.fogEnd
	Lighting.ExposureCompensation = preset.exposure
	local atmos = Lighting:FindFirstChildOfClass("Atmosphere")
	if atmos then
		atmos.Density = preset.atmos.density
		atmos.Haze = preset.atmos.haze
		atmos.Color = colour(preset.atmos.colour)
	end
	writes += 1
	return true
end

local function zoneOf(position)
	local point = { x = position.X, y = position.Y, z = position.Z }
	for _, z in ipairs(volumes) do
		if Zones.contains(z.volume, point) then
			return z.name
		end
	end
	return nil
end

function ZoneLight.start()
	if workspace:GetAttribute("HG_ZoneLight") then
		return
	end
	workspace:SetAttribute("HG_ZoneLight", true)
	volumes = buildVolumes()
	local names = {}
	for _, z in ipairs(volumes) do
		table.insert(names, z.name)
	end
	print(string.format("[ZoneLight] %d dark zones: %s; one fixed preset each, the surface clock is DayCycle's",
		#volumes, table.concat(names, ", ")))

	local accrued = 0
	RunService.Heartbeat:Connect(function(dt)
		accrued += dt
		if accrued < ZoneLight.STEP_SECONDS then
			return
		end
		accrued = 0
		local here = nil
		for _, player in ipairs(Players:GetPlayers()) do
			local ch = player.Character
			local root = ch and ch:FindFirstChild("HumanoidRootPart")
			if root then
				here = zoneOf((root :: BasePart).Position)
				if here then
					break
				end
			end
		end
		if here then
			if applied ~= here then
				applied = here
				workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, here)
				print(string.format("[ZoneLight] a player is in the %s; the whole server takes its fixed preset", here))
			end
			applyPreset(here)
		elseif applied then
			applied = nil
			workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, nil)
			print("[ZoneLight] the last player left the workings; the surface clock takes the light back")
			pcall(function()
				local DayCycle = require(script.Parent:WaitForChild("DayCycle"))
				DayCycle.apply(DayCycle.hour(), true)
			end)
		end
	end)
end

function ZoneLight.report(): string
	return string.format("[ZoneLight] %d preset writes, dark zone now %s", writes,
		tostring(workspace:GetAttribute(ZoneLight.DARK_ATTRIBUTE)))
end

return ZoneLight
