--!nonstrict
-- StarterPlayerScripts/BetaClient/StancePoseRunner
-- Makes the C stance real on the stock R6 rig: stand is untouched, crouch lowers the root/torso and
-- bends both legs, prone lays the torso flat with the legs back. The writer runs in BindToRenderStep at
-- Character + 11, after the default R6 Animator, MoveFeel and PickaxeSwing (+10), and sets the dominated Transform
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
StancePoseRunner.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 11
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

local function round2(value: number): number
	if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then
		return 0
	end
	return math.floor(value * 100 + 0.5) / 100
end

local function findJoints(character)
	if typeof(character) ~= "Instance" then return {} end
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

local function capture(character)
	if typeof(character) ~= "Instance" then return nil end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return nil
	end
	local joints = findJoints(character)
	if not (joints.root and joints.leftHip and joints.rightHip) then
		if warnedCharacter ~= character then
			warnedCharacter = character
			warn(string.format("[Stance] no R6 RootJoint/hips on %s: no stance pose", tostring(character.Name)))
		end
		return nil
	end
	if type(humanoid.HipHeight) ~= "number" or humanoid.HipHeight ~= humanoid.HipHeight or math.abs(humanoid.HipHeight) == math.huge then
		if warnedCharacter ~= character then
			warnedCharacter = character
			warn(string.format("[Stance] non-finite HipHeight on %s: no stance pose", tostring(character.Name)))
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
	if type(entry) ~= "table" then return end
	if not entry then
		return
	end
	if type(entry.wrote) ~= "table" or type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" then entry.wrote = {}; entry.active = false; entry.stance = "stand"; return end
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
	if typeof(base) ~= "CFrame" then return CFrame.identity end
	if type(angle) ~= "number" and type(angle) ~= "string" then angle = 0 end; angle = tonumber(angle) or 0; if angle ~= angle or math.abs(angle) == math.huge then angle = 0 end; local pivot = base.Position
	return CFrame.new(pivot) * CFrame.Angles(angle, 0, 0) * CFrame.new(-pivot) * base
end

local function applyPose(entry, key, row)
	if type(row) ~= "table" then return end
	if type(entry) ~= "table" or type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" or type(entry.wrote) ~= "table" then return end
	local joints = entry.joints
	local base = entry.baseC0

	if joints.root then
		if type(row.torsoPitch) ~= "number" and type(row.torsoPitch) ~= "string" then row.torsoPitch = 0 end; row.torsoPitch = tonumber(row.torsoPitch) or 0; if row.torsoPitch ~= row.torsoPitch or math.abs(row.torsoPitch) == math.huge then row.torsoPitch = 0 end; joints.root.C0 = pivotRotate(joints.root, base.root, -math.rad(row.torsoPitch))
		joints.root.Transform = CFrame.identity
		entry.wrote.root = true
	end
	if joints.neck and base.neck then
		-- Every stance pins the neck; prone has neckPitch 0 and must still stop the Animator head nod.
		if type(row.neckPitch) ~= "number" and type(row.neckPitch) ~= "string" then row.neckPitch = 0 end; row.neckPitch = tonumber(row.neckPitch) or 0; if row.neckPitch ~= row.neckPitch or math.abs(row.neckPitch) == math.huge then row.neckPitch = 0 end; local neckPitch = if row.neckPitch ~= 0 then math.rad(row.neckPitch) else 0
		joints.neck.C0 = pivotRotate(joints.neck, base.neck, neckPitch)
		joints.neck.Transform = CFrame.identity
		entry.wrote.neck = true
	end
	if type(row.hipBend) ~= "number" and type(row.hipBend) ~= "string" then row.hipBend = 0 end; row.hipBend = tonumber(row.hipBend) or 0; if row.hipBend ~= row.hipBend or math.abs(row.hipBend) == math.huge then row.hipBend = 0 end; for _, side in ipairs({ "leftHip", "rightHip" }) do
		local joint = joints[side]
		local jointBase = base[side]
		if joint and joint.Parent and jointBase then
			joint.C0 = pivotRotate(joint, jointBase, math.rad(row.hipBend))
			joint.Transform = CFrame.identity
			entry.wrote[side] = true
		end
	end

	if type(row.hipOffset) ~= "number" and type(row.hipOffset) ~= "string" then row.hipOffset = 0 end; row.hipOffset = tonumber(row.hipOffset) or 0; if row.hipOffset ~= row.hipOffset or math.abs(row.hipOffset) == math.huge then row.hipOffset = 0 end; local targetHip = entry.baseHipHeight + row.hipOffset
	if entry.humanoid and entry.humanoid.Parent then
		local liveHip = entry.humanoid.HipHeight
		if type(liveHip) ~= "number" or liveHip ~= liveHip or math.abs(liveHip) == math.huge or math.abs(liveHip - targetHip) > 0.0001 then
			entry.humanoid.HipHeight = targetHip
		end
		entry.wroteHip = true
	end
	entry.active = true
	entry.stance = key
end

local function readStance(character): string
	if typeof(character) ~= "Instance" then return "stand" end
	local raw = player:GetAttribute("HG_Stance")
	if type(raw) ~= "string" then
		raw = character:GetAttribute("HG_Stance")
	end
	if type(raw) == "string" then raw = string.match(string.lower(raw), "^%s*(.-)%s*$") or "stand" end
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
	if type(entry) ~= "table" then return end
	local character = entry.character
	if typeof(character) ~= "Instance" then return end
	local metrics = StancePose.metrics(key)
	local currentHip = if entry.humanoid and entry.humanoid.Parent then entry.humanoid.HipHeight else entry.baseHipHeight
	if type(currentHip) ~= "number" or currentHip ~= currentHip or math.abs(currentHip) == math.huge then currentHip = entry.baseHipHeight end
	if type(currentHip) ~= "number" or currentHip ~= currentHip or math.abs(currentHip) == math.huge then currentHip = 0 end
	local signature = string.format("%s|%.3f", key, currentHip)
	if entry.published == signature then
		return
	end
	entry.published = signature
	character:SetAttribute("HG_StancePose", key)
	character:SetAttribute("HG_StancePoseRig", "R6")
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
	local staleRig = state and state.character == character and (not state.humanoid or not state.humanoid.Parent or state.humanoid ~= character:FindFirstChildOfClass("Humanoid") or not state.joints or not state.joints.root or not state.joints.root.Parent or not state.joints.leftHip or not state.joints.leftHip.Parent or not state.joints.rightHip or not state.joints.rightHip.Parent)
	if not state or state.character ~= character or staleRig then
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
	if not humanoid or not humanoid.Parent or (type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or math.abs(humanoid.Health) == math.huge or humanoid.Health <= 0) or humanoid.Sit == true or humanoid.PlatformStand == true then
		if state.active then
			restorePose(state)
		end
		publish(state, "stand")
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

print("[Stance] R6 pose ready: stand 5.0, crouch 3.56, prone 1.20; C input and speed stay in PlayerMoves")

return StancePoseRunner
