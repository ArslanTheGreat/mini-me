--!nonstrict
-- StarterPlayerScripts/BetaClient/UndergroundLight
-- Pass 123. The mines are dark per player, from the volume the player is actually inside.
--
-- History, so nobody undoes it: pass 113 tried to hold the mine dark on the client and failed, because the
-- server wrote Lighting four times a second and won. Pass 114 patched the server to darken everything while
-- ANY player was below the mine mouth (Y < -6), which meant one player in the pit changed the sky for the
-- whole server. This pass removes that global switch and does the job where it belongs:
--
--   * ReplicatedStorage/Shared/Zones says which volume a point is in: surface, mine or cavern.
--   * This script measures the real workings from the built parts, so the test is a volume, not a height.
--   * A player inside the mine or the cavern gets the dark preset applied to THEIR OWN client Lighting, and
--     reapplied after any server write. Nobody else's screen changes.
--   * A player on the surface gets the server's published sky back (workspace attribute HG_Sky), so leaving
--     the pit returns them to the exact hour everyone else is in.
--
-- It never writes to the server. Lighting changes made here are local to this client.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Lighting = game:GetService("Lighting")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Zones = require(Shared:WaitForChild("Zones"))

local player = Players.LocalPlayer

-- The dark preset for the workings. Same numbers AreaLight shipped with; they live here now because this is
-- the only place that applies them, and only to a client that is inside the volume.
local DARK = {
	clock = 19.0,
	brightness = 0.22,
	ambient = { 16, 16, 22 },
	outdoor = { 14, 16, 24 },
	fog = { 52, 54, 62 },
	exposure = 0,
}

local function colour(rgb)
	return Color3.fromRGB(rgb[1], rgb[2], rgb[3])
end

-- A box measured from the real world, so the volume is where the mine is, not where a number says it is.
local function measuredVolumes()
	local holder = workspace:FindFirstChild("VillageCavern") or workspace:FindFirstChild("BETA_Nodes")
	if not holder or not holder:IsA("Model") then
		return nil
	end
	local centre, extent = holder:GetBoundingBox()
	local minX = centre.X - extent.X / 2
	local maxX = centre.X + extent.X / 2
	local minZ = centre.Z - extent.Z / 2
	local maxZ = centre.Z + extent.Z / 2
	return {
		cavern = Zones.box(minX, centre.Y - extent.Y / 2, minZ, maxX, Zones.CAVERN_Y, maxZ),
		mine = Zones.box(minX, Zones.CAVERN_Y, minZ, maxX, Zones.MOUTH_Y, maxZ),
		surface = Zones.volumes.surface,
	}
end

local volumes = nil
local volumesAt = 0

local function freshVolumes()
	local now = os.clock()
	if volumes and now - volumesAt < 10 then
		return volumes
	end
	local ok, result = pcall(measuredVolumes)
	volumes = if ok then result else nil
	volumesAt = now
	return volumes
end

local function positionOf()
	local character = player.Character
	local root = character and (character:FindFirstChild("HumanoidRootPart") or character.PrimaryPart)
	if not root or not root:IsDescendantOf(workspace) then
		return nil
	end
	return root.Position
end

local function applyDark()
	local want = DARK
	local drift = math.abs(Lighting.ClockTime - want.clock) > 0.05
		or math.abs(Lighting.Brightness - want.brightness) > 0.02
		or math.abs(Lighting.Ambient.R * 255 - want.ambient[1]) > 2
	if not drift then
		return false
	end
	Lighting.ClockTime = want.clock
	Lighting.Brightness = want.brightness
	Lighting.Ambient = colour(want.ambient)
	Lighting.OutdoorAmbient = colour(want.outdoor)
	Lighting.FogColor = colour(want.fog)
	Lighting.ExposureCompensation = want.exposure
	return true
end

local function applySurfaceSky()
	local sky = workspace:GetAttribute("HG_Sky")
	if type(sky) ~= "table" then
		return false
	end
	Lighting.ClockTime = sky.clock or Lighting.ClockTime
	Lighting.Brightness = sky.brightness or Lighting.Brightness
	if sky.ambient then
		Lighting.Ambient = colour(sky.ambient)
	end
	if sky.outdoor then
		Lighting.OutdoorAmbient = colour(sky.outdoor)
	end
	if sky.fog then
		Lighting.FogColor = colour(sky.fog)
	end
	if sky.exposure then
		Lighting.ExposureCompensation = sky.exposure
	end
	return true
end

local zone = "surface"
local accrued = 0

RunService.Heartbeat:Connect(function(dt)
	accrued += dt
	if accrued < 0.2 then
		-- the dark pass runs every frame while inside, so a server write cannot hold the surface look
		if Zones.isDark(zone) then
			applyDark()
		end
		return
	end
	accrued = 0

	local position = positionOf()
	if not position then
		return
	end
	local here = Zones.of(position, freshVolumes())
	if here ~= zone then
		zone = here
		workspace:SetAttribute("HG_Zone", zone) -- local to this client
		print(string.format("[Zones] this player is in the %s volume; the sky is %s", zone,
			if Zones.isDark(zone) then "dark here only" else "the server's own"))
	end
	if Zones.isDark(zone) then
		applyDark()
	else
		applySurfaceSky()
	end
end)

workspace:SetAttribute("HG_Zone", "surface")
print("[Zones] per-player mine light ready: surface, mine and cavern volumes from the built parts")
