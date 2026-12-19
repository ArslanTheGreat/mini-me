--!nonstrict
-- StarterPlayerScripts/BetaClient/MoveR6Layer
-- ROUND 10 of the R6 movement cycle on the confirmed R6 rig.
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
-- Round 4 (kept): both shoulders driven through C0, opposite phase, wider at sprint, opening outward on
-- the forward swing, tool-hold pin on the right arm cancelled.
-- Round 5 fault (round 4 Play): everything snapped. The first stride started at full amplitude (hipFL
-- -65.2 at 0.20 s after the start), on stop the hip and arm C0 extras dropped to 0.0 in one frame and the
-- right arm jumped back up to the tool hold, and walk<->sprint numbers jumped with the raw speed.
-- Fix: a momentum envelope. An underdamped power spring scales the whole stride and arm swing (first step
-- 40% of full, builds over ~0.35 s, 4% overshoot at full stride, settles back to 1); after a stop the
-- leftover hip/arm extras and twist/bank ease out over ~0.3 s instead of snapping; walk<->sprint numbers
-- blend over 0.16 s.
-- Round 6 fault (round 5 Play, sprint): the pickaxe head rose in front of the chest on the right arm's
-- forward swing. The clips carry no tool, so the right arm mirrored the left arm's full swing with the
-- grip's 45 degree forward lean, and the handle crossed in front of the torso. The stock tool-none pin
-- only holds the right arm at ~89 deg, which is not a carry. Fix: the right arm carries the tool. It
-- holds a carry pitch where the handle stands upright above the fist, swings a smaller amount with the
-- stride (opposite phase), and opens out to the right, so the handle and head stay right of the chest,
-- head up, the whole stride. The left arm keeps the full round 4 swing and the legs keep the clip.
-- Round 7 fault (round 6 Play): the chest twist yawed the single R6 torso block, so the hip sockets
-- swung fore and aft with it and the centre split fell to 1.64 (walk) / 1.56 (sprint) against the 1.70
-- baseline. Fix: the hips carry the twist. Each hip C0 shifts its socket back toward the un-twisted
-- position by carry * the twist shift of (+-1, -1, 0), so the legs stay on the travel line while the
-- chest twist is kept at full round 3 strength.
-- Round 8 fault (round 7 Play): the head rode the chest, so while the chest twisted +-7 (walk) / +-13
-- (sprint) and the body leaned 5 / 15 the head leaned with it (6.7 / 16.7 deg) and turned with the
-- chest (twist -5.2..6.0 walk, -10.7..9.2 sprint). Fix: neck C0 counter-rotation gives back the body
-- lean (share), the chest twist and the bank, so the head stays level and looks ahead.
-- Round 9 fault (round 8 Play): strafe and backward movement still ran the forward stride rows (same
-- reach/kick/out, same lean, twist and arm swing) because the layer never read the travel direction.
-- Fix: read MoveDirection against the body's flat facing and blend per-direction rows. Strafe: lead
-- leg opens into the travel side, trail leg crosses toward it, fore-aft reach mostly cut, torso rolls
-- into the travel side, less lean, twist and arm swing. Backward: shorter steps (reversed clip swing
-- scaled down), small reach and kick, torso sits back, less twist and arm swing.
-- Round 10 fault (round 9 Play, sprint turn): the sprint stayed straight-line while the clip turned
-- into the run. The only turn response was the flat 8 deg bank at 200 deg/s from round 3, the chest
-- twist came only from the leg phase, the legs stepped as in a straight sprint and the head only
-- stayed level. Fix: the turn now scales with speed and momentum. Bank grows with speed (walk 7,
-- sprint 15 deg at 180 deg/s), the chest leads into the turn (lead twist), the outer leg reaches
-- further around the turn and opens out while the inner leg cuts its back kick short, and the head
-- looks into the corner.
-- Round 11 fault (round 10 Play, idle): at rest the layer only restored its own joints, so the idle stayed
-- the stock running-ready pose: the tool-none pin held the right arm up at 89 deg, the stock idle clip
-- swung the left arm +-32 deg, the hips and knees stayed straight and the body was dead still. Fix:
-- relaxed idle. Both arms hang down beside the body (the left-arm swing and the right-arm pin are cancelled
-- through the shoulder C0 closed loop, arms held just clear of the hips), the knees soften, the weight
-- drops 0.045 studs, and a 3.2 s breath sways lean, hips, arms and body height a little. The arms ease
-- from the walk carry into the hang over ~0.2 s and hand back to the carry over 0.16 s on the first step.
-- Round 12 fault (round 11 Play, crouch): StancePoseRunner (+11) already lowers the hips (rootY 1.55, hip
-- bend 93..97 deg, torso pitch 12 deg, head level), but nothing posed the arms or the pickaxe in crouch. The
-- stock idle clip kept swinging the left arm (-40.8..23.5) and the tool-none pin held the right arm at 77 deg
-- with the pickaxe standing in front of the face (pHeadX 1.50, pHeadFwd -0.70, pHeadUp 43.8). Fix: crouch
-- shoulder pose in this layer (StancePoseRunner does not touch the shoulders). Right arm lifts the tool arm
-- out to the right (pitch 78, yaw 40): the pickaxe stands clear at the right side, head up, handle off the
-- floor. Left arm goes forward for balance (pitch 55, out 12). Both ease from the measured arm on the first
-- crouch frame over 0.22 s (no snap in) and hold through the closed loop. Root, hips and neck stay with
-- StancePoseRunner; stand again lowers both arms back to the relaxed idle over 0.20 s.
-- Round 13 fault (round 12 Play, land pass; baseline with rounds 11-12 code): nothing in the layer reacted to
-- landing. On contact from a jump the torso and hips stayed straight (lean 0.00, hipFL -1.1..1.4, torsoY equal
-- to rootY), the left arm stayed in the stock jump swing (shFL 131 -> 17 in 0.11 s) and the right arm stayed
-- pinned at 89 deg: no dip, no arms out, no settle. Only the root part dipped 0.24 studs from physics and
-- snapped back in 0.1 s. Fix: landing absorb. The layer watches Jumping/Freefall -> Landed/Running, records the
-- fall speed, and runs a 0.28 s envelope: smooth dip to full at 0.06 s, then squared ease back to the idle pose
-- by 0.28 s. At the peak: torso drops 0.15 studs (plus the round-11 idle drop), 12 deg forward lean, 18 deg
-- soft knees, both arms go out for balance: left arm opens 38 deg out and 12 deg forward, right arm lifts
-- the pickaxe to the carry-out pose (pitch 36, yaw 40: head up, out to the right, clear of the body). The
-- arms blend back to the idle hang as the envelope falls. Amplitude scales with impact speed (0.45..1.0).
-- The neck counter keeps the head level. The left pitch loop is held at zero gain for the first 0.16 s
-- after contact and ramps back over 0.06 s: the stock jump clip fades the left arm down itself (a loop
-- chasing that fade cancels the clip one frame late and swings the arm back to -31 deg), and the held
-- pitch starts near the idle hang on landing so it does not wind up against the fading clip.
-- Round 14 fault (round 13 Play, swing while moving): contact angles already matched standing still, but at
-- swing end while moving the right arm whipped. PickaxeSwing (+10) writes the right shoulder C0 at its own
-- render step while a swing is active (HG_ComboPhase == "active"), and on release the stock tool-none pin
-- puts the arm back at 89 deg. The layer's right-arm closed loop kept integrating against the swing pose
-- (measured from the PickaxeSwing pose, one frame late), so its delta drifted hard negative and on release
-- the arm snapped back: swingWalk 1 frame after the last swing shFR -31.1, outR -21.3, pHeadX 2.66,
-- pHeadFwd 1.43, pHeadUp 78.2 before recovering; swingRun shFR -28.4, outR -13.9, pHeadX 2.88, pHeadUp
-- 64.2. Fix: read the swing flag from the character attribute. While a swing is active the layer freezes
-- its right-shoulder values (PickaxeSwing owns that joint). On the first frame after a swing it records the
-- measured swing end pose (arm hang, yaw 0) and blends from it to the normal carry target over 0.16 s by
-- writing the pitch delta straight against TOOL.hold (rendered pitch = TOOL.hold + delta), so the arm
-- lifts from the swing end back to the carry with no snap and never overshoots. In the rest branch the
-- loop is likewise frozen during a swing and the idle delta takes over on release.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

local MoveR6Layer = {}

MoveR6Layer.RENDER_NAME = "HG_MoveR6Layer"
MoveR6Layer.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 9
MoveR6Layer.RENDER_WRITER = "R6 RootJoint/hip/shoulder C0 offsets after Animator"

MoveR6Layer.ROUND = 14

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
	-- Round 10: bank grows with speed (walk, sprint degrees at full yaw rate), ref = yaw rate deg/s.
	bank = { walk = 7.0, sprint = 15.0, ref = 180.0, ease = 0.12 },
	twistPeak = 55.0, -- clip hip swing degrees that counts as full stride
	-- Round 7: share of the chest twist's hip-socket fore-aft shift the hip C0s give back (socket
	-- carry), so the centre split stays at the 1.70 baseline walk number with the twist kept.
	carry = { walk = 0.50, sprint = 0.85 },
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

-- Round 6: the right arm carries the pickaxe. carry = right arm pitch in degrees that stands the handle
-- upright above the fist (walk, sprint); swing = how much the tool arm still swings with the stride,
-- opposite phase to the left arm; yaw = shoulder turn to the right in degrees that keeps the arm and
-- handle clear of the chest the whole stride (a roll would tilt the handle inward, a yaw does not);
-- hold = the stock tool-none arm pitch the carry lowers from; drop = seconds for the carry to settle
-- in (no snap on the first step).
MoveR6Layer.TOOL = {
	carry = { walk = 36.0, sprint = 36.0 },
	swing = { walk = 8.0, sprint = 12.0 },
	yaw = { walk = 36.0, sprint = 44.0 },
	hold = 89.0,
	drop = 0.18,
}

local TOOL = MoveR6Layer.TOOL

-- Round 11: relaxed idle. settle = seconds to relax into the hanging stance at rest; wake = seconds for the
-- idle to hand back to the walk/sprint carry on the first step; drop = torso C0 drop in studs (weight
-- settled); hip = soft knee bend in degrees; lean = small forward torso pitch; arms.leftPitch / rightPitch =
-- hanging arm pitch in degrees (0 = straight down), out = left arm opening, yaw = right shoulder turn that
-- keeps the hanging tool clear of the hip; breath = slow sway (period s, lean/hop deg, bob studs, arm deg).
MoveR6Layer.IDLE = {
	settle = 0.45,
	wake = 0.16,
	armEase = 0.20,
	drop = 0.045,
	hip = 3.5,
	lean = 1.5,
	arms = { leftPitch = 3.0, rightPitch = 2.0, out = 4.0, yaw = 6.0 },
	breath = { period = 3.2, lean = 0.9, hip = 0.9, bob = 0.020, arm = 1.3 },
}

local IDLE = MoveR6Layer.IDLE

-- Round 12: crouch arms (shoulders only; StancePoseRunner +11 owns root/neck/hips in crouch). ease = seconds
-- to the crouch arm pose on entering; armLeft / outLeft = left arm forward balance pitch and opening;
-- armRight / yawRight = right arm pitch and shoulder turn to the right so the pickaxe stands clear at the
-- right side, head up, handle off the floor.
MoveR6Layer.CROUCH = {
	ease = 0.22,
	armLeft = 55.0,
	outLeft = 12.0,
	armRight = 78.0,
	yawRight = 40.0,
	clampMax = 160.0, -- left-arm closed-loop clamp in crouch (cancels the stock idle clip swing)
}

local CROUCH = MoveR6Layer.CROUCH

-- Round 13: landing absorb envelope. peakAt = seconds to the full dip; total = seconds back to the idle pose
-- (~a quarter second settle); drop = torso C0 drop in studs; lean = forward torso pitch; hip = soft knee fold;
-- armLeft / armOut = left arm forward lift and side opening (arms out for balance); armRight / yaw = right arm
-- lift and shoulder turn (pickaxe up and out, clear of the body); refFall = impact speed that gives full
-- weight; amp = clamp(minAmp + fallSpeed / refFall, minAmp, 1).
MoveR6Layer.LAND = {
	peakAt = 0.06,
	total = 0.28,
	drop = 0.15,
	lean = 12.0,
	hip = 18.0,
	armLeft = 12.0, -- left arm forward pitch at the dip peak
	armOut = 38.0, -- left arm side opening (arms out for balance)
	armRight = 36.0, -- right arm pitch at the dip peak (carry-out pose: pickaxe upright)
	yaw = 40.0, -- right shoulder turn to the right (pickaxe clear of the body)
	refFall = 55.0,
	minAmp = 0.45,
	fade = 0.16, -- seconds the left pitch loop stays fully off after contact while the stock jump clip fades
	fadeBack = 0.06, -- seconds the left pitch loop takes to ramp back to full gain after fade
}

local LAND = MoveR6Layer.LAND

-- Round 14: swing while moving. PickaxeSwing (+10) owns the right shoulder while HG_ComboPhase == "active";
-- when the swing releases, the stock tool-none pin holds the arm at TOOL.hold again. blend = seconds the
-- layer takes to bring the right arm from the measured swing end pose to the normal carry target.
MoveR6Layer.RELEASE = {
	blend = 0.16,
}

local RELEASE = MoveR6Layer.RELEASE

-- Round 8: head counter-motion on Neck C0. lean / twist / bank = shares of the body lean, chest
-- twist and turn bank the neck gives back (1 = fully level / looking ahead; lean 0.90 keeps a small
-- forward nod).
MoveR6Layer.HEAD = {
	lean = 0.90,
	twist = 1.00,
	bank = 1.00,
}

local HEAD = MoveR6Layer.HEAD

-- Round 9: per-direction stride rows, read against the body's flat facing. forward keeps rounds 2/5.
-- strafe: lead = lead leg opening into the travel side at full clip stride (deg); cross = trail leg
-- crossing toward the travel side (deg); clipScale = share of the clip's fore-aft swing kept;
-- foreKeep = share of forward reach/kick kept; out = small
-- symmetric opening; roll = torso roll into the travel side; leanKeep / twistKeep / armKeep = shares
-- of forward lean, chest twist and arm swing kept. back: reach/kick/out = its own smaller stride;
-- clipScale = share of the reversed clip swing kept (short steps); lean = torso pitch (negative =
-- sits back); twistKeep / armKeep = shares kept.
MoveR6Layer.DIRECTIONS = {
	blend = 0.15,
	strafe = {
		lead = 26.0,
		cross = 12.0,
		clipScale = 0.55, -- the clip's own fore-aft swing is held to this share so the steps go sideways
		foreKeep = 0.25,
		out = 2.0,
		roll = 5.0,
		leanKeep = 0.45,
		twistKeep = 0.55,
		armKeep = 0.60,
	},
	back = {
		reach = { walk = 3.0, sprint = 5.0 },
		kick = { walk = 6.0, sprint = 9.0 },
		out = { walk = 4.0, sprint = 6.0 },
		clipScale = 0.75,
		lean = -2.0,
		twistKeep = 0.45,
		armKeep = 0.45,
	},
}

local DIR = MoveR6Layer.DIRECTIONS

-- Round 10: the sprint turns with direction and momentum. lead = chest twist into the turn (deg at
-- full yaw rate, chest leads the direction); reach = outer leg extra reach around the turn; out =
-- outer leg opening; cut = inner leg back-kick cut; turnLook = head turn into the corner (deg).
local TURN = {
	lead = 8.0,
	reach = 10.0,
	out = 6.0,
	cut = 8.0,
	turnLook = 10.0,
}

-- Round 5: momentum envelope. firstStep = share of full stride on the first step; spring = underdamped
-- spring (stiffness k, damping c) that builds the power, lets the full stride extend ~4% past, then
-- settles at 1; settle = seconds for the leftover hip/arm extras to fade after a stop; runBlend = seconds
-- to blend the walk<->sprint numbers; twistLeave / bankLeave = settle times for twist and bank on stop.
MoveR6Layer.MOMENTUM = {
	firstStep = 0.40,
	spring = { k = 55.0, c = 9.5 },
	settle = 0.30,
	runBlend = 0.16,
	twistLeave = 0.22,
	bankLeave = 0.25,
}

local MOM = MoveR6Layer.MOMENTUM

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
		outLeft = 0,
		outRight = 0,
		armOutLeft = 0,
		armOutRight = 0,
		power = 0,
		powerVel = 0,
		runBlend = 0,
		toolDrop = 0,
		dirSide = 0,
		dirBack = 0,
		relax = 0,
		idleClock = 0,
		holdLeft = nil,
		holdRight = nil,
		airborne = false,
		fallSpeed = 0,
		landAt = nil,
		landAmp = 0,
		swinging = false,
		swingAt = nil,
		swingPitch = 0,
		swingYaw = 0,
		crouchL = nil,
		crouchR = nil,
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

-- Rotate a captured base C0 about its own joint pivot and move the joint pivot by shift (torso frame).
local function pivotShifted(base, shift: Vector3, rx: number, ry: number, rz: number)
	local pivot = base.Position + shift
	return CFrame.new(pivot) * CFrame.Angles(rx, ry, rz) * CFrame.new(-base.Position) * base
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
	local stance = readStance(character)
	if stance ~= "stand" then
		restore(state, "root")
		restore(state, "leftHip")
		restore(state, "rightHip")
		restore(state, "neck")
		state.lean = 0
		state.extraLeft = 0
		state.extraRight = 0
		state.phase = 0
		state.twist = 0
		state.bank = 0
		state.outLeft = 0
		state.outRight = 0
		state.power = 0
		state.powerVel = 0
		state.runBlend = 0
		state.toolDrop = 0
		state.dirSide = 0
		state.dirBack = 0
		state.relax = 0
		state.holdLeft = nil
		state.holdRight = nil
		state.airborne = false
		state.fallSpeed = 0
		state.swingAt = nil
		state.swinging = false
		state.landAt = nil
		state.landAmp = 0
		local hips = state.joints
		local shouldersReady = hips.leftShoulder and hips.rightShoulder and state.baseC0.leftShoulder and state.baseC0.rightShoulder and state.leftArm and state.rightArm
		if stance == "crouch" and shouldersReady then
			-- Round 12: crouch shoulders. Root, neck and hips stay with StancePoseRunner (+11); the shoulders are
			-- free, so this layer poses both arms and holds the pickaxe clear. Left arm forward for balance;
			-- right arm raised out to the right so the pickaxe stands at the right side, head up. Both ease
			-- from the measured arm on the first crouch frame to the crouch pose over CROUCH.ease.
			local measuredLeft = limbPitch(state.torso, state.leftArm, 0)
			local measuredRight = limbPitch(state.torso, state.rightArm, 0)
			if state.crouchL == nil then
				state.crouchL = measuredLeft
				state.crouchR = measuredRight
			end
			local ease = alpha(dt, CROUCH.ease)
			state.crouchL += (CROUCH.armLeft - state.crouchL) * ease
			state.crouchR += (CROUCH.armRight - state.crouchR) * ease
			-- Wide clamp: in crouch the stock idle clip keeps swinging the left arm (up to -41 deg), so the
			-- closed loop needs more than the walk clamp (60) to hold the left arm steady at 55 deg.
			local extraL = math.clamp(state.armExtraLeft + (state.crouchL - measuredLeft), ARMS.clampMin, CROUCH.clampMax)
			local extraR = math.clamp(state.armExtraRight + (state.crouchR - measuredRight), ARMS.clampMin, ARMS.clampMax)
			local outL = state.armOutLeft + (CROUCH.outLeft - state.armOutLeft) * ease
			local yawR = state.armOutRight + (CROUCH.yawRight - state.armOutRight) * ease
			if math.abs(outL) < 0.05 then
				outL = 0
			end
			state.armExtraLeft = extraL
			state.armExtraRight = extraR
			state.armOutLeft = outL
			state.armOutRight = yawR
			hips.leftShoulder.C0 = pivotAngles(state.baseC0.leftShoulder, math.rad(extraL), 0, -math.rad(outL))
			state.wrote.leftShoulder = true
			local deltaRight = CFrame.Angles(0, -math.rad(yawR), 0) * CFrame.Angles(math.rad(extraR), 0, 0)
			local pivot = state.baseC0.rightShoulder.Position
			hips.rightShoulder.C0 = CFrame.new(pivot) * deltaRight * CFrame.new(-pivot) * state.baseC0.rightShoulder
			state.wrote.rightShoulder = true
			publish(state, 0, 0, 0, extraL, 0, 0, MOM.firstStep)
			return
		end
		restore(state, "leftShoulder")
		restore(state, "rightShoulder")
		state.armExtraLeft = 0
		state.armExtraRight = 0
		state.armOutLeft = 0
		state.armOutRight = 0
		state.crouchL = nil
		state.crouchR = nil
		publish(state, 0, 0, 0, 0, 0, 0, MOM.firstStep)
		return
	end
	state.crouchL = nil
	state.crouchR = nil

	local velocity = rootPart.AssemblyLinearVelocity
	local speed = Vector3.new(velocity.X, 0, velocity.Z).Magnitude
	local clip = tostring(character:GetAttribute("HG_ClipState") or "")
	local humanoidState = humanoid:GetState()
	local onGround = humanoidState == Enum.HumanoidStateType.Running or humanoidState == Enum.HumanoidStateType.Landed
	local moving = onGround and (clip == "walk" or clip == "run") and speed > LEAN.quiet

	-- Round 13: landing absorb. Track the air state and the peak fall speed; on the first ground frame after
	-- air (Landed or Running) start the absorb envelope: dip to full at LAND.peakAt, then settle back to the
	-- idle pose over the rest of LAND.total. Amplitude scales with impact speed. landEnv stays 0 if grounded.
	local airNow = humanoidState == Enum.HumanoidStateType.Jumping or humanoidState == Enum.HumanoidStateType.Freefall
	local fallNow = -rootPart.AssemblyLinearVelocity.Y
	if airNow then
		if not state.airborne then
			state.fallSpeed = 0
		end
		state.airborne = true
		if fallNow > state.fallSpeed then
			state.fallSpeed = fallNow
		end
	elseif state.airborne then
		state.airborne = false
		if humanoidState == Enum.HumanoidStateType.Landed or humanoidState == Enum.HumanoidStateType.Running then
			state.landAt = os.clock()
			state.landAmp = math.clamp(LAND.minAmp + state.fallSpeed / LAND.refFall, LAND.minAmp, 1)
		end
	end
	local landEnv = 0
	local landWindow = 0
	if state.landAt then
		local t = os.clock() - state.landAt
		if t >= 0 and t < LAND.total then
			if t < LAND.peakAt then
				local u = t / LAND.peakAt
				landEnv = u * u * (3 - 2 * u)
			else
				local v = (t - LAND.peakAt) / (LAND.total - LAND.peakAt)
				landEnv = (1 - v) * (1 - v)
			end
			landEnv *= state.landAmp
			if t < LAND.fade then
				landWindow = 1
			else
				landWindow = 1 - math.clamp((t - LAND.fade) / LAND.fadeBack, 0, 1)
			end
		else
			state.landAt = nil
		end
	end
	local landLean = LAND.lean * landEnv
	local landDrop = LAND.drop * landEnv
	local landHip = LAND.hip * landEnv
	-- Round 13: the stock jump clip fades the left arm down from ~115 deg to idle in ~0.1 s. A pitch loop
	-- chasing that fade cancels the clip one frame late, so the clip's own 40 deg/frame fall turns into a
	-- backward swing past the target (measured -31 deg at the dip). For the first 0.16 s after contact the
	-- left pitch loop gain is exactly 0 (leftGain = 1 - landWindow): the stock clip brings the arm down
	-- smoothly and the layer only adds the side opening. Over the next 0.06 s the loop ramps back to full
	-- gain and holds the arm at the idle hang.
	local leftGain = 1 - landWindow

	-- Round 5: walk<->sprint numbers blend over 0.16 s instead of following the raw speed in one step.
	local rawRunBlend = 0
	if moving then
		rawRunBlend = math.clamp((speed - 18) / 8, 0, 1)
	end
	state.runBlend += (rawRunBlend - state.runBlend) * alpha(dt, MOM.runBlend)
	if rawRunBlend == 0 and state.runBlend < 0.01 then
		state.runBlend = 0
	end
	local runBlend = state.runBlend

	-- Round 11: relaxed idle weight. At rest on the ground the layer relaxes into the hanging stance; on the
	-- first step (or in the air) it hands back to the walk/sprint carry over IDLE.wake. The slow breath runs
	-- only while relaxed. breath sways lean, hips, height and arms by a small amount.
	local rest = not moving and onGround
	local relaxTarget = if rest then 1 else 0
	local relaxSeconds = if rest then IDLE.settle else IDLE.wake
	state.relax += (relaxTarget - state.relax) * alpha(dt, relaxSeconds)
	if relaxTarget == 0 and state.relax < 0.01 then
		state.relax = 0
	elseif relaxTarget == 1 and state.relax > 0.995 then
		state.relax = 1
	end
	local relax = state.relax
	if relax > 0 then
		state.idleClock += math.clamp(dt or 0, 0, 0.05)
	end
	local breath = math.sin(state.idleClock * (2 * math.pi / IDLE.breath.period))
	local idleLean = (IDLE.lean + IDLE.breath.lean * breath) * relax
	local idleHip = (IDLE.hip + IDLE.breath.hip * breath) * relax
	local idleDrop = (IDLE.drop + IDLE.breath.bob * breath) * relax
	local idleArmL = (IDLE.arms.leftPitch + IDLE.breath.arm * breath) * relax
	local idleArmR = (IDLE.arms.rightPitch + IDLE.breath.arm * breath) * relax
	local idleOutL = IDLE.arms.out * relax
	local idleYawR = IDLE.arms.yaw * relax

	-- Round 9: travel direction against the body's flat facing. sideDot = +1 moving to the body's right,
	-- -1 to its left; backward when the stick points opposite the facing (|angle| > 115 deg). Eased so a
	-- direction change never snaps. wS / wB / wF = side, backward and forward shares (sum 1).
	local sideTarget, backTarget = 0, 0
	if moving then
		local md = humanoid.MoveDirection
		local lk = rootPart.CFrame.LookVector
		local lf = Vector3.new(lk.X, 0, lk.Z)
		if lf.Magnitude > 0.01 and md.Magnitude > 0.01 then
			lf = lf.Unit
			local rt = lf:Cross(Vector3.new(0, 1, 0))
			local fwdDot = md:Dot(lf)
			local sideDot = md:Dot(rt)
			local ang = math.deg(math.atan2(sideDot, fwdDot))
			backTarget = math.clamp((math.abs(ang) - 115) / 45, 0, 1)
			if math.abs(sideDot) > 0.82 then
				sideTarget = (if sideDot < 0 then -1 else 1) * math.clamp((math.abs(sideDot) - 0.82) / 0.12, 0, 1) * (1 - backTarget)
			end
		end
	end
	local dirEase = if moving then DIR.blend else MOM.settle
	state.dirSide += (sideTarget - state.dirSide) * alpha(dt, dirEase)
	state.dirBack += (backTarget - state.dirBack) * alpha(dt, dirEase)
	if sideTarget == 0 and math.abs(state.dirSide) < 0.01 then
		state.dirSide = 0
	end
	if backTarget == 0 and state.dirBack < 0.01 then
		state.dirBack = 0
	end
	local sideAmt = math.abs(state.dirSide)
	local backAmt = state.dirBack
	local dirSum = math.max(1, sideAmt + backAmt)
	local wS = sideAmt / dirSum
	local wB = backAmt / dirSum
	local wF = math.max(0, 1 - wS - wB)

	-- Round 5: momentum power spring. Target 1 while moving, 0 at rest. Underdamped, so the full stride
	-- extends slightly past full before settling at 1; at rest it falls to 0 over about 0.3 s.
	local step = math.clamp(dt or 0, 0, 0.05)
	local powerTarget = if moving then 1 else 0
	state.powerVel += ((powerTarget - state.power) * MOM.spring.k - state.powerVel * MOM.spring.c) * step
	state.power += state.powerVel * step
	if not moving then
		if state.power < 0 then
			state.power = 0
			if state.powerVel < 0 then
				state.powerVel = 0
			end
		end
		if state.power < 0.004 and math.abs(state.powerVel) < 0.02 then
			state.power = 0
			state.powerVel = 0
		end
	end
	local scale = MOM.firstStep + (1 - MOM.firstStep) * state.power

	-- Lean target follows the real ground speed: 0 at rest, 5 at a walk (18), 15 at a sprint (26).
	local target = 0
	if moving then
		local walkShare = math.clamp(speed / 18, 0, 1)
		local fwdLean = LEAN.walk * walkShare + (LEAN.sprint - LEAN.walk) * runBlend
		-- Round 9: strafe keeps part of the forward lean; backward sits the torso back a little.
		target = fwdLean * (1 - (1 - DIR.strafe.leanKeep) * wS) * (1 - wB) + DIR.back.lean * wB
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
	local bankEase = if moving then ROTATE.bank.ease else MOM.bankLeave
	state.lastYaw = yawNow
	state.yawRate += (yawRateNow - state.yawRate) * alpha(dt, bankEase)
	if not moving then
		state.yawRate *= (1 - alpha(dt, bankEase))
	end
	-- Round 10: turn amount (+1 turning right at full yaw rate, -1 left). With the momentum scale it
	-- is the turn input for the chest lead, the turning step and the head look.
	local turnAmt = math.clamp(-state.yawRate / ROTATE.bank.ref, -1, 1)
	local turnIn = if moving then turnAmt * math.min(1, scale) else 0
	local bankFull = ROTATE.bank.walk + (ROTATE.bank.sprint - ROTATE.bank.walk) * runBlend
	local bankTarget = 0
	if moving then
		-- Turning right (negative yaw rate) banks the top to the right (probe roll positive).
		bankTarget = bankFull * turnAmt
	end
	state.bank += (bankTarget - state.bank) * alpha(dt, bankEase)
	if math.abs(state.bank) < 0.05 and bankTarget == 0 then
		state.bank = 0
	end

	-- Round 2/3: stride on top of the clip's own hip swing (read off the posed leg parts).
	local hips = state.joints
	local extraLeft, outLeft, extraRight, outRight = 0, 0, 0, 0
	local clipLeft = 0
	local twistTarget = 0
	local hipsReady = hips.leftHip and hips.rightHip and state.baseC0.leftHip and state.baseC0.rightHip
	if moving and hipsReady then
		local row = { walk = STRIDE.walk, sprint = STRIDE.sprint }
		clipLeft = limbPitch(state.torso, state.leftLeg, state.extraLeft)
		local clipRight = limbPitch(state.torso, state.rightLeg, state.extraRight)
		local reachL, openL = strideExtra(clipLeft, row, runBlend)
		local reachR, openR = strideExtra(clipRight, row, runBlend)
		-- Round 5: the power scale grows the clip's own swing and the add-on together; under 1 it is the
		-- short first step (the clip swing is held back by (scale - 1) * clip).
		local fwdExL = (scale - 1) * clipLeft + scale * reachL
		local fwdExR = (scale - 1) * clipRight + scale * reachR
		local nL = math.clamp(clipLeft / STRIDE.peak, -1, 1)
		local nR = math.clamp(clipRight / STRIDE.peak, -1, 1)
		local mL = math.abs(nL) ^ STRIDE.shape
		local mR = math.abs(nR) ^ STRIDE.shape
		local exL, exR = fwdExL * wF, fwdExR * wF
		local ouL, ouR = scale * openL * wF, scale * openR * wF
		-- Round 9 backward: shorter, lower steps (the reversed clip swing scaled down), own small
		-- reach and kick.
		if wB > 0 then
			local b = DIR.back
			local bReach = b.reach.walk + (b.reach.sprint - b.reach.walk) * runBlend
			local bKick = b.kick.walk + (b.kick.sprint - b.kick.walk) * runBlend
			local bOut = b.out.walk + (b.out.sprint - b.out.walk) * runBlend
			local bScale = scale * (1 + (b.clipScale - 1) * wB)
			local bxL = (bScale - 1) * clipLeft + bScale * (if nL >= 0 then bReach * mL else -bKick * mL)
			local bxR = (bScale - 1) * clipRight + bScale * (if nR >= 0 then bReach * mR else -bKick * mR)
			exL += bxL * wB
			exR += bxR * wB
			ouL += scale * bOut * math.min(1, mL + 0.15) * wB
			ouR += scale * bOut * math.min(1, mR + 0.15) * wB
		end
		-- Round 9 strafe: small fore-aft step kept; the lead leg opens into the travel side on its half
		-- of the stride, the trail leg crosses toward the travel side on the other half.
		if wS > 0 and state.dirSide ~= 0 then
			local sRow = DIR.strafe
			local aL = math.max(nL, 0) ^ STRIDE.shape
			local aR = math.max(nR, 0) ^ STRIDE.shape
			local sScale = scale * (1 + (sRow.clipScale - 1) * wS)
			exL += ((sScale - 1) * clipLeft + sScale * reachL * sRow.foreKeep) * wS
			exR += ((sScale - 1) * clipRight + sScale * reachR * sRow.foreKeep) * wS
			ouL += scale * sRow.out * wS
			ouR += scale * sRow.out * wS
			if state.dirSide < 0 then
				-- strafing left: left leg leads out to the left, right leg crosses toward the left
				ouL += scale * sRow.lead * aL * wS
				ouR -= scale * sRow.cross * aR * wS
			else
				-- strafing right: right leg leads out to the right, left leg crosses toward the right
				ouR += scale * sRow.lead * aR * wS
				ouL -= scale * sRow.cross * aL * wS
			end
		end
		-- Round 10: turn step. The outer leg reaches further around the turn and opens out; the inner
		-- leg cuts its back kick short and stays under the body. turnIn > 0 is a right turn (outer = left).
		if turnIn ~= 0 then
			local backL = math.max(-nL, 0) ^ STRIDE.shape
			local backR = math.max(-nR, 0) ^ STRIDE.shape
			if turnIn > 0 then
				exL += scale * TURN.reach * math.max(nL, 0) ^ STRIDE.shape * turnIn * wF
				ouL += scale * TURN.out * (0.35 + 0.65 * math.max(nL, 0)) * turnIn * wF
				exR += scale * TURN.cut * backR * turnIn * wF
			else
				local t = -turnIn
				exR += scale * TURN.reach * math.max(nR, 0) ^ STRIDE.shape * t * wF
				ouR += scale * TURN.out * (0.35 + 0.65 * math.max(nR, 0)) * t * wF
				exL += scale * TURN.cut * backL * t * wF
			end
		end
		extraLeft = exL
		extraRight = exR
		outLeft = ouL
		outRight = ouR
		state.phase = math.clamp((clipLeft + 66) / 110, 0, 1)
		local s = math.clamp(clipLeft / ROTATE.twistPeak, -1, 1)
		local twistFull = ROTATE.twist.walk + (ROTATE.twist.sprint - ROTATE.twist.walk) * runBlend
		local twistKeep = (1 - (1 - DIR.strafe.twistKeep) * wS) * (1 - (1 - DIR.back.twistKeep) * wB)
		-- Round 10: the chest leads into the turn (right turn = negative twist).
		twistTarget = (twistFull * s - TURN.lead * turnIn) * math.min(1, scale) * twistKeep
	else
		-- Round 5: after a stop the leftover hip extra and opening ease out instead of snapping.
		local k = alpha(dt, MOM.settle)
		extraLeft = state.extraLeft * (1 - k)
		extraRight = state.extraRight * (1 - k)
		outLeft = state.outLeft * (1 - k)
		outRight = state.outRight * (1 - k)
		if math.abs(extraLeft) < 0.05 then
			extraLeft = 0
		end
		if math.abs(extraRight) < 0.05 then
			extraRight = 0
		end
		if outLeft < 0.05 then
			outLeft = 0
		end
		if outRight < 0.05 then
			outRight = 0
		end
		state.phase += (0 - state.phase) * k
		if state.phase < 0.01 then
			state.phase = 0
		end
	end
	state.extraLeft = extraLeft
	state.extraRight = extraRight
	state.outLeft = outLeft
	state.outRight = outRight
	local twistSeconds = if moving then 0.10 else MOM.twistLeave
	state.twist += (twistTarget - state.twist) * alpha(dt, twistSeconds)
	if twistTarget == 0 and math.abs(state.twist) < 0.05 then
		state.twist = 0
	end
	local twistRad = math.rad(state.twist)
	local hipYaw = -(state.twist * (1 + ROTATE.pelvis)) -- hip C0 counter-rotation against the chest twist
	local hipYawRad = math.rad(hipYaw)

	-- Round 9: strafe rolls the torso into the travel side (right = +roll, like the turn bank).
	local sideRoll = DIR.strafe.roll * state.dirSide
	-- Round 11: the relaxed weight adds a small forward lean and a downward torso shift (weight settled, breath bob).
	-- Round 13: the landing absorb adds its forward lean and dip on top.
	local totalLean = state.lean + idleLean + landLean
	local totalDrop = idleDrop + landDrop
	local rootAngle = math.abs(totalLean) + math.abs(state.twist) + math.abs(state.bank + sideRoll) + math.abs(totalDrop)
	if rootAngle > 0.001 then
		state.joints.root.C0 = pivotShifted(state.baseC0.root, Vector3.new(0, -totalDrop, 0), -math.rad(totalLean), twistRad, -math.rad(state.bank + sideRoll))
		state.wrote.root = true
	elseif state.wrote.root then
		restore(state, "root")
	end

	-- Round 7: the hips carry the twist. The root twist moves the hip sockets (+-1, -1, 0) fore-aft by
	-- -+sin(twist); each hip C0 moves its socket back toward the un-twisted spot by carry * that shift
	-- (turn the socket by the opposite of carry * twist), so the legs stay on the travel line.
	local carry = ROTATE.carry.walk + (ROTATE.carry.sprint - ROTATE.carry.walk) * runBlend
	local carryCF = CFrame.Angles(0, -twistRad * carry, 0)
	local leftShift = (carryCF * state.baseC0.leftHip.Position) - state.baseC0.leftHip.Position
	local rightShift = (carryCF * state.baseC0.rightHip.Position) - state.baseC0.rightHip.Position
	-- Round 11: at rest both hips add the small soft-knee bend (idleHip), so the weight settles instead of locking straight.
	-- Round 13: the landing absorb folds both knees further (landHip).
	local hipExtraLeft = extraLeft + idleHip + landHip
	local hipExtraRight = extraRight + idleHip + landHip
	if hipExtraLeft ~= 0 or outLeft ~= 0 or hipYaw ~= 0 or state.twist ~= 0 then
		hips.leftHip.C0 = pivotShifted(state.baseC0.leftHip, leftShift, math.rad(hipExtraLeft), hipYawRad, -math.rad(outLeft))
		state.wrote.leftHip = true
	elseif state.wrote.leftHip then
		restore(state, "leftHip")
	end
	if hipExtraRight ~= 0 or outRight ~= 0 or hipYaw ~= 0 or state.twist ~= 0 then
		hips.rightHip.C0 = pivotShifted(state.baseC0.rightHip, rightShift, math.rad(hipExtraRight), hipYawRad, math.rad(outRight))
		state.wrote.rightHip = true
	elseif state.wrote.rightHip then
		restore(state, "rightHip")
	end

	-- Round 8: head counter-motion. Neck C0 gives back the body lean, chest twist and bank
	-- (torso world = Rx(-lean) * Ry(twist) * Rz(-bank), so the neck turns by its inverse): the head
	-- stays level and looks ahead while the chest twists and the body leans.
	if hips.neck and state.baseC0.neck then
		local headLean = totalLean * HEAD.lean
		-- Round 10: the head also looks into the turn (turnLook deg at full yaw rate).
		local headTwist = state.twist * HEAD.twist + TURN.turnLook * turnAmt
		local headBank = (state.bank + sideRoll) * HEAD.bank
		if math.abs(headLean) > 0.05 or math.abs(headTwist) > 0.05 or math.abs(headBank) > 0.05 then
			local counter = CFrame.Angles(0, 0, math.rad(headBank)) * CFrame.Angles(0, -math.rad(headTwist), 0) * CFrame.Angles(math.rad(headLean), 0, 0)
			local pivot = state.baseC0.neck.Position
			hips.neck.C0 = CFrame.new(pivot) * counter * CFrame.new(-pivot) * state.baseC0.neck
			state.wrote.neck = true
		elseif state.wrote.neck then
			restore(state, "neck")
		end
	end

	-- Round 4: both arms swing together. The stock shoulder swing is read off the posed left arm; the
	-- right arm mirrors it, and its C0 takes out the tool hold pin with a one-step closed-loop correction.
	-- Round 14: swing while moving. PickaxeSwing (+10) owns the right shoulder while a swing is active
	-- (it writes the shoulder C0 at its own render step), and the stock tool-none pin holds the arm back at
	-- TOOL.hold on the frame the swing releases. Read the swing flag; while it is on the right-arm loop is
	-- frozen; on the first frame after a swing record the measured swing end pose and blend from it.
	local swinging = tostring(character:GetAttribute("HG_ComboPhase")) == "active"
	-- Round 14: HG_ComboPhase can read "active" for the last frames of a swing (swing frame 19..20). Only a
	-- swing that starts at frame ~0 cancels a release blend; a tail flap must not restart it mid-blend.
	local swingFrameNow = tonumber(character:GetAttribute("HG_SwingFrameNow")) or 0
	local newSwing = swinging and swingFrameNow < 6
	local releasing = false
	local releaseW = 0
	if newSwing then
		state.swingAt = nil
	elseif not swinging and state.swinging and state.swingAt == nil then
		state.swingAt = os.clock()
		state.swingPitch = limbPitch(state.torso, state.rightArm, 0)
		state.swingYaw = 0
	end
	state.swinging = swinging
	if state.swingAt then
		local t = os.clock() - state.swingAt
		if t < RELEASE.blend then
			releasing = true
			local u = t / RELEASE.blend
			releaseW = u * u * (3 - 2 * u)
		else
			state.swingAt = nil
		end
	end
	-- Round 14: while a release blend runs, a tail "active" flap does not hand the joint back to the swing.
	local swingingHold = swinging and not (state.swingAt ~= nil and not newSwing)
	local armExtraLeft, armExtraRight = 0, 0
	local armOutLeft, armOutRight = 0, 0
	local baseOutLeft, baseOutRight = nil, nil -- round 13: out/yaw without the landing overlay (what the layer holds)
	local shouldersReady = hips.leftShoulder and hips.rightShoulder and state.baseC0.leftShoulder and state.baseC0.rightShoulder and state.leftArm and state.rightArm
	if moving and hipsReady and shouldersReady then
		state.holdLeft = nil
		state.holdRight = nil
		-- Round 4: left arm keeps the full swing (clip swing plus gain, opening out on the forward swing).
		local measuredLeft = limbPitch(state.torso, state.leftArm, 0)
		local measuredRight = limbPitch(state.torso, state.rightArm, 0)
		local clipArm = measuredLeft - state.armExtraLeft
		local gain = ARMS.gain.walk + (ARMS.gain.sprint - ARMS.gain.walk) * runBlend
		-- Round 9: strafe and backward keep only part of the arm swing.
		local armScale = (1 - (1 - DIR.strafe.armKeep) * wS) * (1 - (1 - DIR.back.armKeep) * wB)
		-- Round 11: on the first step the hanging idle arm hands over to the walk swing through relax (no snap).
		local walkLeft = scale * clipArm * (1 + gain) * armScale
		local baseLeft = walkLeft + (idleArmL - walkLeft) * relax
		local desiredLeft = baseLeft + (LAND.armLeft - baseLeft) * landEnv
		local outFull = ARMS.out.walk + (ARMS.out.sprint - ARMS.out.walk) * runBlend
		local fwd = clipArm / ARMS.armPeak
		armExtraLeft = math.clamp(state.armExtraLeft + (desiredLeft - measuredLeft) * leftGain, ARMS.clampMin, ARMS.clampMax)
		local walkOutLeft = scale * outFull * math.clamp(fwd, 0, 1)
		local baseWalkOutLeft = walkOutLeft + (idleOutL - walkOutLeft) * relax
		baseOutLeft = baseWalkOutLeft
		armOutLeft = baseWalkOutLeft + (LAND.armOut - baseWalkOutLeft) * landEnv
		-- Round 6: right arm carries the tool. It lowers from the stock tool hold to the carry pitch
		-- over TOOL.drop (toolDrop), swings a smaller amount opposite the left arm, and stays open to
		-- the right so the pickaxe stays clear of the chest, head up, the whole stride.
		-- Round 11: when the first step starts from the relaxed idle the arm is already lowered, so the
		-- carry weight is 1 - relax; the lift from hang to carry then follows relax alone (no snap).
		if relax > 0 then
			state.toolDrop = 1 - relax
		else
			state.toolDrop += (1 - state.toolDrop) * alpha(dt, TOOL.drop)
			if state.toolDrop > 0.999 then
				state.toolDrop = 1
			end
		end
		local carry = TOOL.carry.walk + (TOOL.carry.sprint - TOOL.carry.walk) * runBlend
		local swing = (TOOL.swing.walk + (TOOL.swing.sprint - TOOL.swing.walk) * runBlend) * armScale
		local toolYaw = TOOL.yaw.walk + (TOOL.yaw.sprint - TOOL.yaw.walk) * runBlend
		local carryTarget = carry - scale * swing * math.clamp(fwd, -1, 1)
		-- Round 11: the hanging tool arm lifts from the idle hang to the carry target through relax (no snap to
		-- the stock pin); after the handoff the round 6 toolDrop blend from TOOL.hold keeps the old start for
		-- any other start (for example straight out of a jump).
		local baseRight
		if relax > 0 then
			baseRight = carryTarget + (idleArmR - carryTarget) * relax
		else
			baseRight = TOOL.hold + (carryTarget - TOOL.hold) * state.toolDrop
		end
		desiredRight = baseRight + (LAND.armRight - baseRight) * landEnv
		local carryYaw = toolYaw * state.toolDrop
		local baseCarryYaw = carryYaw + (idleYawR - carryYaw) * relax
		if swingingHold then
			-- Round 14: PickaxeSwing owns the right shoulder while the swing is active; hold our last values.
			armExtraRight = state.armExtraRight
			baseOutRight = state.armOutRight
			armOutRight = state.armOutRight
		elseif releasing then
			-- Round 14: the stock pin puts the arm back at TOOL.hold on release, so write the pitch delta
			-- against it: rendered pitch = TOOL.hold + delta = blend of the swing end pose and the carry.
			-- With yaw on, the measured pitch reads slightly lower than the joint pitch (tan p * cos yaw), so
			-- the joint pitch is solved back from the wanted pitch: at release end the rendered pitch equals
			-- the carry target exactly and the closed loop takes over with no step.
			local blendPitch = state.swingPitch + (desiredRight - state.swingPitch) * releaseW
			local yaw = state.swingYaw + (baseCarryYaw - state.swingYaw) * releaseW
			local jointPitch = blendPitch
			local cosYaw = math.cos(math.rad(yaw))
			if cosYaw > 0.2 and math.abs(blendPitch) < 80 then
				jointPitch = math.deg(math.atan(math.tan(math.rad(blendPitch)) / cosYaw))
			end
			armExtraRight = jointPitch - TOOL.hold
			baseOutRight = baseCarryYaw
			armOutRight = yaw
		else
			armExtraRight = math.clamp(state.armExtraRight + (desiredRight - measuredRight), ARMS.clampMin, ARMS.clampMax)
			baseOutRight = baseCarryYaw
			armOutRight = baseCarryYaw + (LAND.yaw - baseCarryYaw) * landEnv
		end
	else
		state.toolDrop = 0
		if rest and shouldersReady then
			-- Round 11: relaxed idle. Both arms hang down beside the body. The held pitch starts from the
			-- measured arm on the first rest frame (no snap from the carry), eases to the hanging pitch, and a
			-- closed loop holds it there: it cancels the stock idle left-arm swing and the tool-none right-arm
			-- pin. The slow breath sways both arms a little. out/yaw ease to the small relaxed opening.
			local measuredLeft = limbPitch(state.torso, state.leftArm, 0)
			local measuredRight = limbPitch(state.torso, state.rightArm, 0)
			if state.holdLeft == nil then
				if state.landAt then
					-- Round 13: right after a landing the stock jump clip still holds the left arm high; start the
					-- held pitch near the idle hang so the loop does not wind up against the fading clip.
					state.holdLeft = math.clamp(measuredLeft, -10, IDLE.arms.leftPitch + 12)
				else
					state.holdLeft = measuredLeft
				end
				state.holdRight = measuredRight
			end
			local ease = alpha(dt, IDLE.armEase)
			state.holdLeft += (idleArmL - state.holdLeft) * ease
			state.holdRight += (idleArmR - state.holdRight) * ease
			-- Round 13: the landing absorb blends both arms from the held idle pitch to the balance pose through
			-- landEnv: left arm out 38 and slightly forward, right arm out at pitch 36 / yaw 40 with the pickaxe
			-- upright, clear of the body. As landEnv falls both ease back to the idle hang. The out/yaw bases are
			-- stored without the landing overlay so the blend cannot feed back on itself.
			local idleTargetL = state.holdLeft + (LAND.armLeft - state.holdLeft) * landEnv
			local idleTargetR = state.holdRight + (LAND.armRight - state.holdRight) * landEnv
			armExtraLeft = math.clamp(state.armExtraLeft + (idleTargetL - measuredLeft) * leftGain, ARMS.clampMin, CROUCH.clampMax)
			if swingingHold then
				-- Round 14: PickaxeSwing owns the right shoulder during a swing; hold the idle delta.
				armExtraRight = state.armExtraRight
			else
				armExtraRight = math.clamp(state.armExtraRight + (idleTargetR - measuredRight), ARMS.clampMin, ARMS.clampMax)
			end
			local restOutL = state.armOutLeft + (idleOutL - state.armOutLeft) * ease
			local restYawR = state.armOutRight + (idleYawR - state.armOutRight) * ease
			baseOutLeft = restOutL
			baseOutRight = restYawR
			armOutLeft = restOutL + (LAND.armOut - restOutL) * landEnv
			armOutRight = restYawR + (LAND.yaw - restYawR) * landEnv
			if math.abs(armOutLeft) < 0.05 then
				armOutLeft = 0
			end
			if math.abs(armOutRight) < 0.05 then
				armOutRight = 0
			end
		else
			-- Round 5: in the air (or without shoulders) the arm C0 extras ease back to rest so the stock jump
			-- clip shows through.
			state.holdLeft = nil
			state.holdRight = nil
			local k = alpha(dt, MOM.settle)
			armExtraLeft = state.armExtraLeft * (1 - k)
			armExtraRight = state.armExtraRight * (1 - k)
			armOutLeft = state.armOutLeft * (1 - k)
			armOutRight = state.armOutRight * (1 - k)
			if math.abs(armExtraLeft) < 0.1 then
				armExtraLeft = 0
			end
			if math.abs(armExtraRight) < 0.1 then
				armExtraRight = 0
			end
			if armOutLeft < 0.05 then
				armOutLeft = 0
			end
			if armOutRight < 0.05 then
				armOutRight = 0
			end
		end
	end
	local heldOutLeft = if baseOutLeft ~= nil then baseOutLeft else armOutLeft
	local heldYawRight = if baseOutRight ~= nil then baseOutRight else armOutRight
	state.armExtraLeft = armExtraLeft
	state.armExtraRight = armExtraRight
	state.armOutLeft = heldOutLeft
	state.armOutRight = heldYawRight
	if armExtraLeft ~= 0 or armOutLeft ~= 0 then
		hips.leftShoulder.C0 = pivotAngles(state.baseC0.leftShoulder, math.rad(armExtraLeft), 0, -math.rad(armOutLeft))
		state.wrote.leftShoulder = true
	elseif state.wrote.leftShoulder then
		restore(state, "leftShoulder")
	end
	if armExtraRight ~= 0 or armOutRight ~= 0 then
		-- Round 6: the stock tool-none clip holds the right arm at ~89 deg through the joint Transform, so
		-- the C0 delta is applied after that pose: Ry(-yaw) * Rx(pitch - hold) turns the pinned tool arm
		-- into the carry (pitch = arm pitch from rest, yaw = shoulder turned out to the right).
		local deltaRight = CFrame.Angles(0, -math.rad(armOutRight), 0) * CFrame.Angles(math.rad(armExtraRight), 0, 0)
		local pivot = state.baseC0.rightShoulder.Position
		hips.rightShoulder.C0 = CFrame.new(pivot) * deltaRight * CFrame.new(-pivot) * state.baseC0.rightShoulder
		state.wrote.rightShoulder = true
	elseif state.wrote.rightShoulder then
		restore(state, "rightShoulder")
	end

	publish(state, state.lean, state.twist, extraLeft, armExtraLeft, state.bank, state.phase, scale)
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
print(string.format("[MoveR6] round %d rotate: twist walk %.1f sprint %.1f, pelvis counter %.2f, hip socket carry walk %.2f sprint %.2f, bank walk %.1f sprint %.1f deg at %.0f deg/s",
	MoveR6Layer.ROUND, ROTATE.twist.walk, ROTATE.twist.sprint, ROTATE.pelvis, ROTATE.carry.walk, ROTATE.carry.sprint, ROTATE.bank.walk, ROTATE.bank.sprint, ROTATE.bank.ref))
print(string.format("[MoveR6] round %d turn: chest lead %.1f, outer leg reach %.1f out %.1f, inner cut %.1f, head look %.1f",
	MoveR6Layer.ROUND, TURN.lead, TURN.reach, TURN.out, TURN.cut, TURN.turnLook))
print(string.format("[MoveR6] round %d arms: gain walk %.2f sprint %.2f, out walk %.1f sprint %.1f",
	MoveR6Layer.ROUND, ARMS.gain.walk, ARMS.gain.sprint, ARMS.out.walk, ARMS.out.sprint))
print(string.format("[MoveR6] round %d momentum: firstStep %.2f, spring k %.0f c %.1f, settle %.2f s, runBlend %.2f s",
	MoveR6Layer.ROUND, MOM.firstStep, MOM.spring.k, MOM.spring.c, MOM.settle, MOM.runBlend))
print(string.format("[MoveR6] round %d tool hold (right arm): carry walk %.1f sprint %.1f, swing %.1f/%.1f, yaw %.1f/%.1f",
	MoveR6Layer.ROUND, TOOL.carry.walk, TOOL.carry.sprint, TOOL.swing.walk, TOOL.swing.sprint, TOOL.yaw.walk, TOOL.yaw.sprint))
print(string.format("[MoveR6] round %d head counter: lean share %.2f, twist %.2f, bank %.2f",
	MoveR6Layer.ROUND, HEAD.lean, HEAD.twist, HEAD.bank))
print(string.format("[MoveR6] round %d land: peak %.2f s, total %.2f s, drop %.3f st, lean %.1f, hip %.1f, arms out L %.1f/pitch %.1f R pitch %.1f/yaw %.1f, refFall %.0f",
	MoveR6Layer.ROUND, LAND.peakAt, LAND.total, LAND.drop, LAND.lean, LAND.hip, LAND.armOut, LAND.armLeft, LAND.armRight, LAND.yaw, LAND.refFall))
print(string.format("[MoveR6] round %d crouch: ease %.2f s, armLeft %.1f outLeft %.1f, armRight %.1f yawRight %.1f (shoulders only; StancePoseRunner +11 owns root/neck/hips)",
	MoveR6Layer.ROUND, CROUCH.ease, CROUCH.armLeft, CROUCH.outLeft, CROUCH.armRight, CROUCH.yawRight))
print(string.format("[MoveR6] round %d idle: settle %.2f s, wake %.2f s, drop %.3f st, hip %.1f, lean %.1f, arms hang L %.1f R %.1f out %.1f yaw %.1f, breath %.1f s",
	MoveR6Layer.ROUND, IDLE.settle, IDLE.wake, IDLE.drop, IDLE.hip, IDLE.lean, IDLE.arms.leftPitch, IDLE.arms.rightPitch, IDLE.arms.out, IDLE.arms.yaw, IDLE.breath.period))
print(string.format("[MoveR6] round %d directions: strafe lead %.1f cross %.1f clipScale %.2f foreKeep %.2f roll %.1f; back reach/kick/out walk %.1f/%.1f/%.1f clipScale %.2f lean %.1f",
	MoveR6Layer.ROUND, DIR.strafe.lead, DIR.strafe.cross, DIR.strafe.clipScale, DIR.strafe.foreKeep, DIR.strafe.roll,
	DIR.back.reach.walk, DIR.back.kick.walk, DIR.back.out.walk, DIR.back.clipScale, DIR.back.lean))

return MoveR6Layer
