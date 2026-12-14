--!nonstrict
-- ReplicatedStorage/Shared/MoveClip
-- Pass 190: THE CLIP AS NUMBERS, WRITTEN STRAIGHT TO THE JOINTS.
--
-- An animation uploaded through Open Cloud loads with Length 0.000 (measured: our walk 136400383016824 reads
-- 0.000, the stock walk 507777826 reads 0.667), so an upload cannot carry our movement. The rig's joints are
-- `AnimationConstraint` objects, one per bone, and each has a `Transform` property: that is the layer an
-- animation track writes to. So this module holds the numbers and `MovePoseRunner` writes them to the joints
-- every frame, with no `Animation` object and no upload.
--
-- ONE TABLE. Every number below is the owner's, measured on the Blender rig in `art/blender/walk.py`, and the
-- state's row is looked up by name. Nothing here is tuned per frame.
--
--   phase p from 0 to 1, s = sin(2*pi*p), lift = max(0, sin(2*pi*p - pi/2))
--   Root      lean about X, height = bounce * |cos| plus the flight rise at the crossing points
--   Neck      minus the lean, so the head stays level
--   Hip       minus hip * s on the left, plus hip * s on the right
--   Knee      plus knee * lift, the right one a quarter cycle later
--   Ankle     minus ankle * lift
--   Shoulder  minus drop about X, plus swing * s about Z, the SAME numbers on both sides
--   Elbow     plus elbow about X

local MoveClip = {}

-- One full stride, in seconds. Walk 24 frames at 30 fps, run 18 frames at 30 fps.
-- PASS 198: THE STRIDE THE PHASE IS SET BY. `STRIDE` is how many studs one whole cycle covers at these hip
-- angles: two steps of 2 * leg * sin(hip), with the leg 2 studs long. The phase advances by speed / stride, so
-- the planted foot moves back under the body at the ground speed and does not slide. Without it the phase
-- advanced by a fixed cycle (0.8 s) whatever the speed, and at 18 studs the down foot kept up with only 0.18 of
-- the ground. `CYCLE` still sets the idle and the fallback.
MoveClip.STRIDE = {
	walk = 4.6,
	run = 6.0,
}
MoveClip.CYCLE = {
	idle = 2.0, -- PASS 195: our own idle, two seconds for one breath
	walk = 24 / 30,
	run = 18 / 30,
}

MoveClip.NUMBERS = {
	-- PASS 195: THE IDLE IS OURS TOO. The stock idle clip laid the rebuilt rig flat (body 116.2 degrees), so the
	-- player's idle is written here: arms hanging and a little out, elbows slightly bent, legs straight, body
	-- upright, and a 0.03 stud breath over the two second cycle.
	-- PASS 196: arms hang close, 4 degrees off the side (drop 86 of 90) with elbows at 17, as the owner asked.
	-- PASS 202: `drop` IS A SMALL TILT OUT, NOT A DROP. The stock R15 rig already stands with the arms hanging at the
	-- sides, so an 86 degree drop rotated them into the torso: measured at the idle, the upper arm sat at x 0.59 inside
	-- a torso half a stud wider, and the forearm at x 0.03 under the chest. That is what took the arms away in Play.
	idle = { lean = 0, hip = 0, knee = 0, ankle = 0, swing = 0, elbow = 17, drop = 4, bounce = 0.03, flight = 0, breath = true },
	walk = { lean = 4, hip = 30, knee = 55, ankle = 6, swing = 18, elbow = 70, drop = 4, bounce = 0.04, flight = 0 },
	run = { lean = 10, hip = 34, knee = 55, ankle = 10, swing = 32, elbow = 70, drop = 4, bounce = 0.17, flight = 0.30 },
}

-- The joints this module writes, by the names the rig uses.
MoveClip.JOINTS = {
	"Root",
	"Neck",
	"LeftHip",
	"RightHip",
	"LeftKnee",
	"RightKnee",
	"LeftAnkle",
	"RightAnkle",
	"LeftShoulder",
	"RightShoulder",
	"LeftElbow",
	"RightElbow",
}

-- The pose for one state at one phase: a table of joint name -> CFrame.
function MoveClip.pose(name: string, p: number, dir)
	local n = MoveClip.NUMBERS[name]
	if not n then
		return nil
	end
	local tau = math.pi * 2
	local s = math.sin(tau * p)
	local c = math.cos(tau * p)
	-- PASS 199: a 1.7 power on the lift was tried to raise the planted share and read WORSE (0.60 against 0.70),
	-- so the plain sine stays. The planted share is held down by the hip arc, not the knee: at 30 degrees of hip
	-- the straight stance foot sits 0.27 studs above its lowest point, and the share counts a foot planted only
	-- within 0.12 of its lowest point.
	local liftLeft = math.max(0, math.sin(tau * p - math.pi / 2))
	local liftRight = math.max(0, math.sin(tau * p + math.pi / 2))
	local r = math.rad
	local hipPhase = dir and dir.hip or 0
	local shoulderPhase = dir and dir.shoulder or 0
	local swingScale = dir and dir.swing or 1
	-- PASS 201: THE LEAN IS NOT A FIXED TILT. The runner passes the lean for this frame's speed, and it is zero
	-- when the body stands still, so a stopped character is upright.
	local lean = (dir and dir.lean) or n.lean
	local legSwing = math.sin(tau * (p + hipPhase))
	local armSwing = math.sin(tau * (p + shoulderPhase)) * swingScale
	local height = n.bounce * math.abs(c) + n.flight * math.abs(c)
	if n.breath then
		-- one smooth rise and fall per cycle, not one per half cycle
		height = n.bounce * (0.5 - 0.5 * c)
	end

	return {
		Root = CFrame.new(0, height, 0) * CFrame.Angles(r(lean), 0, 0),
		Neck = CFrame.Angles(r(-lean), 0, 0),
		LeftHip = CFrame.Angles(r(-n.hip * legSwing), 0, 0),
		RightHip = CFrame.Angles(r(n.hip * legSwing), 0, 0),
		LeftKnee = CFrame.Angles(r(n.knee * liftLeft), 0, 0),
		RightKnee = CFrame.Angles(r(n.knee * liftRight), 0, 0),
		LeftAnkle = CFrame.Angles(r(-n.ankle * liftLeft), 0, 0),
		RightAnkle = CFrame.Angles(r(-n.ankle * liftRight), 0, 0),
		-- PASS 201: THE ARM JOINT'S AXES. The drop was written about X and the swing about Z, the wrong way round
		-- for the stock rig: a drop about X swings the arm forward until it points at the camera and the body reads
		-- as a T-pose with no hands. The drop is a roll about Z, mirrored per side, and the walk swing is a pitch
		-- about X.
		LeftShoulder = CFrame.Angles(r(n.swing * armSwing), 0, r(n.drop)),
		RightShoulder = CFrame.Angles(r(n.swing * armSwing), 0, r(-n.drop)),
		LeftElbow = CFrame.Angles(r(n.elbow), 0, 0),
		RightElbow = CFrame.Angles(r(n.elbow), 0, 0),
	}
end

-- PASS 197: EIGHT DIRECTIONS, ONE TABLE. A heading gives the legs and the arms their own phase, so a strafe
-- crosses the legs and leads with the arms differently from a forward step. `hip` and `shoulder` are phase
-- offsets in stride turns (1.0 is one whole stride), and `swing` scales the shoulder swing.
MoveClip.DIRECTIONS = {
	forward = { hip = 0.00, shoulder = 0.00, swing = 1.00 },
	forwardLeft = { hip = 0.06, shoulder = -0.06, swing = 0.90 },
	left = { hip = 0.12, shoulder = -0.12, swing = 0.75 },
	backLeft = { hip = 0.18, shoulder = -0.18, swing = 0.55 },
	back = { hip = 0.25, shoulder = -0.25, swing = 0.40 },
	backRight = { hip = 0.18, shoulder = 0.18, swing = 0.55 },
	right = { hip = 0.12, shoulder = 0.12, swing = 0.75 },
	forwardRight = { hip = 0.06, shoulder = 0.06, swing = 0.90 },
}
MoveClip.DIRECTION_ORDER = { "forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight" }

-- The heading name from the SIGNED angle in degrees between the way the stick points and the camera's flat
-- forward. A positive angle is a turn to the left, a negative angle to the right, so a right strafe reads
-- `right` and not `left`: measured with the absolute angle only, right, back-right and forward-right all fell on
-- their left-hand names.
function MoveClip.directionFor(angleDegrees: number): string
	local index = (math.floor(angleDegrees / 45 + 0.5) % 8) + 1
	return MoveClip.DIRECTION_ORDER[index]
end

return MoveClip
