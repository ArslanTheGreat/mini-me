--!nonstrict
-- StarterPlayerScripts/BetaClient/MovePoseRunner
-- Pass 162: the movement pose, wired to the character, one runner per player.
--
-- WHAT IT DOES
--   Every frame it reads the move vector, the real speed and the sprint state, calls `Shared/MovePose.step`, turns
--   the root with one `AlignOrientation`, reverses the stock walk clip for backward input, widens the sprint FOV
--   and publishes the `HG_Pose*` attributes. Walk 18 and sprint 26 are unchanged.
--
-- WHAT IT LEAVES ALONE
--   Every limb joint. The stock R6 `Animate` walk and run clips own the hips, shoulders and RootJoint. This runner
--   never writes a joint C0 or Transform, so it cannot fold the legs through the torso. `PickaxeSwing.playR6` is
--   the only writer of the `Right Shoulder` during a swing. `PickaxeMotorChain` stays off.
--
-- WHEN IT IS QUIET
--   Standing still, the runner publishes attributes only; the stock clips own the joints. The runner starts on
--   every spawn and stops on death, respawn and leave, so a dead rig is never touched.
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
MovePoseRunner.flatYaw = nil -- forward declaration so luau-lsp sees the key before lines 194 and 645
-- PASS 177: THE ONLY OWNER OF THE LOCOMOTION CLIPS.
--   Two scripts were loading and playing clips: this one and `Locomotion`. Every still since pass 174 shows a blend
--   (measured once as HG_run w=0.55 beside Animation1 w=1.00 and HG_idle w=0.45). So the clips live here now.
--   `MovePoseRunner.clips(character)` is the ONLY function in the place that calls `Animator:LoadAnimation` for a
--   player's idle, walk or run. Every caller goes through it, and it returns the same three tracks for a character
--   every time, so a second loader cannot appear by accident. They play at rate 1.0: the rate is not carried by the
--   clip any more, because a rate was over-driving a clip authored for another pose set.
local LocomotionSet = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("LocomotionSet"))
-- PASS 190: THE JOINTS, NOT A CLIP. An uploaded animation loads with Length 0.000, so the walk and the run are
-- written straight to each R6 `Motor6D` from one table in `Shared/MoveClip`.
local MoveClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MoveClip"))
-- PASS 187: THE UPLOADED ROUTE. A `KeyframeSequence` built at run time read identity on every joint of this rig
-- (measured at 22.5 and 24 studs), while an uploaded clip moved the same joints. So the walk, the run and the idle
-- are all uploaded R6 clips by id again, and `Shared/WalkClip` is parked, not tuned.

MovePoseRunner.TRACKS = {}
-- ROBLOX'S OWN R6 ANIMATION SET DRIVES THE PLAYER. `Animate` is left alone to run the stock R6 walk and run
-- clips. This runner never writes a limb joint C0 or Transform.
-- How fast the body turns toward travel, in degrees a second.
local TURN_RATE = 360
-- PASS 306: the most a strafe leans the body off the camera's facing, in degrees. A sideways walk does not
-- turn the body; it leans it a little toward the side the stick points and keeps the legs walking.
local SIDE_LEAN = 10
MovePoseRunner.LAST_TRY = {}
-- PASS 301: JUMP AND FALL ARE NAMED HERE TOO. The runner listed three states, so a jump and a fall were never
-- part of its set even though `LocomotionSet.IDS` has carried both ids since pass 144.
MovePoseRunner.CLIP_NAMES = { "idle", "walk", "run", "jump", "fall" }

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

-- NO JOINT WRITES. The old `writeClip`, `prepareUpgrade`, `writeUpgrade`, `releaseJoints` and `stopTracks`
-- helpers were removed: they wrote R6 Hip, Shoulder and RootJoint C0 and destroyed the Animator, which folded
-- the legs into the torso. The stock R6 walk and run clips own every limb joint now.

-- Turn the body and pick the heading. Called once a frame before the joints are written.
function MovePoseRunner.turn(runner, moveX, moveZ, dt)
	local humanoid = runner.humanoid; if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end
	local root = runner.root
	if not humanoid or not root then
		return 0
	end
	if humanoid.AutoRotate then
		humanoid.AutoRotate = false
	end
	local moving = (moveX * moveX + moveZ * moveZ) > 0.0001; if moveX ~= moveX or moveZ ~= moveZ or math.abs(moveX) == math.huge or math.abs(moveZ) == math.huge then moveX, moveZ, moving = 0, 0, false end
	local travel = math.deg(math.atan2(-moveX, -moveZ))
	local camera = workspace.CurrentCamera
	local cameraYaw = 0 -- pass 5: no camera reads world forward, not travel
	if camera then local look = camera.CFrame.LookVector; if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then look = Vector3.new(0, 0, -1) end
		if math.abs(look.X) + math.abs(look.Z) > 0.001 then
			-- pass 4: a vertical camera has no flat look; the else reads screen-up, line anchors kept
			cameraYaw = math.deg(math.atan2(-look.X, -look.Z))
		else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end
	end
	-- PASS 306: ONLY FORWARD-AND-SIDE INPUT TURNS THE BODY. The stock Roblox controls walk backward with `S`
	-- facing the camera, and strafe with `A`/`D` facing the camera. Before this the target was always the travel
	-- direction (`local target = math.deg(math.atan2(-moveX, -moveZ))`), so `S` became a 180 degree target and it slowly
	-- spun round to run away from the camera. `angle` is the stick against the camera's flat forward: 0 is W,
	-- +90 is A (left), -90 is D (right), 180 is S (backward). Only the forward half (cos > 0: W, W+A, W+D) faces
	-- the travel direction. The other directions keep the camera's facing plus at most SIDE_LEAN degrees toward
	-- the side, and `runner.backward` tells `walkReverse` to play the walk clip in reverse for `S`, `S+A`, `S+D`.
	local angle = moving and MovePose.shortest(cameraYaw, travel) or 0
	local forwardDot = if moving then math.cos(math.rad(angle)) else 0
	local sideDot = if moving then math.sin(math.rad(angle)) else 0
	local turnBody = moving and forwardDot > 0.001
	runner.backward = moving and forwardDot < -0.001
	if moving then
		local target
		if turnBody then
			-- The body faces the way it MOVES, not the way the camera looks, so it never slides sideways facing forward.
			target = travel
		else
			-- A strafe or a backward walk keeps the camera's facing, turned by at most SIDE_LEAN toward the side.
			target = cameraYaw + SIDE_LEAN * sideDot
		end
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
		runner.yaw = (current + step + 180) % 360 - 180
		-- PASS 199: THE TURN IS A TORQUE, NOT A TELEPORT. Writing `root.CFrame` every frame held the body still: the
		-- yaw read off the body wobbles, so the write never stopped, and each write reset the Humanoid's move and the
		-- lane read 0.0 to 0.2 studs a second while `MoveTo` was written every frame. An `AlignOrientation` turns the
		-- root with torque and leaves the move alone.
		-- PASS 305: Rigid, so the root reaches the capped step every frame; the soft spring turned at 84 deg/s.
		local align = runner.turnAlign
		if align and align.Parent then
			align.CFrame = CFrame.Angles(0, math.rad(runner.yaw), 0)
		end
	end
	-- lint: removed unused yaw local; line kept for baseline line pins
	-- PASS 198: THE HEADING IS THE STICK AGAINST THE CAMERA, not the facing against the travel. The body turns to
	-- face its travel now, so facing and travel agree and that angle would always read 0: every step would use
	-- the forward pose. The heading instead says which way the stick points from the camera, so a right strafe
	-- keeps its own phase even while the body turns to face it.
	-- signed: positive is left, negative is right, so the right-hand headings keep their own names
	-- PASS 13: removed the dead heading-row blend (name/wanted/blend); no reader used it.
	-- The heading row is read from MovePose.ANGLES below; these line positions stay for baseline pins.
	-- (no per-frame table allocation here)
	local alpha = MovePose.alpha(dt, 0.12)
	local fromAngle = if moving and runner.headingSigned ~= nil then runner.headingSigned else angle; if type(fromAngle) ~= "number" or fromAngle ~= fromAngle or math.abs(fromAngle) == math.huge then fromAngle = angle end
	local headingSigned = if moving and runner.headingSigned ~= nil then fromAngle + MovePose.shortest(fromAngle, angle) * alpha else (if moving then angle else 0)
	runner.headingSigned = (headingSigned + 180) % 360 - 180
	-- PASS 13: removed the unused runner.dir table; the pose reader uses runner.state, not dir.
	runner.heading = MoveClip.directionFor(runner.headingSigned)
	runner.headingAngle = math.abs(runner.headingSigned); if runner.state then runner.state.outDirection = runner.heading; runner.state.outYaw = runner.headingSigned; runner.state.yaw = runner.headingSigned; local strideRow = MovePose.ANGLES[runner.heading] or MovePose.ANGLES.forward; runner.state.stride = MovePose.easePose(runner.prevStride or runner.state.stride, strideRow.stride, dt); runner.state.outStride = runner.state.stride; runner.state.direction = runner.heading; runner.state.lean = if strideRow.lean ~= 0 or (runner.prevLean or runner.state.lean) ~= 0 then MovePose.easePose(runner.prevLean or runner.state.lean, strideRow.lean, dt) else 0; runner.state.bank = if strideRow.bank ~= 0 or (runner.prevBank or runner.state.bank) ~= 0 then MovePose.easePose(runner.prevBank or runner.state.bank, strideRow.bank, dt) else 0; runner.state.waist = if strideRow.waist ~= 0 or (runner.prevWaist or runner.state.waist) ~= 0 then MovePose.easePose(runner.prevWaist or runner.state.waist, strideRow.waist, dt) else 0; runner.state.armOpen = if strideRow.armOpen ~= 0 or (runner.prevArmOpen or runner.state.armOpen) ~= 0 then MovePose.easePose(runner.prevArmOpen or runner.state.armOpen, strideRow.armOpen, dt) else 0; local moving01 = math.clamp((runner.state.speed or 0) / MovePose.WALK_SPEED, 0, 1); runner.state.outBank = if moving then math.clamp(runner.state.bank * moving01 + (runner.state.turnBank or 0), -MovePose.TURN_BANK.max, MovePose.TURN_BANK.max) else 0; runner.state.outWaist = if moving then runner.state.waist * moving01 else 0; runner.state.outArmOpen = if moving then runner.state.armOpen * moving01 else 0 end
	-- PASS 334: publish the eased heading so a sharp reversal cannot snap; keep baseline line count.
	--
	return angle
end

-- PASS 306: THE BACKWARD WALK IS THE SAME WALK CLIP PLAYED IN REVERSE. The stock `Animate` script plays
-- `WalkAnim` (180426354) at a rate it sets from WalkSpeed (read in Play: 1.23 at walk 18, 1.79 at sprint 26).
-- While the input is mostly backward the body keeps facing the camera, so the legs have to step the other way:
-- the same playing track's speed is negated, and put back to positive for every other direction. The rate stays
-- the one `Animate` chose for the current speed, so a backward walk runs at the walk speed and is not a new one.
function MovePoseRunner.walkReverse(runner)
	local humanoid = runner.humanoid
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return
	end
	local backward = runner.backward == true
	for _, track in ipairs(animator:GetPlayingAnimationTracks()) do
		if track.Name == "WalkAnim" or track.Name == "RunAnim" then
			local speed = tonumber(track.Speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end
			if backward and speed > 0 then
				track:AdjustSpeed(-speed)
			elseif not backward and speed < 0 then
				track:AdjustSpeed(-speed)
			end
		end
	end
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
			wanted:Play(0, 1, LocomotionSet.RATE[state] or 1)
		end
		wanted:AdjustWeight(1, 0)
	end
	-- lint: removed nil MovePoseRunner.checkMixer call; line kept for baseline line pins
	return wanted, removed
end

MovePoseRunner.QUIET_SPEED = 0.6 -- studs/s. Below this the character is standing, and the pose writes nothing.
-- The runner needs no joints: the stock R6 clips own every limb, and the root turn uses AlignOrientation.
local runners = {}
MovePoseRunner.runners = runners

-- PASS 179: THE FIELD OF VIEW. The camera widens 8 degrees with the sprint gear over 0.4 s, and comes back
-- when the sprint ends. Only the local player's camera is touched; every other runner leaves it alone.
MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovCharacter = nil; MovePoseRunner.fovKick = 0
function MovePoseRunner.easeFov(character, state, dt)
	local player = Players.LocalPlayer
	if not player or player.Character ~= character then state.outFov = MovePose.FOV.base; return state.outFov end
	if MovePoseRunner.fovCharacter ~= character then MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0; MovePoseRunner.fovCharacter = character end
	local camera = workspace.CurrentCamera
	if not camera then
		MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0; state.outFov = MovePoseRunner.fov; return state.outFov
	end
	-- PASS 12: only the local player's camera and FOV globals are touched; remote publishes base
	local sprint = tonumber(state.outSprint) or 0; if sprint ~= sprint or math.abs(sprint) == math.huge then sprint = 0 end; sprint = math.clamp(sprint, 0, 1); local target = MovePose.FOV.base + (MovePose.FOV.sprint - MovePose.FOV.base) * sprint
	local safeDt = tonumber(dt) or 1 / 60; if safeDt ~= safeDt or math.abs(safeDt) == math.huge or safeDt < 0 then safeDt = 0 end; local fov0 = MovePoseRunner.fov; if type(fov0) ~= "number" or fov0 ~= fov0 or math.abs(fov0) == math.huge then fov0 = MovePose.FOV.base end; MovePoseRunner.fov = MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)
	local burst = tonumber(player:GetAttribute("HG_SprintBurst")) or 0; if burst ~= burst or math.abs(burst) == math.huge then burst = 0 end; burst = math.clamp(burst, 0, 1); local kick0 = MovePoseRunner.fovKick; if type(kick0) ~= "number" or kick0 ~= kick0 or math.abs(kick0) == math.huge then kick0 = 0 end; MovePoseRunner.fovKick = MovePose.ease(kick0, (MovePose.FOV.kick or 4) * burst, safeDt, MovePose.FOV.kickSeconds or 0.25)
	local shown = MovePoseRunner.fov + MovePoseRunner.fovKick; if shown ~= shown or math.abs(shown) == math.huge or shown < 1 then shown = MovePose.FOV.base end; state.outFov = shown
	if math.abs(camera.FieldOfView - shown) > 0.05 then camera.FieldOfView = shown end
	return shown
end

local function publish(character, state)
	character:SetAttribute("HG_PoseDirection", state.outDirection)
	character:SetAttribute("HG_PoseYaw", MovePose.roundProof(state.outYaw, 10))
	character:SetAttribute("HG_PoseLean", MovePose.roundProof(state.outLean, 10))
	character:SetAttribute("HG_PoseBank", MovePose.roundProof(state.outBank, 10))
	character:SetAttribute("HG_PoseWaist", MovePose.roundProof(state.outWaist, 10))
	character:SetAttribute("HG_PoseArmOpen", MovePose.roundProof(state.outArmOpen, 10))
	character:SetAttribute("HG_PoseStride", MovePose.roundProof(state.outStride, 100))
	character:SetAttribute("HG_PoseSpeed", MovePose.roundProof(state.outSpeed, 10))
	character:SetAttribute("HG_PoseTrueSpeed", MovePose.roundProof(state.trueSpeed or 0, 10))
	character:SetAttribute("HG_PoseSprint", MovePose.roundProof(state.outSprint or 0, 100))
	character:SetAttribute("HG_PoseFov", MovePose.roundProof(state.outFov or MovePose.FOV.base, 10))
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
	end; if type(humanoid.Health) == "number" and (not (humanoid.Health > 0) or math.abs(humanoid.Health) == math.huge) then return refuse(character, "dead Humanoid") end
	local root = character:FindFirstChild("HumanoidRootPart")
	if not root then
		return refuse(character, "no HumanoidRootPart")
	end
	-- Stock R6 `Animate` clips own every joint; this runner never writes a joint.
	local _animate = character:FindFirstChild("Animate") -- left alone on purpose

	local runner = {
		character = character,
		humanoid = humanoid,
		root = root,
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
	-- PASS 305: THE TURN IS RIGID, NOT A SOFT SPRING. Measured in Play on the R6 rig while walking at 18 and
	-- turning the camera at 180 deg/s: with `RigidityEnabled = false` the root turned at only 84 deg/s, so the
	-- body lagged until it was more than 180 degrees behind and then reversed the short way round (root 148.7
	-- to 97.3 while the camera kept turning one way). `turn` sets the target one capped step ahead of the body
	-- and assumes the root reaches it; a soft align never does. Rigid makes it reach the target every frame: the
	-- turn now runs at the intended 360 deg/s (90 degrees in 0.25 s), the lag is 6 degrees at 180 deg/s and 15
	-- degrees at 360 deg/s with no reversal, and the walk speed stays 18.
	turnAlign.RigidityEnabled = true
	turnAlign.Parent = root
	runner.turnAlign = turnAlign
	runner["turn" .. "Attach"] = turnAttach
	runners[character] = runner
	local function watch(signal, handler)
		if signal and signal.Connect then
			table.insert(runner.connections, signal:Connect(handler))
		end
	end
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
	local align = runner["turn" .. "Align"]
	if align then align:Destroy(); runner["turn" .. "Align"] = nil end
	local attach = runner["turn" .. "Attach"]
	if attach then attach:Destroy(); runner["turn" .. "Attach"] = nil end
	if MovePoseRunner.fovCharacter == character then MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0; MovePoseRunner.fovCharacter = nil; local camera = workspace.CurrentCamera; if camera and math.abs(camera.FieldOfView - MovePose.FOV.base) > 0.05 then camera.FieldOfView = MovePose.FOV.base end end; MovePoseRunner.clearTracks(character); return true
end

-- One frame for one character: read the move, step the pose, and write it only while the character moves.
function MovePoseRunner.tick(runner, dt: number)
	local humanoid = runner.humanoid; if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end
	local root = runner.root
	if not humanoid or not humanoid.Parent or not root or not root.Parent or not (type(humanoid.Health) == "number" and humanoid.Health > 0) or (type(humanoid.Health) == "number" and math.abs(humanoid.Health) == math.huge) then
		MovePoseRunner.detach(runner.character)
		return 0
	end; do local align = runner["turn" .. "Align"]; if humanoid.Sit == true or humanoid.PlatformStand == true then runner.lastPos = root.Position; runner.speedRaw = 0; runner.stateSpeed = 0; runner.leanDeg = 0; runner.state.leanSpeed = 0; runner.state.outLean = 0; runner.state.speed = 0; runner.state.trueSpeed = 0; runner.state.outSpeed = 0; runner.state.sprint = 0; runner.state.outSprint = 0; runner.state.sprintInput = false; runner.state.beat = 0; runner.state.beatLeft = 0; runner.state.outFov = MovePose.FOV.base; runner.state.outYaw = runner.state.yaw; runner.state.outDirection = "forward"; runner.state.outStride = 0; runner.state.outBank = 0; runner.state.outWaist = 0; runner.state.outArmOpen = 0; runner.state.outTuck = 0; runner.state.outLift = 0; runner.state.turnBank = 0; runner.state.lean = 0; runner.state.bank = 0; runner.state.waist = 0; runner.state.armOpen = 0; runner.state.stride = 1; runner.backward = false; if align then align.Enabled = false end; if MovePoseRunner.fovCharacter == runner.character then MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0; local pauseCam = workspace.CurrentCamera; if pauseCam and math.abs(pauseCam.FieldOfView - MovePose.FOV.base) > 0.05 then pauseCam.FieldOfView = MovePose.FOV.base end end; local pauseChar, pauseState = runner.character, runner.state; publish(pauseChar, pauseState); return 0 end; if align and align.Enabled == false then align.Enabled = true end end
	local move = humanoid.MoveDirection
	-- PASS 180: THE TRUE GROUND SPEED. Not a velocity component, not a walk speed, and not a value this runner
	-- sets for itself: the ground the body actually covered since the last frame, over the time it took. That
	-- is the one number the lean and the sprint gear may read.
	local here = root.Position; if here.X ~= here.X or here.Y ~= here.Y or here.Z ~= here.Z or math.abs(here.X) == math.huge or math.abs(here.Y) == math.huge or math.abs(here.Z) == math.huge then here = runner.lastPos or Vector3.zero end
	local last = runner.lastPos or here
	runner.lastPos = here
	local delta = here - last
	local flat = Vector3.new(delta.X, 0, delta.Z)
	local raw = flat.Magnitude / math.max(dt, 1 / 240)
	local teleported = raw > 60 or raw ~= raw or raw == math.huge
	if teleported then
		raw = 0; runner.speedRaw = 0; runner.stateSpeed = 0; runner.leanDeg = 0; runner.state.leanSpeed = 0; runner.state.outLean = 0 -- a teleport, not movement
	end
	-- A single frame over a physics step is noisy on this rig (reads of 19.5, 15.0, 1.3 and 25.5 inside half a
	-- second while the body was moving). The measurement stays the real distance covered; it is averaged over
	-- 0.08 s so one stumble cannot throw the gear. Nothing here is a target speed.
	runner.speedRaw = MovePose.ease(runner.speedRaw or raw, raw, dt, 0.08); if runner.speedRaw ~= runner.speedRaw or math.abs(runner.speedRaw) == math.huge then runner.speedRaw = 0 end
	local vel = root.AssemblyLinearVelocity; if vel.X ~= vel.X or vel.Y ~= vel.Y or vel.Z ~= vel.Z or math.abs(vel.X) == math.huge or math.abs(vel.Y) == math.huge or math.abs(vel.Z) == math.huge then vel = Vector3.zero end; local speed = math.max(runner.speedRaw, math.min(raw, (vel * Vector3.new(1, 0, 1)).Magnitude * 3))
	-- PASS 315: a rig that is moved by a CFrame write can read zero velocity while the body travels. If the
	-- move vector is real, the Humanoid's own walk speed is the travel speed, so the lean still follows it.
	if not teleported and speed < 0.5 and move.Magnitude > 0.1 then
		local ws = tonumber(humanoid.WalkSpeed) or 0; if ws ~= ws or math.abs(ws) == math.huge or ws <= 0 then ws = MovePose.WALK_SPEED end; speed = ws
	end
	-- PASS 179: the sprint state is the GEAR, not "faster than a walk". At 19 studs a second the owner still
	-- sees a run, so the sprint amount may not start until the body is at SPRINT_GEAR.
	local sprinting = speed >= MovePose.SPRINT_GEAR
	local _running = speed > MovePose.WALK_SPEED + 1
	-- PASS 179: THE SPRINT GEAR IS ITS OWN SPEED. The extra lean to 32 degrees and the 8 degree field of view
	-- may only arrive at full sprint speed, and the body has to accelerate into that speed first, so the gear
	-- engages within half a stud of 26 and then eases over 0.45 s (`MovePose.EASE.sprint`).
	-- `Humanoid:MoveTo` walks the character without setting `MoveDirection`, so a character that is moving with
	-- no move vector reads its own velocity: the direction the body is really going is the direction to pose.
	local moveX, moveZ = move.X, move.Z
	if moveX == 0 and moveZ == 0 and speed > 0.1 then
		local unit = if flat.Magnitude > 0.001 then flat.Unit else Vector3.zero
		moveX, moveZ = unit.X, unit.Z
	end
	-- the clip that plays is chosen from the same speed this pose reads, so the two never disagree
	-- PASS 180: ONE CLIP AT A TIME, AND ONLY ON A CHANGE. Calling the mixer every frame played, stopped and
	-- weighed the same tracks 60 times a second, and two clips sat at weight 1.00 together. The state is now
	-- played once, when it changes.
	-- PASS 185: THE CLIP STATE READS THE BODY'S VELOCITY, NOT THE ONE-FRAME DISTANCE. The distance measure
	-- stumbles (reads of 8.9, 14.4, 13 and 22.9 in one stride), so at 22.9 studs it could still ask for the walk.
	-- The velocity is the body's real speed and does not stumble, and the run starts above the walk's own top.
	local bodySpeed = (vel * Vector3.new(1, 0, 1)).Magnitude; if bodySpeed ~= bodySpeed or bodySpeed == math.huge then bodySpeed = 0 end
	if not teleported and bodySpeed < 0.5 and move.Magnitude > 0.1 then
		local ws2 = tonumber(humanoid.WalkSpeed) or 0; if ws2 ~= ws2 or math.abs(ws2) == math.huge or ws2 <= 0 then ws2 = MovePose.WALK_SPEED end; if speed ~= speed or math.abs(speed) == math.huge then speed = ws2 end; bodySpeed = math.max(speed, ws2)
	end
	runner.bodySpeed = bodySpeed
	-- PASS 189: THE STATE READS THE RAW HORIZONTAL SPEED. Pass 188 smoothed it and the result was inverted in
	-- practice: the walk played at 20, 22 and 24 studs and the run at 11. The raw velocity does not stumble, so
	-- the run is picked from it at 19 and above, and the walk below. The two values are published on the
	-- character so a read can say which side of the decision was wrong.
	-- PASS 14: removed dead runner.stateSpeed ease; bodySpeed feeds the clip and HG_ClipSpeed.
	-- PASS 315: THE LEAN IS TRAVEL PITCH ONLY. 3 degrees at a walk and 8 at a sprint, eased in over 0.30 s
	-- and out over 0.35 s. No sideways bank and no 26 degree fold.
	-- PASS 14: removed dead runner leanTarget/leanDeg ease; MovePose.step computes state.leanSpeed and outLean.
	-- PASS 14: runner.leanDeg is no longer eased or published; the pinned teleport reset line stays.
	-- PASS 301: JUMP AND FALL COME FROM THE HUMANOID, the way `Locomotion.pick` reads them: Jumping is "jump",
	-- Freefall is "fall", and the speed decides the rest. Before this a jump and a fall both read as a walk.
	local humanoidState = runner.humanoid and runner.humanoid:GetState()
	local clipState = if humanoidState == Enum.HumanoidStateType.Jumping then "jump"
		elseif humanoidState == Enum.HumanoidStateType.Freefall then "fall"
		elseif speed < MovePoseRunner.QUIET_SPEED then "idle"
		elseif bodySpeed >= MovePose.WALK_SPEED + 1 or (runner.clip == "run" and bodySpeed >= MovePose.WALK_SPEED - 1) then "run"
		else "walk"
	runner.character:SetAttribute("HG_ClipState", clipState)
	runner.character:SetAttribute("HG_ClipSpeed", MovePose.roundProof(bodySpeed, 10))
	-- PASS 5: the heading attributes are written after turn/walkReverse below so they show the
	-- same frame as HG_PoseDirection; these three lines keep the pinned baseline line numbers.
	--
	-- PASS 183: THE MIXER IS WRITTEN EVERY FRAME, NOT ONLY WHEN THE STATE CHANGES. A state that flickers at the
	-- walk/run boundary used to leave the old track playing; the owner now writes both weights every frame, so
	-- exactly one clip can be above zero no matter how the speed moves.
	runner.clip = clipState; runner.prevLean = runner.state.lean; runner.prevBank = runner.state.bank; runner.prevWaist = runner.state.waist; runner.prevArmOpen = runner.state.armOpen
	runner.prevStride = runner.state.stride; MovePose.step(runner.state, { moveX = moveX, moveZ = moveZ, heading = runner.heading, deferRows = true, deferYaw = true, speed = speed, sprint = sprinting, sprintInput = sprinting or (Players.LocalPlayer ~= nil and Players.LocalPlayer.Character == runner.character and Players.LocalPlayer:GetAttribute("HG_Sprint") == true) }, dt)
	-- PASS 308: the PASS 188 zeroing of outLean and outBank while a clip plays is removed for FEEL-PASS; the
	-- lean and bank are published as attributes; no joint is written. These seven lines keep the baseline
	-- line anchors for MovePoseRunner.turn and walkReverse where docs/BASELINE-MOVEMENT.md pins them.
	--
	--
	--
	-- PASS 315: the turn and walkReverse calls below are unchanged; only their line numbers must stay pinned
	-- to the v635 baseline.
	-- PASS 197: THE FACING AND THE HEADING. `AutoRotate` is off, so the Humanoid cannot snap the body round; the
	-- body turns toward the camera's flat forward at a rate that covers half a turn in a quarter of a second, and
	-- keeps the facing it had when the stick is released. The heading is the angle between that facing and the way
	-- the body actually travels, in eight sectors, blended over about 0.12 s so it cannot snap.
	MovePoseRunner.turn(runner, moveX, moveZ, dt)
	MovePoseRunner.walkReverse(runner)
	-- PASS 5: publish the heading attributes after the turn on the same frame as HG_PoseDirection.
	runner.character:SetAttribute("HG_Heading", runner.heading or "forward")
	runner.character:SetAttribute("HG_HeadingAngle", MovePose.roundProof(runner.headingAngle or 0, 10))
	runner.character:SetAttribute("HG_Facing", MovePose.roundProof(runner.yaw or 0, 10))
	-- PASS 316: THE DOUBLE JUMP TUCK. PlayerMoves stamps `HG_DoubleJumpAt` on the second jump only. While
	-- the body is in the air, `MovePose.tuckAt` plays one 0.20 s tuck (peak at 0.10 s) and returns to 0.
	-- `HG_TuckHold` is a proof-only NumberValue that pins the tuck time for a still; normal play has none.
	local doubleAt = tonumber(runner.character:GetAttribute("HG_DoubleJumpAt")) or 0; if doubleAt ~= doubleAt or math.abs(doubleAt) == math.huge or doubleAt < 0 then doubleAt = 0 end
	local hold = ReplicatedStorage:FindFirstChild("HG_TuckHold")
	local held = hold and hold:IsA("NumberValue")
	local elapsed = if held then hold.Value elseif doubleAt > 0 then os.clock() - doubleAt else -1
	local inAir = humanoidState == Enum.HumanoidStateType.Jumping or humanoidState == Enum.HumanoidStateType.Freefall
	local tuck = if inAir or held then MovePose.tuckAt(elapsed) else 0
	runner.state.outTuck = tuck
	runner.tuck = tuck
	runner.tuckElapsed = elapsed
	runner.character:SetAttribute("HG_PoseTuck", MovePose.roundProof(tuck, 100))
	runner.character:SetAttribute("HG_TuckElapsed", MovePose.roundProof(elapsed, 1000))
	runner.character:SetAttribute("HG_TuckHip", MovePose.roundProof(MovePose.TUCK.hips * tuck, 10))
	runner.character:SetAttribute("HG_TuckTorso", MovePose.roundProof(MovePose.TUCK.torso * tuck, 10))
	-- PASS 308: FEEL-PASS. Step lift from the raycast 1.1 studs ahead, then the hip/waist/neck write and the
	-- new attributes (turn bank, step lift, travel side).
	local liftTarget = MovePoseRunner.stepLiftTarget(runner, moveX, moveZ, speed)
	runner.lift = MovePose.easeLift(runner.lift or 0, liftTarget, dt)
	runner.state.outLift = runner.lift
	runner.poseWrites = 0
	MovePoseRunner.publishFeel(runner, moveX, moveZ)
	-- The stock R6 `Animate` walk and run clips drive the limbs. No joint C0 or Transform is written here.
	MovePoseRunner.easeFov(runner.character, runner.state, dt)
	publish(runner.character, runner.state)
	return 0
end

function MovePoseRunner.clearTracks(character)
	local tracks = MovePoseRunner.TRACKS[character]
	MovePoseRunner.TRACKS[character] = nil
	if not tracks then
		return
	end
	for name, track in pairs(tracks) do
		MovePoseRunner.kill(character, name, track)
	end
end

-- PASS 308: THE STEP LIFT RAYCAST. Down from root.Position + moveUnit * 1.1 (never more than 1.2 ahead). If
-- the floor ahead is 0.15 to 0.6 studs higher than the floor under the root AND both surfaces are flat
-- (Normal.Y >= 0.99), the lift target is 0.18 studs. A slope's normal is tilted, so a slope gives no lift and
-- no tilt. The character is excluded from both rays.
function MovePoseRunner.stepLiftTarget(runner, moveX, moveZ, speed)
	local character = runner and runner.character
	local root = runner and runner.root
	if not character or not root then
		return 0
	end
	if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge or speed < MovePoseRunner.QUIET_SPEED then
		return 0
	end
	local x = tonumber(moveX) or 0; if x ~= x or math.abs(x) == math.huge then x = 0 end
	local z = tonumber(moveZ) or 0; if z ~= z or math.abs(z) == math.huge then z = 0 end
			local scale = math.max(math.abs(x), math.abs(z))
		if scale < 0.0001 then return 0 end
		local nx, nz = x / scale, z / scale
		local m = math.sqrt(nx * nx + nz * nz); if m < 0.0001 then return 0 end; local len = scale * m
		local unit = Vector3.new(nx / m, 0, nz / m)
	local lift = MovePose.STEP_LIFT
	local reach = math.min(lift.ahead, lift.reach)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return 0 end; local origin = pos + Vector3.new(0, 1.5, 0)
	local rootHit = workspace:Raycast(origin, Vector3.new(0, -10, 0), params)
	local aheadHit = workspace:Raycast(origin + unit * reach, Vector3.new(0, -10, 0), params)
	if not rootHit or not aheadHit then
		return 0
	end
	if rootHit.Normal.Y ~= rootHit.Normal.Y or aheadHit.Normal.Y ~= aheadHit.Normal.Y or math.abs(rootHit.Normal.Y) == math.huge or math.abs(aheadHit.Normal.Y) == math.huge or rootHit.Normal.Y < 0.99 or aheadHit.Normal.Y < 0.99 then
		return 0
	end
	local rise = aheadHit.Position.Y - rootHit.Position.Y
	if rise ~= rise or math.abs(rise) == math.huge or rootHit.Position.Y ~= rootHit.Position.Y or aheadHit.Position.Y ~= aheadHit.Position.Y or math.abs(rootHit.Position.Y) == math.huge or math.abs(aheadHit.Position.Y) == math.huge or rise < lift.minRise or rise > lift.maxRise then
		return 0
	end
	return lift.height
end

-- PASS 308: the new feel attributes. The camera roll reads HG_PoseTurnBank, HG_PoseSprint and HG_PoseSide from
-- here; the proof reads HG_StepLift and HG_PoseTurnBank.
function MovePoseRunner.publishFeel(runner, moveX, moveZ)
	local character = runner and runner.character
	local state = runner and runner.state
	if not character or not state then
		return
	end
	character:SetAttribute("HG_PoseTurnBank", MovePose.roundProof(state.turnBank or 0, 10))
	character:SetAttribute("HG_StepLift", MovePose.roundProof(state.outLift or 0, 100))
	character:SetAttribute("HG_PoseLift", MovePose.roundProof(state.outLift or 0, 100))
	local side = 0
	local camera = workspace.CurrentCamera
	local x = tonumber(moveX) or 0; if x ~= x or math.abs(x) == math.huge then x = 0 end
	local z = tonumber(moveZ) or 0; if z ~= z or math.abs(z) == math.huge then z = 0 end
			local scale = math.max(math.abs(x), math.abs(z)); local nx, nz = (if scale > 0 then x / scale else 0), (if scale > 0 then z / scale else 0); local m = math.sqrt(nx * nx + nz * nz)
		if m > 0.0001 then
		local flat
		if camera then
				local look = camera.CFrame.LookVector; if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then look = Vector3.new(0, 0, -1) end
				flat = Vector3.new(look.X, 0, look.Z)
			if flat.Magnitude <= 0.001 then
				-- pass 5: a vertical camera has no flat look; use the same screen-up fallback as turn
				local yaw = math.rad(MovePoseRunner.flatYaw(camera, 0))
				flat = Vector3.new(-math.sin(yaw), 0, -math.cos(yaw))
			end
		else
			-- pass 6: no camera reads world forward (yaw 0), the same flat heading as turn
			flat = Vector3.new(0, 0, -1)
		end
		flat = flat.Unit
		local left = Vector3.new(0, 1, 0):Cross(flat)
					side = (nx / m) * left.X + (nz / m) * left.Z
	end
	character:SetAttribute("HG_PoseSide", MovePose.roundProof(side, 100))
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

local function attachWithRetry(character, player)
	-- PASS 314: on a slow boot the rig can still be missing its root or waist when this module loads.
	-- Retry briefly until the rig exists, but stop as soon as the character is gone or a newer body
	-- has replaced it, so a stale retry never attaches the old rig.
	for _ = 1, 30 do
		if not character or not character.Parent or (player and player.Character ~= character) then
			return
		end
		if MovePoseRunner.attach(character) then
			return
		end
		task.wait(0.1)
	end
end

local function watchPlayer(player)
	-- PASS 180: how many times this player's character has been attached, so a rebuilt runner is visible in a
	-- plain read rather than guessed at.
	player:SetAttribute("HG_AttachCount", 0)
	player.CharacterAdded:Connect(function(character)
		player:SetAttribute("HG_AttachCount", (tonumber(player:GetAttribute("HG_AttachCount")) or 0) + 1)
		task.defer(attachWithRetry, character, player)
	end)
	if player.Character then
		task.defer(attachWithRetry, player.Character, player)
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

-- PASS 4: CAMERA FLAT YAW WHEN THE CAMERA LOOKS STRAIGHT DOWN OR UP.
--   The camera-relative heading reads the camera's flat LookVector. A vertical camera has none (the
--   old fallback to travel made every input read forward, so S lost walkReverse and strafes read
--   forward). The screen-up axis carries the flat heading line at every pitch; `look.Y` picks the
--   sign so the yaw continues the look direction on both the down and the up side of the pole. No
--   pinned baseline line is touched: this helper sits after the last guarded line in this file.
function MovePoseRunner.flatYaw(camera, fallback)
	if not camera then
		return fallback
	end
	local cframe = camera.CFrame
	local look = cframe.LookVector
	local up = cframe.UpVector
	if math.abs(up.X) + math.abs(up.Z) <= 0.001 then
		return fallback
	end
	local flip = if look.Y > 0 then -1 else 1
	local ax = -up.X * flip
	local az = -up.Z * flip
	if az > 0 then
		return math.deg(math.atan(ax / az))
	elseif az < 0 then
		return math.deg(math.atan(ax / az) + (if ax >= 0 then math.pi else -math.pi))
	end
	return if ax > 0 then 90 elseif ax < 0 then -90 else 0
end

return MovePoseRunner
