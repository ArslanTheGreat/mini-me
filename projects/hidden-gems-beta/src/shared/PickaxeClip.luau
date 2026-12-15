--!nonstrict
-- ReplicatedStorage/Shared/PickaxeClip
-- The pickaxe swing as one clip: five keys at 30 fps, 20 frames = 0.667 s, the four phases the owner asked for.
--
--   frame 0   the idle pose, the hand at rest
--   frame 4   the chamber: the pick cocked up and behind the head, the elbow folded, the waist turned away
--   frame 7   the contact, 35% of the swing: 4 wind-up frames plus 3 strike frames. The pick meets the seam
--             here, once.
--   frame 12  the follow-through: 5 frames past the contact, the pick still down and a little lower
--   frame 20  the recover: 8 frames back to the idle pose
--
-- PASS 167: THE OWNER'S SPEC IS BACK.
--   Pass 166 stretched this clip by thirteen frames from his video. The owner then repeated his own spec in
--   his own words: **20 frames at 30 fps, contact on frame 7 (0.2333 s)**, so the retime came out. This file
--   owns the frame count: the Blender table and the export are checked against it, never the other way round.
--   The stretched numbers live on only in `docs/SWING-RETIME.md`, which is the record of the change.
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
	{ name = "windup", frames = 4, first = 1, last = 4 },
	{ name = "strike", frames = 3, first = 5, last = 7 },
	{ name = "follow", frames = 5, first = 8, last = 12 },
	{ name = "recover", frames = 8, first = 13, last = 20 },
}
PickaxeClip.WINDUP_FRAMES = 4
PickaxeClip.STRIKE_FRAMES = 3
PickaxeClip.FOLLOW_FRAMES = 5
PickaxeClip.RECOVER_FRAMES = 8
PickaxeClip.CONTACT_FRAME = 7 -- 4 wind-up + 3 strike, 35% of 20 frames
PickaxeClip.CONTACT_TIME = 7 / 30 -- 0.2333 s
PickaxeClip.FOLLOW_FRAME = 12 -- 0.4000 s, where the follow-through starts
PickaxeClip.FOLLOW_TIME = 12 / 30
PickaxeClip.LENGTH_FRAMES = 20
PickaxeClip.LENGTH = 20 / 30 -- 0.6667 s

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
	{ frame = 4, RightShoulder = 60, RightShoulderRoll = 0, RightElbow = -45, Waist = 0 },
	{ frame = 7, RightShoulder = -30, RightShoulderRoll = -40, RightElbow = -45, Waist = 30 },
	{ frame = 12, RightShoulder = -30, RightShoulderRoll = 0, RightElbow = -65, Waist = 30 },
	{ frame = 20, RightShoulder = 0, RightShoulderRoll = 0, RightElbow = 0, Waist = 0 },
}

-- PASS 290: THE R6 ROUTE. R6 has no elbow and no waist joint. Its joints are `RootJoint`, `Neck`,
-- `Left Shoulder`, `Right Shoulder`, `Left Hip`, `Right Hip`. So the elbow fold has no joint of its own and is
-- added to the shoulder's pitch, and the waist goes on `RootJoint` as a small pitch, capped at 8 degrees so the
-- body does not duck.
PickaxeClip.ROOT_CAP_DEG = 8
-- PASS 292: the shoulder is capped at -95 degrees. The old frame-12 key asked for -120, which the rig cannot
-- trace: the blade came back up and the return swung past the contact. The frame-12 elbow is re-solved to -65 so
-- the total pitch is -95, and every frame is clamped to the cap.
PickaxeClip.PITCH_CAP_DEG = 95
PickaxeClip.R6_SHOULDER = "Right Shoulder"
PickaxeClip.R6_ROOT = "RootJoint"

-- The R6 pose at a moment of the clip: one pitch and one roll for the shoulder, one pitch for the root.
-- `pitch` is the shoulder's own pitch plus the elbow fold; `shoulder` and `elbow` are kept apart so the table can
-- show what was folded in.
function PickaxeClip.sampleR6(time: number)
	local t = math.clamp(time, 0, PickaxeClip.LENGTH)
	local keys = PickaxeClip.KEYS
	local frame = t * PickaxeClip.FPS
	local function row(k)
		return {
			pitch = math.clamp((k.RightShoulder or 0) + (k.RightElbow or 0), -PickaxeClip.PITCH_CAP_DEG, PickaxeClip.PITCH_CAP_DEG),
			roll = k.RightShoulderRoll or 0,
			rootPitch = math.clamp(k.Waist or 0, -PickaxeClip.ROOT_CAP_DEG, PickaxeClip.ROOT_CAP_DEG),
			shoulder = k.RightShoulder or 0,
			elbow = k.RightElbow or 0,
			waist = k.Waist or 0,
		}
	end
	local out
	if frame <= keys[1].frame then
		out = row(keys[1])
	elseif frame >= keys[#keys].frame then
		out = row(keys[#keys])
	else
		for i = 1, #keys - 1 do
			local a = keys[i]
			local b = keys[i + 1]
			if frame >= a.frame and frame <= b.frame then
				local span = b.frame - a.frame
				local k = if span > 0 then (frame - a.frame) / span else 1
				k = k * k * (3 - 2 * k)
				local ra = row(a)
				local rb = row(b)
				out = {
					pitch = ra.pitch + (rb.pitch - ra.pitch) * k,
					roll = ra.roll + (rb.roll - ra.roll) * k,
					rootPitch = ra.rootPitch + (rb.rootPitch - ra.rootPitch) * k,
					shoulder = ra.shoulder + (rb.shoulder - ra.shoulder) * k,
					elbow = ra.elbow + (rb.elbow - ra.elbow) * k,
					waist = ra.waist + (rb.waist - ra.waist) * k,
				}
				break
			end
		end
	end
	out.frame = frame
	return out
end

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
