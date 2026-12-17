--!nonstrict
-- StarterPlayerScripts/BetaClient/MoveFeel
-- PASS 22: LEAN INTO TURNS RESTORED. Baseline commit 3d9c0208 removed the camera roll and left
-- MoveFeel.targetRoll() returning 0. Master's order restores it: roll max 3 degrees at walk and 5 at
-- sprint into the same turn, plus a 1.5 degree travel roll, eased 0.30 s in / 0.35 s out, applied as
-- workspace.CurrentCamera.CFrame * CFrame.Angles(0, 0, math.rad(roll)) for the local player only.
-- The roll follows HG_PoseTurnBank, HG_PoseSprint and HG_PoseSide; HG_CameraRoll publishes it.
--
-- PASS 328: THE SPRINT ARMS. The stock R6 run clip already alternates the arms, but at 26 studs/s its
-- swing reads short. While the sprint is held and the body is running, this module adds a share of the
-- clip's own shoulder swing back on top of both shoulders, in the same direction and phase as the clip,
-- so the forward and back travel both get bigger. Walk does not meet the sprint gate, so its arms stay
-- exactly where they are. The right shoulder is still skipped whenever a tool is carried or PickaxeIK is
-- active, so the pickaxe swing keeps its own arm. The rest of the pose is untouched: no lean, tuck, turn,
-- camera roll or camera bank is written here.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
local MovePose = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MovePose"))

local MoveFeel = { roll = 0 }

MoveFeel.ROLL = { walk = 3, sprint = 5, travel = 1.5, enter = 0.30, leave = 0.35, max = 6.5 }
local ROLL = MoveFeel.ROLL

MoveFeel.ARMS = {
	gain = 0.42, -- extra share of the clip's own shoulder swing added per arm
	fadeIn = 0.12, -- seconds to bring the extra swing in
	fadeOut = 0.20, -- seconds to ease it out when the sprint stops
	minSpeed = 19.5, -- studs/s; a walk at 18 never meets this gate
	maxExtra = 28, -- degrees cap on the added shoulder rotation
}

local ARMS = MoveFeel.ARMS

local armState = {
	character = nil,
	left = nil,
	right = nil,
	baseLeft = nil,
	baseRight = nil,
	weight = 0,
	wroteLeft = false,
	wroteRight = false,
}

local function clear(character)
	MoveFeel.roll = 0
	player:SetAttribute("HG_CameraRoll", 0)
	if character then
		character:SetAttribute("HG_CameraRoll", 0)
	end
end

local function restoreArms()
	-- Only put back a shoulder this module actually wrote. An idle frame with no sprint and no arm write
	-- must not rewrite Right Shoulder.C0: that was resetting the pickaxe writer's pose every frame.
	if armState.wroteLeft and armState.left and armState.baseLeft and armState.left.Parent then
		armState.left.C0 = armState.baseLeft
	end
	if armState.wroteRight and armState.right and armState.baseRight and armState.right.Parent then
		armState.right.C0 = armState.baseRight
	end
	armState.wroteLeft = false
	armState.wroteRight = false
end

local function forgetCharacter()
	restoreArms()
	armState.character = nil
	armState.left = nil
	armState.right = nil
	armState.baseLeft = nil
	armState.baseRight = nil
	armState.weight = 0
end

clear(player.Character)
player.CharacterAdded:Connect(function(character)
	forgetCharacter()
	clear(character)
end)
player.CharacterRemoving:Connect(function(character)
	if armState.character == character then
		forgetCharacter()
	end
end)

function MoveFeel.targetRoll(turnBank, sprint, side)
	local tb = tonumber(turnBank) or 0; if tb ~= tb or math.abs(tb) == math.huge then tb = 0 end
	local sp = tonumber(sprint) or 0; if sp ~= sp or math.abs(sp) == math.huge then sp = 0 end; sp = math.clamp(sp, 0, 1)
	local sd = tonumber(side) or 0; if sd ~= sd or math.abs(sd) == math.huge then sd = 0 end; sd = math.clamp(sd, -1, 1)
	local maxTurn = ROLL.walk + (ROLL.sprint - ROLL.walk) * sp
	local maxBank = 6 + 3 * sp
	local turnRoll = if maxBank > 0 then math.clamp(tb / maxBank, -1, 1) * maxTurn else 0
	local travelRoll = sd * ROLL.travel
	return math.clamp(turnRoll + travelRoll, -ROLL.max, ROLL.max)
end

local function clipPitch(joint, sign)
	if not joint or not joint:IsA("Motor6D") then
		return 0
	end
	local tr = joint.Transform
	local x = tr.XVector.X; local y = tr.XVector.Y; if x ~= x or y ~= y or math.abs(x) == math.huge or math.abs(y) == math.huge then return 0 end
	local z = math.atan2(y, x); if z ~= z or math.abs(z) == math.huge then return 0 end
	return sign * math.deg(z)
end

-- R6 shoulders only: the stock Motor6D joints under the Torso. There is no R15 or MovePose
-- joint binder here; the old MovePose.bind call was removed with the limb-write seam.
local function r6Shoulders(character)
	local left, right = nil, nil
	for _, item in ipairs(character:GetDescendants()) do
		if item:IsA("Motor6D") then
			if item.Name == "Left Shoulder" then
				left = item
			elseif item.Name == "Right Shoulder" then
				right = item
			end
		end
	end
	return left, right
end

local function publishArms(character, weight, clipLeft, clipRight, extraLeft, extraRight)
	if not character then
		return
	end
	character:SetAttribute("HG_RunArmsWeight", math.floor(weight * 100 + 0.5) / 100)
	character:SetAttribute("HG_RunArmsGain", ARMS.gain)
	character:SetAttribute("HG_RunArmsClipLeft", math.floor(clipLeft * 10 + 0.5) / 10)
	character:SetAttribute("HG_RunArmsClipRight", math.floor(clipRight * 10 + 0.5) / 10)
	character:SetAttribute("HG_RunArmsExtraLeft", math.floor(extraLeft * 10 + 0.5) / 10)
	character:SetAttribute("HG_RunArmsExtraRight", math.floor(extraRight * 10 + 0.5) / 10)
end

local function finiteCFrame(cf)
	if typeof(cf) ~= "CFrame" then
		return false
	end
	local p = cf.Position; local x = cf.XVector; local y = cf.YVector; local z = cf.ZVector
	for _, v in ipairs({ p.X, p.Y, p.Z, x.X, x.Y, x.Z, y.X, y.Y, y.Z, z.X, z.Y, z.Z }) do
		if type(v) ~= "number" or v ~= v or math.abs(v) == math.huge then
			return false
		end
	end
	return true
end

local function armFrame(dt)
	if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end
	local character = player.Character
	if not character or not character.Parent then
		if armState.character then
			forgetCharacter()
		end
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local root = character:FindFirstChild("HumanoidRootPart")
	if not humanoid or not root then
		if armState.character then
			forgetCharacter()
		end
		return
	end
	local health = humanoid.Health
	if type(health) ~= "number" or health ~= health or math.abs(health) == math.huge then
		forgetCharacter()
		return
	end
	if humanoid.Health <= 0 then
		forgetCharacter()
		return
	end
	if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or humanoid.Sit == true or humanoid.PlatformStand == true then
		forgetCharacter()
		return
	end
	if humanoid:GetState() == Enum.HumanoidStateType.Dead then
		forgetCharacter()
		return
	end
	if armState.character ~= character then
		forgetCharacter()
		local left, right = r6Shoulders(character)
		armState.character = character
		armState.left = left
		armState.right = right
		armState.baseLeft = if left then left.C0 else nil
		armState.baseRight = if right then right.C0 else nil
	end
	if armState.baseLeft and not finiteCFrame(armState.baseLeft) then armState.baseLeft = nil end
	if armState.baseRight and not finiteCFrame(armState.baseRight) then armState.baseRight = nil end
	if not armState.left or not armState.right or not armState.baseLeft or not armState.baseRight then
		return
	end

	local target = 0
	local carriesTool = character:FindFirstChildOfClass("Tool") ~= nil
	local ikActive = humanoid:FindFirstChild("HG_IKControl") ~= nil
	local rightAllowed = not carriesTool and not ikActive
	if player:GetAttribute("HG_Sprint") == true then
		local speed = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end
		local state = humanoid:GetState()
		if speed >= ARMS.minSpeed and (state == Enum.HumanoidStateType.Running or state == Enum.HumanoidStateType.Landed) then
			target = 1
		end
	end

	local seconds = if target > armState.weight then ARMS.fadeIn else ARMS.fadeOut
	armState.weight = MovePose.ease(armState.weight, target, dt, seconds)
	if armState.weight < 0.002 and target == 0 then
		armState.weight = 0
		restoreArms()
		publishArms(character, 0, 0, 0, 0, 0)
		return
	end

	local clipLeft = clipPitch(armState.left, -1)
	local clipRight = clipPitch(armState.right, 1)
	local extraLeft = math.clamp(ARMS.gain * armState.weight * clipLeft, -ARMS.maxExtra, ARMS.maxExtra)
	local extraRight = math.clamp(ARMS.gain * armState.weight * clipRight, -ARMS.maxExtra, ARMS.maxExtra)
	armState.left.C0 = CFrame.Angles(math.rad(extraLeft), 0, 0) * armState.baseLeft
	armState.wroteLeft = true
	if rightAllowed then
		armState.right.C0 = CFrame.Angles(math.rad(extraRight), 0, 0) * armState.baseRight
		armState.wroteRight = true
	elseif armState.wroteRight then
		armState.right.C0 = armState.baseRight
		armState.wroteRight = false
	end
	publishArms(character, armState.weight, clipLeft, clipRight, extraLeft, extraRight)
end

local function rollFrame(dt)
	if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end
	if player ~= Players.LocalPlayer then
		clear(player.Character)
		return
	end
	local character = player.Character
	if not character or not character.Parent then
		clear(character)
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		clear(character)
		return
	end
	if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or math.abs(humanoid.Health) == math.huge or humanoid.Health <= 0 or humanoid.Sit == true or humanoid.PlatformStand == true then
		clear(character)
		return
	end
	if humanoid:GetState() == Enum.HumanoidStateType.Dead then
		clear(character)
		return
	end
	local turnBank = tonumber(character:GetAttribute("HG_PoseTurnBank")) or 0
	local sprint = tonumber(character:GetAttribute("HG_PoseSprint")) or 0
	local side = tonumber(character:GetAttribute("HG_PoseSide")) or 0
	local target = MoveFeel.targetRoll(turnBank, sprint, side)
	local seconds = if math.abs(target) >= math.abs(MoveFeel.roll) then ROLL.enter else ROLL.leave
	MoveFeel.roll = MovePose.ease(MoveFeel.roll, target, dt, seconds)
	if MoveFeel.roll ~= MoveFeel.roll or math.abs(MoveFeel.roll) == math.huge then MoveFeel.roll = 0 end
	MoveFeel.roll = math.clamp(MoveFeel.roll, -ROLL.max, ROLL.max)
	local shown = MovePose.roundProof(MoveFeel.roll, 100)
	player:SetAttribute("HG_CameraRoll", shown)
	character:SetAttribute("HG_CameraRoll", shown)
	local camera = workspace.CurrentCamera
	if camera then
		camera.CFrame = camera.CFrame * CFrame.Angles(0, 0, math.rad(MoveFeel.roll))
	end
end

RunService:BindToRenderStep("HG_RunArms", Enum.RenderPriority.Character.Value + 1, function(dt)
	rollFrame(dt)
	armFrame(dt)
end)

return MoveFeel
