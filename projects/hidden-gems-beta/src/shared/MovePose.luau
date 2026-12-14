--!nonstrict
-- ReplicatedStorage/Shared/MovePose
-- Pass 160: the locomotion half of the owner's movement, as numbers and one joint write.
--
-- WHAT THE OWNER ASKED FOR
--   His clips show 8-direction movement, a body that turns and eases instead of snapping, a small torso
--   bank into a strafe, a small lean in a sprint, and a lean in on the first stride with a settle out on the
--   stop. This module holds those numbers and computes one pose per frame from the move vector and the speed.
--
-- WHAT IT DOES NOT DO
--   It plays no clip and it owns no legs. `Shared/LocomotionSet` keeps the idle, walk, run, jump and fall
--   clips exactly as they are, walk 18 and sprint 26 stay as they are, and this module only adds a rotation
--   on the waist and the two shoulders on top of what those clips make. A joint it cannot find is skipped.
--
-- THE SEAM
--   `MovePose.write(joint, target)` is the only place a joint is touched, and it handles both kinds an R15
--   character spawns with: a `Motor6D` carries its rest offset in `C0` and `C1`, an `AnimationConstraint`
--   carries it in `Attachment0` and `Attachment1`. `MovePose.restOf(joint)` reads whichever it has. The
--   studio chat replaces `MovePose.write` with its proven write and nothing else here changes.
--
-- THE NUMBERS
--   Every angle is in `MovePose.ANGLES`, one row per direction, and the doc `docs/MOVE-POSE.md` prints the
--   same table. `bar` tests read this file's tables, so a wrong number fails a test.

local MovePose = {}

MovePose.WALK_SPEED = 18
MovePose.SPRINT_SPEED = 26
-- PASS 179: THE SPRINT GEAR. The owner says the run has two gears, not one: a run lean of 8 to 10 degrees
-- and a sprint lean of 30 to 35 degrees, and the sprint lean may only come in through the acceleration at
-- full sprint speed. So the sprint gear does not start until the body is within half a stud of 26.
MovePose.SPRINT_GEAR = 25.5

-- How long each eased value takes to cover 90% of the way to its target, in seconds. The stock humanoid snaps
-- its facing in one frame; these are the times that make the turn and the ramp read as a movement, not a step.
MovePose.EASE = {
	turn = 0.18, -- the body's facing
	speed = 0.14, -- the speed the pose believes it is at
	pose = 0.10, -- each angle below, so a change of direction leans through, not to
	sprint = 0.45, -- the sprint amount itself: 30 to 35 degrees may not arrive in one frame
}

-- 8 directions. `yaw` is where the body ends up, in degrees, 0 straight forward and positive to the
-- character's left. The four diagonals sit exactly between their neighbours.
MovePose.DIRECTIONS = {
	{ name = "forward", yaw = 0 },
	{ name = "forwardLeft", yaw = 45 },
	{ name = "left", yaw = 90 },
	{ name = "backLeft", yaw = 135 },
	{ name = "back", yaw = 180 },
	{ name = "backRight", yaw = -135 },
	{ name = "right", yaw = -90 },
	{ name = "forwardRight", yaw = -45 },
}

-- The pose per direction, in degrees, on top of the walk or run clip. All small on purpose:
--   lean     torso pitch, positive tips forward. PASS 180: the three forward rows are 0. A run's 9 degrees and a
--            sprint's 32 are the SPEED lean, and a fixed 4 on top of them read 13 at a run and 35 at a sprint.
--   bank     torso roll, positive rolls toward the character's left
--   waist    torso twist, positive turns the chest to the left
--   armOpen  the shoulder's Z, how far the arms come off the body. CLIP-SPEC part 1 reads 0 in every
--            direction: the clip's strafe does not open the arms, and an open here was read as the fold.
--   stride   how much of the clip's stride this direction keeps, 1 is the full forward stride
MovePose.ANGLES = {
	forward = { yaw = 0, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 1.00 },
	forwardLeft = { yaw = 45, lean = 0, bank = 4, waist = 6, armOpen = 0, stride = 0.95 },
	left = { yaw = 90, lean = 2, bank = 8, waist = 10, armOpen = 0, stride = 0.85 },
	backLeft = { yaw = 135, lean = -3, bank = 4, waist = 6, armOpen = 0, stride = 0.80 },
	back = { yaw = 180, lean = -4, bank = 0, waist = 0, armOpen = 0, stride = 0.75 },
	backRight = { yaw = -135, lean = -3, bank = -4, waist = -6, armOpen = 0, stride = 0.80 },
	right = { yaw = -90, lean = 2, bank = -8, waist = -10, armOpen = 0, stride = 0.85 },
	forwardRight = { yaw = -45, lean = 0, bank = -4, waist = -6, armOpen = 0, stride = 0.95 },
}

-- The lean a speed adds, in degrees: none at a walk, nine at a run, thirty-two at a sprint.
-- PASS 179: the numbers are the owner's close read, not ours. A run leans 8 to 10 degrees off vertical;
-- a full sprint leans 30 to 35. `runFrom` and `sprintFrom` are the two speeds the gears are locked to:
-- the run gear is full by 22 studs a second, and the sprint gear only opens at SPRINT_GEAR and is full at 26.
MovePose.LEAN = { walk = 0, run = 9, sprint = 32 }
MovePose.LEAN_SPEED = { runFrom = 22, sprintFrom = 26 }

-- The field of view widens with the sprint gear: 8 degrees over 0.4 s, and back when the sprint ends.
MovePose.FOV = { base = 70, sprint = 78, seconds = 0.4 }

-- The sprint beat: a lean in on the first stride and a settle out on the stop, each 0.25 s and each fading
-- to nothing, so it is a beat and not a permanent angle.
MovePose.BEAT = { start = 3, stop = -2, seconds = 0.25 }

-- Degrees the arms swing forward and back on the shoulder's X axis, opposite each other, scaled by the
-- stride. A real run holds the body near vertical with the elbows at about 90 degrees; this is the arm half
-- only, the clip bends the elbows.
MovePose.SWING = 0 -- pass 174: the clip owns the arm beat now; a second swing on top drifted out of step

-- The seven names in the order the doc and the log print them.
MovePose.ORDER = { "forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight" }

-- How much of the way to go in `dt`, reaching 90% after `seconds`.
function MovePose.alpha(dt: number, seconds: number): number
	if not dt or dt <= 0 then
		return 0
	end
	if not seconds or seconds <= 0 then
		return 1
	end
	return 1 - 0.1 ^ (dt / seconds)
end

function MovePose.ease(current: number, target: number, dt: number, seconds: number): number
	return current + (target - current) * MovePose.alpha(dt, seconds)
end

-- The short way round from one yaw to another, in degrees, between -180 and 180.
function MovePose.shortest(from: number, to: number): number
	return (to - from + 180) % 360 - 180
end

function MovePose.turnToward(from: number, to: number, dt: number, seconds: number): number
	local next = from + MovePose.shortest(from, to) * MovePose.alpha(dt, seconds)
	return (next + 180) % 360 - 180
end

-- The lean a speed adds: 0 at a walk, 9 by 22 studs a second, 32 at a full sprint, smooth between.
-- PASS 179: two gears, so the curve is two smooth steps, not one straight ramp from 18 to 26.
function MovePose.leanFor(speed: number): number
	local walk = MovePose.WALK_SPEED
	local runFrom = MovePose.LEAN_SPEED.runFrom
	local sprintFrom = MovePose.LEAN_SPEED.sprintFrom
	if not speed or speed <= walk then
		return MovePose.LEAN.walk
	end
	if speed <= runFrom then
		local k = (speed - walk) / (runFrom - walk)
		local smooth = k * k * (3 - 2 * k)
		return MovePose.LEAN.walk + (MovePose.LEAN.run - MovePose.LEAN.walk) * smooth
	end
	if speed >= sprintFrom then
		return MovePose.LEAN.sprint
	end
	local k = (speed - runFrom) / (sprintFrom - runFrom)
	local smooth = k * k * (3 - 2 * k)
	return MovePose.LEAN.run + (MovePose.LEAN.sprint - MovePose.LEAN.run) * smooth
end

-- The nearest of the 8 directions for a world-space move vector, and the yaw that goes with it.
function MovePose.directionOf(moveX: number, moveZ: number)
	local x = moveX or 0
	local z = moveZ or 0
	if x * x + z * z < 0.0001 then
		return nil, nil
	end
	local yaw = math.deg(math.atan2(-x, -z))
	local index = math.floor((yaw + 22.5) / 45 + 0.5) % 8
	local row = MovePose.DIRECTIONS[index + 1]
	return row.name, row.yaw
end

function MovePose.newState()
	return {
		trueSpeed = 0,
		direction = "forward",
		yaw = 0,
		speed = 0,
		sprint = 0,
		lean = 0,
		bank = 0,
		waist = 0,
		armOpen = 0,
		stride = 1,
		leanSpeed = 0,
		beat = 0,
		beatLeft = 0,
		beatSeconds = MovePose.BEAT.seconds,
		-- the pose the joints get, flat fields so a frame allocates nothing
		outYaw = 0,
		outLean = 0,
		outBank = 0,
		outWaist = 0,
		outArmOpen = 0,
		outStride = 1,
		outSprint = 0,
		outDirection = "forward",
		outSpeed = 0,
	}
end

-- One frame. `input` is { moveX, moveZ, speed, sprint }; the pose is written onto `state`, and `state` is
-- returned so a caller can chain it.
function MovePose.step(state, input, dt: number)
	input = input or {}
	local speed = input.speed or 0
	local sprint = input.sprint == true
	local moving = (input.moveX or 0) * (input.moveX or 0) + (input.moveZ or 0) * (input.moveZ or 0) > 0.0001

	-- 1. the facing: the body turns the short way toward the move, it does not snap
	local name, yaw = MovePose.directionOf(input.moveX, input.moveZ)
	if name then
		state.direction = name
		state.yaw = MovePose.turnToward(state.yaw, yaw, dt, MovePose.EASE.turn)
	end

	-- 2. the sprint amount and its beat: a lean in when it starts, a settle when it stops
	local wasSprint = state.sprint > 0.5
	state.sprint = MovePose.ease(state.sprint, if sprint then 1 else 0, dt, MovePose.EASE.sprint)
	local isSprint = state.sprint > 0.5
	if isSprint and not wasSprint then
		state.beat = MovePose.BEAT.start
		state.beatLeft = MovePose.BEAT.seconds
	elseif wasSprint and not isSprint then
		state.beat = MovePose.BEAT.stop
		state.beatLeft = MovePose.BEAT.seconds
	end
	local beat = 0
	if state.beatLeft > 0 then
		state.beatLeft = math.max(0, state.beatLeft - dt)
		beat = state.beat * (state.beatLeft / state.beatSeconds)
	end

	-- 3. THE SPEED THE BODY IS REALLY GOING, AND THE LEAN THAT SPEED BRINGS.
	--   PASS 180: the lean used to be read off `state.speed`, an eased belief this module kept for itself. It
	--   lagged, and when a runner was rebuilt the belief restarted at zero, so a body held at 26 studs sat at 22
	--   in the pose and never reached the sprint gear. The lean now reads the true speed the caller measured this
	--   frame. The eased value is still kept, but only as a number to report.
	state.trueSpeed = speed
	state.speed = MovePose.ease(state.speed, speed, dt, MovePose.EASE.speed)
	state.leanSpeed = MovePose.leanFor(state.trueSpeed)

	-- 4. the four pose angles ease toward the direction's numbers, on top of the clip the legs play
	local angles = MovePose.ANGLES[state.direction] or MovePose.ANGLES.forward
	state.lean = MovePose.ease(state.lean, angles.lean, dt, MovePose.EASE.pose)
	state.bank = MovePose.ease(state.bank, angles.bank, dt, MovePose.EASE.pose)
	state.waist = MovePose.ease(state.waist, angles.waist, dt, MovePose.EASE.pose)
	state.armOpen = MovePose.ease(state.armOpen, angles.armOpen, dt, MovePose.EASE.pose)
	state.stride = MovePose.ease(state.stride, angles.stride, dt, MovePose.EASE.pose)

	-- 5. the pose the joints get. A strafe's bank only counts while the body moves, so a standing character
	-- does not lean into a direction it is not going.
	state.outYaw = state.yaw
	-- A standing body is upright. The lean, the sprint beat and the direction's small pitch only count while the
	-- body is actually moving: at rest the idle clip owns everything and this writes the rest pose back.
	local moving01 = math.clamp(state.speed / MovePose.WALK_SPEED, 0, 1)
	state.outLean = (state.lean + state.leanSpeed + beat) * (if moving then moving01 else 0)
	state.outBank = state.bank * (if moving then moving01 else 0)
	state.outWaist = state.waist * (if moving then moving01 else 0)
	state.outArmOpen = state.armOpen * (if moving then moving01 else 0)
	state.outStride = state.stride
	state.outSprint = state.sprint
	state.outDirection = state.direction
	state.outSpeed = state.speed
	-- the arms swing with the legs: the clip's own stride scaled into degrees, zero at rest
	state.swing = MovePose.SWING * (if moving then moving01 else 0) * (if sprint then 1 else 0.6)
	return state
end

-- The rest offset of either joint kind: a Motor6D keeps it in C0 and C1, an AnimationConstraint in its two
-- attachments. This is the one place that knows the difference.
function MovePose.restOf(joint)
	if not joint then
		return nil
	end
	if joint:IsA("Motor6D") then
		return joint.C0
	end
	if joint:IsA("AnimationConstraint") then
		local a0 = joint.Attachment0
		local a1 = joint.Attachment1
		if a0 and a1 then
			return a0.CFrame * a1.CFrame:Inverse()
		end
	end
	return nil
end

-- THE SEAM. One function, both joint kinds. The studio chat replaces this with its proven write.
function MovePose.write(joint, target): boolean
	if not joint or not target then
		return false
	end
	if joint:IsA("Motor6D") or joint:IsA("AnimationConstraint") then
		joint.Transform = target
		return true
	end
	return false
end

-- The joints this pose moves, found once for a character. A missing joint is nil and is skipped.
function MovePose.bind(character)
	local joints = {}
	if not character then
		return joints
	end
	local function jointOn(partName: string, jointName: string)
		local part = character:FindFirstChild(partName)
		return part and part:FindFirstChild(jointName) or nil
	end
	-- PASS 179: THE LEAN IS THE WHOLE BODY, TURNED AT THE HIP.
	--   The lean used to be written on the Waist, which is the spine: a 9 degree lean plus the clip's own
	--   torso pitch plus the sprint beat bent the chest over the hips and the owner read that as "folds over".
	--   The lean now turns the character at the hip joint (`Root`, inside the HumanoidRootPart), so the body
	--   stays one straight line from the head to the feet, and the Neck carries the opposite angle so the
	--   head stays level. The Waist only twists, never pitches.
	-- The hip joint is `LowerTorso.Root` on an R15 rig, not a child of the HumanoidRootPart: a Play read on
	-- 13 Dec 2026 listed 17 joints and `LowerTorso.Root` is the one that carries the pelvis. Any joint named
	-- `Root` is accepted, so both rig kinds bind.
	local lower = character:FindFirstChild("LowerTorso") or character:FindFirstChild("Torso")
	joints.hip = lower and lower:FindFirstChild("Root") or nil
	if not joints.hip then
		for _, part in ipairs(character:GetChildren()) do
			local joint = part:FindFirstChild("Root")
			if joint and (joint:IsA("Motor6D") or joint:IsA("AnimationConstraint")) then
				joints.hip = joint
				break
			end
		end
	end
	joints.neck = jointOn("Head", "Neck")
	-- PASS 221: NO DOTTED R15 LOOKUP. `jointOn` reached into a part by name, and on a creature with no R15 parts
	-- that raised "LowerTorso is not a valid member of Model". Every lookup here is a guarded `FindFirstChild` and
	-- falls back to the R6 name, so the same code runs on both rigs and on models with neither.
	local function safeJoint(parentName, jointName, fallbackParent, fallbackJoint)
		local ok, found = pcall(jointOn, parentName, jointName)
		if ok and found then
			return found
		end
		if fallbackParent then
			local ok2, other = pcall(jointOn, fallbackParent, fallbackJoint or jointName)
			if ok2 and other then
				return other
			end
		end
		return nil
	end
	-- PASS 227: THE R6 WAIST IS `RootJoint`. The R15 order looked for `UpperTorso`, `Waist` and `Torso` FIRST, and
	-- the R6 rig has no joint with any of those names, so `joints.waist` was nil, the runner's REQUIRED check
	-- refused every character ("no joint waist") and no runner ever wrote a joint. `RootJoint` is first now.
	-- PASS 228: `jointOn` takes the PART first, the JOINT second, so pass 227's (`"RootJoint"`, `"Waist"`) asked for
	-- a part named RootJoint and still read nil. On R6 the waist the pose needs is the ROOT JOINT: the part is
	-- `HumanoidRootPart` and the joint inside it is `RootJoint`.
	joints.waist = safeJoint("HumanoidRootPart", "RootJoint", "Torso", "Root")
	joints.shoulderLeft = safeJoint("LeftUpperArm", "LeftShoulder", "Torso", "Left Shoulder")
	joints.shoulderRight = safeJoint("RightUpperArm", "RightShoulder", "Torso", "Right Shoulder")
	joints.character = character
	return joints
end

-- The pose as CFrames. The waist carries the turn, the lean and the bank; the shoulders carry the arm open.
-- One CFrame per joint, made here and written through the seam.
function MovePose.apply(joints, state)
	if not joints or not state then
		return 0
	end
	local written = 0
	local rad = math.rad
	-- THE FOLD-INWARD FIX (pass 173)
	--   Three faults were in this one block, and the owner saw all three as "folded inward, not upright":
	--   1. `outYaw` is the DIRECTION the player moves, up to 180 degrees. It was written onto the Waist, so a
	--      player walking back or sideways had the whole chest twisted round by up to a half turn. The facing is
	--      the root's job by the platform's own turning; the waist only carries the small twist below.
	--   2. The bank was on the same axis family as the lean, so a strafe rolled the chest instead of tilting it.
	--      Lean is X (forward/back), bank is Z (side to side), twist is Y. One axis each, in that order.
	--   3. The shoulders were written on Z, which ROLLS the arm across the chest. An arm swings forward and back
	--      on X; Z only opens it off the body, and a real run keeps that small.
	-- PASS 179, the two lean gears, one axis each:
	--   hip   X = the lean that turns the whole straight body; Z = the bank
	--   waist Y = the small chest twist only. The waist never pitches any more, so the body cannot fold.
	--   neck  X = the opposite of the lean and half the bank, so the head stays level while the body tilts
	local lean = rad(state.outLean or 0)
	local bank = rad(state.outBank or 0)
	if joints.hip then
		if MovePose.write(joints.hip, CFrame.Angles(lean, 0, bank)) then
			written += 1
		end
	end
	if joints.waist then
		local target = CFrame.Angles(0, rad(state.outWaist or 0), 0)
		if MovePose.write(joints.waist, target) then
			written += 1
		end
	end
	if joints.neck then
		if MovePose.write(joints.neck, CFrame.Angles(-lean, 0, -bank * 0.5)) then
			written += 1
		end
	end
	-- The arms swing opposite each other on X, in step with the stride the clip plays. The roll stays clamped:
	-- every direction asks 0 now (CLIP-SPEC part 1), and the clamp keeps a pose card from opening it wide again.
	local open = math.clamp(state.outArmOpen or 0, 0, 6)
	local swing = math.clamp((state.swing or 0) * (state.outStride or 1), -24, 24)
	if joints.shoulderLeft then
		if MovePose.write(joints.shoulderLeft, CFrame.Angles(rad(swing), 0, rad(-open))) then
			written += 1
		end
	end
	if joints.shoulderRight then
		if MovePose.write(joints.shoulderRight, CFrame.Angles(rad(-swing), 0, rad(open))) then
			written += 1
		end
	end
	return written
end

return MovePose
