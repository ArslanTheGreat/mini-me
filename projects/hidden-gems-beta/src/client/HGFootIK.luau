--!nonstrict
-- StarterPlayerScripts/BetaClient/HGFootIK
-- PASS 286: FOOT IK, RIG FIRST, PLANTED BY HEIGHT. The last test measured a rig that was still in the air,
-- because every part of `HG_MoveRig` had `CanCollide = false`, so it could never stand. This pass grounds the
-- rig, picks the planted foot by height, and publishes the ray so a miss and a broken pin cannot be confused.
--
-- WHO IT RUNS ON
--   `ReplicatedStorage.HG_RigIK` true  -> workspace.HG_MoveRig only. The measuring rig is the test bed.
--   `ReplicatedStorage.HG_FootIK` true -> the player. Stays off until the rig passes.
--
-- WHAT IT WRITES, AND WHAT IT NEVER WRITES
--   `Left Hip` and `Right Hip` on the Torso, and nothing else. `RootJoint` is never touched.
--
-- THE RULE
--   The planted foot is the lower of the two foot bottoms, and only when that bottom is within 0.4 studs of
--   the ground under it. While it is planted, the foot is held over the world spot it first landed on and the
--   hip angle becomes the clip's own angle plus the IK angle. A swinging foot is left exactly as the clip has
--   it. The reach is clamped to legLength * 1.15, and a foot it cannot reach lifts instead of breaking.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local REACH = 1.15
local PLANT_NEAR = 0.40
local RAY_UP = 4

local player = Players.LocalPlayer
local state = {}

local function flag(name)
	local f = ReplicatedStorage:FindFirstChild(name)
	return f and f:IsA("BoolValue") and f.Value or false
end

local function legInfo(rig, legName, motorName)
	local torso = rig:FindFirstChild("Torso")
	local leg = rig:FindFirstChild(legName)
	if not (torso and torso:IsA("BasePart") and leg and leg:IsA("BasePart")) then
		return nil
	end
	local motor = torso:FindFirstChild(motorName)
	if not (motor and motor:IsA("Motor6D")) then
		return nil
	end
	state[legName] = state[legName] or { spot = nil, base = nil }
	local s = state[legName]
	if not s.base then
		s.base = { c0 = motor.C0 }
	end
	local legLen = leg.Size.Y
	local bottom = leg.Position.Y - legLen * 0.5
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { rig }
	local origin = Vector3.new(leg.Position.X, bottom + RAY_UP, leg.Position.Z)
	local hit = workspace:Raycast(origin, Vector3.new(0, -(RAY_UP * 2), 0), params)
	return {
		leg = legName, motor = motor, base = s.base, legLen = legLen, bottom = bottom,
		ground = hit and hit.Position.Y or nil,
		hitName = hit and hit.Instance.Name or "miss",
		state = s,
	}
end

-- The real pin, written plainly: hold the foot bottom over the spot it landed on.
local function pin(rig, info)
	local torso = rig:FindFirstChild("Torso")
	local leg = rig:FindFirstChild(info.leg)
	if not (torso and leg) then
		return "no leg"
	end
	local hipWorld = torso.CFrame:PointToWorldSpace(info.base.c0.Position)
	local footWorld = (leg.CFrame * CFrame.new(0, -info.legLen * 0.5, 0)).Position
	if not info.state.spot then
		info.state.spot = Vector3.new(footWorld.X, info.ground, footWorld.Z)
	end
	local spot = info.state.spot
	local want = spot - hipWorld
	local need = want.Magnitude
	local reach = info.legLen * REACH
	if need > reach then
		want = want.Unit * reach
		need = reach
	end
	local localPoint = torso.CFrame:PointToObjectSpace(hipWorld + want) - info.base.c0.Position
	local pitch = math.atan2(localPoint.Z, -localPoint.Y)
	local stretch = math.max(0, need - info.legLen) * 0.5
	info.motor.C0 = CFrame.new(info.base.c0.Position) * CFrame.Angles(pitch, 0, 0)
	info.motor.C1 = CFrame.new(0, -stretch, 0)
	return string.format("planted need %.2f stretch %.2f", need, stretch)
end

local function step(rig)
	local left = legInfo(rig, "Left Leg", "Left Hip")
	local right = legInfo(rig, "Right Leg", "Right Hip")
	if not (left and right) then
		return
	end
	-- the planted foot is the lower one, and only within 0.4 studs of its ground
	local lower = (left.bottom <= right.bottom) and left or right
	local other = (lower == left) and right or left
	local gap = lower.ground and (lower.bottom - lower.ground) or 999
	local isPlanted = lower.ground ~= nil and gap <= PLANT_NEAR
	other.state.spot = nil
	local word = isPlanted and pin(rig, lower) or "swing"
	if not isPlanted then
		lower.state.spot = nil
	end
	rig:SetAttribute("HG_IKState", string.format(
		"L %.2f (%s at %.2f) | R %.2f (%s at %.2f) | planted %s %s",
		left.bottom, left.hitName, left.ground or -1,
		right.bottom, right.hitName, right.ground or -1,
		lower.leg, word))
end

-- Pass 169: no permanent RenderStepped. The loop connects only while HG_RigIK or HG_FootIK is true
-- and disconnects as soon as both are false, so a place with neither flag pays nothing per frame.
local loopConn = nil

local function wantsIK(): boolean
	return flag("HG_RigIK") or flag("HG_FootIK")
end

local function stepAll()
	if flag("HG_RigIK") then
		local rig = workspace:FindFirstChild("HG_MoveRig")
		if rig then
			step(rig)
		end
	end
	if flag("HG_FootIK") then
		local character = player.Character
		if character then
			step(character)
		end
	end
end

local function syncLoop()
	if wantsIK() then
		if not loopConn then
			loopConn = RunService.RenderStepped:Connect(stepAll)
		end
	elseif loopConn then
		loopConn:Disconnect()
		loopConn = nil
	end
end

for _, name in ipairs({ "HG_RigIK", "HG_FootIK" }) do
	local f = ReplicatedStorage:FindFirstChild(name)
	if f and f:IsA("BoolValue") then
		f:GetPropertyChangedSignal("Value"):Connect(syncLoop)
	end
end
ReplicatedStorage.DescendantAdded:Connect(function(d)
	if d:IsA("BoolValue") and (d.Name == "HG_RigIK" or d.Name == "HG_FootIK") then
		d:GetPropertyChangedSignal("Value"):Connect(syncLoop)
		syncLoop()
	end
end)
ReplicatedStorage.DescendantRemoving:Connect(function(d)
	if d:IsA("BoolValue") and (d.Name == "HG_RigIK" or d.Name == "HG_FootIK") then
		task.defer(syncLoop)
	end
end)
syncLoop()

print("[HG] foot IK idle: loop connects only while HG_RigIK or HG_FootIK is true")
