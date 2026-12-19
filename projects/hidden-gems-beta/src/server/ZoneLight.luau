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

-- Pass 52: Shared may load after this module; use bounded waits and a quiet fallback so boot never hangs or errors.
local okShared, SharedModule = pcall(function()
	return ReplicatedStorage:WaitForChild("Shared", 5)
end)
local okCaveLight, CaveLightModule = false, nil
if okShared and SharedModule then
	okCaveLight, CaveLightModule = pcall(function()
		return require(SharedModule:WaitForChild("CaveLight", 5))
	end)
end
local CaveLight = if okCaveLight and type(CaveLightModule) == "table" then CaveLightModule else {
	measure = function() return {} end,
	pick = function() return nil end,
	table = function() return "CaveLight unavailable" end,
}

local ZoneLight = {}

ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"
ZoneLight.AREA_ATTRIBUTE = "HG_CaveArea"
ZoneLight.STEP_SECONDS = 0.25

local areas = {}
local applied = nil
local reads = 0
local connection = nil

local function zoneOf(position)
	reads += 1
	return CaveLight.pick(position, areas)
end

local dayCycle = nil

local function update(applyDay)
	local here = nil
	for _, player in ipairs(Players:GetPlayers()) do
		local ch = player.Character
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		local area = nil
		local position = root and root:IsA("BasePart") and root.Position or nil
		if position and typeof(position) == "Vector3" and position.X == position.X and position.Y == position.Y and position.Z == position.Z and math.abs(position.X) ~= math.huge and math.abs(position.Y) ~= math.huge and math.abs(position.Z) ~= math.huge then
			area = root and root:IsA("BasePart") and zoneOf(root.Position) or nil
		end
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
			-- Brightness pass 3: DayCycle yields only on boolean true (`HG_DarkZone == true`). This used
			-- to store the area name string, so the surface clock never held and the server kept writing
			-- day light over the cave fade every 0.25 s. The area name stays on player.HG_CaveArea.
			workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, true)
			print(string.format("[ZoneLight] a player is in %s: the surface clock holds while the client fades", here))
		end
	elseif applied then
		applied = nil
		workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, nil)
		print("[ZoneLight] the last player left the workings; the surface clock takes the light back")
		if applyDay and dayCycle then
			pcall(function()
				dayCycle.apply(dayCycle.hour(), true)
			end)
		end
	end
	return here
end

function ZoneLight.start(DayCycle)
	if workspace:GetAttribute("HG_ZoneLight") then
		return
	end
	dayCycle = DayCycle
	local okMeasure, measured = pcall(function()
		return CaveLight.measure()
	end)
	areas = if okMeasure and type(measured) == "table" then measured else {}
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

	local accrued = 0
	connection = RunService.Heartbeat:Connect(function(dt)
		if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then
			return
		end
		accrued += dt
		if accrued < ZoneLight.STEP_SECONDS then
			return
		end
		accrued = 0
		update(true)
	end)
	workspace:SetAttribute("HG_ZoneLight", true)
end

function ZoneLight.stop()
	if connection then
		connection:Disconnect()
		connection = nil
	end
	applied = nil
	workspace:SetAttribute("HG_ZoneLight", nil)
	workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, nil)
end

function ZoneLight.refresh()
	return update(false)
end

function ZoneLight.report(): string
	return string.format("[ZoneLight] %d reads, dark zone now %s, no Lighting writes",
		reads, tostring(workspace:GetAttribute(ZoneLight.DARK_ATTRIBUTE)))
end

return ZoneLight
