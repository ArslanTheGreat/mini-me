--!nonstrict
-- StarterPlayerScripts/BetaClient/StancePoseRunner
-- Makes the C stance real on stock R6 and R15 rigs: stand is untouched, crouch lowers the root/torso
-- and bends the legs, prone lays the torso flat with the legs back. The writer runs in BindToRenderStep
-- at Character + 10, after the default Animator and after MoveFeel.
--
-- R6: finds the Motor6D joints (RootJoint, Neck, Left Hip, Right Hip) and writes C0 with Transform set
-- to identity while it writes, exactly as before. Stand restores the captured base C0, Transform and
-- HipHeight.
-- R15: finds the same pose joints whichever joint type exists (AnimationConstraint or Motor6D), by the
-- names Root, Neck, LeftHip, RightHip and the knees, and writes each joint's Transform every frame so it
-- holds after the Animator. Stand restores the captured Transform and HipHeight.
--
-- Speed, stamina, C input and the climb/stand rules stay in PlayerMoves and Shared/Parkour. This module
-- only reads HG_Stance / HG_Climb and poses the rig; it writes no WalkSpeed, no camera and no GUI.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local StancePose = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("StancePose"))

local StancePoseRunner = {}

StancePoseRunner.RENDER_NAME = "HG_StancePose_R6"
StancePoseRunner.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10
StancePoseRunner.RENDER_WRITER = "R6 C0 and R15 Transform joints in BindToRenderStep after Animator"

local player = Players.LocalPlayer
local state = nil
local warnedCharacter = nil

local JOINT_KEYS = {
	RootJoint = "root",
	Neck = "neck",
	["Left Hip"] = "leftHip",
	["Right Hip"] = "rightHip",
}

local R15_JOINT_KEYS = {
	Root = "root",
	Neck = "neck",
	LeftHip = "leftHip",
	RightHip = "rightHip",
	LeftKnee = "leftKnee",
	RightKnee = "rightKnee",
}

local function round2(value: number): number
	return math.floor(value * 100 + 0.5) / 100
end

local function findJoints(character)
	local found = {}
	for _, item in ipairs(character:GetDescendants()) do
		if item:IsA("Motor6D") then
			local key = JOINT_KEYS[item.Name]
			if key and not found[key] then
				found[key] = item
			end
		end
	end
	return found
end

-- R15 fallback: accept the joint whatever type it is, AnimationConstraint or Motor6D.
local function findR15Joints(character)
	local found = {}
	for _, item in ipairs(character:GetDescendants()) do
		local key = R15_JOINT_KEYS[item.Name]
		if key and not found[key] and (item.ClassName == "AnimationConstraint" or item:IsA("Motor6D")) then
			found[key] = item
		end
	end
	return found
end

-- R15 joints are AnimationConstraint instances whose Transform writes do not move the rig in this
-- build. For an active stance each needed joint gets a temporary Motor6D beside it (the same Part0,
-- Part1 and attachment C0/C1), the constraint is switched off, and the pose is written to C0. Stand
-- destroys each Motor6D and switches the constraint back on.
local function bridgeFor(entry, key)
	local bridge = entry.bridges[key]
	if bridge then
		return bridge
	end
	local joint = entry.joints[key]
	if not joint or not joint.Parent then
		return nil
	end
	if joint.ClassName == "AnimationConstraint" then
		local a0 = joint.Attachment0
		local a1 = joint.Attachment1
		if not a0 or not a1 or not a0.Parent or not a1.Parent then
			return nil
		end
		local motor = Instance.new("Motor6D")
		motor.Name = "HGStance" .. key .. "Motor"
		motor.Part0 = a0.Parent
		motor.Part1 = a1.Parent
		motor.C0 = a0.CFrame
		motor.C1 = a1.CFrame
		motor.Parent = a1.Parent
		bridge = { motor = motor, joint = joint, baseC0 = motor.C0, wasEnabled = joint.Enabled }
		joint.Enabled = false
	elseif joint:IsA("Motor6D") then
		bridge = { native = joint, baseC0 = joint.C0 }
	else
		return nil
	end
	entry.bridges[key] = bridge
	return bridge
end

local function releaseBridges(entry)
	for key, bridge in pairs(entry.bridges) do
		if bridge.motor then
			if bridge.motor.Parent then
				bridge.motor:Destroy()
			end
			if bridge.joint and bridge.joint.Parent then
				bridge.joint.Enabled = bridge.wasEnabled
			end
		elseif bridge.native and bridge.native.Parent then
			bridge.native.C0 = bridge.baseC0
		end
	end
	entry.bridges = {}
end

local function writeR15Joint(entry, key, delta)
	local bridge = bridgeFor(entry, key)
	if not bridge then
		return false
	end
	if bridge.motor then
		bridge.motor.C0 = bridge.baseC0 * delta
	else
		bridge.native.C0 = bridge.baseC0 * delta
	end
	return true
end

local function capture(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return nil
	end
	local isR15 = humanoid.RigType ~= Enum.HumanoidRigType.R6
	local joints = if isR15 then findR15Joints(character) else findJoints(character)
	if not (joints.root and joints.leftHip and joints.rightHip) then
		if warnedCharacter ~= character then
			warnedCharacter = character
			warn(string.format("[Stance] no %s RootJoint/hips on %s: no stance pose", if isR15 then "R15" else "R6", tostring(character.Name)))
		end
		return nil
	end
	local baseC0 = {}
	local baseTransform = {}
	for key, joint in pairs(joints) do
		if joint:IsA("Motor6D") then
			baseC0[key] = joint.C0
		end
		baseTransform[key] = joint.Transform
	end
	return {
		character = character,
		humanoid = humanoid,
		joints = joints,
		baseC0 = baseC0,
		baseTransform = baseTransform,
		isR15 = isR15,
		baseHipHeight = humanoid.HipHeight,
		active = false,
		stance = "stand",
		wrote = {},
		bridges = {},
		published = nil,
	}
end

local function restorePose(entry)
	if not entry then
		return
	end
	if entry.isR15 then
		releaseBridges(entry)
	else
		for key in pairs(entry.wrote) do
			local joint = entry.joints[key]
			local base = entry.baseC0[key]
			if joint and joint.Parent and base then
				joint.C0 = base
				joint.Transform = CFrame.identity
			end
		end
	end
	if entry.humanoid and entry.humanoid.Parent and entry.wroteHip then
		entry.humanoid.HipHeight = entry.baseHipHeight
	end
	entry.wroteHip = false
	entry.active = false
	entry.stance = "stand"
	entry.wrote = {}
end

local function pivotRotate(joint, base, angle: number)
	local pivot = base.Position
	return CFrame.new(pivot) * CFrame.Angles(angle, 0, 0) * CFrame.new(-pivot) * base
end

local function applyR15Pose(entry, key, row)
	local joints = entry.joints
	if joints.root then
		if writeR15Joint(entry, "root", CFrame.Angles(-math.rad(row.torsoPitch), 0, 0)) then
			entry.wrote.root = true
		end
	end
	if joints.neck and (row.neckPitch ~= 0 or entry.wrote.neck) then
		if writeR15Joint(entry, "neck", CFrame.Angles(math.rad(row.neckPitch), 0, 0)) then
			entry.wrote.neck = row.neckPitch ~= 0
		end
	end
	local hipAngle = math.rad(row.hipBend)
	for _, side in ipairs({ "leftHip", "rightHip" }) do
		if joints[side] and joints[side].Parent then
			if writeR15Joint(entry, side, CFrame.Angles(hipAngle, 0, 0)) then
				entry.wrote[side] = true
			end
		end
	end
	local r15 = StancePose.getR15(key)
	local kneeAngle = -math.rad(if r15 then r15.kneeBend else 0)
	for _, side in ipairs({ "leftKnee", "rightKnee" }) do
		if joints[side] and joints[side].Parent then
			if writeR15Joint(entry, side, CFrame.Angles(kneeAngle, 0, 0)) then
				entry.wrote[side] = true
			end
		end
	end
end

local function applyPose(entry, key, row)
	if entry.isR15 then
		applyR15Pose(entry, key, row)
	else
		local joints = entry.joints
		local base = entry.baseC0

		if joints.root then
			joints.root.C0 = pivotRotate(joints.root, base.root, -math.rad(row.torsoPitch))
			joints.root.Transform = CFrame.identity
			entry.wrote.root = true
		end
		if joints.neck and (row.neckPitch ~= 0 or entry.wrote.neck) then
			joints.neck.C0 = pivotRotate(joints.neck, base.neck, math.rad(row.neckPitch))
			joints.neck.Transform = CFrame.identity
			entry.wrote.neck = row.neckPitch ~= 0
		end
		for _, side in ipairs({ "leftHip", "rightHip" }) do
			local joint = joints[side]
			local jointBase = base[side]
			if joint and joint.Parent and jointBase then
				joint.C0 = pivotRotate(joint, jointBase, math.rad(row.hipBend))
				joint.Transform = CFrame.identity
				entry.wrote[side] = true
			end
		end
	end

	local targetHip = entry.baseHipHeight + row.hipOffset
	if entry.humanoid and entry.humanoid.Parent then
		if math.abs(entry.humanoid.HipHeight - targetHip) > 0.0001 then
			entry.humanoid.HipHeight = targetHip
		end
		entry.wroteHip = true
	end
	entry.active = true
	entry.stance = key
end

local function readStance(character): string
	local raw = player:GetAttribute("HG_Stance")
	if type(raw) ~= "string" then
		raw = character:GetAttribute("HG_Stance")
	end
	local key = StancePose.normalize(raw)
	if key ~= "crouch" and key ~= "prone" then
		return "stand"
	end
	-- Climb owns the body and reports stand; never keep a crouch pose over it.
	if player:GetAttribute("HG_Climb") == true or character:GetAttribute("HG_Climb") == true then
		return "stand"
	end
	return key
end

local function publish(entry, key)
	local character = entry.character
	local rig = if entry.isR15 then "R15" else "R6"
	local currentHip = if entry.humanoid and entry.humanoid.Parent then entry.humanoid.HipHeight else entry.baseHipHeight
	local signature = string.format("%s|%s|%.3f", rig, key, currentHip)
	if entry.published == signature then
		return
	end
	entry.published = signature
	character:SetAttribute("HG_StancePose", key)
	character:SetAttribute("HG_StancePoseRig", rig)
	character:SetAttribute("HG_StancePoseWriter", StancePoseRunner.RENDER_WRITER)
	character:SetAttribute("HG_StancePosePriority", StancePoseRunner.RENDER_PRIORITY)
	character:SetAttribute("HG_StancePoseHipHeight", round2(currentHip))
	if not entry.isR15 then
		local metrics = StancePose.metrics(key)
		character:SetAttribute("HG_StancePoseRootY", round2(metrics.rootY))
		character:SetAttribute("HG_StancePoseTorsoY", round2(metrics.torsoY))
		character:SetAttribute("HG_StancePoseHeadY", round2(metrics.headY))
		character:SetAttribute("HG_StancePoseHeight", round2(metrics.height))
		character:SetAttribute("HG_StancePoseLegBottom", round2(metrics.legBottom))
	end
end

local function frame(_dt)
	local character = player.Character
	if not character or not character.Parent then
		if state and state.active then
			restorePose(state)
		end
		state = nil
		return
	end
	if not state or state.character ~= character then
		if state and state.active then
			restorePose(state)
		end
		warnedCharacter = nil
		state = capture(character)
		if not state then
			return
		end
	end
	local humanoid = state.humanoid
	if not humanoid or not humanoid.Parent or humanoid.Health <= 0 then
		if state.active then
			restorePose(state)
		end
		return
	end

	local key = readStance(character)
	if key == "stand" then
		if state.active then
			restorePose(state)
		end
		publish(state, "stand")
		return
	end
	local row = StancePose.get(key)
	applyPose(state, key, row)
	publish(state, key)
end

player.CharacterRemoving:Connect(function(character)
	if state and state.character == character then
		if state.active then
			restorePose(state)
		end
		state = nil
	end
end)

RunService:BindToRenderStep(StancePoseRunner.RENDER_NAME, StancePoseRunner.RENDER_PRIORITY, frame)

print("[Stance] R6 and R15 pose ready: crouch and prone on both rigs; C input and speed stay in PlayerMoves")

return StancePoseRunner
