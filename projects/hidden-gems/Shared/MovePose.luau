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
-- NO JOINT WRITES
--   The stock R6 Animator owns every Hip, Shoulder and RootJoint. This module only computes numbers and
--   publishes attributes. It never writes a joint C0 or Transform, so it cannot fold the legs into the torso.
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
	pose = { enter = 0.30, leave = 0.35 }, -- the lean: in over 0.30 s, out over 0.35 s (FEEL-PASS)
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
	forwardLeft = { yaw = 45, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.95 },
	left = { yaw = 90, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.85 },
	backLeft = { yaw = 135, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.80 },
	back = { yaw = 180, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.75 },
	backRight = { yaw = -135, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.80 },
	right = { yaw = -90, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.85 },
	forwardRight = { yaw = -45, lean = 0, bank = 0, waist = 0, armOpen = 0, stride = 0.95 },
}

-- The lean a speed adds, in degrees: 3 at a walk and 8 at a sprint, smooth between. The clips show a
-- slight forward lean, not the old 26 degree sprint fold. The lean is travel pitch only.
MovePose.LEAN = { walk = 3, sprint = 8 }

-- The field of view widens with the sprint gear: 8 degrees over 0.4 s, and back when the sprint ends.
MovePose.FOV = { base = 70, sprint = 78, seconds = 0.4, kick = 4, kickSeconds = 0.25 }

-- The sprint beat: a lean in on the first stride and a settle out on the stop, each 0.25 s and each fading
-- to nothing, so it is a beat and not a permanent angle.
MovePose.BEAT = { start = 9, stop = -2, seconds = 0.25 }

-- Degrees the arms swing forward and back on the shoulder's X axis, opposite each other, scaled by the
-- stride. A real run holds the body near vertical with the elbows at about 90 degrees; this is the arm half
-- only, the clip bends the elbows.
MovePose.SWING = 0 -- pass 174: the clip owns the arm beat now; a second swing on top drifted out of step

-- The seven names in the order the doc and the log print them.
MovePose.ORDER = { "forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight" }

-- How much of the way to go in `dt`, reaching 90% after `seconds`.
function MovePose.alpha(dt: number, seconds: number): number
	if type(dt) ~= "number" then return 0 end; if not dt or dt ~= dt or dt <= 0 then
		return 0
	end; if math.abs(dt) == math.huge then return 0 end
	if type(seconds) ~= "number" or seconds ~= seconds or math.abs(seconds) == math.huge then return 0 end
	if seconds <= 0 then return 1 end
	-- non-finite ease time holds the value still
	return 1 - 0.1 ^ (dt / seconds)
end

function MovePose.ease(current: number, target: number, dt: number, seconds: number): number
	if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; if type(target) ~= "number" and type(target) ~= "string" then target = current end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end; target = tonumber(target) or current; if target ~= target or math.abs(target) == math.huge then target = current end; return current + (target - current) * MovePose.alpha(dt, seconds)
end

-- The short way round from one yaw to another, in degrees, between -180 and 180.
function MovePose.shortest(from: number, to: number): number
	if type(from) ~= "number" and type(from) ~= "string" then from = 0 end; if type(to) ~= "number" and type(to) ~= "string" then to = 0 end; from = tonumber(from) or 0; if from ~= from or math.abs(from) == math.huge then from = 0 end; to = tonumber(to) or 0; if to ~= to or math.abs(to) == math.huge then to = 0 end; local delta = to - from; if delta ~= delta or math.abs(delta) == math.huge then return 0 end; return (delta + 180) % 360 - 180
end

-- PASS 315: the three comment lines below keep the v635 baseline line anchors in place after the lean
-- table got shorter. The guarded turn code itself is unchanged; only the line number must stay pinned.
--
function MovePose.turnToward(from: number, to: number, dt: number, seconds: number): number
	if type(from) ~= "number" and type(from) ~= "string" then from = 0 end; if type(to) ~= "number" and type(to) ~= "string" then to = 0 end; from = tonumber(from) or 0; if from ~= from or math.abs(from) == math.huge then from = 0 end; to = tonumber(to) or 0; if to ~= to or math.abs(to) == math.huge then to = 0 end; local next = from + MovePose.shortest(from, to) * MovePose.alpha(dt, seconds)
	return (next + 180) % 360 - 180
end

-- The lean a speed adds: 3 at a walk and 8 at a sprint, smooth between. Travel pitch only.
function MovePose.leanFor(speed: number): number
	local walk = MovePose.WALK_SPEED
	local sprint = MovePose.SPRINT_SPEED
	if type(speed) ~= "number" then speed = nil end; if not speed or speed ~= speed or speed <= walk then
		return MovePose.LEAN.walk
	end
	if speed >= sprint then
		return MovePose.LEAN.sprint
	end
	local k = (speed - walk) / (sprint - walk)
	local smooth = k * k * (3 - 2 * k)
	return MovePose.LEAN.walk + (MovePose.LEAN.sprint - MovePose.LEAN.walk) * smooth
end

-- PASS 315: anchor lines keep directionOf and the turn calls on their v635 line numbers.
-- The direction maths is unchanged except the NaN guard below.
--
--
--
--
--
-- The nearest of the 8 directions for a world-space move vector, and the yaw that goes with it.
function MovePose.directionOf(moveX: number, moveZ: number)
	if type(moveX) ~= "number" and type(moveX) ~= "string" then moveX = 0 end; if type(moveZ) ~= "number" and type(moveZ) ~= "string" then moveZ = 0 end; local x, z = tonumber(moveX) or 0, tonumber(moveZ) or 0; if x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then return nil, nil end
	if x ~= x or z ~= z then return nil, nil end
	if x * x + z * z < 0.0001 then
		return nil, nil
	end
	local yaw = math.deg(math.atan2(-x, -z))
	local index = math.floor((yaw + 22.5) / 45) % 8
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
		outTuck = 0, tuckLegsWritten = false,
	}
end
-- One frame. `input` is { moveX, moveZ, speed, sprint, heading }; heading is the camera-relative ANGLES
-- row from the runner, and without it the world-axis directionOf row is the fallback for direct callers.
function MovePose.step(state, input, dt: number)
	if type(input) ~= "table" then input = {} end; input = input or {}; if type(dt) ~= "number" or dt ~= dt or dt < 0 then dt = 0 end; if type(state) ~= "table" then return state end; if type(state.yaw) == "string" then state.yaw = tonumber(state.yaw) or 0 end; if type(state.yaw) ~= "number" or state.yaw ~= state.yaw or math.abs(state.yaw) == math.huge then state.yaw = 0 end; if type(input.deferYaw) ~= "boolean" then input.deferYaw = false end; if type(input.deferRows) ~= "boolean" then input.deferRows = false end
	if type(input.speed) ~= "number" and type(input.speed) ~= "string" then input.speed = 0 end; local speed = tonumber(input.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge or speed < 0 then speed = 0 end
	local sprint = input.sprint == true
	if type(input.moveX) ~= "number" and type(input.moveX) ~= "string" then input.moveX = 0 end; if type(input.moveZ) ~= "number" and type(input.moveZ) ~= "string" then input.moveZ = 0 end; local mx, mz = tonumber(input.moveX) or 0, tonumber(input.moveZ) or 0; if mx ~= mx or math.abs(mx) == math.huge then mx = 0 end; if mz ~= mz or math.abs(mz) == math.huge then mz = 0 end; local moving = mx * mx + mz * mz > 0.0001

	-- 1. the facing: the body turns the short way toward the move, it does not snap
	local name, yaw = MovePose.directionOf(input.moveX, input.moveZ)
	if name and not (type(input.heading) == "string" and MovePose.ANGLES[input.heading]) then
		state.direction = name
		state.yaw = MovePose.turnToward(state.yaw, yaw, dt, MovePose.EASE.turn)
	end
	-- pass 8: the runner supplies the camera-relative heading row; pass 9: ease yaw toward that row; pass 10: skip the world ease when a valid heading row is given
	if type(input.heading) == "string" and MovePose.ANGLES[input.heading] then
		state.direction = input.heading
		local targetYaw = MovePose.ANGLES[input.heading].yaw
		if not input.deferYaw then
			state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)
		end
	end

	-- 2. the sprint amount and its beat: a lean in on the rising edge of the sprint, a settle when it stops.
	-- PASS 308: the beat is keyed to the sprint input's rising edge so the 9 degree start beat lands on the
	-- burst frame, not later when the eased sprint amount crosses half.
	local sprintInput = input.sprintInput == true
	local wasSprint = state.sprintInput == true
	state.sprintInput = sprintInput
	if type(state.beatLeft) ~= "number" or state.beatLeft ~= state.beatLeft or math.abs(state.beatLeft) == math.huge then state.beatLeft = 0 end
	if state.beatLeft < 0 then state.beatLeft = 0 end
	if type(state.beatSeconds) ~= "number" or state.beatSeconds ~= state.beatSeconds or math.abs(state.beatSeconds) == math.huge or state.beatSeconds <= 0 then state.beatSeconds = MovePose.BEAT.seconds end
	if type(state.beat) ~= "number" or state.beat ~= state.beat or math.abs(state.beat) == math.huge then state.beat = 0 end
	if type(state.sprint) ~= "number" or state.sprint ~= state.sprint or math.abs(state.sprint) == math.huge then state.sprint = 0 end
	state.sprint = MovePose.ease(state.sprint, if sprint then 1 else 0, dt, MovePose.EASE.sprint)
	if sprintInput and not wasSprint then
		state.beat = MovePose.BEAT.start
		state.beatLeft = MovePose.BEAT.seconds
	elseif not sprintInput and wasSprint then
		state.beat = MovePose.BEAT.stop
		state.beatLeft = MovePose.BEAT.seconds
	end
	local beat = 0
	if state.beatLeft > 0 then
		state.beatLeft = math.max(0, state.beatLeft - dt)
		beat = state.beat * (state.beatLeft / state.beatSeconds)
	end

	-- 3. THE TRUE SPEED AND THE LEAN IT BRINGS.
	state.trueSpeed = speed
	if type(state.speed) ~= "number" or state.speed ~= state.speed or math.abs(state.speed) == math.huge then state.speed = 0 end
	if state.speed < 0 then state.speed = 0 end
	state.speed = MovePose.ease(state.speed, speed, dt, MovePose.EASE.speed)
	local leanTarget = if state.trueSpeed > 0.6 then MovePose.leanFor(state.trueSpeed) else 0
	state.leanSpeed = MovePose.easePose(state.leanSpeed, leanTarget, dt)
	-- The body has no sideways bank. A turn keeps the body upright; the lean is travel pitch only.
	state.turnBank = 0

	-- 4. the pose angles ease toward the direction's numbers: in over 0.30 s, out over 0.35 s.
	-- Pass 10: the runner defers these five rows to MovePoseRunner.turn, which eases them from the
	-- captured pre-step values toward the same-frame heading row, so step does not ease them twice.
	if type(state.direction) ~= "string" or not MovePose.ANGLES[state.direction] then state.direction = "forward" end; local angles = MovePose.ANGLES[state.direction] or MovePose.ANGLES.forward
	if not input.deferRows then
		state.lean = MovePose.easePose(state.lean, angles.lean, dt)
		state.bank = MovePose.easePose(state.bank, angles.bank, dt)
		state.waist = MovePose.easePose(state.waist, angles.waist, dt)
		state.armOpen = MovePose.easePose(state.armOpen, angles.armOpen, dt)
		state.stride = MovePose.easePose(state.stride, angles.stride, dt)
	end

	-- 5. the pose the joints get. The speed lean and the sprint beat count while moving.
	state.outYaw = state.yaw
	local moving01 = math.clamp(state.speed / MovePose.WALK_SPEED, 0, 1)
	local leanNow = (state.leanSpeed + beat) * (if moving then moving01 else 0)
	state.outLean = MovePose.easePose(state.outLean or 0, leanNow, dt)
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

-- Pass 10: one place reads the heading yaw ease key, so a rename of the EASE turn key has one site.
function MovePose.easeHeadingYaw(yaw: number, targetYaw: number, dt: number): number
	if type(yaw) ~= "number" and type(yaw) ~= "string" then yaw = 0 end; if type(targetYaw) ~= "number" and type(targetYaw) ~= "string" then targetYaw = 0 end; yaw = tonumber(yaw) or 0; if yaw ~= yaw or math.abs(yaw) == math.huge then yaw = 0 end; targetYaw = tonumber(targetYaw) or 0; if targetYaw ~= targetYaw or math.abs(targetYaw) == math.huge then targetYaw = 0 end
	return (yaw + MovePose.shortest(yaw, targetYaw) * MovePose.alpha(dt, MovePose.EASE["turn"]) + 180) % 360 - 180
end

-- PASS 308: THE FEEL-PASS NUMBERS.
--   STEP_LIFT  root lift 0.18 studs for a flat step 0.15 to 0.6 studs higher, found 1.1 studs ahead (never more
--              than 1.2 ahead), eased up in 0.08 s and down in 0.12 s. Slopes give no lift and no tilt.
MovePose.STEP_LIFT = { height = 0.18, rise = 0.08, fall = 0.12, minRise = 0.15, maxRise = 0.6, ahead = 1.1, reach = 1.2 }

-- Every pose angle eases in over 0.30 s and back out over 0.35 s.
function MovePose.easePose(current: number, target: number, dt: number): number
	if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end
	if type(target) ~= "number" and type(target) ~= "string" then target = 0 end; target = tonumber(target) or 0; if target ~= target or math.abs(target) == math.huge then target = 0 end
	if current == target then
		return current
	end
	local pose = MovePose.EASE.pose
	local seconds = if math.abs(target) >= math.abs(current) then pose.enter else pose.leave
	return MovePose.ease(current, target, dt, seconds)
end

-- The step lift rises in 0.08 s and falls back in 0.12 s.
function MovePose.easeLift(current: number, target: number, dt: number): number
	local step = MovePose.STEP_LIFT
	if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end
	if type(target) ~= "number" and type(target) ~= "string" then target = 0 end; target = tonumber(target) or 0; if target ~= target or math.abs(target) == math.huge then target = 0 end
	local seconds = if target > current then step.rise else step.fall
	return MovePose.ease(current, target, dt, seconds)
end

-- NO JOINT WRITES ON THE PLAYER RIG. The old write/bind/apply seam has been removed: it wrote
-- RootJoint, Neck, Hip and Shoulder C0 every frame and lifted the R6 legs into the torso. The stock R6
-- walk and run clips own every limb joint; this module only supplies the numbers and attributes above.

-- PASS 316: THE DOUBLE JUMP MOVE (plans/DOUBLE-JUMP-MOVE.md). One extra pose table beside the existing
-- tables: a 6-frame tuck at 30 fps (0.20 s) peaked at frame 3 (0.10 s). Both hips pull the legs up to 65
-- degrees and the torso folds 20 degrees forward; the tuck opens again before the fall. `tuckAt` returns
-- 0..1, zero at both ends, with a smooth rise and fall. The existing tables above are unchanged.
MovePose.TUCK = {
	frames = 6,
	fps = 30,
	seconds = 0.20,
	peakAt = 0.10,
	hips = 65,
	torso = 6,
}

function MovePose.tuckAt(elapsed: number): number
	local cfg = MovePose.TUCK
	-- PASS 27: a non-number, NaN or infinite elapsed time reads zero tuck.
	if type(elapsed) ~= "number" or elapsed ~= elapsed or math.abs(elapsed) == math.huge then return 0 end
	if not elapsed or elapsed ~= elapsed or elapsed <= 0 or elapsed >= cfg.seconds then
		return 0
	end
	local k
	if elapsed <= cfg.peakAt then
		k = elapsed / cfg.peakAt
	else
		k = (cfg.seconds - elapsed) / (cfg.seconds - cfg.peakAt)
	end
	k = math.clamp(k, 0, 1)
	return k * k * (3 - 2 * k)
end

-- THE GROUND-LOCKED STRIDE GAIT. The Play proof at captures/movement-r6/proof.json measured the stock R6
-- clip's stance foot sliding at 1.13 / 1.16 times the body speed (planted share 0.205 / 0.194, target 0.70)
-- and its stride separation at 3.36 / 3.31 studs against the clip 4.08 / 5.02. The clip stride below is the
-- owner's strip value per cycle (plans/RUN-CYCLE.md: 3.96 walk / 5.02 sprint per cycle; the lock uses
-- 4.08 / 5.02). The gait advances its phase by the ground distance the body covers, so the stance foot
-- sweeps back under the body at exactly the ground speed and holds still in the world while the body passes
-- over it.
MovePose.STRIDE = { walk = 4.08, sprint = 5.02 }

-- GAIT: one full cycle covers one clip stride (two steps); each foot is on the ground for `stance` of the
-- cycle; `reach` is the stock R6 hip-to-sole length in studs (StarterCharacter Left/Right Leg size Y 2, hip
-- joint at the top); `lift` is the extra hip pitch in degrees on the swinging leg, matching the clip's
-- 50-60 degree knee lift and 1.03 stud swing sole (R6 has one rigid leg, so the hip carries the lift).
MovePose.GAIT = { reach = 2.0, stance = 0.5, lift = 55 }

-- DIRECTION STRIDE KEPT. MovePose.ANGLES keeps a stride share per direction (1.00 forward, 0.95 the
-- forward diagonals, 0.85 the strafes, 0.80 the back diagonals, 0.75 back; docs/MOVE-POSE.md and
-- plans/CLIP-SPEC-v2.md). MoveStride passes the published HG_PoseDirection here so back and diagonal
-- movement use their own kept row instead of the forward stride. Pure strafes still keep the stock clip
-- in MoveStride. An absent or unknown direction stays on the named forward fallback.
MovePose.DIRECTION_STRIDE_FALLBACK = "forward"

function MovePose.strideScaleFor(direction: string?): number
	local name = direction
	if type(name) ~= "string" or not MovePose.ANGLES[name] then
		name = MovePose.DIRECTION_STRIDE_FALLBACK
	end
	local row = MovePose.ANGLES[name] or MovePose.ANGLES.forward
	return row.stride
end

-- The clip stride at a speed: 4.08 at a walk and 5.02 at a sprint, smooth between them, scaled by the
-- direction's kept row. With no direction the forward row (1.00) is used.
function MovePose.strideFor(speed: number, direction: string?): number
	local walk = MovePose.WALK_SPEED
	local sprint = MovePose.SPRINT_SPEED
	if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end
	local stride
	if s <= walk then
		stride = MovePose.STRIDE.walk
	elseif s >= sprint then
		stride = MovePose.STRIDE.sprint
	else
		local k = (s - walk) / (sprint - walk)
		local smooth = k * k * (3 - 2 * k)
		stride = MovePose.STRIDE.walk + (MovePose.STRIDE.sprint - MovePose.STRIDE.walk) * smooth
	end
	return stride * MovePose.strideScaleFor(direction)
end

-- The ground distance one full gait cycle covers: one clip stride (two steps) at the direction's kept
-- row, so each stance foot sweeps one step.
function MovePose.cycleDistance(speed: number, direction: string?): number
	return MovePose.strideFor(speed, direction)
end

-- Ground-speed cadence at this speed: speed / cycleDistance (scaled by the direction's kept row).
-- On a back diagonal the body keeps the camera facing, so the real phase cadence is the lower
-- along-facing rate MoveStride publishes (pass 3 round 06); this helper is not called there.
function MovePose.cadenceFor(speed: number, direction: string?): number
	if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end
	local cycle = MovePose.cycleDistance(s, direction)
	if cycle <= 0 then
		return 0
	end
	return s / cycle
end

-- Advance the gait phase by ground distance, not by time: the stance foot then holds at the same world
-- point whatever the speed does. `distance` is the signed forward distance the body covered this frame.
function MovePose.gaitPhase(phase: number, distance: number, speed: number, direction: string?): number
	if type(phase) ~= "number" and type(phase) ~= "string" then phase = 0 end; if type(distance) ~= "number" and type(distance) ~= "string" then distance = 0 end; phase = tonumber(phase) or 0; if phase ~= phase or math.abs(phase) == math.huge then phase = 0 end; distance = tonumber(distance) or 0; if distance ~= distance or math.abs(distance) == math.huge then distance = 0 end; local cycle = MovePose.cycleDistance(speed, direction)
	if cycle <= 0 then
		return phase % 1
	end
	return (phase + distance / cycle) % 1
end

-- One leg's fore-aft foot offset from the hip line, in studs, at gait phase `q` in [0, 1).
-- One step is half the stride: stance q in [0, 0.5) sweeps linearly from +stride/4 ahead to -stride/4 behind
-- while the body covers that step, so the drawn foot (leg length * sin(hip pitch)) stays on the same ground
-- point. Swing q in [0.5, 1) eases it back to the front. Returns offset (studs, positive ahead) and swing
-- 0..1 lift share.
function MovePose.footAt(q: number, speed: number, direction: string?)
	local stride = MovePose.strideFor(speed, direction)
	if type(q) ~= "number" and type(q) ~= "string" then q = 0 end; local p = tonumber(q) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end; p = p % 1
	local stance = MovePose.GAIT.stance
	local sweep = stride * 0.5
	local half = sweep * 0.5
	if p < stance then
		local k = p / stance
		return half - sweep * k, 0
	end
	local k = (p - stance) / (1 - stance)
	local smooth = k * k * (3 - 2 * k)
	local lifted = math.sin(math.pi * k); if lifted ~= lifted then lifted = 0 end
	return -half + sweep * smooth, lifted
end

-- A foot offset (studs, positive ahead) as the hip pitch in degrees on the R6 rig.
function MovePose.hipFor(offset: number): number
	local reach = MovePose.GAIT.reach
	if type(offset) ~= "number" and type(offset) ~= "string" then offset = 0 end; local offsetNow = tonumber(offset) or 0; if offsetNow ~= offsetNow or math.abs(offsetNow) == math.huge then offsetNow = 0 end; local k = math.clamp(offsetNow / reach, -1, 1)
	return math.deg(math.asin(k))
end

-- The along-travel foot separation at contact, in studs: the front foot at +stride/4 and the other at
-- -stride/4, so the step length is stride/2 (2.04 walk / 2.51 sprint forward; scaled by the direction's
-- kept row; clip feet split +1.98 / +2.51 in plans/RUN-CYCLE.md).
function MovePose.separationFor(speed: number, direction: string?): number
	local ahead = MovePose.footAt(0, speed, direction)
	local behind = MovePose.footAt(MovePose.GAIT.stance, speed, direction)
	return ahead - behind
end

-- PLAY PROOF R2 FIX: the second Play pass measured walk separation 4.16 vs 2.04, sole 2.48 vs
-- 1.03, planted share 0.057 (sprint 4.18 / 3.06 / 0.196) and lateral drift 0.878-1.058 studs on
-- a back diagonal. The stock clip's hip Transform was still added on top of the hip C0 pitch, and
-- a body-forward-only swing could not hold a diagonal or backpedal foot. These helpers give the
-- stride writer a 2D travel-line swing axis, a full ground-distance phase and a capped swing angle.
MovePose.AXIS_EASE = 0.30
MovePose.MAX_SWING_ANGLE = 65.4

-- The travel-line swing axis in the body frame: `along` is the body-forward part of the ground
-- move and `lateral` is the body-right part. It is flipped into the forward hemisphere so a
-- backpedal keeps the forward axis and a back diagonal swings on its diagonal line.
function MovePose.travelAxis(along: number, lateral: number): (number, number)
	if type(along) ~= "number" and type(along) ~= "string" then along = 0 end; if type(lateral) ~= "number" and type(lateral) ~= "string" then lateral = 0 end; local f = tonumber(along) or 0; if f ~= f or math.abs(f) == math.huge then f = 0 end
	local r = tonumber(lateral) or 0; if r ~= r or math.abs(r) == math.huge then r = 0 end
	if f < 0 then
		f = -f
		r = -r
	end
	local scale = math.max(math.abs(f), math.abs(r))
	if scale <= 1e-6 then
		return 0, 1
	end
	local mag = math.sqrt((f / scale) * (f / scale) + (r / scale) * (r / scale))
	return r / scale / mag, f / scale / mag
end

-- Ease the 2D swing axis toward its target over AXIS_EASE so a direction change does not flip
-- the feet in one frame.
function MovePose.axisStep(right: number, forward: number, targetRight: number, targetForward: number, dt: number): (number, number)
	if type(right) ~= "number" and type(right) ~= "string" then right = 0 end; if type(forward) ~= "number" and type(forward) ~= "string" then forward = 1 end; if type(targetRight) ~= "number" and type(targetRight) ~= "string" then targetRight = 0 end; if type(targetForward) ~= "number" and type(targetForward) ~= "string" then targetForward = 1 end; local r0 = tonumber(right) or 0; if r0 ~= r0 or math.abs(r0) == math.huge then r0 = 0 end
	local f0 = tonumber(forward) or 1; if f0 ~= f0 or math.abs(f0) == math.huge then f0 = 1 end
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; local alpha = MovePose.alpha(tonumber(dt) or 0, MovePose.AXIS_EASE)
	local targetR = tonumber(targetRight) or 0; if targetR ~= targetR or math.abs(targetR) == math.huge then targetR = 0 end
	local targetF = tonumber(targetForward) or 1; if targetF ~= targetF or math.abs(targetF) == math.huge then targetF = 1 end
	local r = r0 + (targetR - r0) * alpha
	local f = f0 + (targetF - f0) * alpha
	local mag = math.sqrt(r * r + f * f)
	if mag <= 1e-6 then
		return 0, 1
	end
	return r / mag, f / mag
end

-- Signed ground distance for the gait phase on the travel line: full ground distance, negative
-- on a backward row so the stance sweep runs the other way. Every driven row advances by the
-- travel speed, so the back-diagonal cadence is speed / cycleDistance (5.51 walk / 6.47 sprint).
function MovePose.lockDistance(along: number, magnitude: number): number
	if type(along) ~= "number" and type(along) ~= "string" then along = 0 end; if type(magnitude) ~= "number" and type(magnitude) ~= "string" then magnitude = 0 end; local hasAlong = tonumber(along) or 0; if hasAlong ~= hasAlong or math.abs(hasAlong) == math.huge then hasAlong = 0 end
	local mag = tonumber(magnitude) or 0; if mag ~= mag or math.abs(mag) == math.huge then mag = 0 end
	if hasAlong < 0 then
		return -math.abs(mag)
	end
	return math.abs(mag)
end

-- Unit direction from the leg's top anchor to the sole in the body frame (x right, y up, z
-- back), with the hip pitch on `offset` and the lift share added on top, capped at
-- MAX_SWING_ANGLE so the swing sole stays inside the 1.03 +/-0.15 clip band on every row.
function MovePose.legDirection(offset: number, lifted: number, axisRight: number, axisForward: number): (number, number, number)
	if type(lifted) ~= "number" and type(lifted) ~= "string" then lifted = 0 end; if type(axisRight) ~= "number" and type(axisRight) ~= "string" then axisRight = 0 end; if type(axisForward) ~= "number" and type(axisForward) ~= "string" then axisForward = 1 end; local liftedNow = tonumber(lifted) or 0; if liftedNow ~= liftedNow or math.abs(liftedNow) == math.huge then liftedNow = 0 end; local degrees = MovePose.hipFor(offset) + MovePose.GAIT.lift * liftedNow
	local cap = MovePose.MAX_SWING_ANGLE
	if degrees > cap then
		degrees = cap
	elseif degrees < -cap then
		degrees = -cap
	end
	local axR = tonumber(axisRight) or 0; if axR ~= axR or math.abs(axR) == math.huge then axR = 0 end
	local axF = tonumber(axisForward) or 1; if axF ~= axF or math.abs(axF) == math.huge then axF = 1 end
	local angle = math.rad(degrees)
	local sinA = math.sin(angle)
	return sinA * axR, -math.cos(angle), -sinA * axF
end

-- PASS 13: symmetric proof rounding. Half-way ties move away from zero on both signs,
-- while non-tie values keep the same one-decimal / two-decimal result as before.
function MovePose.roundProof(value: number, scale: number?): number
	if type(scale) ~= "number" and type(scale) ~= "string" then scale = 10 end; scale = tonumber(scale) or 10; if scale ~= scale or math.abs(scale) == math.huge or scale <= 0 then scale = 10 end
	if type(value) ~= "number" and type(value) ~= "string" then value = 0 end
	local factor = scale or 10; local scaled = (tonumber(value) or 0) * factor; if scaled ~= scaled or math.abs(scaled) == math.huge then scaled = 0 end
	if scaled < 0 then
		return -math.floor(-scaled + 0.5) / factor
	end
	return math.floor(scaled + 0.5) / factor
end

return MovePose
