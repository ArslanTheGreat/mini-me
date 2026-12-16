--!nonstrict
-- StarterPlayerScripts/BetaClient/MoveR6Layer
-- ROUND 1 of the R6 movement cycle on the confirmed R6 rig.
-- The stock Animate LocalScript keeps playing the stock walk clip (180426354); this module only adds
-- C0 rotations on top of the captured rest C0. It never writes Transform and never plays or stops a clip,
-- so the walk and run stay live the whole time. Runs at Character + 9: after MoveFeel (+1), before
-- PickaxeSwing (+10) and StancePoseRunner (+11), so those keep the last word on their own joints.
--
-- Round 1 fault (baseline Play, 18 and 26 studs/s): the torso is bolt upright, lean reads 0.0 degrees at
-- both speeds, and the run is the walk clip at a faster rate. Fix: a forward RootJoint lean that follows
-- the real ground speed (walk 5 degrees, sprint 15), builds over about a quarter second, and eases out
-- over 0.30 s when the body stops.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

local MoveR6Layer = {}

MoveR6Layer.RENDER_NAME = "HG_MoveR6Layer"
MoveR6Layer.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 9
MoveR6Layer.RENDER_WRITER = "R6 RootJoint/hip/shoulder C0 offsets after Animator"

MoveR6Layer.ROUND = 1

-- Angles in degrees, times in seconds. enter = 0.25 s to the lean (90% at 0.25 s), leave = 0.30 s settle.
MoveR6Layer.LEAN = {
	walk = 5.0, -- forward pitch at 18 studs/s
	sprint = 15.0, -- forward pitch at 26 studs/s
	enter = 0.25,
	leave = 0.30,
	quiet = 1.2, -- studs/s; below this the clip is idle and the lean eases back to 0
}

local LEAN = MoveR6Layer.LEAN

local JOINT_KEYS = {
	RootJoint = "root",
	Neck = "neck",
	["Left Hip"] = "leftHip",
	["Right Hip"] = "rightHip",
	["Left Shoulder"] = "leftShoulder",
	["Right Shoulder"] = "rightShoulder",
}

local state = nil
local warnedCharacter = nil

local function round2(value: number): number
	return math.floor(value * 100 + 0.5) / 100
end

local function alpha(dt: number, seconds: number): number
	if not dt or dt <= 0 then
		return 0
	end
	if not seconds or seconds <= 0 then
		return 1
	end
	return 1 - 0.1 ^ (dt / seconds)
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

local function capture(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return nil
	end
	local joints = findJoints(character)
	if not joints.root then
		if warnedCharacter ~= character then
			warnedCharacter = character
			warn(string.format("[MoveR6] no R6 RootJoint on %s: layer idle", tostring(character.Name)))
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
		rootPart = character:FindFirstChild("HumanoidRootPart"),
		joints = joints,
		baseC0 = baseC0,
		lean = 0,
		wrote = {},
		published = nil,
	}
end

local function restore(entry, key)
	if not entry then
		return
	end
	if entry.wrote[key] and entry.joints[key] and entry.baseC0[key] and entry.joints[key].Parent then
		entry.joints[key].C0 = entry.baseC0[key]
	end
	entry.wrote[key] = false
end

-- Rotate a captured base C0 about its own joint pivot.
local function pivotAngles(base, rx: number, ry: number, rz: number)
	local pivot = base.Position
	return CFrame.new(pivot) * CFrame.Angles(rx, ry, rz) * CFrame.new(-pivot) * base
end

local function readStance(character): string
	local raw = player:GetAttribute("HG_Stance")
	if type(raw) ~= "string" then
		raw = character:GetAttribute("HG_Stance")
	end
	if raw == "crouch" or raw == "prone" then
		return raw
	end
	return "stand"
end

local function publish(entry, offLean, offTwist, offHip, offArm, offSide, phase, stride)
	local character = entry.character
	local signature = string.format("%.2f|%.2f|%.2f|%.2f|%.2f|%.3f|%.2f", offLean, offTwist, offHip, offArm, offSide, phase, stride)
	if entry.published == signature then
		return
	end
	entry.published = signature
	character:SetAttribute("HG_R6OffLean", round2(offLean))
	character:SetAttribute("HG_R6OffTwist", round2(offTwist))
	character:SetAttribute("HG_R6OffHip", round2(offHip))
	character:SetAttribute("HG_R6OffArm", round2(offArm))
	character:SetAttribute("HG_R6OffSide", round2(offSide))
	character:SetAttribute("HG_R6Phase", round2(phase))
	character:SetAttribute("HG_R6Stride", round2(stride))
	character:SetAttribute("HG_R6LayerRound", MoveR6Layer.ROUND)
	character:SetAttribute("HG_R6LayerRig", "R6")
	character:SetAttribute("HG_R6LayerWriter", MoveR6Layer.RENDER_WRITER)
end

local function frame(dt: number)
	local character = player.Character
	if not character or not character.Parent then
		if state then
			for key in pairs(state.wrote) do
				restore(state, key)
			end
		end
		state = nil
		return
	end
	if not state or state.character ~= character or not state.joints.root:IsDescendantOf(character) then
		state = capture(character)
		warnedCharacter = nil
		if not state then
			return
		end
	end
	local humanoid = state.humanoid
	local rootPart = state.rootPart
	if not humanoid or not humanoid.Parent or humanoid.Health <= 0 or not rootPart or not rootPart.Parent then
		return
	end
	if readStance(character) ~= "stand" then
		restore(state, "root")
		state.lean = 0
		publish(state, 0, 0, 0, 0, 0, 0, 1)
		return
	end

	local velocity = rootPart.AssemblyLinearVelocity
	local speed = Vector3.new(velocity.X, 0, velocity.Z).Magnitude
	local clip = tostring(character:GetAttribute("HG_ClipState") or "")
	local humanoidState = humanoid:GetState()
	local onGround = humanoidState == Enum.HumanoidStateType.Running or humanoidState == Enum.HumanoidStateType.Landed
	local moving = onGround and (clip == "walk" or clip == "run") and speed > LEAN.quiet

	-- Lean target follows the real ground speed: 0 at rest, 5 at a walk (18), 15 at a sprint (26).
	local target = 0
	local runBlend = 0
	if moving then
		local walkShare = math.clamp(speed / 18, 0, 1)
		runBlend = math.clamp((speed - 18) / 8, 0, 1)
		target = LEAN.walk * walkShare + (LEAN.sprint - LEAN.walk) * runBlend
	end
	local seconds = if target > state.lean then LEAN.enter else LEAN.leave
	state.lean += (target - state.lean) * alpha(dt, seconds)
	if target == 0 and state.lean < 0.05 then
		state.lean = 0
	end

	if state.lean > 0 then
		state.joints.root.C0 = pivotAngles(state.baseC0.root, -math.rad(state.lean), 0, 0)
		state.wrote.root = true
	elseif state.wrote.root then
		restore(state, "root")
	end

	publish(state, state.lean, 0, 0, 0, 0, 0, 1)
end

player.CharacterRemoving:Connect(function(character)
	if state and state.character == character then
		for key in pairs(state.wrote) do
			restore(state, key)
		end
		state = nil
	end
end)

RunService:BindToRenderStep(MoveR6Layer.RENDER_NAME, MoveR6Layer.RENDER_PRIORITY, frame)

print(string.format("[MoveR6] round %d ready: lean walk %.1f sprint %.1f, enter %.2f s, leave %.2f s at Character+%d",
	MoveR6Layer.ROUND, LEAN.walk, LEAN.sprint, LEAN.enter, LEAN.leave, 9))

return MoveR6Layer
