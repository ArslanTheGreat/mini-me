--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- The pickaxe swing, as a keyframed track on the animation channel (Motor6D.Transform), not a tween of the
-- whole arm. Five poses: idle sway, wind-up, arc down, follow-through, snap back, recover.
--
-- WHY THIS SHAPE
--   * ORE-DROPS.md: 3 hits land the break, one hit every 0.4 s. So a swing may not be longer than 0.4 s,
--     and the blow has to land early enough that the next one is ready on time. The strike pose sits at
--     0.20 s; everything after it is follow-through and recovery inside the same 0.4 s.
--   * The third swing is the break: same length, a bigger arc and a 40 ms hold, so it reads as the break
--     without breaking the rhythm.
--   * The core cut is 2 s per the contract, with a slow follow-through and a long settle.
--
-- The track runs on Motor6D.Transform because that is the property Roblox's own Animation system writes.
-- A clip upload can replace a track later by setting the id in Shared/PickaxeTiers (animations.swing and
-- friends); while those ids are 0 this keyframe track plays, so the swing works with no upload at all.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local PickaxeSwing = {}

PickaxeSwing.SWING_SECONDS = 0.40
PickaxeSwing.BREAK_SECONDS = 0.40
PickaxeSwing.CORE_SECONDS = 2.00
PickaxeSwing.STRIKE_AT = 0.20 -- seconds into a swing when the pick meets the seam

local function deg(x, y, z)
	return CFrame.Angles(math.rad(x or 0), math.rad(y or 0), math.rad(z or 0))
end

-- Pose = an offset from the joint's rest C0. `arm` is the shoulder, `wrist` the tool joint.
local REST = { arm = deg(0, 0, 0), wrist = deg(0, 0, 0) }

local function pose(armX, armY, armZ, wristX)
	return { arm = deg(armX, armY, armZ), wrist = deg(wristX or 0, 0, 0) }
end

local TRACKS = {
	-- idle: a slow sway so the pickaxe is never dead still in the hand
	idle = {
		duration = 2.4,
		loop = true,
		keys = {
			{ t = 0.00, pose = pose(-4, 0, 3) },
			{ t = 0.60, pose = pose(2, 4, 1) },
			{ t = 1.20, pose = pose(-2, 0, 4) },
			{ t = 1.80, pose = pose(3, -3, 2) },
			{ t = 2.40, pose = pose(-4, 0, 3) },
		},
	},
	-- swing: wind-up, arc down (strike at 0.20 s), follow-through, snap back, recover
	swing = {
		duration = 0.40,
		loop = false,
		strike = 0.20,
		keys = {
			{ t = 0.00, pose = pose(0, 0, 0, 0) },
			{ t = 0.10, pose = pose(-86, 14, -16, -22) }, -- wind-up over the shoulder
			{ t = 0.20, pose = pose(52, -10, 8, 26) }, -- arc down and through
			{ t = 0.27, pose = pose(38, -4, 6, 14) }, -- follow-through
			{ t = 0.33, pose = pose(-12, 4, -2, -6) }, -- snap back
			{ t = 0.40, pose = pose(0, 0, 0, 0) }, -- recover
		},
	},
	-- breaking: the third blow. Same 0.40 s, bigger arc, 40 ms hold at the end of the follow-through
	breaking = {
		duration = 0.40,
		loop = false,
		strike = 0.20,
		keys = {
			{ t = 0.00, pose = pose(0, 0, 0, 0) },
			{ t = 0.10, pose = pose(-104, 20, -20, -30) },
			{ t = 0.20, pose = pose(66, -16, 12, 34) },
			{ t = 0.28, pose = pose(58, -12, 10, 30) }, -- held: this is the break
			{ t = 0.34, pose = pose(-8, 2, 0, -4) },
			{ t = 0.40, pose = pose(0, 0, 0, 0) },
		},
	},
	-- core cut: 2 s, slow follow-through, long settle
	coreCut = {
		duration = 2.00,
		loop = false,
		strike = 1.10,
		keys = {
			{ t = 0.00, pose = pose(0, 0, 0, 0) },
			{ t = 0.55, pose = pose(-96, 18, -18, -26) }, -- slow wind-up
			{ t = 1.10, pose = pose(60, -14, 10, 30) }, -- the cut
			{ t = 1.40, pose = pose(70, -18, 14, 36) }, -- slow follow-through
			{ t = 1.75, pose = pose(24, -6, 4, 12) },
			{ t = 2.00, pose = pose(0, 0, 0, 0) }, -- settle
		},
	},
}

PickaxeSwing.TRACKS = TRACKS

local function lerp(a, b, t)
	return a + (b - a) * t
end

local function ease(t)
	-- smooth start and end, so a keyframe never snaps on its own
	return t * t * (3 - 2 * t)
end

local function sample(track, time)
	local keys = track.keys
	local duration = track.duration
	local t = time
	if track.loop then
		t = t % duration
	end
	if t <= keys[1].t then
		return keys[1].pose
	end
	for i = 1, #keys - 1 do
		local a, b = keys[i], keys[i + 1]
		if t >= a.t and t <= b.t then
			local span = b.t - a.t
			local k = if span > 0 then ease((t - a.t) / span) else 1
			return {
				arm = a.pose.arm:Lerp(b.pose.arm, k),
				wrist = a.pose.wrist:Lerp(b.pose.wrist, k),
			}
		end
	end
	return keys[#keys].pose
end

-- The joints to write. R15 uses UpperTorso.RightShoulder; R6 uses Torso["Right Shoulder"].
local function shoulderOf(character)
	local torso = character:FindFirstChild("UpperTorso") or character:FindFirstChild("Torso")
	local joint = torso and torso:FindFirstChild("RightShoulder")
	if joint and joint:IsA("Motor6D") then
		return joint
	end
	local arm = character:FindFirstChild("RightUpperArm") or character:FindFirstChild("Right Arm")
	local found = arm and (arm:FindFirstChild("RightShoulder") or arm:FindFirstChildOfClass("Motor6D"))
	if found and found:IsA("Motor6D") then
		return found
	end
	return nil
end

local function wristOf(character)
	local hand = character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
	return hand and hand:FindFirstChild("HG_ToolJoint")
end

-- A Motor6D from the hand to the tool, so the pickaxe has its own animation channel. Roblox's default
-- RightGrip is a Weld and cannot be keyframed; this replaces it on equip.
function PickaxeSwing.attach(tool, character)
	local hand = character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
	local handle = tool and tool:FindFirstChild("Handle")
	if not hand or not handle then
		return nil
	end
	local existing = hand:FindFirstChild("HG_ToolJoint")
	if existing then
		existing:Destroy()
	end
	local grip = tool.Grip or CFrame.new(0, -0.18, 0)
	local joint = Instance.new("Motor6D")
	joint.Name = "HG_ToolJoint"
	joint.Part0 = hand
	joint.Part1 = handle
	joint.C0 = grip
	joint.C1 = CFrame.new()
	joint.Parent = hand
	return joint
end

local active = {} -- character -> { track, elapsed }

-- Play one track on a character. Returns the length in seconds, so a caller can log the real number.
function PickaxeSwing.play(character, kind)
	local track = TRACKS[kind or "swing"]
	if not character or not track then
		return 0
	end
	active[character] = { track = track, elapsed = 0 }
	return track.duration
end

function PickaxeSwing.stop(character)
	active[character] = nil
end

function PickaxeSwing.length(kind)
	local track = TRACKS[kind or "swing"]
	return track and track.duration or 0
end

-- Keyframe channels are absolute from the joint rest, so the rest C0 is captured once per character.
local rest = setmetatable({}, { __mode = "k" })

RunService.RenderStepped:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			active[character] = nil
			continue
		end
		local shoulder = shoulderOf(character)
		if not shoulder then
			active[character] = nil
			continue
		end
		if not rest[character] then
			rest[character] = { shoulder = shoulder.C0 }
		end
		state.elapsed += dt
		local behind = state.track.loop or state.elapsed <= state.track.duration
		if not behind then
			shoulder.Transform = CFrame.new()
			local wrist = wristOf(character)
			if wrist then
				wrist.Transform = CFrame.new()
			end
			active[character] = nil
			continue
		end
		local sampleAt = sample(state.track, state.elapsed)
		-- Transform is the animation channel: the shoulder C0/C1 stay untouched
		shoulder.Transform = sampleAt.arm
		local wrist = wristOf(character)
		if wrist then
			wrist.Transform = sampleAt.wrist
		end
	end
end)

-- Idle sway is started by the tool holder, not by the swing, so a player holding a pickaxe always breathes.
function PickaxeSwing.idle(character)
	if character and not active[character] then
		active[character] = { track = TRACKS.idle, elapsed = 0 }
	end
end

PickaxeSwing.Players = Players

return PickaxeSwing
