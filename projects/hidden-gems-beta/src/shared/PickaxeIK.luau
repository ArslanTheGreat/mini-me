--!nonstrict
-- ReplicatedStorage/Shared/PickaxeIK
-- Pass 167: the swing is 20 frames at 30 fps (0.667 s), contact frame 7 at 0.2333 s.
-- Pass 160: the swing drives the arm with `IKControl`, the route Roblox documents for posing a limb toward a
-- goal point, and the one it says "seamlessly bridges with the new joint upgrade".
--
-- WHY IK AND NOT A JOINT WRITE
--   With Avatar Joint Upgrade on, an R15 spawns with `AnimationConstraint` + `BallSocketConstraint` joints, and
--   `C0`, `C1`, `Part0`, `Part1` on those are read-only: a write errors. Measured on pass 157 and 158: a write to
--   the constraint's `Transform` is not kept, and a `Motor6D` built beside it moved the arm 0.01 studs. Measured
--   on pass 160 in Play on this place: one `IKControl` (ChainRoot = RightUpperArm, EndEffector = RightHand,
--   Type = Transform) moved the hand 3.09 studs and turned the upper arm 93.7 degrees in 25 frames. IK works on
--   both joint kinds, so it keeps working after the forced migration in Feb 2027.
--
-- WHAT IT DOES
--   For the length of one swing it adds one invisible anchored target part, one `Attachment` on it, and one
--   `IKControl` on the Humanoid. Each frame the target part is placed where the clip says the hand is, and turned
--   so the blade points where the clip says it points. The pickaxe is held by a Motor6D (Part0 = RightHand,
--   Part1 = Handle), so the hand carries it: the blade lands where the hand goes.
--
-- THE PATH
--   `PATH` is the hand's own path in the root's frame, one row per clip key, and the aim is the direction the
--   blade points. Frames 0 and 20 are the pose the rig stood in when the swing started, measured at attach, so
--   the arm neither jumps when the target appears nor when it goes. Frames 4, 7 and 12 are the chamber, the
--   contact and the follow, on the owner's spec: the contact is 35% of the swing, frame 7 at 0.2333 s.
--
-- NO ORPHANS
--   `clear` destroys the target, the attachment and the control, whatever state the swing was in, and it is
--   called from the swing driver's own hooks: the end of the clip, a death, a respawn, a leave.

local PickaxeIK = {}

PickaxeIK.ENABLED = true
PickaxeIK.CHAIN = { "RightUpperArm", "RightLowerArm", "RightHand" }
PickaxeIK.TARGET_NAME = "HG_IKTarget"
PickaxeIK.CONTROL_NAME = "HG_IKControl"

-- frame, hand position in the root's frame, and the direction the blade points in the root's frame.
-- Frames 4 / 7 / 12 are the chamber, contact and follow (pass 167: 20 frames, 0.667 s).
-- -Z is forward, +Y is up, +X is the character's right.
PickaxeIK.PATH = {
	{ frame = 4, pos = Vector3.new(0.75, 1.55, 0.85), aim = Vector3.new(0, 1, 0.55) }, -- chamber: up and behind
	{ frame = 7, pos = Vector3.new(0.55, -0.30, -1.55), aim = Vector3.new(0, -0.75, -1) }, -- contact: low, forward
	{ frame = 12, pos = Vector3.new(0.45, -0.70, -1.15), aim = Vector3.new(0, -1, -0.35) }, -- follow: lower still
}

-- The clip's own length, so the frame count is written once, in `PickaxeClip`: 20 frames at 30 fps is 0.667 s.
PickaxeIK.CLIP_FRAMES = 20
PickaxeIK.CLIP_SECONDS = 20 / 30

local states = {}
PickaxeIK.states = states

local function smooth(k: number): number
	return k * k * (3 - 2 * k)
end

-- The smallest turn that takes `from` to `to`, so the blade's aim can be set without a second axis to guess.
local function align(from: Vector3, to: Vector3): CFrame
	local a = from.Unit
	local b = to.Unit
	local dot = math.clamp(a:Dot(b), -1, 1)
	if dot > 0.9999 then
		return CFrame.identity
	end
	if dot < -0.9999 then
		local axis = a:Cross(Vector3.yAxis)
		if axis.Magnitude < 0.001 then
			axis = a:Cross(Vector3.xAxis)
		end
		return CFrame.fromAxisAngle(axis.Unit, math.pi)
	end
	local axis = a:Cross(b)
	return CFrame.fromAxisAngle(axis.Unit, math.acos(dot))
end

-- The hand's place and the blade's aim at a moment of the clip, in the root's frame. Pure numbers, no instances.
function PickaxeIK.sample(time: number, restPos: Vector3, restAim: Vector3, out)
	local t = math.clamp(time, 0, PickaxeIK.CLIP_SECONDS)
	local rows = PickaxeIK.PATH
	local first = rows[1]
	local last = rows[#rows]
	local pos, aim
	if t <= first.frame / 30 then
		local k = smooth(math.clamp(t / (first.frame / 30), 0, 1))
		pos = restPos:Lerp(first.pos, k)
		aim = restAim:Lerp(first.aim, k)
	elseif t >= last.frame / 30 then
		local k = smooth(math.clamp((t - last.frame / 30) / ((PickaxeIK.CLIP_FRAMES - last.frame) / 30), 0, 1))
		pos = last.pos:Lerp(restPos, k)
		aim = last.aim:Lerp(restAim, k)
	else
		for i = 1, #rows - 1 do
			local a = rows[i]
			local b = rows[i + 1]
			local ta = a.frame / 30
			local tb = b.frame / 30
			if t >= ta and t <= tb then
				local k = smooth(if tb > ta then (t - ta) / (tb - ta) else 1)
				pos = a.pos:Lerp(b.pos, k)
				aim = a.aim:Lerp(b.aim, k)
				break
			end
		end
	end
	out = out or {}
	out.pos = pos or restPos
	out.aim = aim or restAim
	return out
end

-- The wide head of the pick, in the world. `BLADE_SIGN` is measured on the rig: in Play on pass 160 the head
-- sits at the -X end of the handle and the narrow butt at +X, so the head is the end the aim turns.
PickaxeIK.BLADE_SIGN = -1

local function bladeOf(handle)
	return handle.CFrame * Vector3.new(PickaxeIK.BLADE_SIGN * handle.Size.X * 0.5, 0, 0)
end

-- Build the target and the control for one character. Returns the state, or nil with a reason.
function PickaxeIK.attach(character)
	if not PickaxeIK.ENABLED or not character then
		return nil, "off"
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local root = character:FindFirstChild("HumanoidRootPart")
	local hand = character:FindFirstChild("RightHand")
	local upper = character:FindFirstChild("RightUpperArm")
	local tool = character:FindFirstChildOfClass("Tool")
	local handle = tool and tool:FindFirstChild("Handle")
	if not (humanoid and root and hand and upper and handle and handle:IsA("BasePart")) then
		return nil, "no rig or no pickaxe"
	end
	PickaxeIK.clear(character)

	local target = Instance.new("Part")
	target.Name = PickaxeIK.TARGET_NAME
	target.Anchored = true
	target.CanCollide = false
	target.CanQuery = false
	target.CanTouch = false
	target.CastShadow = false
	target.Transparency = 1
	target.Size = Vector3.new(0.2, 0.2, 0.2)
	target.CFrame = hand.CFrame
	target.Parent = workspace

	local attachment = Instance.new("Attachment")
	attachment.Name = "HG_IKTargetAttachment"
	attachment.Parent = target

	local control = Instance.new("IKControl")
	control.Name = PickaxeIK.CONTROL_NAME
	control.Type = Enum.IKControlType.Transform
	control.ChainRoot = upper
	control.EndEffector = hand
	control.Target = attachment
	control.Weight = 1
	control.SmoothTime = 0
	control.Enabled = true
	control.Parent = humanoid

	local restRot = hand.CFrame - hand.CFrame.Position
	local bladeLocal = hand.CFrame:PointToObjectSpace(bladeOf(handle))
	local state = {
		character = character,
		target = target,
		attachment = attachment,
		control = control,
		hand = hand,
		root = root,
		handle = handle,
		restPos = root.CFrame:PointToObjectSpace(hand.Position),
		restAim = root.CFrame:VectorToObjectSpace(bladeOf(handle) - hand.Position),
		bladeLocal = bladeLocal,
		restRot = restRot,
		restBladeDir = (bladeOf(handle) - hand.Position).Unit,
		pose = {},
	}
	states[character] = state
	return state
end

-- One frame of the clip: place the target where the hand goes and turn it so the blade points the clip's way.
function PickaxeIK.setPose(state, time: number)
	if not state or not state.target or not state.target.Parent then
		return nil
	end
	local rootCF = state.root.CFrame
	local pose = PickaxeIK.sample(time, state.restPos, state.restAim, state.pose)
	local handPos = rootCF * pose.pos
	local aimWorld = rootCF:VectorToWorldSpace(pose.aim)
	local handCF = CFrame.new(handPos) * align(state.restBladeDir, aimWorld) * state.restRot
	state.target.CFrame = handCF
	return handCF
end

function PickaxeIK.clear(character)
	local state = character and states[character]
	if not state then
		return false
	end
	states[character] = nil
	if state.control then
		state.control.Enabled = false
		state.control:Destroy()
	end
	if state.target then
		state.target:Destroy()
	end
	return true
end

return PickaxeIK
