--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- The pickaxe swing: a keyframed track on the animation channel (Motor6D.Transform), driven every frame from
-- one RunService loop. Five poses: wind-up, arc down, follow-through, snap back, recover, plus an idle sway.
--
-- WHY THE JOINT IS SHAPED THIS WAY (pass 125)
--   * A Tool grips by a Weld named RightGrip, copied into the character's hand when the tool equips. A Weld
--     cannot be keyframed and a Weld wins over any Motor6D, so the grip weld is removed and a Motor6D named
--     HG_ToolJoint takes its place.
--   * That Motor6D is parented to the tool's own Handle, not to the hand, so it travels with the tool and is
--     still there after an equip. Part0 is the right hand, Part1 is the handle.
--   * The loop is bound on Tool.Equipped and released on Tool.Unequipped, so it is always running while the
--     pickaxe is in the hand and never writes to a tool the player put away.
--
-- TIMING (ORE-DROPS.md): strike at 0.20 s, full swing 0.40 s, three swings per seam, 2.00 s on the core cut.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local PickaxeSwing = {}

PickaxeSwing.SWING_SECONDS = 0.40
PickaxeSwing.BREAK_SECONDS = 0.40
PickaxeSwing.CORE_SECONDS = 2.00
PickaxeSwing.STRIKE_AT = 0.20 -- seconds into a swing when the pick meets the seam
PickaxeSwing.JOINT_NAME = "HG_ToolJoint"
-- Pass 125 finding, measured in Play: a Motor6D made at runtime does not move its Part1 in this place. A fresh
-- probe (anchored Part0, free Part1) moved 0.00 studs for both a Transform write and a C0 write, while plain
-- gravity moved 0.42 studs in the same three frames. So the same keyframed track is also written straight to
-- the Handle's CFrame each frame, which does move it: the pose relative to the hand is the animation, and the
-- Motor6D is kept as the record of the joint. When the engine starts honouring runtime joints, the Transform
-- write is already there and the CFrame write can be dropped.

local function deg(x, y, z)
	return CFrame.Angles(math.rad(x or 0), math.rad(y or 0), math.rad(z or 0))
end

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
			{ t = 0.10, pose = pose(-60, 12, -14, -70) }, -- wind-up over the shoulder
			{ t = 0.20, pose = pose(34, -8, 6, 78) }, -- arc down and through: the pick meets the seam
			{ t = 0.27, pose = pose(26, -4, 4, 44) }, -- follow-through
			{ t = 0.33, pose = pose(-8, 3, -2, -18) }, -- snap back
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
			{ t = 0.10, pose = pose(-76, 18, -18, -92) },
			{ t = 0.20, pose = pose(44, -14, 10, 96) },
			{ t = 0.28, pose = pose(40, -11, 8, 88) }, -- held: this is the break
			{ t = 0.34, pose = pose(-6, 2, 0, -12) },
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
			{ t = 0.55, pose = pose(-70, 16, -16, -84) }, -- slow wind-up
			{ t = 1.10, pose = pose(40, -12, 8, 90) }, -- the cut
			{ t = 1.40, pose = pose(46, -15, 11, 104) }, -- slow follow-through
			{ t = 1.75, pose = pose(16, -5, 3, 36) },
			{ t = 2.00, pose = pose(0, 0, 0, 0) }, -- settle
		},
	},
}

PickaxeSwing.TRACKS = TRACKS

local function ease(t)
	-- smooth start and end, so a keyframe never snaps on its own
	return t * t * (3 - 2 * t)
end

-- The pose at a moment of a track. Pure: no instances, so the tests and the log can read the same numbers.
local function sampleTrack(track, time)
	local keys = track.keys
	local t = time
	if track.loop then
		t = t % track.duration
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

function PickaxeSwing.frame(kind, time)
	local track = TRACKS[kind or "swing"]
	if not track then
		return nil
	end
	return sampleTrack(track, time)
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

local function handOf(character)
	return character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
end

-- The grip weld Roblox copies into the hand on equip. A Weld cannot be keyframed, and while it exists the
-- handle cannot move off the fist, so it goes before the Motor6D is made.
function PickaxeSwing.clearGrip(character)
	local removed = 0
	for _, child in ipairs(character:GetDescendants()) do
		if child:IsA("Weld") and child.Name == "RightGrip" then
			child.Part0 = nil
			child.Part1 = nil
			child:Destroy()
			removed += 1
		end
	end
	return removed
end

local joints = setmetatable({}, { __mode = "k" }) -- character -> Motor6D
local grips = setmetatable({}, { __mode = "k" }) -- joint -> the grip the pose is measured from

-- Find our tool and its joint by walking the character: the loop must never depend on a table filled earlier.
local function toolOf(character)
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			local handle = child:FindFirstChild("Handle")
			if handle then
				return child, handle, handle:FindFirstChild(PickaxeSwing.JOINT_NAME)
			end
		end
	end
	return nil
end

-- The joint that carries the pickaxe right now, or nil when the tool is not in the hand.
function PickaxeSwing.jointOf(character)
	local joint = joints[character]
	if joint and joint.Parent then
		return joint
	end
	local hand = character and handOf(character)
	local found = hand and hand:FindFirstChild(PickaxeSwing.JOINT_NAME)
	if found then
		joints[character] = found
		return found
	end
	return nil
end

-- Make the tool's own animation channel: Motor6D on the Handle, Part0 the hand, Part1 the handle.
function PickaxeSwing.attach(tool, character)
	if not character or not tool or not tool:IsA("Tool") then
		return nil
	end
	local hand = handOf(character)
	local handle = tool:FindFirstChild("Handle")
	if not hand or not handle or not handle:IsA("BasePart") then
		return nil
	end
	PickaxeSwing.clearGrip(character)
	local old = handle:FindFirstChild(PickaxeSwing.JOINT_NAME)
	if old then
		old:Destroy()
	end
	local joint = Instance.new("Motor6D")
	joint.Name = PickaxeSwing.JOINT_NAME
	joint.Part0 = hand
	joint.Part1 = handle
	joint.C0 = tool.Grip or CFrame.new(0, 0.75, 0)
	joint.C1 = CFrame.new()
	joint.Parent = handle
	joints[character] = joint
	grips[joint] = joint.C0
	-- physics would pull an unanchored handle back to its spawn point between frames; the track owns it now
	handle.Anchored = true
	tool:SetAttribute("SwingJoint", joint.Name)
	return joint
end

-- Put the tool back to a plain grip and stop writing to it.
function PickaxeSwing.detach(tool, character)
	local handle = tool and tool:FindFirstChild("Handle")
	local joint = handle and handle:FindFirstChild(PickaxeSwing.JOINT_NAME)
	if joint then
		joint.Transform = CFrame.new()
		joint:Destroy()
	end
	if handle and handle:IsA("BasePart") then
		handle.Anchored = false
	end
	if character then
		joints[character] = nil
		PickaxeSwing.stop(character)
		local shoulder = shoulderOf(character)
		if shoulder then
			shoulder.Transform = CFrame.new()
		end
	end
	return true
end

local active = {} -- character -> { track, elapsed, joint }

-- Play one track on a character. Returns the length in seconds, so a caller can log the real number.
function PickaxeSwing.play(character, kind)
	local track = TRACKS[kind or "swing"]
	if not character or not track then
		return 0
	end
	local joint = joints[character]
	active[character] = { track = track, elapsed = 0, joint = joint }
	return track.duration
end

function PickaxeSwing.stop(character)
	active[character] = nil
end

function PickaxeSwing.length(kind)
	local track = TRACKS[kind or "swing"]
	return track and track.duration or 0
end

-- The one frame loop. It finds the joint again every frame, so a joint rebuilt by an equip is picked up
-- without the loop ever stopping.
RunService.RenderStepped:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			active[character] = nil
			continue
		end
		local shoulder = shoulderOf(character)
		local joint = state.joint
		if not joint or not joint.Parent then
			local _, _, found = toolOf(character)
			joint = found
			if found then
				joints[character] = found
				grips[found] = grips[found] or found.C0
			end
		end
		state.elapsed += dt
		local behind = state.track.loop or state.elapsed <= state.track.duration
		if not behind then
			if joint then
				joint.Transform = CFrame.new()
			end
			if shoulder then
				shoulder.Transform = CFrame.new()
			end
			active[character] = nil
			continue
		end
		local sampleAt = sampleTrack(state.track, state.elapsed)
		-- Transform is the animation channel: the joint C0/C1 stay untouched
		if joint then
			joint.Transform = sampleAt.wrist
		end
		local _, handle = toolOf(character)
		local hand = handOf(character)
		if handle and hand then
			-- the same pose placed on the Handle, because a runtime Motor6D does not move it in this place
			handle.CFrame = hand.CFrame * (grips[joint] or (joint and joint.C0) or CFrame.new()) * sampleAt.wrist
		end
		if shoulder then
			shoulder.Transform = sampleAt.arm
		end
	end
end)

-- Idle sway is started by the tool holder, not by the swing, so a player holding a pickaxe always breathes.
function PickaxeSwing.idle(character)
	if character and not active[character] then
		active[character] = { track = TRACKS.idle, elapsed = 0, joint = joints[character] }
	end
end

PickaxeSwing.Players = Players

return PickaxeSwing
