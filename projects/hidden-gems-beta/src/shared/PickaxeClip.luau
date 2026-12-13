--!nonstrict
-- ReplicatedStorage/Shared/PickaxeClip
-- The pickaxe swing as one clip: five keys at 30 fps, 33 frames = 1.10 s, the four phases the owner asked for.
--
--   frame 0   the idle pose, the hand at rest
--   frame 6   the chamber: the pick cocked up and behind the head, the elbow folded, the waist turned away
--   frame 12  the contact, 35% of the swing: 6 wind-up frames plus 6 strike frames. The pick meets the seam
--             here, once.
--   frame 20  the follow-through: 8 frames past the contact, the pick still down and a little lower
--   frame 33  the recover: 13 frames back to the idle pose
--
-- PASS 166: RETIMED TO THE OWNER'S CLIP.
--   The owner read his own swing clip: 681 frames at 30 fps, one segment 1.03 s and another 0.83 s, so about
--   one second. Ours was only two thirds of that - we were running his clip too short at 0.6667 s,
--   which is why the swing read quick and weightless. The swing is now **1.10 s = 33 frames** at 30 fps, the
--   contact stays at the same 35% share (frame 12 = 0.4000 s), and the follow starts on frame 20 (0.6667 s).
--   The contact beat and the four phases stay; only the times changed.
--
-- ONE JOINT CANNOT DO BOTH HALVES (pass 157)
--   Measured: the shoulder's pitch alone runs up-and-forward against down-and-back, so no single number on it can
--   put the blade high behind the head at the chamber and forward and low at the contact. The clip therefore
--   drives the shoulder on two axes - pitch and roll - and adds elbow fold and waist twist on top, which is what a
--   person's arm does. All four are measured numbers, not guessed (pass 158, see docs/PICKAXE-SWING-BLOCKER.md).
--
-- WHO PLAYS IT (pass 159)
--   The rig's limb joints are `AnimationConstraint`s with `IsKinematic = true`, so a script write to their
--   `Transform` is thrown away and a keyframe sequence loads at 0 seconds. `Shared/PickaxeMotorChain` adds a
--   `Motor6D` beside each constraint for the length of a swing and drives these keys through it; the constraint
--   keeps the walk and the idle. This file stays pure numbers, so a test and the log read the same values.

local PickaxeClip = {}

PickaxeClip.FPS = 30
PickaxeClip.FRAME = 1 / 30
PickaxeClip.CLIP_ID = 74454413073147 -- the uploaded Animation asset (Approved 13 Dec 2026)
PickaxeClip.PRIORITY = Enum.AnimationPriority.Action2
PickaxeClip.NAME = "HG Pickaxe Swing"

-- the four phases in frames, in the order they run
PickaxeClip.PHASES = {
	{ name = "windup", frames = 6, first = 1, last = 6 },
	{ name = "strike", frames = 6, first = 7, last = 12 },
	{ name = "follow", frames = 8, first = 13, last = 20 },
	{ name = "recover", frames = 13, first = 21, last = 33 },
}
PickaxeClip.WINDUP_FRAMES = 6
PickaxeClip.STRIKE_FRAMES = 6
PickaxeClip.FOLLOW_FRAMES = 8
PickaxeClip.RECOVER_FRAMES = 13
PickaxeClip.CONTACT_FRAME = 12 -- 6 wind-up + 6 strike, 35% of 33 frames
PickaxeClip.CONTACT_TIME = 12 / 30 -- 0.4000 s
PickaxeClip.FOLLOW_FRAME = 20 -- 0.6667 s, where the follow-through starts
PickaxeClip.FOLLOW_TIME = 20 / 30
PickaxeClip.LENGTH_FRAMES = 33
PickaxeClip.LENGTH = 33 / 30 -- 1.10 s

-- The joints the clip moves, by the name they carry in this place's R15 rigs, and the part each one parents.
PickaxeClip.JOINTS = {
	{ joint = "RightShoulder", part = "RightUpperArm" },
	{ joint = "RightElbow", part = "RightLowerArm" },
	{ joint = "Waist", part = "UpperTorso" },
}

-- One row per key: frame, and the angle of each joint in degrees.
-- `RightShoulder` is pitch (forward and back), `RightShoulderRoll` is roll (the arm's line across the body),
-- `RightElbow` is the fold, and `Waist` is the twist about the vertical.
--
-- Measured in Play on pass 158 through the motor chain, blade = the wide head of the pickaxe, `ahead` = dot with
-- the root's LookVector, `up` = over the root:
--   chamber 60 / 0 / -45 / 0    ->  blade +0.34 ahead, +2.55 up  (above the shoulder, over the head)
--   contact -30 / -40 / -45 / 30 ->  blade +1.43 ahead, -0.82 up  (in front, below the chest)
--   follow  -30 / 0 / -90 / 30   ->  blade +1.00 ahead, -1.38 up  (further down, just past the contact)
-- The pass-156 keys (74 / -84 / -92) read chamber -1.54 ahead, -0.32 up; contact +1.40 ahead, +0.41 up: a low
-- chop that never went up, measured the same way.
PickaxeClip.KEYS = {
	{ frame = 0, RightShoulder = 0, RightShoulderRoll = 0, RightElbow = 0, Waist = 0 },
	{ frame = 6, RightShoulder = 60, RightShoulderRoll = 0, RightElbow = -45, Waist = 0 },
	{ frame = 12, RightShoulder = -30, RightShoulderRoll = -40, RightElbow = -45, Waist = 30 },
	{ frame = 20, RightShoulder = -30, RightShoulderRoll = 0, RightElbow = -90, Waist = 30 },
	{ frame = 33, RightShoulder = 0, RightShoulderRoll = 0, RightElbow = 0, Waist = 0 },
}

local function shoulderFrame(pitch: number, roll: number): CFrame
	return CFrame.Angles(math.rad(pitch), 0, 0) * CFrame.Angles(0, 0, math.rad(roll))
end

local function elbowFrame(fold: number): CFrame
	return CFrame.Angles(math.rad(fold), 0, 0)
end

local function waistFrame(twist: number): CFrame
	return CFrame.Angles(0, math.rad(twist), 0)
end

-- The pose of one key, as a table of joint -> CFrame.
function PickaxeClip.poseAt(index: number)
	local key = PickaxeClip.KEYS[index]
	local out = {}
	out.RightShoulder = shoulderFrame(key.RightShoulder or 0, key.RightShoulderRoll or 0)
	out.RightElbow = elbowFrame(key.RightElbow or 0)
	out.Waist = waistFrame(key.Waist or 0)
	return out
end

-- The pose at a moment of the clip, written into `out` so the swing loop allocates nothing per frame.
function PickaxeClip.sampleInto(time: number, out)
	local t = math.clamp(time, 0, PickaxeClip.LENGTH)
	local keys = PickaxeClip.KEYS
	if t <= keys[1].frame / PickaxeClip.FPS then
		local first = keys[1]
		out.RightShoulder = shoulderFrame(first.RightShoulder or 0, first.RightShoulderRoll or 0)
		out.RightElbow = elbowFrame(first.RightElbow or 0)
		out.Waist = waistFrame(first.Waist or 0)
		return out
	end
	for i = 1, #keys - 1 do
		local a = keys[i]
		local b = keys[i + 1]
		local ta = a.frame / PickaxeClip.FPS
		local tb = b.frame / PickaxeClip.FPS
		if t >= ta and t <= tb then
			local span = tb - ta
			local k = if span > 0 then (t - ta) / span else 1
			k = k * k * (3 - 2 * k) -- smoothstep, the easing the clip's keys carry
			local function blend(field: string): number
				local from = a[field] or 0
				local to = b[field] or 0
				return from + (to - from) * k
			end
			out.RightShoulder = shoulderFrame(blend("RightShoulder"), blend("RightShoulderRoll"))
			out.RightElbow = elbowFrame(blend("RightElbow"))
			out.Waist = waistFrame(blend("Waist"))
			return out
		end
	end
	local last = keys[#keys]
	out.RightShoulder = shoulderFrame(last.RightShoulder or 0, last.RightShoulderRoll or 0)
	out.RightElbow = elbowFrame(last.RightElbow or 0)
	out.Waist = waistFrame(last.Waist or 0)
	return out
end

-- The pose at a moment of the clip. Pure: no instances, so a test and the log read the same numbers.
function PickaxeClip.sample(time: number)
	return PickaxeClip.sampleInto(time, {})
end

-- The frame table in one line, for the board and the log.
function PickaxeClip.describe(): string
	return string.format("%s: %d frames at %d fps (%.4f s), windup %d, strike %d (contact frame %d at %.4f s), follow-through %d, recover %d",
		PickaxeClip.NAME, PickaxeClip.LENGTH_FRAMES, PickaxeClip.FPS, PickaxeClip.LENGTH,
		PickaxeClip.WINDUP_FRAMES, PickaxeClip.STRIKE_FRAMES, PickaxeClip.CONTACT_FRAME,
		PickaxeClip.CONTACT_TIME, PickaxeClip.FOLLOW_FRAMES, PickaxeClip.RECOVER_FRAMES)
end

return PickaxeClip
