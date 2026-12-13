--!nonstrict
-- ReplicatedStorage/Shared/PickaxeClip
-- The pickaxe swing as one clip: five keys at 30 fps, the four phases the owner asked for.
--
--   frame 0   the idle pose, the hand at rest
--   frame 4   the chamber: the arm up and back over the shoulder, the elbow bent, the waist turned away
--   frame 7   the contact: 4 wind-up frames plus 3 strike frames. The pick meets the seam here, once.
--   frame 12  the follow-through: 5 frames past the contact, the arm still down
--   frame 20  the recover: 8 frames back to the idle pose
--
-- 20 frames at 30 fps is 0.6667 s. `contact` is frame 7 at 0.2333 s.
--
-- TWO WAYS TO PLAY IT, ONE CLIP
--   `CLIP_ID` is a real Animation asset, uploaded from `scripts/pickaxe_swing_clip.py` through
--   `scripts/roblox_upload_asset.py` (asset type Animation, R15 skeleton, approved). The client loads it with
--   the Animator at `Enum.AnimationPriority.Action2` and lands the blow on `TimePosition >= CONTACT_TIME`.
--   Roblox answered "0 keyframes" for every upload of it on 13 Dec 2026, so the same file is also kept here as
--   the five keys below: when the track comes back empty, the client drives those keys into the same joints
--   (PreSimulation, the one phase that keeps a joint write) on the same 30 fps clock. The contact frame, the
--   timing and the pose are identical either way, and the client says which path it took in `HG_SwingSource`.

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
PickaxeClip.CONTACT_FRAME = 7 -- 4 wind-up + 3 strike
PickaxeClip.CONTACT_TIME = 7 / 30
PickaxeClip.LENGTH_FRAMES = 20
PickaxeClip.LENGTH = 20 / 30

-- The joints the clip moves, by the name they carry in this place's R15 rigs, and the part each one parents.
PickaxeClip.JOINTS = {
	{ joint = "RightShoulder", part = "RightUpperArm" },
	{ joint = "RightElbow", part = "RightLowerArm" },
	{ joint = "Waist", part = "UpperTorso" },
}

local function deg(x: number, axis: string): CFrame
	local r = math.rad(x)
	if axis == "y" then
		return CFrame.Angles(0, r, 0)
	end
	return CFrame.Angles(r, 0, 0)
end

-- One row per key: frame, and the pitch of each joint in degrees.
-- Pass 156, measured in Play with the tool in hand and the joint's rest pose as the base (ahead = dot with
-- the root's LookVector, up = over the root):
--   old table {74, 18, -7} / {-84, -5, 9} / {-92, -5, 9} put the blade 2.38 studs AHEAD and 2.77 up at the
--   chamber, then 3.18 studs BEHIND at the contact: the strike travelled backwards, which is what the owner
--   felt in his hands. Flipping the signs alone measured worse (contact 2.46 behind, 2.53 up), because the
--   shoulder's pitch axis runs up-and-forward against down-and-back: no sign makes it reach forward and down.
--   The table below is the one that does, read the same way: chamber 1.15 ahead and 3.88 up (the pick cocked
--   overhead), contact 1.51 ahead and 2.24 down (the pick in front, at the ground), follow 0.83 ahead and
--   2.58 down. The blade travels overhead -> down in front.
PickaxeClip.KEYS = {
	{ frame = 0, RightShoulder = 0, RightElbow = 0, Waist = 0 },
	{ frame = 4, RightShoulder = 120, RightElbow = 0, Waist = -7 },
	{ frame = 7, RightShoulder = 0, RightElbow = -5, Waist = 9 },
	{ frame = 12, RightShoulder = -12, RightElbow = -5, Waist = 9 },
	{ frame = 20, RightShoulder = 0, RightElbow = 0, Waist = 0 },
}

-- The pose of one key, as a table of joint -> CFrame.
function PickaxeClip.poseAt(index: number)
	local key = PickaxeClip.KEYS[index]
	local out = {}
	for _, row in ipairs(PickaxeClip.JOINTS) do
		local axis = if row.joint == "Waist" then "y" else "x"
		out[row.joint] = deg(key[row.joint] or 0, axis)
	end
	return out
end

-- The pose at a moment of the clip. Pure: no instances, so a test and the log read the same numbers.
function PickaxeClip.sample(time: number)
	local t = math.clamp(time, 0, PickaxeClip.LENGTH)
	local keys = PickaxeClip.KEYS
	if t <= keys[1].frame / PickaxeClip.FPS then
		return PickaxeClip.poseAt(1)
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
			local out = {}
			for _, row in ipairs(PickaxeClip.JOINTS) do
				local axis = if row.joint == "Waist" then "y" else "x"
				local from = a[row.joint] or 0
				local to = b[row.joint] or 0
				out[row.joint] = deg(from + (to - from) * k, axis)
			end
			return out
		end
	end
	return PickaxeClip.poseAt(#keys)
end

-- The frame table in one line, for the board and the log.
function PickaxeClip.describe(): string
	return string.format("%s: %d frames at %d fps (%.4f s), windup %d, strike %d (contact frame %d at %.4f s), follow-through %d, recover %d",
		PickaxeClip.NAME, PickaxeClip.LENGTH_FRAMES, PickaxeClip.FPS, PickaxeClip.LENGTH,
		PickaxeClip.WINDUP_FRAMES, PickaxeClip.STRIKE_FRAMES, PickaxeClip.CONTACT_FRAME,
		PickaxeClip.CONTACT_TIME, PickaxeClip.FOLLOW_FRAMES, PickaxeClip.RECOVER_FRAMES)
end

return PickaxeClip
