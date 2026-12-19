--!nonstrict
-- StarterPlayerScripts/BetaClient/MoveFeel
-- PASS 315: THE CAMERA IS STEADY. The old module rolled the camera every frame on top of the default
-- camera, and the roll followed the body bank and the travel side. In a fresh Play the camera roll moved
-- 1.185 degrees in a 2 s walk-turn while the pitch stayed at -15.000. A steady camera beats a leaning one,
-- so this module now writes no camera CFrame at all. It keeps the HG_CameraRoll attribute at 0 for a read.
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
	if typeof(character) ~= "Instance" then character = nil end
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
	if typeof(armState.character) == "Instance" then
		armState.character:SetAttribute("HG_RunArmsWeight", 0)
		armState.character:SetAttribute("HG_RunArmsClipLeft", 0)
		armState.character:SetAttribute("HG_RunArmsClipRight", 0)
		armState.character:SetAttribute("HG_RunArmsExtraLeft", 0)
		armState.character:SetAttribute("HG_RunArmsExtraRight", 0)
	end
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

function MoveFeel.targetRoll()
	return 0
end

local function clipPitch(joint, sign)
	if typeof(joint) ~= "Instance" then return 0 end
	if not joint or not joint:IsA("Motor6D") then
		return 0
	end
	local tr = joint.Transform
	if tr.XVector.X ~= tr.XVector.X or tr.XVector.Y ~= tr.XVector.Y or math.abs(tr.XVector.X) == math.huge or math.abs(tr.XVector.Y) == math.huge then
		return 0
	end
	if type(sign) ~= "number" and type(sign) ~= "string" then sign = 0 end; sign = tonumber(sign) or 0; if sign ~= sign or math.abs(sign) == math.huge then sign = 0 end
	local z = math.atan2(tr.XVector.Y, tr.XVector.X)
	if type(sign) ~= "number" and type(sign) ~= "string" then sign = 1 end; local signNow = tonumber(sign) or 1; if signNow ~= signNow or math.abs(signNow) == math.huge then signNow = 1 end; return signNow * math.deg(z)
end

-- R6 shoulders only: the stock Motor6D joints under the Torso. There is no R15 or MovePose
-- joint binder here; the old MovePose.bind call was removed with the limb-write seam.
local function r6Shoulders(character)
	if typeof(character) ~= "Instance" then return nil, nil end
	local left, right = nil, nil
	local torso = character:FindFirstChild("Torso")
	local items = if torso then torso:GetDescendants() else character:GetDescendants()
	for _, item in ipairs(items) do
		if item:IsA("Motor6D") and (not torso or item.Parent == torso) then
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
	if typeof(character) ~= "Instance" then return end
	local function finiteValue(v)
		if type(v) ~= "number" or v ~= v or math.abs(v) == math.huge then
			return 0
		end
		return v
	end
	local function round1(v)
		local x = finiteValue(v) * 10
		if x < 0 then
			return -math.floor(-x + 0.5) / 10
		end
		return math.floor(x + 0.5) / 10
	end
	character:SetAttribute("HG_RunArmsWeight", math.floor(finiteValue(weight) * 100 + 0.5) / 100)
	character:SetAttribute("HG_RunArmsGain", ARMS.gain)
	character:SetAttribute("HG_RunArmsClipLeft", round1(clipLeft))
	character:SetAttribute("HG_RunArmsClipRight", round1(clipRight))
	character:SetAttribute("HG_RunArmsExtraLeft", round1(extraLeft))
	character:SetAttribute("HG_RunArmsExtraRight", round1(extraRight))
end

local function armFrame(dt)
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = nil end; local stepDt = tonumber(dt) or 1 / 60; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 1 / 60 end
	local character = player.Character
	if character and typeof(character) ~= "Instance" then character = nil end
	if not character or not character.Parent then
		if armState.character then
			forgetCharacter()
		end
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local root = character:FindFirstChild("HumanoidRootPart")
	if root and not root:IsA("BasePart") then root = nil end
	if not humanoid or not root then
		if armState.character then
			forgetCharacter()
		end
		return
	end
	if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then
		forgetCharacter()
		return
	end
	if math.abs(humanoid.Health) == math.huge then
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
	if armState.character ~= character then
		forgetCharacter()
		local left, right = r6Shoulders(character)
		armState.character = character
		armState.left = left
		armState.right = right
		armState.baseLeft = if left then left.C0 else nil
		armState.baseRight = if right then right.C0 else nil
	end
	if armState.character == character and ((armState.left and not armState.left.Parent) or (armState.right and not armState.right.Parent)) then
		forgetCharacter()
		local left, right = r6Shoulders(character)
		armState.character = character
		armState.left = left
		armState.right = right
		armState.baseLeft = if left then left.C0 else nil
		armState.baseRight = if right then right.C0 else nil
	end
	if not armState.left or not armState.right or not armState.baseLeft or not armState.baseRight then
		return
	end

	local target = 0
	local carriesTool = character:FindFirstChildOfClass("Tool") ~= nil
	local ikActive = humanoid:FindFirstChild("HG_IKControl") ~= nil
	local rightAllowed = not carriesTool and not ikActive
	if rightAllowed and player:GetAttribute("HG_Sprint") == true then
		local speed = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude; if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge then speed = 0 end
		local state = humanoid:GetState()
		if speed >= ARMS.minSpeed and (state == Enum.HumanoidStateType.Running or state == Enum.HumanoidStateType.Landed) then
			target = 1
		end
	end

	if type(armState.weight) ~= "number" or armState.weight ~= armState.weight or math.abs(armState.weight) == math.huge then armState.weight = 0 end
	local seconds = if target > armState.weight then ARMS.fadeIn else ARMS.fadeOut
	armState.weight = MovePose.ease(armState.weight, target, stepDt, seconds)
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

RunService:BindToRenderStep("HG_RunArms", Enum.RenderPriority.Character.Value + 1, function(dt)
	armFrame(dt)
end)

return MoveFeel
