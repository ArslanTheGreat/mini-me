--!nonstrict
-- StarterPlayerScripts/BetaClient/UndergroundLight
-- Pass 113. The surface now has a slow day/night clock. The mine and the cavern must NOT follow it: they stay
-- dark at every hour, exactly as they were before, with the braziers and the mine lights doing the work.
--
-- Lighting written from a LocalScript is local to this client, so each player gets the underground look only
-- while they are underground and the surface cycle everywhere else. Nothing here touches another player, and
-- nothing is deleted: the surface values are remembered and put back on the way out.

local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local MOUTH_Y = -6 -- the mine mouth sits at about y = 1; below this a player is in the workings
local STEP = 0.5 -- twice a second is plenty, and it writes nothing when the zone did not change

local UNDERGROUND = {
	ClockTime = 19.0,
	Brightness = 0.22,
	Ambient = Color3.fromRGB(16, 16, 22),
	OutdoorAmbient = Color3.fromRGB(14, 16, 24),
	FogColor = Color3.fromRGB(52, 54, 62),
	FogEnd = 1200,
	ExposureCompensation = 0,
}

local player = Players.LocalPlayer
local underground = false
local saved = nil
local accrued = 0

local function isUnderground()
	local char = player and player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root then
		return false
	end
	if not root:IsDescendantOf(workspace) then
		return false
	end
	if workspace:GetAttribute("HG_Underground") == true then
		return true
	end
	return root.Position.Y < MOUTH_Y
end

local function enter()
	saved = {
		ClockTime = Lighting.ClockTime,
		Brightness = Lighting.Brightness,
		Ambient = Lighting.Ambient,
		OutdoorAmbient = Lighting.OutdoorAmbient,
		FogColor = Lighting.FogColor,
		FogEnd = Lighting.FogEnd,
		ExposureCompensation = Lighting.ExposureCompensation,
	}
	for key, value in pairs(UNDERGROUND) do
		Lighting[key] = value
	end
	print(string.format("[Underground] in the workings: clock held at %.1f, brightness %.2f, the surface cycle is paused",
		UNDERGROUND.ClockTime, UNDERGROUND.Brightness))
end

local function leave()
	if saved then
		for key, value in pairs(saved) do
			Lighting[key] = value
		end
		saved = nil
	end
	print("[Underground] back on the surface: the day/night clock owns the light again")
end

RunService.Heartbeat:Connect(function()
	accrued += 1 / 60
	if accrued < STEP then
		return
	end
	accrued = 0
	local now = isUnderground()
	if now == underground then
		return
	end
	underground = now
	if now then
		enter()
	else
		leave()
	end
end)

print("[Underground] watching the mine mouth at y " .. MOUTH_Y .. ", surface cycle untouched")
