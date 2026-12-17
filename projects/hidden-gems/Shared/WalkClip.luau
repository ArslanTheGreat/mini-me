--!nonstrict
-- ReplicatedStorage/Shared/WalkClip
-- PASS 187: PARKED. Do not tune this file and do not require it.
--   Built clips were tried at run time and read identity on every joint of this rig (`LeftHip`, `LeftKnee`,
--   `LeftShoulder`, `LeftElbow` all 0.0 at 22.5 and 24 studs), while an uploaded clip moved the same joints. The
--   walk and the run are uploaded assets now, and this file stays only as the record of the curve numbers:
--   walk lean 4, shoulder 18, elbow 90, arms out 12, hip 22, knee 26, bounce 0.10; run lean 10, shoulder 32,
--   elbow 88, open 12, hip 38, knee 55, bounce 0.17, flight 0.30. The owner's Blender export replaces them.
--
-- Pass 181: OUR walk. Legs moving, arms swaying, nothing else.
--
-- WHY THIS FILE EXISTS
--   The walk played a Roblox stock clip, and the owner's close read asks for a different body: upright with 3 to 5
--   degrees of lean, arms held bent at 90 and out from the trunk with an 18 degree shoulder swing, a small knee
--   lift, a heel then flat foot roll and one small hip bounce per stride. No stock clip has all of that, so the
--   walk is authored here.
--
-- WHERE IT IS AUTHORED
--   Blender is not installed on the build machine, so the clip is built as a `KeyframeSequence` at run time and
--   loaded through `Animator:LoadAnimation`. That is the same data a Blender export carries: a list of joint
--   rotations per key time. Nothing is uploaded and no asset id is used. A later Blender pass can replace this
--   table with its own curve and the wiring does not change.
--
-- THE NUMBERS
--   WalkClip.LEAN       4 degrees of body pitch, the middle of the owner's 3 to 5
--   WalkClip.SWING      18 degrees at each shoulder, the owner's number
--   WalkClip.ELBOW      90 degrees of bend, held
--   WalkClip.OPEN       10 degrees out from the trunk, so the hands never cross the chest
--   WalkClip.KNEE       26 degrees on the swing leg, the small walk lift
--   WalkClip.HIP        1.4 degrees of upper leg swing each way, tuned to the rig's 2 stud leg
--   WalkClip.BOUNCE     0.10 studs of hip rise, once per stride
--   WalkClip.SECONDS    0.75 for one full cycle, so the loop is clean at walk 18
--
-- WHAT IT DOES NOT DO
--   It plays no clip and it touches no other module. `MovePoseRunner.clips` is still the only loader, and it asks
--   this module for the walk track.

local WalkClip = {}

WalkClip.NAME = "HG_walk_local"
WalkClip.LEAN = 4
WalkClip.SWING = 18
WalkClip.ELBOW = 90
WalkClip.OPEN = 10
WalkClip.KNEE = 26
WalkClip.HIP = 22
WalkClip.BOUNCE = 0.10
WalkClip.SECONDS = 0.75
WalkClip.KEYS = 8

-- PASS 182: THE RUN, built the same way and kept here so every locomotion curve is one file. The numbers are the
-- owner's close read: lean 10, knee lift 55, shoulder swing 32, elbow 88, hip bounce 0.17, both feet off the
-- ground for part of the stride. Blender on the owner's machine mirrors these curves key for key.
WalkClip.RUN = {
	LEAN = 10,
	SHOULDER = 32,
	ELBOW = 88,
	OPEN = 12,
	KNEE = 55,
	HIP = 38,
	BOUNCE = 0.17,
	FLIGHT = 0.30,
	SECONDS = 0.55,
	KEYS = 10,
}

local rad = math.rad

-- One pose at phase `p` in [0, 1). Left and right are the same curve half a cycle apart, so the loop closes.
function WalkClip.pose(p: number)
	local tau = math.pi * 2
	local s = math.sin(tau * p)
	local c = math.cos(tau * p)
	-- the swing legs: left leads when s is positive
	local left = s
	local right = -s
	-- a knee bends most as its leg passes under the body, and stays nearly straight at the plant
	local kneeLeft = 0.5 + 0.5 * math.sin(tau * p - math.pi / 2)
	local kneeRight = 0.5 + 0.5 * math.sin(tau * p + math.pi / 2)
	return {
		-- PASS 181: the names are the JOINT names on this rig, not the part names. A read of the character listed
		-- `LeftUpperArm.LeftShoulder`, `LeftUpperLeg.LeftHip`, `Head.Neck`, `LowerTorso.Root`, so a pose called
		-- `LeftUpperArm` matched nothing and the first still showed a body with no arms and fused legs.
		Root = CFrame.new(0, WalkClip.BOUNCE * math.abs(c), 0) * CFrame.Angles(rad(WalkClip.LEAN), 0, 0),
		LeftHip = CFrame.Angles(rad(WalkClip.HIP * left), 0, 0),
		RightHip = CFrame.Angles(rad(WalkClip.HIP * right), 0, 0),
		LeftKnee = CFrame.Angles(rad(-WalkClip.KNEE * kneeLeft), 0, 0),
		RightKnee = CFrame.Angles(rad(-WalkClip.KNEE * kneeRight), 0, 0),
		LeftAnkle = CFrame.Angles(rad(8 * left), 0, 0),
		RightAnkle = CFrame.Angles(rad(8 * right), 0, 0),
		LeftShoulder = CFrame.Angles(rad(WalkClip.SWING * -left), 0, rad(-WalkClip.OPEN)),
		RightShoulder = CFrame.Angles(rad(WalkClip.SWING * -right), 0, rad(WalkClip.OPEN)),
		LeftElbow = CFrame.Angles(rad(-WalkClip.ELBOW), 0, 0),
		RightElbow = CFrame.Angles(rad(-WalkClip.ELBOW), 0, 0),
		Waist = CFrame.new(),
		Neck = CFrame.new(),
	}
end

-- One run pose at phase `p`. The run has a flight phase: at the two crossing points of the cycle the support leg
-- is tucked and the Root is lifted, so both feet leave the ground. That is the one shape a walk must not have.
function WalkClip.runPose(p: number)
	local R = WalkClip.RUN
	local tau = math.pi * 2
	local s = math.sin(tau * p)
	local c = math.cos(tau * p)
	local left = s
	local right = -s
	-- the knee is at its highest as its leg swings through, and straight at the plant
	local kneeLeft = 0.5 + 0.5 * math.sin(tau * p - math.pi / 2)
	local kneeRight = 0.5 + 0.5 * math.sin(tau * p + math.pi / 2)
	-- flight: the body is highest between the two plants, which is where both feet are clear of the floor
	local flight = R.FLIGHT * (0.5 + 0.5 * math.abs(c))
	local bounce = R.BOUNCE * (0.5 + 0.5 * math.cos(tau * (p * 2)))
	return {
		Root = CFrame.new(0, flight + bounce, 0) * CFrame.Angles(rad(R.LEAN), 0, 0),
		LeftHip = CFrame.Angles(rad(R.HIP * left), 0, 0),
		RightHip = CFrame.Angles(rad(R.HIP * right), 0, 0),
		LeftKnee = CFrame.Angles(rad(-R.KNEE * kneeLeft), 0, 0),
		RightKnee = CFrame.Angles(rad(-R.KNEE * kneeRight), 0, 0),
		LeftAnkle = CFrame.Angles(rad(10 * left), 0, 0),
		RightAnkle = CFrame.Angles(rad(10 * right), 0, 0),
		LeftShoulder = CFrame.Angles(rad(R.SHOULDER * -left), 0, rad(-R.OPEN)),
		RightShoulder = CFrame.Angles(rad(R.SHOULDER * -right), 0, rad(R.OPEN)),
		LeftElbow = CFrame.Angles(rad(-R.ELBOW), 0, 0),
		RightElbow = CFrame.Angles(rad(-R.ELBOW), 0, 0),
		Waist = CFrame.new(),
		Neck = CFrame.new(),
	}
end

-- PASS 185: THE POSE TREE. A `Pose` must sit under the `Pose` of its PARENT joint, not flat under the keyframe.
--   The rig's own joints, read from the character: Root, Waist, Neck, LeftShoulder, LeftElbow, LeftWrist,
--   RightShoulder, RightElbow, RightWrist, LeftHip, LeftKnee, LeftAnkle and the same on the right. Every one is an
--   `AnimationConstraint`. Flat poses reached no joint at all, which is why the run drew a column.
WalkClip.PARENT = {
	Waist = "Root",
	Neck = "Waist",
	LeftShoulder = "Waist",
	RightShoulder = "Waist",
	LeftElbow = "LeftShoulder",
	RightElbow = "RightShoulder",
	LeftWrist = "LeftElbow",
	RightWrist = "RightElbow",
	LeftHip = "Root",
	RightHip = "Root",
	LeftKnee = "LeftHip",
	RightKnee = "RightHip",
	LeftAnkle = "LeftKnee",
	RightAnkle = "RightKnee",
}

-- A registered `Animation` from any pose function, built as a nested tree.
function WalkClip.build(name: string, seconds: number, keys: number, poseFn)
	local sequence = Instance.new("KeyframeSequence")
	sequence.Name = name
	sequence.Loop = true
	sequence.Priority = Enum.AnimationPriority.Movement
	for index = 0, keys - 1 do
		local phase = index / keys
		local key = Instance.new("Keyframe")
		key.Time = phase * seconds
		key.Weight = 1
		local poses = poseFn(phase)
		local made = {}
		local function poseFor(joint)
			local existing = made[joint]
			if existing then
				return existing
			end
			local pose = Instance.new("Pose")
			pose.Name = joint
			pose.CFrame = poses[joint] or CFrame.new()
			pose.Weight = 1
			local parentName = WalkClip.PARENT[joint]
			pose.Parent = parentName and poseFor(parentName) or key
			made[joint] = pose
			return pose
		end
		for joint in pairs(poses) do
			poseFor(joint)
		end
		key.Parent = sequence
	end
	local animation = Instance.new("Animation")
	animation.Name = name
	local ok, hash = pcall(function()
		return game:GetService("KeyframeSequenceProvider"):RegisterKeyframeSequence(sequence)
	end)
	if ok and type(hash) == "string" then
		animation.AnimationId = hash
	end
	sequence.Parent = animation
	return animation
end

function WalkClip.runAnimation()
	return WalkClip.build("HG_run_local", WalkClip.RUN.SECONDS, WalkClip.RUN.KEYS, WalkClip.runPose)
end

-- The sequence, ready to be a child of an `Animation` object.
function WalkClip.sequence()
	local sequence = Instance.new("KeyframeSequence")
	sequence.Name = WalkClip.NAME
	sequence.Loop = true
	sequence.Priority = Enum.AnimationPriority.Movement
	for index = 0, WalkClip.KEYS - 1 do
		local phase = index / WalkClip.KEYS
		local key = Instance.new("Keyframe")
		key.Time = phase * WalkClip.SECONDS
		local poses = WalkClip.pose(phase)
		for name, cframe in pairs(poses) do
			local pose = Instance.new("Pose")
			pose.Name = name
			pose.CFrame = cframe
			pose.Weight = 1
			pose.Parent = key
		end
		key.Parent = sequence
	end
	return sequence
end

-- An `Animation` object whose clip is this sequence, for `Animator:LoadAnimation`.
-- PASS 181: an `Animation` with a `KeyframeSequence` child and no id is refused ("LoadAnimation requires the asset
-- id to not be empty"). The sequence has to be registered first; the provider hands back a `rbxasset://` hash that
-- `LoadAnimation` accepts. That hash lives for this session only, which is why the walk is registered, not uploaded.
function WalkClip.animation()
	local animation = Instance.new("Animation")
	animation.Name = WalkClip.NAME
	local sequence = WalkClip.sequence()
	local provider = game:GetService("KeyframeSequenceProvider")
	local ok, hash = pcall(function()
		return provider:RegisterKeyframeSequence(sequence)
	end)
	if ok and type(hash) == "string" then
		animation.AnimationId = hash
		sequence.Parent = animation
	else
		-- keep the sequence on the object so a read can see what was built even when the register failed
		warn(string.format("[WalkClip] register failed: %s", tostring(hash)))
		sequence.Parent = animation
	end
	return animation
end

return WalkClip
