--!nonstrict
-- StarterPlayerScripts/BetaClient/MoveR6Layer
-- ROUND 4 of the R6 movement cycle on the confirmed R6 rig.
-- The stock Animate LocalScript keeps playing the stock walk clip (180426354); this module only adds
-- C0 rotations on top of the captured rest C0. It never writes Transform and never plays or stops a clip,
-- so the walk and run stay live the whole time. Runs at Character + 9: after MoveFeel (+1), before
-- PickaxeSwing (+10) and StancePoseRunner (+11), so those keep the last word on their own joints.
--
-- Round 1 (kept): forward RootJoint lean that follows the real ground speed (walk 5 degrees, sprint 15),
-- builds over about a quarter second, and eases out over 0.30 s when the body stops.
-- Round 2 (kept): stride on top of the clip's own hip swing, read off the posed leg parts (read only,
-- never a Transform write); extra reach in front, a higher back kick, small outward opening; walk row and
-- sprint row.
-- Round 3 (kept): chest twist with the stride on RootJoint, hips counter-rotate against it through the hip
-- C0 yaw, and the body banks into a turn by the measured yaw rate (8 deg at 200 deg/s).
-- Round 4 fault (round 3 Play): the arms do not swing together. The right arm stays pinned up at 84/74 deg
-- by the tool hold (pickaxe), the left arm is only the stock swing, so the body reads lopsided next to the
-- owner's clips. Fix: both shoulders are driven through their C0 (the stock shoulder swing is read off the
-- posed arm parts, the pin on the right arm is countered by a small closed-loop correction), arms swing
-- opposite each other, wider at sprint speed and opening a little outward on the forward swing.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

local MoveR6Layer = {}

MoveR6Layer.RENDER_NAME = "HG_MoveR6Layer"
MoveR6Layer.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 9
MoveR6Layer.RENDER_WRITER = "R6 RootJoint/hip/shoulder C0 offsets after Animator"

MoveR6Layer.ROUND = 4

-- Angles in degrees, times in seconds. enter = 0.25 s to the lean (90% at 0.25 s), leave = 0.30 s settle.
MoveR6Layer.LEAN = {
	walk = 5.0, -- forward pitch at 18 studs/s
	sprint = 15.0, -- forward pitch at 26 studs/s
	enter = 0.25,
	leave = 0.30,
	quiet = 1.2, -- studs/s; below this the clip is idle and the lean eases back to 0
}

-- Stride in degrees on top of the clip's own hip swing. reach = extra forward, kick = extra backward
-- (higher back kick), out = outward opening at full stride, peak = clip hip swing that counts as full stride.
MoveR6Layer.STRIDE = {
	walk = { reach = 6.0, kick = 9.0, out = 2.0 },
	sprint = { reach = 14.0, kick = 22.0, out = 5.0 },
	peak = 58.0,
	shape = 1.2,
}

-- Round 3: twist in degrees on RootJoint at full stride, chest turns left when the left leg is forward;
-- pelvis is the share of the twist the hips counter-rotate the other way (world pelvis yaw);
-- bank = side angle in degrees into a turn, ref = yaw rate in deg/s that gives the full bank.
MoveR6Layer.ROTATE = {
	twist = { walk = 7.0, sprint = 13.0 },
	pelvis = 0.5, -- hips counter-rotate by half the chest twist, the other way
	bank = { max = 8.0, ref = 200.0, ease = 0.12 },
	twistPeak = 55.0, -- clip hip swing degrees that counts as full stride
}

local LEAN = MoveR6Layer.LEAN
local STRIDE = MoveR6Layer.STRIDE
local ROTATE = MoveR6Layer.ROTATE

-- Round 4: arm swing. gain = extra share of the stock shoulder swing added (walk, sprint); out = shoulder
-- opening in degrees on the forward swing (walk, sprint); armPeak = stock swing degrees at full forward.
MoveR6Layer.ARMS = {
	gain = { walk = 0.20, sprint = 0.55 },
	out = { walk = 2.0, sprint = 10.0 },
	armPeak = 55.0,
	clampMin = -150.0,
	clampMax = 60.0,
}

local ARMS = MoveR6Layer.ARMS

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
		torso = character:FindFirstChild("Torso"),
		leftLeg = character:FindFirstChild("Left Leg"),
		rightLeg = character:FindFirstChild("Right Leg"),
		leftArm = character:FindFirstChild("Left Arm"),
		rightArm = character:FindFirstChild("Right Arm"),
		joints = joints,
		baseC0 = baseC0,
		lean = 0,
		extraLeft = 0,
		extraRight = 0,
		phase = 0,
		twist = 0,
		bank = 0,
		armExtraLeft = 0,
		armExtraRight = 0,
		lastYaw = nil,
		yawRate = 0,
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

-- Read-only: how far a limb hangs pitched from the torso this frame, in degrees, read off the rendered R6
-- parts (the split between Torso and the limb part is the joint's C0 * Transform). Positive pitches a
-- hanging limb forward. `previous` is the extra this module added last frame, taken back out so the value
-- is the stock clip's own swing. Transform is never written, and reading joint.Transform at render time
-- returned identity, so the posed parts are the read.
local function limbPitch(torso, limb, previous: number): number
	if not torso or not limb then
		return 0
	end
	local rel = torso.CFrame:ToObjectSpace(limb.CFrame)
	local y = rel.YVector
	return math.deg(math.atan2(y.Z, y.Y)) - previous
end

local function strideExtra(pitch: number, row, runBlend: number): (number, number)
	local n = math.clamp(pitch / STRIDE.peak, -1, 1)
	local mag = math.abs(n) ^ STRIDE.shape
	local reach = row.walk.reach + (row.sprint.reach - row.walk.reach) * runBlend
	local kick = row.walk.kick + (row.sprint.kick - row.walk.kick) * runBlend
	local out = row.walk.out + (row.sprint.out - row.walk.out) * runBlend
	if n >= 0 then
		return reach * mag, out * math.min(1, mag + 0.15)
	end
	return -kick * mag, out * math.min(1, mag + 0.15)
end

local function shortest(from: number, to: number): number
	return (to - from + 180) % 360 - 180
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
		restore(state, "leftHip")
		restore(state, "rightHip")
		restore(state, "leftShoulder")
		restore(state, "rightShoulder")
		state.lean = 0
		state.extraLeft = 0
		state.extraRight = 0
		state.phase = 0
		state.twist = 0
		state.bank = 0
		state.armExtraLeft = 0
		state.armExtraRight = 0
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

	-- Round 3: yaw rate off the body's facing (for the bank into a turn), smoothed.
	local lookNow = rootPart.CFrame.LookVector
	local yawNow = math.deg(math.atan2(-lookNow.X, -lookNow.Z))
	local yawRateNow = 0
	if state.lastYaw ~= nil and dt and dt > 0.0001 and moving then
		yawRateNow = shortest(state.lastYaw, yawNow) / dt
	end
	state.lastYaw = yawNow
	state.yawRate += (yawRateNow - state.yawRate) * alpha(dt, ROTATE.bank.ease)
	if not moving then
		state.yawRate *= (1 - alpha(dt, ROTATE.bank.ease))
	end
	local bankTarget = 0
	if moving then
		-- Turning right (negative yaw rate) banks the top to the right (probe roll positive).
		bankTarget = ROTATE.bank.max * math.clamp(-state.yawRate / ROTATE.bank.ref, -1, 1)
	end
	state.bank += (bankTarget - state.bank) * alpha(dt, ROTATE.bank.ease)
	if math.abs(state.bank) < 0.05 and bankTarget == 0 then
		state.bank = 0
	end

	-- Round 2/3: stride on top of the clip's own hip swing (read off the posed leg parts).
	local hips = state.joints
	local extraLeft, outLeft, extraRight, outRight = 0, 0, 0, 0
	local clipLeft = 0
	local twistTarget = 0
	if moving and hips.leftHip and hips.rightHip and state.baseC0.leftHip and state.baseC0.rightHip then
		local row = { walk = STRIDE.walk, sprint = STRIDE.sprint }
		clipLeft = limbPitch(state.torso, state.leftLeg, state.extraLeft)
		local clipRight = limbPitch(state.torso, state.rightLeg, state.extraRight)
		extraLeft, outLeft = strideExtra(clipLeft, row, runBlend)
		extraRight, outRight = strideExtra(clipRight, row, runBlend)
		state.phase = math.clamp((clipLeft + 66) / 110, 0, 1)
		local s = math.clamp(clipLeft / ROTATE.twistPeak, -1, 1)
		local twistFull = ROTATE.twist.walk + (ROTATE.twist.sprint - ROTATE.twist.walk) * runBlend
		twistTarget = twistFull * s
	end
	state.extraLeft = extraLeft
	state.extraRight = extraRight
	state.twist += (twistTarget - state.twist) * alpha(dt, 0.10)
	if twistTarget == 0 and math.abs(state.twist) < 0.05 then
		state.twist = 0
	end
	local twistRad = math.rad(state.twist)
	local hipYaw = -(state.twist * (1 + ROTATE.pelvis)) -- hip C0 counter-rotation against the chest twist
	local hipYawRad = math.rad(hipYaw)

	local rootAngle = math.abs(state.lean) + math.abs(state.twist) + math.abs(state.bank)
	if rootAngle > 0 then
		state.joints.root.C0 = pivotAngles(state.baseC0.root, -math.rad(state.lean), twistRad, -math.rad(state.bank))
		state.wrote.root = true
	elseif state.wrote.root then
		restore(state, "root")
	end

	if extraLeft ~= 0 or outLeft ~= 0 or hipYaw ~= 0 then
		hips.leftHip.C0 = pivotAngles(state.baseC0.leftHip, math.rad(extraLeft), hipYawRad, -math.rad(outLeft))
		state.wrote.leftHip = true
	elseif state.wrote.leftHip then
		restore(state, "leftHip")
	end
	if extraRight ~= 0 or outRight ~= 0 or hipYaw ~= 0 then
		hips.rightHip.C0 = pivotAngles(state.baseC0.rightHip, math.rad(extraRight), hipYawRad, math.rad(outRight))
		state.wrote.rightHip = true
	elseif state.wrote.rightHip then
		restore(state, "rightHip")
	end

	-- Round 4: both arms swing together. The stock shoulder swing is read off the posed left arm; the
	-- right arm mirrors it, and its C0 takes out the tool hold pin with a one-step closed-loop correction.
	local armExtraLeft, armExtraRight = 0, 0
	local armOutLeft, armOutRight = 0, 0
	if moving and hips.leftShoulder and hips.rightShoulder and state.baseC0.leftShoulder and state.baseC0.rightShoulder and state.leftArm and state.rightArm then
		local measuredLeft = limbPitch(state.torso, state.leftArm, 0)
		local measuredRight = limbPitch(state.torso, state.rightArm, 0)
		local clipArm = measuredLeft - state.armExtraLeft
		local gain = ARMS.gain.walk + (ARMS.gain.sprint - ARMS.gain.walk) * runBlend
		local desiredLeft = clipArm * (1 + gain)
		local desiredRight = -clipArm * (1 + gain)
		local outFull = ARMS.out.walk + (ARMS.out.sprint - ARMS.out.walk) * runBlend
		local fwd = clipArm / ARMS.armPeak
		armExtraLeft = math.clamp(state.armExtraLeft + (desiredLeft - measuredLeft), ARMS.clampMin, ARMS.clampMax)
		armExtraRight = math.clamp(state.armExtraRight + (desiredRight - measuredRight), ARMS.clampMin, ARMS.clampMax)
		armOutLeft = outFull * math.clamp(fwd, 0, 1)
		armOutRight = outFull * math.clamp(-fwd, 0, 1)
	end
	state.armExtraLeft = armExtraLeft
	state.armExtraRight = armExtraRight
	if armExtraLeft ~= 0 or armOutLeft ~= 0 then
		hips.leftShoulder.C0 = pivotAngles(state.baseC0.leftShoulder, math.rad(armExtraLeft), 0, -math.rad(armOutLeft))
		state.wrote.leftShoulder = true
	elseif state.wrote.leftShoulder then
		restore(state, "leftShoulder")
	end
	if armExtraRight ~= 0 or armOutRight ~= 0 then
		hips.rightShoulder.C0 = pivotAngles(state.baseC0.rightShoulder, math.rad(armExtraRight), 0, math.rad(armOutRight))
		state.wrote.rightShoulder = true
	elseif state.wrote.rightShoulder then
		restore(state, "rightShoulder")
	end

	publish(state, state.lean, state.twist, extraLeft, armExtraLeft, state.bank, state.phase, 1)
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

print(string.format("[MoveR6] round %d ready: lean walk %.1f sprint %.1f, enter %.2f s, leave %.2f s; stride reach/kick/out walk %.1f/%.1f/%.1f sprint %.1f/%.1f/%.1f at Character+%d",
	MoveR6Layer.ROUND, LEAN.walk, LEAN.sprint, LEAN.enter, LEAN.leave,
	STRIDE.walk.reach, STRIDE.walk.kick, STRIDE.walk.out,
	STRIDE.sprint.reach, STRIDE.sprint.kick, STRIDE.sprint.out, 9))
print(string.format("[MoveR6] round %d rotate: twist walk %.1f sprint %.1f, pelvis counter %.2f, bank %.1f deg at %.0f deg/s",
	MoveR6Layer.ROUND, ROTATE.twist.walk, ROTATE.twist.sprint, ROTATE.pelvis, ROTATE.bank.max, ROTATE.bank.ref))
print(string.format("[MoveR6] round %d arms: gain walk %.2f sprint %.2f, out walk %.1f sprint %.1f",
	MoveR6Layer.ROUND, ARMS.gain.walk, ARMS.gain.sprint, ARMS.out.walk, ARMS.out.sprint))

return MoveR6Layer
