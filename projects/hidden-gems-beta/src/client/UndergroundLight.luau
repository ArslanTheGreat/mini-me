--!nonstrict
-- StarterPlayerScripts/BetaClient/UndergroundLight
-- Pass 113 added this script to hold the mine dark. Pass 114 measured that it cannot: Lighting replicates from
-- the server, so every one of the day cycle's four writes a second put the bright surface values back, and the
-- mine read 10.27 clock, 2.43 brightness at y = -112.
--
-- Lighting now has one owner, the server `DayCycle` module, which applies the workings preset while any player is
-- below the mine mouth. This script keeps its place and does the cheap part: it reports the zone change, so a log
-- says plainly when the dark preset is expected. Nothing here deletes or duplicates anything.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local MOUTH_Y = -6
local STEP = 0.5

local player = Players.LocalPlayer
local underground = false
local accrued = 0

local function isUnderground()
	local char = player and player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsDescendantOf(workspace) then
		return false
	end
	return root.Position.Y < MOUTH_Y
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
	print(string.format("[Underground] %s the mine mouth; the server day cycle owns the light (workspace HG_Underground %s)",
		if now then "below" else "above", tostring(workspace:GetAttribute("HG_Underground"))))
end)
