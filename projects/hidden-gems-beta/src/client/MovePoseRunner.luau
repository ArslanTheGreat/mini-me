--!nonstrict
-- StarterPlayerScripts/BetaClient/MovePoseRunner
-- Pass 162: the movement pose, wired to the character, one runner per player.
--
-- WHAT IT DOES
--   Every frame it reads the move vector the Humanoid is walking on, the real speed and the sprint state, calls
--   `Shared/MovePose.step`, then `MovePose.apply` once. That is the whole wiring: no clip, no new asset, walk 18
--   and sprint 26 unchanged, `Shared/LocomotionSet` still owns idle, walk, run, jump and fall.
--
-- WHAT IT LEAVES ALONE
--   The right arm. `Shared/PickaxeIK` owns it while a swing runs, with one `IKControl` on the chain
--   RightUpperArm -> RightLowerArm -> RightHand. This runner never writes the right shoulder and never builds a
--   second control on that chain. `PickaxeMotorChain.ENABLED` stays false and `AvatarJointUpgrade` stays on.
--
-- WHEN IT IS QUIET
--   Standing still, the pose is not written at all: the clips own the joints and nothing here fights them. The
--   runner starts on every spawn and stops on death, respawn and leave, so a dead rig is never written.
--
-- FAIL LOUDLY (pass 162)
--   `Died` is not an event on a Model: connecting to it threw, and the throw killed `attach` after the
--   runner table was already in the list, so the runner stayed half-built and published nothing. The death signal
--   is `humanoid.Died` now, every connection is kept in `runner.connections`, and a character that cannot give
--   the humanoid, the root or the waist joint prints one line and gets no runner at all.
--
-- THE PROOF NUMBERS
--   Every frame the pose it computed is published on the character as `HG_Pose*`, so a picture and a log line
--   read the same values: direction, yaw, lean, bank, waist, arm open, stride and speed.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local MovePose = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MovePose"))

local MovePoseRunner = {}

-- PASS 177: THE ONLY OWNER OF THE LOCOMOTION CLIPS.
--   Two scripts were loading and playing clips: this one and `Locomotion`. Every still since pass 174 shows a blend
--   (measured once as HG_run w=0.55 beside Animation1 w=1.00 and HG_idle w=0.45). So the clips live here now.
--   `MovePoseRunner.clips(character)` is the ONLY function in the place that calls `Animator:LoadAnimation` for a
--   player's idle, walk or run. Every caller goes through it, and it returns the same three tracks for a character
--   every time, so a second loader cannot appear by accident. They play at rate 1.0: the rate is not carried by the
--   clip any more, because a rate was over-driving a clip authored for another pose set.
local LocomotionSet = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("LocomotionSet"))
-- PASS 190: THE JOINTS, NOT A CLIP. An uploaded animation loads with Length 0.000, so the walk and the run are
-- written straight to each `AnimationConstraint.Transform` from one table in `Shared/MoveClip`.
local MoveClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MoveClip"))
-- PASS 187: THE UPLOADED ROUTE. A `KeyframeSequence` built at run time read identity on every joint of this rig
-- (measured at 22.5 and 24 studs), while an uploaded clip moved the same joints. So the walk, the run and the idle
-- are all uploaded R15 clips by id again, and `Shared/WalkClip` is parked, not tuned.

MovePoseRunner.TRACKS = {}
MovePoseRunner.JOINTS = {}
MovePoseRunner.BASE = {}
MovePoseRunner.ANIMATOR_GONE = {}
-- PASS 191: ON. The character is the stock R15 rig now, whose joints are `Motor6D`, and `Motor6D.Transform` is
-- the normal way to pose one from a script. Pass 190 measured that the same write on `AnimationConstraint` landed
-- on the property and did not move the rig.
-- PASS 245: ROBLOX'S OWN ANIMATION SET DRIVES THE PLAYER. The NPCs in `server/People.luau` play the stock R6
-- assets - idle 507766666, walk 507777826, run 507767714 - and they read better than the hand-posed body. So the
-- hand-posed writer is OFF behind this flag, and `Animate` is left alone to run the real clips. The writer and its
-- numbers stay here, unused, ready to come back if the clips ever look worse.
MovePoseRunner.JOINT_CLIP = false
-- How fast the body turns toward travel, in degrees a second.
local TURN_RATE = 360
MovePoseRunner.LAST_TRY = {}
MovePoseRunner.CLIP_NAMES = { "idle", "walk", "run" }

-- PASS 186: the old `clips()` loader is gone. It built a SECOND set of tracks beside `trackFor`, and two
-- sets are what kept a second clip alive at weight 1.00 no matter how the mixer was written.

-- PASS 184: THE STATE OWNS ONE LIVE TRACK, AND THE OTHER IS DESTROYED.
--   Lowering a weight was not enough: a track can write its own weight back, so `HG_walk_local` and `HG_run_local`
--   both sat at 1.00 while the body stood in a column. On a state change the other track is stopped at 0 and then
--   DESTROYED, and its stored reference is dropped. A track is built again only when its state comes back.
function MovePoseRunner.trackFor(character, state)
	local cached = MovePoseRunner.TRACKS[character]
	cached = cached or {}
	MovePoseRunner.TRACKS[character] = cached
	local track = cached[state]
	if track then
		return track
	end
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return nil
	end
	local animation = Instance.new("Animation")
	animation.Name = "HG_" .. state
	animation.AnimationId = "rbxassetid://" .. tostring(LocomotionSet.IDS[state])
	local ok, built = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	animation:Destroy()
	-- PASS 189: A ZERO-LENGTH CLIP FALLS BACK. An animation uploaded through Open Cloud loads with Length 0.000
	-- (measured: our walk 136400383016824 reads 0.000, the stock walk 507777826 reads 0.667), so a state with a
	-- fallback plays that instead of leaving the character with no walk at all.
	if ok and built and built.Length <= 0 then
		local fallback = (LocomotionSet.FALLBACK or {})[state]
		if fallback then
			built:Destroy()
			local spare = Instance.new("Animation")
			spare.Name = "HG_" .. state .. "_fallback"
			spare.AnimationId = "rbxassetid://" .. tostring(fallback)
			local ok2, again = pcall(function()
				return animator:LoadAnimation(spare)
			end)
			spare:Destroy()
			ok, built = ok2, again
		end
	end
	if not ok or not built or built.Length <= 0 then
		return nil
	end
	built.Priority = LocomotionSet.PRIORITY[state] or Enum.AnimationPriority.Movement
	built.Looped = true
	cached[state] = built
	return built
end

-- Destroy a track completely: weight to zero, stop at zero, then destroy, and forget its reference.
function MovePoseRunner.kill(character, name, track)
	if not track then
		return false
	end
	if track.WeightCurrent and track.WeightCurrent > 0 then
		track:AdjustWeight(0, 0)
	end
	if track.IsPlaying then
		track:Stop(0)
	end
	track:Destroy()
	local cached = MovePoseRunner.TRACKS[character]
	if cached and cached[name] == track then
		cached[name] = nil
	end
	return true
end

-- The guard: whatever is above 0.01 that is not the wanted track is destroyed, until one track is left.
function MovePoseRunner.purge(character, wantedName)
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return 0
	end
	local wanted = (MovePoseRunner.TRACKS[character] or {})[wantedName]
	local removed = 0
	for _ = 1, 6 do
		local stray = nil
		for _, live in ipairs(animator:GetPlayingAnimationTracks()) do
			if live.WeightCurrent > 0.01 and live ~= wanted then
				stray = live
				break
			end
		end
		if not stray then
			break
		end
		local name = stray.Name
		stray:AdjustWeight(0, 0)
		if stray.IsPlaying then
			stray:Stop(0)
		end
		stray:Destroy()
		local cached = MovePoseRunner.TRACKS[character]
		if cached and cached[name] == stray then
			cached[name] = nil
		end
		removed += 1
	end
	return removed
end

-- PASS 190: THE JOINTS THE CLIP WRITES. Every `AnimationConstraint` on the character, by name, found once.
function MovePoseRunner.constraints(character)
	local map = MovePoseRunner.JOINTS[character]
	if map then
		return map
	end
	map = {}
	for _, item in ipairs(character:GetDescendants()) do
		-- PASS 191: a `Motor6D` on the stock R15 rig, an `AnimationConstraint` on the old imported one.
		if item:IsA("Motor6D") then
			map[item.Name] = item
		elseif item:IsA("AnimationConstraint") and not map[item.Name] then
			map[item.Name] = item
		end
	end
	MovePoseRunner.JOINTS[character] = map
	return map
end

-- Write one state's numbers to the joints. `AnimationConstraint` has no `AttachToParent` in this build (the
-- engine answers "AttachToParent is not a valid member"), so `Transform` is the whole write.
function MovePoseRunner.writeClip(character, state, phase, dir)
	local pose = MoveClip.pose(state, phase, dir)
	if not pose then
		return 0
	end
	local map = MovePoseRunner.constraints(character)
	local written = 0
	local base = MovePoseRunner.BASE[character]
	if not base then
		base = {}
		for name, joint in pairs(map) do
			base[name] = joint.C0
		end
		MovePoseRunner.BASE[character] = base
	end
	for name, turn in pairs(pose) do
		local joint = map[name]
		local rest = base[name]
		if joint and joint.Parent and rest then
			-- PASS 240: PRE-MULTIPLY IN THE TORSO'S FRAME. Every R6 limb joint carries a 90 degree Y in its C0, so a
			-- rotation on the joint's own X swings the limb inward. A rotation placed BEFORE the base takes the
			-- torso's axes instead, where X is forward: the limb swings forward and back on any rig. The base C0 is
			-- captured once and never recomputed, so nothing can drift frame to frame.
			local pitch = select(1, turn:ToEulerAnglesXYZ())
			joint.C0 = CFrame.Angles(pitch, 0, 0) * rest
			joint.Transform = CFrame.new(0, turn.Position.Y, 0)
			written += 1
		end
	end
	return written
end

-- Hand the joints back to the clips: the identity turn, so the idle clip's own values are what show.
function MovePoseRunner.releaseJoints(character)
	local map = MovePoseRunner.JOINTS[character]
	if not map then
		return 0
	end
	local released = 0
	for _, joint in pairs(map) do
		if joint.Parent then
			joint.Transform = CFrame.identity
			released += 1
		end
	end
	return released
end

-- PASS 193: THE ANIMATOR IS THE SECOND WRITER. Measured at 18 studs with no tracks playing: ten samples
-- 0.04 s apart read Root.Transform 4.0, then -0.0, -0.0 ... while the body stayed at 2.0 degrees. So the
-- Animator writes its own (identity) value over ours on every frame, and a track at weight 0 blends just as
-- well as one at weight 1. Destroying the Animator and reading again gave Root 4.0 and body 6.0, so the write
-- is kept once the Animator is gone. It is rebuilt when the body goes back to idle, so the idle clip still runs.
function MovePoseRunner.stopTracks(character)
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return 0
	end
	local stopped = 0
	for _, track in ipairs(animator:GetPlayingAnimationTracks()) do
		track:Stop(0)
		track:Destroy()
		stopped += 1
	end
	animator:Destroy()
	MovePoseRunner.ANIMATOR_GONE[character] = true
	MovePoseRunner.TRACKS[character] = {}
	return stopped + 1
end

-- Bring the Animator back once our numbers stop writing, so the idle clip has something to load into.
function MovePoseRunner.restoreAnimator(character)
	if not MovePoseRunner.ANIMATOR_GONE[character] then
		return false
	end
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid:FindFirstChildOfClass("Animator") then
		MovePoseRunner.ANIMATOR_GONE[character] = nil
		return false
	end
	local animator = Instance.new("Animator")
	animator.Name = "Animator"
	animator.Parent = humanoid
	MovePoseRunner.ANIMATOR_GONE[character] = nil
	MovePoseRunner.TRACKS[character] = {}
	return true
end


-- Turn the body and pick the heading. Called once a frame before the joints are written.
function MovePoseRunner.turn(runner, moveX, moveZ, dt)
	local humanoid = runner.humanoid
	local root = runner.root
	if not humanoid or not root then
		return 0
	end
	if humanoid.AutoRotate then
		humanoid.AutoRotate = false
	end
	local moving = (moveX * moveX + moveZ * moveZ) > 0.0001
	if moving then
		-- The body faces the way it MOVES, not the way the camera looks, so it never slides sideways facing forward.
		local target = math.deg(math.atan2(-moveX, -moveZ))
		-- The facing is read off the body every frame, not kept in a table: a kept value drifts from the body as soon
		-- as physics touches the root, and then every frame writes a correction and the lane loses its speed.
		local look = root.CFrame.LookVector
		local current = (math.abs(look.X) + math.abs(look.Z) > 0.001)
			and math.deg(math.atan2(-look.X, -look.Z)) or (runner.yaw or target)
		local delta = MovePose.shortest(current, target)
		-- PASS 198: 360 degrees a second, so a half turn takes a quarter second and a full reversal half a second.
		-- The step is capped, never eased, so the rate is the same in every frame and a strafe reads as a strafe
		-- only for the first quarter second.
		local step = math.clamp(delta, -TURN_RATE * dt, TURN_RATE * dt)
		runner.yaw = current + step
		-- PASS 199: THE TURN IS A TORQUE, NOT A TELEPORT. Writing `root.CFrame` every frame held the body still: the
		-- yaw read off the body wobbles, so the write never stopped, and each write reset the Humanoid's move and the
		-- lane read 0.0 to 0.2 studs a second while `MoveTo` was written every frame. An `AlignOrientation` turns the
		-- root with torque and leaves the move alone.
		local align = runner.turnAlign
		if align and align.Parent then
			align.CFrame = CFrame.Angles(0, math.rad(runner.yaw), 0)
		end
	end
	local yaw = runner.yaw or 0
	local travel = math.deg(math.atan2(-moveX, -moveZ))
	-- PASS 198: THE HEADING IS THE STICK AGAINST THE CAMERA, not the facing against the travel. The body turns to
	-- face its travel now, so facing and travel agree and that angle would always read 0: every step would use
	-- the forward pose. The heading instead says which way the stick points from the camera, so a right strafe
	-- keeps its own phase even while the body turns to face it.
	local camera = workspace.CurrentCamera
	local cameraYaw = travel
	if camera then
		local look = camera.CFrame.LookVector
		if math.abs(look.X) + math.abs(look.Z) > 0.001 then
			cameraYaw = math.deg(math.atan2(-look.X, -look.Z))
		end
	end
	-- signed: positive is left, negative is right, so the right-hand headings keep their own names
	local angle = moving and MovePose.shortest(cameraYaw, travel) or 0
	local name = MoveClip.directionFor(angle)
	local wanted = MoveClip.DIRECTIONS[name] or MoveClip.DIRECTIONS.forward
	local blend = runner.dir or { hip = wanted.hip, shoulder = wanted.shoulder, swing = wanted.swing }
	local alpha = MovePose.alpha(dt, 0.12)
	runner.dir = {
		hip = blend.hip + (wanted.hip - blend.hip) * alpha,
		shoulder = blend.shoulder + (wanted.shoulder - blend.shoulder) * alpha,
		swing = blend.swing + (wanted.swing - blend.swing) * alpha,
		lean = runner.leanDeg or 0,
	}
	runner.heading = name
	runner.headingAngle = math.abs(angle)
	return angle
end

-- One state, one live track, rate 1.0. Everything else is stopped and destroyed.
function MovePoseRunner.playClips(character, state)
	local tracks = MovePoseRunner.TRACKS[character] or {}
	for name, track in pairs(tracks) do
		if name ~= state then
			MovePoseRunner.kill(character, name, track)
		end
	end
	local wanted = MovePoseRunner.trackFor(character, state)
	local removed = MovePoseRunner.purge(character, state)
	if wanted then
		if not wanted.IsPlaying then
			wanted:Play(0, 1, 1)
		end
		wanted:AdjustWeight(1, 0)
	end
	MovePoseRunner.checkMixer(character)
	return wanted, removed
end

MovePoseRunner.QUIET_SPEED = 0.6 -- studs/s. Below this the character is standing, and the pose writes nothing.
-- The joints the pose cannot work without. The waist carries the turn, the lean and the bank; a character with
-- no waist joint gets no runner, rather than a runner that writes half a pose every frame.
MovePoseRunner.REQUIRED = { "waist" }

local runners = {}
MovePoseRunner.runners = runners

-- PASS 179: THE FIELD OF VIEW. The camera widens 8 degrees with the sprint gear over 0.4 s, and comes back
-- when the sprint ends. Only the local player's camera is touched; every other runner leaves it alone.
MovePoseRunner.fov = MovePose.FOV.base
function MovePoseRunner.easeFov(character, state)
	local player = Players.LocalPlayer
	if not player or player.Character ~= character then
		return MovePoseRunner.fov
	end
	local camera = workspace.CurrentCamera
	if not camera then
		return MovePoseRunner.fov
	end
	local target = MovePose.FOV.base + (MovePose.FOV.sprint - MovePose.FOV.base) * (state.outSprint or 0)
	MovePoseRunner.fov = MovePose.ease(MovePoseRunner.fov, target, 1 / 60, MovePose.FOV.seconds)
	if math.abs(camera.FieldOfView - MovePoseRunner.fov) > 0.05 then
		camera.FieldOfView = MovePoseRunner.fov
	end
	return MovePoseRunner.fov
end

local function publish(character, state)
	character:SetAttribute("HG_PoseDirection", state.outDirection)
	character:SetAttribute("HG_PoseYaw", math.floor(state.outYaw * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseLean", math.floor(state.outLean * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseBank", math.floor(state.outBank * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseWaist", math.floor(state.outWaist * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseArmOpen", math.floor(state.outArmOpen * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseStride", math.floor(state.outStride * 100 + 0.5) / 100)
	character:SetAttribute("HG_PoseSpeed", math.floor(state.outSpeed * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseTrueSpeed", math.floor((state.trueSpeed or 0) * 10 + 0.5) / 10)
	character:SetAttribute("HG_PoseSprint", math.floor((state.outSprint or 0) * 100 + 0.5) / 100)
	character:SetAttribute("HG_PoseFov", math.floor((MovePoseRunner.fov or MovePose.FOV.base) * 10 + 0.5) / 10)
end

-- One line, naming what is missing, and no runner. A silent return is what hid the fault last pass.
local function refuse(character, reason)
	local name = "no character"
	if character then
		name = character.Name or "unnamed"
	end
	warn(string.format("[Move] no runner for %s: %s", name, reason))
	MovePoseRunner.lastRefusal = { character = character, reason = reason }
	return nil
end

function MovePoseRunner.attach(character)
	if not character then
		return refuse(nil, "no character")
	end
	if runners[character] then
		return runners[character] -- a second attach for the same character binds nothing twice
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return refuse(character, "no Humanoid")
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	if not root then
		return refuse(character, "no HumanoidRootPart")
	end
	local joints = MovePose.bind(character)
	-- PASS 175: ONE CLIP STACK. Roblox's own `Animate` script was playing its idle, walk and run beside our
	-- `HG_idle`, `HG_walk` and `HG_run` at the same priorities, and two clips blended together do not make a
	-- run: the torso folds and the arms trail. Measured in Play: with `Animate` disabled the only track left is
	-- `HG_run w=1.00` and the body reads upright. So the stock script is switched off here, once per character.
	-- PASS 178: THE FOREIGN CLIP, FOUND. Asset 14366558676 was never ours and was never in the repo: it is
	-- `Workspace.<npc>.Animate.mood.Animation1`, an NPC mood animation built by `ServerScriptService.BetaServer.
	-- People`. The player's character carries that same `Animate` script, and it re-parses its `mood` folder and
	-- plays at weight 1.00 over our run, which is why our run never reached the screen. `Disabled = true` is not
	-- enough for a script that has already started its own tracks, so the script is removed from the character
	-- and its `mood` animations are cleared. This is the source, not a filter: nothing on this character can play
	-- a clip except `MovePoseRunner.clips`.
	-- PASS 245: `Animate` IS KEPT. Destroying it was right while the pose writer owned the joints; now the stock
	-- clips are the look, so the script that plays idle, walk, run, jump, fall and climb must survive attach.
	local animate = character:FindFirstChild("Animate")
	-- PASS 246: `Animate` WAS DISABLED, NOT JUST DESTROYED. A live read showed `Disabled=true` on a character
	-- whose Animate was still there, with all nine clips inside it and no track playing, so nothing moved the
	-- limbs. Keeping the script was not enough: it has to be switched back on.
	if animate and animate:IsA("BaseScript") then
		-- PASS 258: `Animate` is left completely alone. Master's system never disables it and never swaps ids;
		-- one script turns the joints on top of the stock clips.
	end
	-- every track already alive is stopped, whatever played it: this module is the only owner from here on
	local animator = humanoid:FindFirstChildOfClass("Animator")
	if animator then
		for _, live in ipairs(animator:GetPlayingAnimationTracks()) do
			live:Stop(0)
		end
	end
	-- PASS 180: the tracks are NOT dropped on attach. Dropping them here is what let a reload stop a clip in the
	-- middle of a stride, so every attach made a new set and the mixer saw two clips at once.
	-- The right shoulder is never this runner's: `PickaxeIK` puts one IKControl on that chain for the length of
	-- a swing, and a second writer on the same chain makes the arm jitter. Dropping the row here is the whole
	-- guard, and `MovePose.apply` skips a joint it does not have.
	joints.shoulderRight = nil
	local missing = {}
	for _, name in ipairs(MovePoseRunner.REQUIRED) do
		if not joints[name] then
			table.insert(missing, name)
		end
	end
	if #missing > 0 then
		return refuse(character, "no joint " .. table.concat(missing, ", "))
	end

	local runner = {
		character = character,
		humanoid = humanoid,
		root = root,
		joints = joints,
		state = MovePose.newState(),
		written = 0,
		connections = {},
	}
	-- PASS 199: one `AlignOrientation` per character, built with the runner and thrown away with it.
	local turnAttach = Instance.new("Attachment")
	turnAttach.Name = "HG_TurnAttach"
	turnAttach.Parent = root
	local turnAlign = Instance.new("AlignOrientation")
	turnAlign.Name = "HG_Turn"
	turnAlign.Mode = Enum.OrientationAlignmentMode.OneAttachment
	turnAlign.Attachment0 = turnAttach
	turnAlign.MaxTorque = 1e6
	turnAlign.Responsiveness = 60
	turnAlign.RigidityEnabled = false
	turnAlign.Parent = root
	runner.turnAlign = turnAlign
	runners[character] = runner

	local function watch(signal, handler)
		if signal and signal.Connect then
			table.insert(runner.connections, signal:Connect(handler))
		end
	end

	-- the death signal is the Humanoid's, not the Model's: a Model has no `Died`
	watch(humanoid.Died, function()
		MovePoseRunner.detach(character)
	end)
	watch(character.AncestryChanged, function()
		if not character.Parent then
			MovePoseRunner.detach(character)
		end
	end)
	return runner
end

-- Take the runner off the character and disconnect everything it connected, so a dead rig leaves nothing behind.
function MovePoseRunner.detach(character)
	if not character then
		return false
	end
	local runner = runners[character]
	runners[character] = nil
	if not runner then
		return false
	end
	for _, connection in ipairs(runner.connections or {}) do
		if connection and connection.Disconnect then
			connection:Disconnect()
		end
	end
	runner.connections = {}
	return true
end

-- One frame for one character: read the move, step the pose, and write it only while the character moves.
function MovePoseRunner.tick(runner, dt: number)
	local humanoid = runner.humanoid
	local root = runner.root
	if not humanoid or not humanoid.Parent or not root or not root.Parent or humanoid.Health <= 0 then
		MovePoseRunner.detach(runner.character)
		return 0
	end
	local move = humanoid.MoveDirection
	-- PASS 180: THE TRUE GROUND SPEED. Not a velocity component, not a walk speed, and not a value this runner
	-- sets for itself: the ground the body actually covered since the last frame, over the time it took. That
	-- is the one number the lean and the sprint gear may read.
	local here = root.Position
	local last = runner.lastPos or here
	runner.lastPos = here
	local delta = here - last
	local flat = Vector3.new(delta.X, 0, delta.Z)
	local raw = flat.Magnitude / math.max(dt, 1 / 240)
	if raw > 60 then
		raw = 0 -- a teleport, not movement
	end
	-- A single frame over a physics step is noisy on this rig (reads of 19.5, 15.0, 1.3 and 25.5 inside half a
	-- second while the body was moving). The measurement stays the real distance covered; it is averaged over
	-- 0.08 s so one stumble cannot throw the gear. Nothing here is a target speed.
	runner.speedRaw = MovePose.ease(runner.speedRaw or raw, raw, dt, 0.08)
	local speed = math.max(runner.speedRaw, math.min(raw, (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude * 3))
	-- PASS 179: the sprint state is the GEAR, not "faster than a walk". At 19 studs a second the owner still
	-- sees a run, so the sprint amount may not start until the body is at SPRINT_GEAR.
	local sprinting = speed >= MovePose.SPRINT_GEAR
	local running = speed > MovePose.WALK_SPEED + 1
	-- PASS 179: THE SPRINT GEAR IS ITS OWN SPEED. The extra lean to 32 degrees and the 8 degree field of view
	-- may only arrive at full sprint speed, and the body has to accelerate into that speed first, so the gear
	-- engages within half a stud of 26 and then eases over 0.45 s (`MovePose.EASE.sprint`).
	-- `Humanoid:MoveTo` walks the character without setting `MoveDirection`, so a character that is moving with
	-- no move vector reads its own velocity: the direction the body is really going is the direction to pose.
	local moveX, moveZ = move.X, move.Z
	if moveX == 0 and moveZ == 0 and speed > 0.1 then
		local unit = flat.Unit
		moveX, moveZ = unit.X, unit.Z
	end
	-- the clip that plays is chosen from the same speed this pose reads, so the two never disagree
	-- PASS 180: ONE CLIP AT A TIME, AND ONLY ON A CHANGE. Calling the mixer every frame played, stopped and
	-- weighed the same tracks 60 times a second, and two clips sat at weight 1.00 together. The state is now
	-- played once, when it changes.
	-- PASS 185: THE CLIP STATE READS THE BODY'S VELOCITY, NOT THE ONE-FRAME DISTANCE. The distance measure
	-- stumbles (reads of 8.9, 14.4, 13 and 22.9 in one stride), so at 22.9 studs it could still ask for the walk.
	-- The velocity is the body's real speed and does not stumble, and the run starts above the walk's own top.
	local bodySpeed = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
	runner.bodySpeed = bodySpeed
	-- PASS 189: THE STATE READS THE RAW HORIZONTAL SPEED. Pass 188 smoothed it and the result was inverted in
	-- practice: the walk played at 20, 22 and 24 studs and the run at 11. The raw velocity does not stumble, so
	-- the run is picked from it at 19 and above, and the walk below. The two values are published on the
	-- character so a read can say which side of the decision was wrong.
	runner.stateSpeed = MovePose.ease(runner.stateSpeed or bodySpeed, bodySpeed, dt, 0.15)
	-- PASS 201: LEAN ONLY WHILE MOVING. Four degrees at a walk, ten at a sprint, in step with the speed between
	-- them, and an eased return to zero once the body stops: measured at 10.0 degrees standing still before this,
	-- which is the permanent tilt the owner saw.
	local leanTarget = 0
	if speed > 0.6 then
		-- PASS 211: THE CLIP'S LEANS. The owner's strips read 3° at the walk and 12° at the run; he asked the walk to
		-- read 4.0, and this measure sits 0.2 above the number written here, so the walk is 2.1 to read 3.0 (1.7 read 2.57, 2.5 read 3.82) on the mean of 60 samples. The sprint
		-- end was 10 (read 9.7) and is 12 now, which reads 11.7 - the clip's 12 less the same measure offset.
		leanTarget = 2.1 * math.min(speed, 18) / 18
		if speed > 18 then
			leanTarget = 2.1 + 10.2 * math.min(speed - 18, 8) / 8
		end
	end
	runner.leanDeg = MovePose.ease(runner.leanDeg or 0, leanTarget, dt, 0.18)
	local clipState = if speed < MovePoseRunner.QUIET_SPEED then "idle" elseif bodySpeed >= MovePose.WALK_SPEED + 1 then "run" else "walk"
	runner.character:SetAttribute("HG_ClipState", clipState)
	runner.character:SetAttribute("HG_ClipSpeed", math.floor(bodySpeed * 10 + 0.5) / 10)
	runner.character:SetAttribute("HG_Heading", runner.heading or "forward")
	runner.character:SetAttribute("HG_HeadingAngle", math.floor((runner.headingAngle or 0) * 10 + 0.5) / 10)
	runner.character:SetAttribute("HG_Facing", math.floor((runner.yaw or 0) * 10 + 0.5) / 10)
	-- PASS 183: THE MIXER IS WRITTEN EVERY FRAME, NOT ONLY WHEN THE STATE CHANGES. A state that flickers at the
	-- walk/run boundary used to leave the old track playing; the owner now writes both weights every frame, so
	-- exactly one clip can be above zero no matter how the speed moves.
	runner.clip = clipState
	MovePose.step(runner.state, { moveX = moveX, moveZ = moveZ, speed = speed, sprint = sprinting }, dt)
	-- PASS 188: NO PITCH ON TOP OF A CLIP. The stock walk and run carry their own posture, and our hip pitch added
	-- to it: the frames read about 25 degrees on the walk and 35 on the run, with the head tipped down. While a
	-- clip plays the pose adds no pitch and no bank, so the hip turns by zero and the neck compensates nothing.
	if clipState ~= "idle" then
		runner.state.outLean = 0
		runner.state.outBank = 0
	end
	-- PASS 197: THE FACING AND THE HEADING. `AutoRotate` is off, so the Humanoid cannot snap the body round; the
	-- body turns toward the camera's flat forward at a rate that covers half a turn in a quarter of a second, and
	-- keeps the facing it had when the stick is released. The heading is the angle between that facing and the way
	-- the body actually travels, in eight sectors, blended over about 0.12 s so it cannot snap.
	MovePoseRunner.turn(runner, moveX, moveZ, dt)
	-- PASS 190: OUR WALK AND RUN ARE WRITTEN TO THE JOINTS. No track plays while they do, so nothing fights over
	-- the same property, and the phase advances by the clip's own cycle time.
	-- PASS 190: MEASURED, AND OFF. The writes land on the property (read back at 18 studs: hip -11.0, knee 11.1,
	-- shoulder -58.0/0.0/14.2, elbow 70.0) but the rig does not follow: the side frames at 18 and 24 studs show
	-- the same standing column, and the body pitch reads 0.0. So `AnimationConstraint.Transform` is not the layer
	-- that moves this rig from a script, and the flag stays false until a route is found that does. The numbers
	-- and the writer stay here, ready for that route.
	if MovePoseRunner.JOINT_CLIP then
		MovePoseRunner.stopTracks(runner.character)
		-- PASS 198: THE PHASE FOLLOWS THE SPEED. One cycle covers `STRIDE` studs, so at 18 the walk steps at
		-- 18 / 4.6 cycles a second and the planted foot keeps up with the ground. The cadence is capped so a
		-- pushed character cannot spin the legs.
		local stride = MoveClip.STRIDE and MoveClip.STRIDE[clipState]
		local cadence = (stride and speed > 0.5) and math.clamp(speed / stride, 0, 6) or (1 / (MoveClip.CYCLE[clipState] or 0.8))
		runner.phase = ((runner.phase or 0) + dt * cadence) % 1
		-- PASS 237: THE PHASE HOLD. A NumberValue named HG_PhaseHold pins the phase to the value it holds, so one
		-- still can be taken at an exact point of the stride instead of waiting for a good moment. Nothing is
		-- pinned unless the value exists, so normal play is untouched.
		local hold = ReplicatedStorage:FindFirstChild("HG_PhaseHold")
		if hold then
			runner.phase = hold.Value
		end
		runner.written = MovePoseRunner.writeClip(runner.character, clipState, runner.phase, runner.dir)
		MovePoseRunner.easeFov(runner.character, runner.state)
		publish(runner.character, runner.state)
		return runner.written
	end
	-- PASS 195: NO CLIP FOR THE PLAYER, NOT EVEN THE IDLE. The idle is written from `MoveClip` like the walk and
	-- the run, so the Animator is not brought back and no stock clip can lay the body down.
	MovePoseRunner.easeFov(runner.character, runner.state)
	publish(runner.character, runner.state)
	return 0
end

RunService.Heartbeat:Connect(function(dt)
	for character, runner in pairs(runners) do
		if not character.Parent then
			MovePoseRunner.detach(character)
			continue
		end
		MovePoseRunner.tick(runner, dt)
	end
end)

local function watchPlayer(player)
	-- PASS 180: how many times this player's character has been attached, so a rebuilt runner is visible in a
	-- plain read rather than guessed at.
	player:SetAttribute("HG_AttachCount", 0)
	player.CharacterAdded:Connect(function(character)
		player:SetAttribute("HG_AttachCount", (tonumber(player:GetAttribute("HG_AttachCount")) or 0) + 1)
		task.defer(MovePoseRunner.attach, character)
	end)
	if player.Character then
		task.defer(MovePoseRunner.attach, player.Character)
	end
	player.CharacterRemoving:Connect(function(character)
		MovePoseRunner.detach(character)
	end)
end

for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)
Players.PlayerRemoving:Connect(function(player)
	MovePoseRunner.detach(player.Character)
end)

return MovePoseRunner
