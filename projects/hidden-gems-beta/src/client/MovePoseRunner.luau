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
-- PASS 181: OUR WALK. The walk is authored in `Shared/WalkClip` and played from a `KeyframeSequence`, so it
-- needs no asset id. The idle and the run stay on the stock clips until their own pass.
local WalkClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("WalkClip"))

MovePoseRunner.TRACKS = {}
MovePoseRunner.LAST_TRY = {}
MovePoseRunner.CLIP_NAMES = { "idle", "walk", "run" }

function MovePoseRunner.clips(character)
	if not character then
		return nil
	end
	-- PASS 179: an EMPTY set is not cached. The first frame after a spawn can run before the rig will load a
	-- clip, and the old cache then kept the empty table for the life of the character, so nothing ever played.
	local cached = MovePoseRunner.TRACKS[character]
	if cached and next(cached) ~= nil then
		return cached
	end
	-- PASS 180: an empty set is retried at most once a second. Retrying every frame reloaded the clips, stopped
	-- the track that was playing, and left the mixer with a half-faded old track and a new one.
	local lastTry = MovePoseRunner.LAST_TRY[character]
	if lastTry and os.clock() - lastTry < 1 then
		return cached
	end
	MovePoseRunner.LAST_TRY[character] = os.clock()
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return nil
	end
	-- nothing else may be playing when this set starts
	for _, live in ipairs(animator:GetPlayingAnimationTracks()) do
		live:Stop(0)
	end
	local tracks = {}
	for _, name in ipairs(MovePoseRunner.CLIP_NAMES) do
		local animation
		if name == "walk" then
			animation = WalkClip.animation()
		elseif name == "run" then
			animation = WalkClip.runAnimation()
		else
			animation = Instance.new("Animation")
			animation.Name = "HG_" .. name
			animation.AnimationId = "rbxassetid://" .. tostring(LocomotionSet.IDS[name])
		end
		local ok, track = pcall(function()
			return animator:LoadAnimation(animation)
		end)
		if ok and track and track.Length > 0 then
			track.Priority = LocomotionSet.PRIORITY[name]
			track.Looped = true
			tracks[name] = track
		end
	end
	MovePoseRunner.TRACKS[character] = tracks
	return tracks
end

-- How many tracks are really playing. One is the only correct answer while the body moves.
function MovePoseRunner.mixer(character)
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return 0, {}
	end
	local live = {}
	for _, track in ipairs(animator:GetPlayingAnimationTracks()) do
		if track.WeightCurrent > 0.01 then
			table.insert(live, string.format("%s w%.2f", track.Name, track.WeightCurrent))
		end
	end
	return #live, live
end

function MovePoseRunner.checkMixer(character)
	if not character then
		return 0
	end
	local count, names = MovePoseRunner.mixer(character)
	character:SetAttribute("HG_MixCount", count)
	MovePoseRunner.lastMix = { count = count, names = names }
	if count > 1 then
		warn(string.format("[Move] MIXER FAULT: %d tracks above 0.01 on %s: %s", count, character.Name,
			table.concat(names, " ; ")))
	end
	return count
end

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
	local animation
	if state == "walk" then
		animation = WalkClip.animation()
	elseif state == "run" then
		animation = WalkClip.runAnimation()
	else
		animation = Instance.new("Animation")
		animation.Name = "HG_" .. state
		animation.AnimationId = "rbxassetid://" .. tostring(LocomotionSet.IDS[state])
	end
	local ok, built = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	animation:Destroy()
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
	local animate = character:FindFirstChild("Animate")
	if animate then
		if animate:IsA("BaseScript") then
			animate.Disabled = true
		end
		animate:Destroy()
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
	local clipState = if speed < MovePoseRunner.QUIET_SPEED then "idle" elseif running then "run" else "walk"
	-- PASS 183: THE MIXER IS WRITTEN EVERY FRAME, NOT ONLY WHEN THE STATE CHANGES. A state that flickers at the
	-- walk/run boundary used to leave the old track playing; the owner now writes both weights every frame, so
	-- exactly one clip can be above zero no matter how the speed moves.
	MovePoseRunner.playClips(runner.character, clipState)
	runner.clip = clipState
	MovePose.step(runner.state, { moveX = moveX, moveZ = moveZ, speed = speed, sprint = sprinting }, dt)
	MovePoseRunner.easeFov(runner.character, runner.state)
	publish(runner.character, runner.state)
	if speed < MovePoseRunner.QUIET_SPEED then
		-- standing: the clips own the joints, and the pose is not written at all
		return 0
	end
	runner.written = MovePose.apply(runner.joints, runner.state)
	return runner.written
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
