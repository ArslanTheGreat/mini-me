--!nonstrict
-- ServerScriptService/BetaServer/ZoneLight
-- Pass 135 made the light one value for the whole server, so a mine visit darkened the town. Pass 139
-- takes the colour off the server: the dark look belongs to the player who is in the cave, and each
-- client paints its own screen (src/client/UndergroundLight.luau, numbers in Shared/CaveLight).
--
-- What is left here is the part that must be shared, and it is not a colour:
--   * who is underground, measured from the built parts by Shared/CaveLight - three named areas,
--     LightZone_Mine, LightZone_Vault, LightZone_DeepHall, the smallest one wins, never a height;
--   * workspace.HG_DarkZone while anyone is inside, which stops DayCycle writing the surface clock
--     on top of the client that is fading its own screen;
--   * player.HG_CaveArea, so the owner can read who is where without opening the cave.
--
-- This module writes no Lighting property. When the last player comes out, DayCycle takes the surface
-- back, exactly as before.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local CaveLight = require(Shared:WaitForChild("CaveLight"))

local ZoneLight = {}

ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"
ZoneLight.AREA_ATTRIBUTE = "HG_CaveArea"
ZoneLight.STEP_SECONDS = 0.25
ZoneLight.refresh = nil

local areas = {}
local applied = nil
local reads = 0

local function zoneOf(position)
	reads += 1
	return CaveLight.pick(position, areas)
end

function ZoneLight.start(DayCycle)
	if workspace:GetAttribute("HG_ZoneLight") then
		return
	end
	areas = CaveLight.measure()
	-- The boxes are published, so the client paints from the same geometry the server measures. One
	-- measurement, one rule, no drift between the two sides.
	for _, area in ipairs(areas) do
		if area.box then
			workspace:SetAttribute(string.format("HG_%s_Min", area.name),
				Vector3.new(area.box.minX, area.box.minY, area.box.minZ))
			workspace:SetAttribute(string.format("HG_%s_Max", area.name),
				Vector3.new(area.box.maxX, area.box.maxY, area.box.maxZ))
		end
	end
	local names = {}
	for _, area in ipairs(areas) do
		if area.box then
			table.insert(names, string.format("%s (%.0f x %.0f x %.0f studs)", area.name,
				area.box.maxX - area.box.minX, area.box.maxY - area.box.minY, area.box.maxZ - area.box.minZ))
		end
	end
	print(string.format("[ZoneLight] %d named areas: %s; the look is the client's, this module only holds the clock",
		#names, table.concat(names, ", ")))
	print("[ZoneLight] " .. CaveLight.table():gsub("\n", "\n[ZoneLight] "))

	local function syncZones()
		local here = nil
		for _, player in ipairs(Players:GetPlayers()) do
			local ch = player.Character
			local root = ch and ch:FindFirstChild("HumanoidRootPart")
			local area = root and root:IsA("BasePart") and zoneOf(root.Position) or nil
			if player:GetAttribute(ZoneLight.AREA_ATTRIBUTE) ~= area then
				player:SetAttribute(ZoneLight.AREA_ATTRIBUTE, area)
			end
			if area and not here then
				here = area
			end
		end
		if here then
			if applied ~= here then
				applied = here
				workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, here)
				print(string.format("[ZoneLight] a player is in %s: the surface clock holds while the client fades", here))
			end
		elseif applied then
			applied = nil
			workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, nil)
			print("[ZoneLight] the last player left the workings; the surface clock takes the light back")
			if DayCycle then
				pcall(function()
					DayCycle.apply(DayCycle.hour(), true)
				end)
			end
		end
	end

	-- A client asks for this the moment its own fade starts, so the surface clock is held before
	-- DayCycle's next tick even after a straight teleport from the surface into a cave.
	ZoneLight.refresh = syncZones
	local sync = ReplicatedStorage:FindFirstChild("HG_CaveSync")
	if not sync then
		sync = Instance.new("RemoteEvent")
		sync.Name = "HG_CaveSync"
		sync.Parent = ReplicatedStorage
	end
	if sync:IsA("RemoteEvent") then
		sync.OnServerEvent:Connect(function()
			syncZones()
		end)
	end
	syncZones()

	local accrued = 0
	RunService.Heartbeat:Connect(function(dt)
		accrued += dt
		if accrued < ZoneLight.STEP_SECONDS then
			return
		end
		accrued = 0
		syncZones()
	end)
	-- Pass 11 round 2: the guard is set last, after measure and wiring succeed, so a throw
	-- leaves the module retryable instead of stuck with no boxes, no sync and no loop.
	workspace:SetAttribute("HG_ZoneLight", true)
end

function ZoneLight.report(): string
	return string.format("[ZoneLight] %d reads, dark zone now %s, no Lighting writes",
		reads, tostring(workspace:GetAttribute(ZoneLight.DARK_ATTRIBUTE)))
end

return ZoneLight
