--!nonstrict
-- StarterPlayerScripts/BetaClient/UndergroundLight
-- Pass 123, rewritten in pass 135. This script is the ZONE REPORTER and nothing else.
--
-- History, so nobody undoes it: pass 113 held the mine dark on the client and failed, because the server
-- wrote Lighting four times a second and won. Pass 123 moved the dark preset onto each client, which made
-- one player's screen dark while another player's stayed bright - the mixed patches the owner reported.
-- Pass 135 takes the light off the client completely: the server owns it (DayCycle for the surface,
-- ZoneLight for the workings) and every player sees the same values.
--
-- What is left here: measure which volume the player is inside from the built parts, publish it as
-- workspace.HG_Zone for the HUD, and say so once per change. It writes no Lighting property at all.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Zones = require(Shared:WaitForChild("Zones"))

local player = Players.LocalPlayer

-- A box measured from the real world, so the volume is where the mine is, not where a number says it is.
local function measuredVolumes()
	local holder = workspace:FindFirstChild("VillageCavern")
	if not holder then
		return nil
	end
	-- the holder is a Folder, so the union comes from the Models inside it
	local minX, maxX, minY, minZ, maxZ = math.huge, -math.huge, math.huge, math.huge, -math.huge
	local found = false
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
	if not found then
		return nil
	end
	return {
		cavern = Zones.box(minX, minY, minZ, maxX, Zones.CAVERN_Y, maxZ),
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

local zone = "surface"
local accrued = 0

RunService.Heartbeat:Connect(function(dt)
	accrued += dt
	if accrued < 0.2 then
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
		workspace:SetAttribute("HG_Zone", zone) -- local to this client, read by the HUD
		print(string.format("[Zones] this player is in the %s volume; the light is the server's, the same for everyone", zone))
	end
end)

workspace:SetAttribute("HG_Zone", "surface")
print("[Zones] zone reporter ready: surface, mine and cavern volumes from the built parts; no Lighting writes")
