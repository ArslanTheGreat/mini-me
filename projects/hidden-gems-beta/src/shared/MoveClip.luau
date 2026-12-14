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
	idle = { lean = 0, hip = 0, knee = 0, ankle = 0, swing = 0, elbow = 17, drop = 86, bounce = 0.03, flight = 0, breath = true },
	walk = { lean = 4, hip = 14, knee = 18, ankle = 6, swing = 18, elbow = 70, drop = 58, bounce = 0.10, flight = 0 },
	run = { lean = 10, hip = 34, knee = 55, ankle = 10, swing = 32, elbow = 70, drop = 58, bounce = 0.17, flight = 0.30 },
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
function MoveClip.pose(name: string, p: number)
	local n = MoveClip.NUMBERS[name]
	if not n then
		return nil
	end
	local tau = math.pi * 2
	local s = math.sin(tau * p)
	local c = math.cos(tau * p)
	local liftLeft = math.max(0, math.sin(tau * p - math.pi / 2))
	local liftRight = math.max(0, math.sin(tau * p + math.pi / 2))
	local r = math.rad
	local height = n.bounce * math.abs(c) + n.flight * math.abs(c)
	if n.breath then
		-- one smooth rise and fall per cycle, not one per half cycle
		height = n.bounce * (0.5 - 0.5 * c)
	end

	return {
		Root = CFrame.new(0, height, 0) * CFrame.Angles(r(n.lean), 0, 0),
		Neck = CFrame.Angles(r(-n.lean), 0, 0),
		LeftHip = CFrame.Angles(r(-n.hip * s), 0, 0),
		RightHip = CFrame.Angles(r(n.hip * s), 0, 0),
		LeftKnee = CFrame.Angles(r(n.knee * liftLeft), 0, 0),
		RightKnee = CFrame.Angles(r(n.knee * liftRight), 0, 0),
		LeftAnkle = CFrame.Angles(r(-n.ankle * liftLeft), 0, 0),
		RightAnkle = CFrame.Angles(r(-n.ankle * liftRight), 0, 0),
		LeftShoulder = CFrame.Angles(r(-n.drop), 0, r(n.swing * s)),
		RightShoulder = CFrame.Angles(r(-n.drop), 0, r(n.swing * s)),
		LeftElbow = CFrame.Angles(r(n.elbow), 0, 0),
		RightElbow = CFrame.Angles(r(n.elbow), 0, 0),
	}
end

return MoveClip
