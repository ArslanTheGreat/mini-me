--!nonstrict
-- StarterPlayerScripts/BetaClient/StancePoseRunner
-- Makes the C stance real on the stock R6 rig: stand is untouched, crouch lowers the root/torso and
-- bends both legs, prone lays the torso flat with the legs back. The writer runs in BindToRenderStep at
-- Character + 10, after the default R6 Animator and after MoveFeel, and sets the dominated Transform
-- to identity while it writes C0. Stand restores the captured base C0, Transform and HipHeight exactly.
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
StancePoseRunner.RENDER_WRITER = "R6 joints in BindToRenderStep after Animator"

local player = Players.LocalPlayer
local state = nil
local warnedCharacter = nil

local JOINT_KEYS = {
	RootJoint = "root",
	Neck = "neck",
	["Left Hip"] = "leftHip",
	["Right Hip"] = "rightHip",
}

-- Pass 174: R15 avatars use Root/Waist, Neck and LeftHip/RightHip instead of the R6 names. The same
-- crouch and prone rows apply to both rigs; the writer runs after the Animator and restores every C0.
local JOINT_KEYS_R15 = {
	Root = "root",
	RootJoint = "root",
	Waist = "waist",
	Neck = "neck",
	LeftHip = "leftHip",
	RightHip = "rightHip",
}

local function round2(value: number): number
	return math.floor(value * 100 + 0.5) / 100
end

local function findJoints(character, keys)
	local found = {}
	for _, item in ipairs(character:GetDescendants()) do
		if item:IsA("Motor6D") then
			local key = keys[item.Name]
			if key and not found[key] then
				found[key] = item
			end
		end
	end
	return found
end

local function rigOf(humanoid): string
	if humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return "R15"
	end
	return "R6"
end

local function capture(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return nil
	end
	local rig = rigOf(humanoid)
	local joints = findJoints(character, if rig == "R15" then JOINT_KEYS_R15 else JOINT_KEYS)
	if not (joints.root and joints.leftHip and joints.rightHip) then
		if warnedCharacter ~= character then
			warnedCharacter = character
			warn(string.format("[Stance] no %s RootJoint/hips on %s: no stance pose", rig, tostring(character.Name)))
		end
		return nil
	end
	local baseC0 = {}
	for key, joint in pairs(joints) do
		baseC0[key] = joint.C0
	end
	return {
		character = character,
		humanoid = humanoid,
		rig = rig,
		joints = joints,
		baseC0 = baseC0,
		baseHipHeight = humanoid.HipHeight,
		active = false,
		stance = "stand",
		wrote = {},
		published = nil,
	}
end

local function restorePose(entry)
	if not entry then
		return
	end
	for key in pairs(entry.wrote) do
		local joint = entry.joints[key]
		local base = entry.baseC0[key]
		if joint and joint.Parent and base then
			joint.C0 = base
			joint.Transform = CFrame.identity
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

local function applyPose(entry, key, row)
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
	local metrics = StancePose.metrics(key)
	local currentHip = if entry.humanoid and entry.humanoid.Parent then entry.humanoid.HipHeight else entry.baseHipHeight
	local signature = string.format("%s|%s|%.3f", entry.rig or "R6", key, currentHip)
	if entry.published == signature then
		return
	end
	entry.published = signature
	character:SetAttribute("HG_StancePose", key)
	character:SetAttribute("HG_StancePoseRig", entry.rig or "R6")
	character:SetAttribute("HG_StancePoseWriter", StancePoseRunner.RENDER_WRITER)
	character:SetAttribute("HG_StancePosePriority", StancePoseRunner.RENDER_PRIORITY)
	character:SetAttribute("HG_StancePoseRootY", round2(metrics.rootY))
	character:SetAttribute("HG_StancePoseTorsoY", round2(metrics.torsoY))
	character:SetAttribute("HG_StancePoseHeadY", round2(metrics.headY))
	character:SetAttribute("HG_StancePoseHeight", round2(metrics.height))
	character:SetAttribute("HG_StancePoseLegBottom", round2(metrics.legBottom))
	character:SetAttribute("HG_StancePoseHipHeight", round2(currentHip))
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

print("[Stance] R6 and R15 pose ready: stand 5.0, crouch 3.56, prone 1.20; C input and speed stay in PlayerMoves")

return StancePoseRunner
