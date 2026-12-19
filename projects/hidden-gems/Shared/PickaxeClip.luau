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
-- WHO PLAYS IT
--   The stock R6 rig has `Right Arm` on the `Right Shoulder` Motor6D under the Torso, and `RootJoint`
--   on the HumanoidRootPart. `Shared/PickaxeSwing.playR6` drives these keys on those R6 joints; this file
--   stays pure numbers, so a test and the log read the same values.
--
-- CLIP 8860: SHORT, LOW, FORWARD CHOP (pass 330)
--   The owner's clip 8860 and `plans/CLIP-SPEC-v2.md` section 4 want shoulder pitch +60 at the chamber
--   (frame 4), -30 at contact (frame 7) and -30 at the follow-through (frame 12), with roll -40 at
--   contact. The R6 shoulder now takes `RightShoulder` as its pitch directly: the old sampler added the
--   elbow fold, so the same clip keys read +15 / -75 / -95 on the shoulder C0. The elbow stays in the
--   keys because the Blender table and the clip spec carry it; R6 has no elbow joint.
--
-- CLIP 8860 ELBOW, WRIST AND TORSO TWIST (pass 332)
--   `plans/CLIP-SPEC-v2.md` section 4 rows 4 / 7 / 12 carry elbow -45 / -45 / -65, wrist -15 / +10 / +16
--   and torso twist 0 / +30 / +30 (0 at rows 0 and 20). The R6 route keeps the shoulder pitch +60 / -30 / -30
--   and roll 0 / -40 / 0 untouched, carries the clip's elbow, wrist and twist in the same sample, and puts
--   the torso twist on `RootJoint` as yaw beside the capped pitch. Stock R6 has no elbow or wrist joint, so
--   those two ride in the sample and the proof attributes only; they do not bend a joint.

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

-- PASS 332: the clip 8860 wrist column (`plans/CLIP-SPEC-v2.md` section 4: row 4 -15, row 7 +10, row 12 +16,
-- rows 0 and 20 0). The live KEYS rows stay four-field so the clip-spec pins stay exact; the R6 route reads
-- the wrist here and smoothsteps it with the other fields.
PickaxeClip.WRIST_DEG = {
	[0] = 0,
	[4] = -15,
	[7] = 10,
	[9] = 10,
	[12] = 16,
	[15] = 8,
	[20] = 0,
}

-- ONE HIT PER CLICK: THE THREE-SWING PATTERN.
-- One click plays one complete 20-frame swing at 30 fps with contact on frame 7: the chamber, the contact, the
-- follow-through, then back to rest. Nothing chains from one click into a second hit.
-- Clicks repeat three angles in order, then start again at straight down:
--   click 1  straight down   a forward chop with the clip 8860 contact roll -40
--   click 2  left diagonal   the same chop with a roll to the character's left
--   click 3  right diagonal  the same chop with the opposite roll to the right
--   click 4  straight down   the pattern wraps back to stage 1
-- Every swing has the same weight and timing: 20 frames, contact 7, hold 7..9, follow 12, settle 15, rest 20.
-- The 2-frame contact hold lets the hit read before the follow-through. The settle key at frame 15
-- lifts the pick a little before the last 5 frames return to the shoulder rest, so the arm does not snap.
-- The pattern advances once per click and resets to straight down after the third click, after
-- PATTERN_RESET_SECONDS (1.0 s) with no click, and on respawn or re-equip (`patternReset`).
-- The tier gap from the cadence work stays in PickaxeLadder and the server cooldown; the clip itself stays
-- 20 frames with contact on frame 7.
PickaxeClip.PATTERN_COUNT = 3
PickaxeClip.PATTERN_SWING_FRAMES = 20
PickaxeClip.CONTACT_HOLD_FRAMES = 2
PickaxeClip.HOLD_FRAME = 9
PickaxeClip.SETTLE_FRAME = 15
PickaxeClip.PATTERN_HOLD_FRAMES = { 2, 2, 2 }
PickaxeClip.PATTERN_TOTAL_FRAMES = 20
PickaxeClip.PATTERN_TOTAL_SECONDS = 20 / 30
PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }
PickaxeClip.PATTERN_FOLLOW_FRAMES = { 12, 12, 12 }
PickaxeClip.PATTERN_NEXT = { 2, 3, 1 } -- next stage after click 1, 2, 3; click 4 is straight down again
PickaxeClip.PATTERN_RESET_SECONDS = 1.0

-- The pose rows for the three pattern swings. A helper keeps the base `KEYS` block above as the spec clip
-- (and the row scan in the clip-spec tests reading only the base clip); the pattern rows carry the same
-- four joint fields.
local function strikeKey(frame: number, shoulder: number, roll: number, elbow: number, waist: number)
	return { frame = frame, RightShoulder = shoulder, RightShoulderRoll = roll, RightElbow = elbow, Waist = waist }
end

PickaxeClip.STRIKES = {
	{
		stage = 1,
		id = "down",
		name = "straight down",
		frames = PickaxeClip.PATTERN_SWING_FRAMES,
		holdFrames = PickaxeClip.CONTACT_HOLD_FRAMES,
		holdFrame = PickaxeClip.HOLD_FRAME,
		settleFrame = PickaxeClip.SETTLE_FRAME,
		totalFrames = PickaxeClip.PATTERN_TOTAL_FRAMES,
		contactFrame = 7,
		contactTime = 7 / PickaxeClip.FPS,
		followFrame = 12,
		followTime = 12 / PickaxeClip.FPS,
		keys = {
			strikeKey(0, 0, 0, 0, 0),
			strikeKey(4, 60, 0, -45, 0),
			strikeKey(7, -30, -40, -45, 30),
			strikeKey(9, -30, -40, -45, 30),
			strikeKey(12, -30, 0, -65, 30),
			strikeKey(15, -18, 0, -35, 18),
			strikeKey(20, 0, 0, 0, 0),
		},
	},
	{
		stage = 2,
		id = "left",
		name = "left diagonal",
		frames = PickaxeClip.PATTERN_SWING_FRAMES,
		holdFrames = PickaxeClip.CONTACT_HOLD_FRAMES,
		holdFrame = PickaxeClip.HOLD_FRAME,
		settleFrame = PickaxeClip.SETTLE_FRAME,
		totalFrames = PickaxeClip.PATTERN_TOTAL_FRAMES,
		contactFrame = 7,
		contactTime = 7 / PickaxeClip.FPS,
		followFrame = 12,
		followTime = 12 / PickaxeClip.FPS,
		keys = {
			strikeKey(0, 0, 0, 0, 0),
			strikeKey(4, 60, -25, -45, 0),
			strikeKey(7, -30, 55, -45, 30),
			strikeKey(9, -30, 55, -45, 30),
			strikeKey(12, -30, 30, -65, 30),
			strikeKey(15, -18, 18, -35, 18),
			strikeKey(20, 0, 0, 0, 0),
		},
	},
	{
		stage = 3,
		id = "right",
		name = "right diagonal",
		frames = PickaxeClip.PATTERN_SWING_FRAMES,
		holdFrames = PickaxeClip.CONTACT_HOLD_FRAMES,
		holdFrame = PickaxeClip.HOLD_FRAME,
		settleFrame = PickaxeClip.SETTLE_FRAME,
		totalFrames = PickaxeClip.PATTERN_TOTAL_FRAMES,
		contactFrame = 7,
		contactTime = 7 / PickaxeClip.FPS,
		followFrame = 12,
		followTime = 12 / PickaxeClip.FPS,
		keys = {
			strikeKey(0, 0, 0, 0, 0),
			strikeKey(4, 60, 25, -45, 0),
			strikeKey(7, -30, -55, -45, 30),
			strikeKey(9, -30, -55, -45, 30),
			strikeKey(12, -30, -30, -65, 30),
			strikeKey(15, -18, -18, -35, 18),
			strikeKey(20, 0, 0, 0, 0),
		},
	},
}

-- PASS 290: THE R6 ROUTE. R6 has no elbow, wrist or waist joint. Its joints are `RootJoint`, `Neck`,
-- `Left Shoulder`, `Right Shoulder`, `Left Hip`, `Right Hip`. The shoulder C0 takes the clip's shoulder
-- pitch (+60 chamber, -30 contact, -30 follow) and roll, `RootJoint` takes the waist as a small pitch
-- capped at 8 degrees so the body does not duck, and PASS 332 adds the clip's torso twist on `RootJoint`
-- as yaw plus the clip's elbow and wrist in the R6 sample.
PickaxeClip.ROOT_CAP_DEG = 8
-- PASS 292: the shoulder is capped at 95 degrees. The old frame-12 key asked for -120, which the rig cannot
-- trace: the blade came back up and the return swung past the contact. PASS 330: the R6 shoulder pitch is the
-- clip's own `RightShoulder` angle (+60 / -30 / -30) and is clamped to the cap.
PickaxeClip.PITCH_CAP_DEG = 95
PickaxeClip.R6_SHOULDER = "Right Shoulder"
PickaxeClip.R6_ROOT = "RootJoint"

-- The R6 pose at a moment of the clip: one pitch and one roll for the shoulder, one pitch and one twist
-- for the root, and the clip's elbow, wrist and torso twist carried in the same sample.
-- `pitch` is the clip's shoulder pitch itself, clamped to the cap; the elbow fold is not added on R6, because
-- the Studio Play proof read that sum as +15 / -75 / -95 on the shoulder C0 where clip 8860 wants +60 / -30 / -30.
-- PASS 332: `twist` is the clip's torso twist (`Waist`), applied on `RootJoint` as yaw beside the capped
-- pitch; `wrist` comes from `WRIST_DEG`. `elbow`, `wrist` and `twist` follow the clip in the sample.
local function wristOf(key)
	-- Pass 47 round 11: a non-table WRIST_DEG or key must not be indexed.
	if type(PickaxeClip.WRIST_DEG) ~= "table" or type(key) ~= "table" then
		return 0
	end
	if type(key.frame) ~= "number" then
		return 0
	end
	return PickaxeClip.WRIST_DEG[key.frame] or 0
end

local function sampleR6Keys(keys, time: number)
	-- Pass 29 round 8: a non-number, non-string time must not be passed to tonumber.
	if type(time) ~= "number" and type(time) ~= "string" then
		time = 0
	end
	-- Pass 8 round 1: a nil or NaN time must not leave `out` nil and crash at `out.frame`.
	local t = tonumber(time)
	if not t or t ~= t then
		t = 0
	end
	-- Pass 53 round 05: malformed clip constants must not poison the R6 sample.
	if type(PickaxeClip.LENGTH) ~= "number" or PickaxeClip.LENGTH ~= PickaxeClip.LENGTH or PickaxeClip.LENGTH <= 0 or math.abs(PickaxeClip.LENGTH) == math.huge then
		PickaxeClip.LENGTH = 20 / 30
	end
	if type(PickaxeClip.FPS) ~= "number" or PickaxeClip.FPS ~= PickaxeClip.FPS or PickaxeClip.FPS <= 0 or math.abs(PickaxeClip.FPS) == math.huge then
		PickaxeClip.FPS = 30
	end
	if type(PickaxeClip.PITCH_CAP_DEG) ~= "number" or PickaxeClip.PITCH_CAP_DEG ~= PickaxeClip.PITCH_CAP_DEG or PickaxeClip.PITCH_CAP_DEG <= 0 or math.abs(PickaxeClip.PITCH_CAP_DEG) == math.huge then
		PickaxeClip.PITCH_CAP_DEG = 95
	end
	if type(PickaxeClip.ROOT_CAP_DEG) ~= "number" or PickaxeClip.ROOT_CAP_DEG ~= PickaxeClip.ROOT_CAP_DEG or PickaxeClip.ROOT_CAP_DEG <= 0 or math.abs(PickaxeClip.ROOT_CAP_DEG) == math.huge then
		PickaxeClip.ROOT_CAP_DEG = 8
	end
	t = math.clamp(t, 0, PickaxeClip.LENGTH)
	local frame = t * PickaxeClip.FPS
	-- Pass 53 round 04: malformed key rows must not be read for frame or angles.
	if type(keys) ~= "table" or #keys < 1 then
		return { ["frame"] = 0, pitch = 0, roll = 0, rootPitch = 0, twist = 0, shoulder = 0, elbow = 0, wrist = 0, waist = 0 }
	end
	for _, key in ipairs(keys) do
		if type(key) ~= "table" or type(key.frame) ~= "number" or key.frame ~= key.frame or math.abs(key.frame) == math.huge then
			return { ["frame"] = 0, pitch = 0, roll = 0, rootPitch = 0, twist = 0, shoulder = 0, elbow = 0, wrist = 0, waist = 0 }
		end
	end
	-- Pass 21 round 3: a corrupted key angle must not error math.clamp or poison the sample.
	local function angle(value)
		-- Pass 31 round 13: a non-number, non-string key angle must not be passed to tonumber.
		if type(value) ~= "number" and type(value) ~= "string" then
			value = 0
		end
		local n = tonumber(value)
		if not n or n ~= n or math.abs(n) == math.huge then
			return 0
		end
		return n
	end
	local function row(k)
		local out = {
			pitch = math.clamp(angle(k.RightShoulder), -PickaxeClip.PITCH_CAP_DEG, PickaxeClip.PITCH_CAP_DEG),
			roll = angle(k.RightShoulderRoll),
			rootPitch = math.clamp(angle(k.Waist), -PickaxeClip.ROOT_CAP_DEG, PickaxeClip.ROOT_CAP_DEG),
			twist = angle(k.Waist),
			shoulder = angle(k.RightShoulder),
			elbow = angle(k.RightElbow),
			wrist = wristOf(k),
			waist = angle(k.Waist),
		}
		-- Pass 24 round 3: a non-finite wrist angle from WRIST_DEG must read as 0, not NaN.
		out.wrist = angle(out.wrist)
		return out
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
					twist = ra.twist + (rb.twist - ra.twist) * k,
					shoulder = ra.shoulder + (rb.shoulder - ra.shoulder) * k,
					elbow = ra.elbow + (rb.elbow - ra.elbow) * k,
					wrist = ra.wrist + (rb.wrist - ra.wrist) * k,
					waist = ra.waist + (rb.waist - ra.waist) * k,
				}
				break
			end
		end
	end
	out.frame = frame
	return out
end

function PickaxeClip.sampleR6(time: number)
	-- Pass 47 round 08: a non-table or empty KEYS must not be counted or indexed.
	if type(PickaxeClip.KEYS) ~= "table" or #PickaxeClip.KEYS < 1 then
		return { ["frame"] = 0, pitch = 0, roll = 0, rootPitch = 0, twist = 0, shoulder = 0, elbow = 0, wrist = 0, waist = 0 }
	end
	return sampleR6Keys(PickaxeClip.KEYS, time)
end

-- The same R6 sample for one of the three pattern swings: 1 straight down, 2 left diagonal, 3 right diagonal.
function PickaxeClip.sampleStrikeR6(stage: number, time: number)
	local row = PickaxeClip.strike(stage)
	-- Pass 47 round 09: a missing strike row or key list must not be sampled.
	if type(row) ~= "table" or type(row.keys) ~= "table" or #row.keys < 1 then
		return { ["frame"] = 0, pitch = 0, roll = 0, rootPitch = 0, twist = 0, shoulder = 0, elbow = 0, wrist = 0, waist = 0 }
	end
	return sampleR6Keys(row.keys, time)
end


-- The frame table in one line, for the board and the log.
function PickaxeClip.describe(): string
	-- Pass 53 round 01: malformed clip constants must not reach the describe format.
	if type(PickaxeClip.NAME) ~= "string" then
		PickaxeClip.NAME = "HG Pickaxe Swing"
	end
	local descDefaults = { FPS = 30, LENGTH_FRAMES = 20, WINDUP_FRAMES = 4, STRIKE_FRAMES = 3, CONTACT_FRAME = 7, FOLLOW_FRAMES = 5, RECOVER_FRAMES = 8 }
	for key, fallback in pairs(descDefaults) do
		local v = PickaxeClip[key]
		if type(v) ~= "number" or v ~= v or math.abs(v) == math.huge or v <= 0 then
			PickaxeClip[key] = fallback
		end
	end
	if type(PickaxeClip.LENGTH) ~= "number" or PickaxeClip.LENGTH ~= PickaxeClip.LENGTH or math.abs(PickaxeClip.LENGTH) == math.huge or PickaxeClip.LENGTH <= 0 then
		PickaxeClip.LENGTH = 20 / 30
	end
	if type(PickaxeClip.CONTACT_TIME) ~= "number" or PickaxeClip.CONTACT_TIME ~= PickaxeClip.CONTACT_TIME or math.abs(PickaxeClip.CONTACT_TIME) == math.huge or PickaxeClip.CONTACT_TIME <= 0 then
		PickaxeClip.CONTACT_TIME = 7 / 30
	end
	return string.format("%s: %d frames at %d fps (%.4f s), windup %d, strike %d (contact frame %d at %.4f s), follow-through %d, recover %d",
		PickaxeClip.NAME, PickaxeClip.LENGTH_FRAMES, PickaxeClip.FPS, PickaxeClip.LENGTH,
		PickaxeClip.WINDUP_FRAMES, PickaxeClip.STRIKE_FRAMES, PickaxeClip.CONTACT_FRAME,
		PickaxeClip.CONTACT_TIME, PickaxeClip.FOLLOW_FRAMES, PickaxeClip.RECOVER_FRAMES)
end

-- The three pattern swings, normalised to 1..3. Stage 0 or no stage is straight down.
local function normalizeStage(stage): number
	-- Pass 29 round 7: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	-- Pass 8 round 3: NaN is truthy in Luau, so `tonumber(stage) or 1` let it through.
	local n = tonumber(stage)
	if not n or not (n >= 1) then
		n = 1
	end
	-- Pass 23 round 6: an infinite stage must read as straight down, not the last pattern swing.
	if n == math.huge then
		n = 1
	end
	-- Pass 47 round 12: a non-table or empty STRIKES must not be counted.
	if type(PickaxeClip.STRIKES) ~= "table" or #PickaxeClip.STRIKES < 1 then
		return 1
	end
	return math.clamp(math.floor(n), 1, #PickaxeClip.STRIKES)
end

function PickaxeClip.strike(stage: number)
	local n = normalizeStage(stage)
	-- Pass 52 round 06: a non-table strike row must not be returned to callers.
	local row = PickaxeClip.STRIKES[n]
	if type(row) ~= "table" then
		return nil, n
	end
	return PickaxeClip.STRIKES[n], n
end

-- The next stage after `stage`: 1 -> 2 -> 3 -> 1, so the fourth click is straight down again.
function PickaxeClip.nextStage(stage: number)
	local n = normalizeStage(stage)
	-- Pass 47 round 10: a non-table PATTERN_NEXT must not be indexed.
	if type(PickaxeClip.PATTERN_NEXT) ~= "table" then
		return 1
	end
	local nextStage = PickaxeClip.PATTERN_NEXT[n]
	if type(nextStage) ~= "number" or nextStage < 1 then
		return 1
	end
	-- Pass 49 round 07: a NaN or infinite next stage must fall back to straight down.
	if nextStage ~= nextStage or math.abs(nextStage) == math.huge then
		return 1
	end
	return PickaxeClip.PATTERN_NEXT[n]
end

function PickaxeClip.contactFramesText(): string
	-- Pass 49 round 01: a non-table contact frame list must not be walked with ipairs.
	if type(PickaxeClip.PATTERN_CONTACT_FRAMES) ~= "table" then
		return ""
	end
	local parts = {}
	for i, frame in ipairs(PickaxeClip.PATTERN_CONTACT_FRAMES) do
		parts[i] = tostring(frame)
	end
	return table.concat(parts, ",")
end

function PickaxeClip.describePattern(): string
	-- Pass 49 round 02: a non-table strike list must not be walked with ipairs.
	if type(PickaxeClip.STRIKES) ~= "table" then
		return "pattern unavailable"
	end
	local parts = {}
	for _, row in ipairs(PickaxeClip.STRIKES) do
		-- Pass 52 round 05: a non-table strike row must not be formatted.
		if type(row) ~= "table" then
			continue
		end
		-- Pass 53 round 02: malformed strike fields must not reach the pattern format.
		local rowNumbers = {
			stage = { 1, true },
			frames = { 20, true },
			contactFrame = { 7, true },
			contactTime = { 7 / 30, false },
			followFrame = { 12, true },
			holdFrames = { 1, true },
		}
		for field, spec in pairs(rowNumbers) do
			local value = row[field]
			if type(row[field]) ~= "number" or row[field] ~= row[field] or math.abs(row[field]) == math.huge or row[field] < 0 then
				row[field] = spec[1]
			elseif spec[2] then
				row[field] = math.floor(value)
			end
		end
		if type(row.name) ~= "string" then
			row.name = "swing"
		end
		parts[#parts + 1] = string.format("%d %s: %d frames, contact %d at %.4f s, follow %d, hold %d",
			row.stage, row.name, row.frames, row.contactFrame, row.contactTime, row.followFrame, row.holdFrames)
	end
	-- Pass 53 round 03: malformed pattern summary fields must not reach the format.
	local summaryDefaults = { PATTERN_COUNT = 3, PATTERN_TOTAL_FRAMES = 20, PATTERN_TOTAL_SECONDS = 20 / 30, PATTERN_RESET_SECONDS = 1.0 }
	for key, fallback in pairs(summaryDefaults) do
		local value = PickaxeClip[key]
		if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge or value <= 0 then
			PickaxeClip[key] = fallback
		end
	end
	return string.format("pattern %d swings, one hit per click, %d frames = %.4f s per swing; %s; contacts %s; order 1->2->3->1; pause reset %.1f s",
		PickaxeClip.PATTERN_COUNT, PickaxeClip.PATTERN_TOTAL_FRAMES, PickaxeClip.PATTERN_TOTAL_SECONDS,
		table.concat(parts, "; "), PickaxeClip.contactFramesText(), PickaxeClip.PATTERN_RESET_SECONDS)
end

-- THE PATTERN INPUT AND TIMING.
-- One tap plays the next swing in the pattern and nothing else: `patternTap` answers "start" with stage 1, 2 or
-- 3, or "ignore" while that swing is still running (no queue, no restart, no second hit).
-- `patternStep` ends the active swing after its 20 frames, counts the completed click, and resets the pattern to
-- straight down after PATTERN_RESET_SECONDS with no click. `patternReset` is the respawn and re-equip reset.
local PATTERN_EPS = 1e-6

function PickaxeClip.newPattern()
	return { nextStage = 1, activeStage = 0, elapsed = 0, idle = 0, loops = 0, resets = 0, lastAction = "idle" }
end

function PickaxeClip.patternReset(state)
	if not state then
		return PickaxeClip.newPattern()
	end
	-- Pass 32 round 03: a non-table state must not be written as a pattern.
	if type(state) ~= "table" then
		return PickaxeClip.newPattern()
	end
	state.nextStage = 1
	state.activeStage = 0
	state.elapsed = 0
	state.idle = 0
	state.loops = 0
	state.resets = 0
	state.lastAction = "reset"
	return state
end

function PickaxeClip.patternTap(state)
	if not state then
		return "ignore", 0
	end
	-- Pass 32 round 01: a non-table state must not be indexed for its stages.
	if type(state) ~= "table" then
		return "ignore", 0
	end
	-- Pass 32 round 04: a non-number, non-string activeStage must not be passed to tonumber.
	if type(state.activeStage) ~= "number" and type(state.activeStage) ~= "string" then
		state.activeStage = 0
	end
	-- Pass 10 round 6: a corrupted activeStage must not report busy or crash the pattern.
	local activeStage = tonumber(state.activeStage)
	if not activeStage or not (activeStage >= 0) or activeStage == math.huge then
		activeStage = 0
	end
	state.activeStage = math.floor(activeStage)
	if state.activeStage ~= 0 then
		-- One click owns one full swing; another tap during it cannot chain, queue or restart a hit.
		state.lastAction = "busy"
		return "ignore", state.activeStage
	end
	-- Pass 37 round 7: a non-number, non-string nextStage must not be passed to tonumber.
	if type(state.nextStage) ~= "number" and type(state.nextStage) ~= "string" then
		state.nextStage = 1
	end
	-- Pass 8 round 4: a corrupted nextStage must not start an invalid stage and crash patternStep.
	local raw = tonumber(state.nextStage)
	if not raw or not (raw >= 1) then
		raw = 1
	end
	-- Pass 26 round 10: an infinite nextStage must read as straight down, not the last swing.
	if raw == math.huge then
		raw = 1
	end
	-- Pass 49 round 03: a non-table or empty STRIKES must not be counted for the clamp.
	if type(PickaxeClip.STRIKES) ~= "table" or #PickaxeClip.STRIKES < 1 then
		return "ignore", 0
	end
	local stage = math.clamp(math.floor(raw), 1, #PickaxeClip.STRIKES)
	state.activeStage = stage
	state.elapsed = 0
	state.idle = 0
	state.nextStage = PickaxeClip.nextStage(stage)
	state.lastAction = "start"
	return "start", stage
end

function PickaxeClip.patternStep(state, dt: number)
	if not state then
		return "idle", 0, 0
	end
	-- Pass 32 round 02: a non-table state must not be indexed for its clocks.
	if type(state) ~= "table" then
		return "idle", 0, 0
	end
	-- Pass 32 round 05: a non-number, non-string dt must not be passed to tonumber.
	if type(dt) ~= "number" and type(dt) ~= "string" then
		dt = 0
	end
	-- Pass 8 round 2: NaN or nil dt must not poison elapsed/idle and stall the pattern.
	local step = tonumber(dt)
	if not step or step ~= step or step < 0 then
		step = 0
	end
	-- Pass 26 round 9: a positive infinite dt must not poison the pattern clocks.
	if step == math.huge then
		step = 0
	end
	-- Pass 37 round 8: a non-number, non-string activeStage must not be passed to tonumber.
	if type(state.activeStage) ~= "number" and type(state.activeStage) ~= "string" then
		state.activeStage = 0
	end
	-- Pass 10 round 6: a corrupted activeStage must not skip the end frame or crash the step.
	local activeStage = tonumber(state.activeStage)
	if not activeStage or not (activeStage >= 0) or activeStage == math.huge then
		activeStage = 0
	end
	state.activeStage = math.floor(activeStage)
	-- Pass 37 round 9: a non-number, non-string elapsed clock must not be passed to tonumber.
	if type(state.elapsed) ~= "number" and type(state.elapsed) ~= "string" then
		state.elapsed = 0
	end
	-- Pass 21 round 1: a corrupted elapsed clock must not error or poison the active swing timer.
	local elapsed = tonumber(state.elapsed)
	if not elapsed or elapsed ~= elapsed or elapsed < 0 or math.abs(elapsed) == math.huge then
		elapsed = 0
	end
	state.elapsed = elapsed
	-- Pass 37 round 10: a non-number, non-string idle clock must not be passed to tonumber.
	if type(state.idle) ~= "number" and type(state.idle) ~= "string" then
		state.idle = 0
	end
	-- Pass 21 round 2: a corrupted idle clock must not error or lose the pause reset.
	local idle = tonumber(state.idle)
	if not idle or idle ~= idle or idle < 0 or math.abs(idle) == math.huge then
		idle = 0
	end
	state.idle = idle
	state.idle += step
	if state.activeStage ~= 0 then
		local fromStage = state.activeStage
		local row = PickaxeClip.strike(fromStage)
		-- Pass 49 round 04: a missing strike row must not be read for totalFrames.
		if type(row) ~= "table" then
			state.activeStage = 0
			state.elapsed = 0
			state.lastAction = "end"
			return "end", 0, fromStage
		end
		-- Pass 49 round 05: a malformed FPS must not poison the swing end time.
		if type(PickaxeClip.FPS) ~= "number" or PickaxeClip.FPS ~= PickaxeClip.FPS or PickaxeClip.FPS <= 0 or math.abs(PickaxeClip.FPS) == math.huge then
			PickaxeClip.FPS = 30
		end
		-- Pass 50 round 01: a malformed totalFrames must end the active swing safely.
		if type(row.totalFrames) ~= "number" or row.totalFrames ~= row.totalFrames or row.totalFrames <= 0 or math.abs(row.totalFrames) == math.huge then
			state.activeStage = 0
			state.elapsed = 0
			state.lastAction = "end"
			return "end", 0, fromStage
		end
		local totalTime = row.totalFrames / PickaxeClip.FPS
		state.elapsed += step
		if state.elapsed >= totalTime - PATTERN_EPS then
			state.activeStage = 0
			state.elapsed = 0
			-- Pass 37 round 11: a non-number, non-string loops counter must not be passed to tonumber.
			if type(state.loops) ~= "number" and type(state.loops) ~= "string" then
				state.loops = 0
			end
			-- Pass 19 round 4: a corrupted loops counter must not poison the count.
			local loops = tonumber(state.loops)
			if not loops or loops ~= loops or math.abs(loops) == math.huge then
				loops = 0
			end
			state.loops = math.max(0, math.floor(loops)) + 1
			state.lastAction = "end"
			return "end", 0, fromStage
		end
		return "run", fromStage, fromStage
	end
	-- Pass 49 round 06: a malformed PATTERN_RESET_SECONDS must not error or stall the pause reset.
	if type(PickaxeClip.PATTERN_RESET_SECONDS) ~= "number" or PickaxeClip.PATTERN_RESET_SECONDS ~= PickaxeClip.PATTERN_RESET_SECONDS or PickaxeClip.PATTERN_RESET_SECONDS <= 0 or math.abs(PickaxeClip.PATTERN_RESET_SECONDS) == math.huge then
		PickaxeClip.PATTERN_RESET_SECONDS = 1.0
	end
	if state.nextStage ~= 1 and state.idle >= PickaxeClip.PATTERN_RESET_SECONDS - PATTERN_EPS then
		state.nextStage = 1
		-- Pass 37 round 12: a non-number, non-string resets counter must not be passed to tonumber.
		if type(state.resets) ~= "number" and type(state.resets) ~= "string" then
			state.resets = 0
		end
		-- Pass 19 round 5: a corrupted resets counter must not poison the count.
		local resets = tonumber(state.resets)
		if not resets or resets ~= resets or math.abs(resets) == math.huge then
			resets = 0
		end
		state.resets = math.max(0, math.floor(resets)) + 1
		state.lastAction = "reset"
		return "reset", 1, 0
	end
	state.lastAction = "idle"
	return "idle", 0, 0
end

return PickaxeClip
