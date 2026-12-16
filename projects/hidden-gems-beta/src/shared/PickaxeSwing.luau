--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- Pass 142: the swing is one authored clip - `Shared/PickaxeClip` - played at Action2.
--
-- WHAT CHANGED FROM PASS 140
--   Pass 140 built the arc as a table of numbers and wrote the shoulder's Transform itself. That is a
--   procedural offset, not an animation. The clip is now a real KeyframeSequence with five keys (0, 4, 7, 12,
--   20 at 30 fps, the owner's spec), uploaded as Animation asset 74454413073147 and recorded in ASSET-IDS.md, and the client
--   loads it with the Animator at `Enum.AnimationPriority.Action2` - above the character's own idle and walk,
--   below nothing else.
--
-- WHY THERE IS STILL A SECOND PATH
--   Roblox returned "0 keyframes" for every upload of that clip on 13 Dec 2026 (two text and two binary
--   uploads; `KeyframeSequenceProvider:GetKeyframeSequenceAsync` answers with an empty sequence, while a
--   Roblox-made clip answers with 28 keys). So when the track comes back empty the client drives the very
--   same five keys from `PickaxeClip` into the very same joints, in PreSimulation, on the same 30 fps clock.
--   The pose, the contact frame and the phases are identical; only the writer differs. `HG_SwingSource` says
--   which one ran, so nobody has to guess which they are looking at.
--
-- THE BLOW LANDS ON THE CONTACT FRAME
--   Damage, dust and sound are one call, fired once, when the clip's clock first reaches contact, frame 7 of 20
--   (0.2333 s), 35% into the 0.667 s swing:
--   the end of the 3 strike frames that follow the 4 wind-up frames. Not on the click, not at the end.
--
-- THE TOOL CANNOT FLOAT OR LAG
--   The pickaxe is held by a Motor6D (Part0 = RightHand, Part1 = Handle), installed by `Pickaxe.grip` when the
--   tool reaches the hand. A joint is rigid: the arm turns, the hand turns, the pickaxe turns in the same
--   frame. Nothing here writes the grip.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))
local PickaxeMotorChain = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeMotorChain"))
local PickaxeIK = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeIK"))

local PickaxeSwing = {}

PickaxeSwing.FPS = PickaxeClip.FPS
PickaxeSwing.CONTACT_FRAME = PickaxeClip.CONTACT_FRAME
PickaxeSwing.CONTACT_TIME = PickaxeClip.CONTACT_TIME
PickaxeSwing.LENGTH = PickaxeClip.LENGTH
PickaxeSwing.CLIP_ID = PickaxeClip.CLIP_ID
-- PASS 329: the visible shoulder write runs after the Animator and after MoveFeel's sprint arms.
PickaxeSwing.RENDER_NAME = "HG_PickaxeSwing_R6"
PickaxeSwing.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10
PickaxeSwing.R6_WRITER = "shoulder Transform in BindToRenderStep after Animator"
PickaxeSwing.R15_WRITER = "R15 RightShoulder, RightElbow and Waist Transforms in BindToRenderStep after Animator"
PickaxeSwing.R15_JOINTS = { "RightShoulder", "RightElbow", "Waist" }

local active = {} -- character -> state
local anchors = {} -- character -> the joint pose at equip, so a swing cannot build on a swing

local function handOf(character)
	return character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
end

local function jointOf(character, jointName: string)
	local row
	for _, entry in ipairs(PickaxeClip.JOINTS) do
		if entry.joint == jointName then
			row = entry
			break
		end
	end
	local part = character:FindFirstChild(row and row.part or "")
	local joint = part and part:FindFirstChild(jointName)
	if joint and (joint.ClassName == "AnimationConstraint" or joint:IsA("Motor6D")) then
		return joint
	end
	return nil
end

-- PASS 317: R6 joint lookup. The R6 arm is `Right Arm`, its shoulder is the `Right Shoulder` Motor6D under
-- the Torso, and the hip/waist is `RootJoint` on the HumanoidRootPart. `jointOf` above only knows the R15 names.
local function r6JointOf(character, name: string)
	for _, item in ipairs(character:GetDescendants()) do
		if item.Name == name and (item:IsA("Motor6D") or item.ClassName == "AnimationConstraint") then
			return item
		end
	end
	return nil
end

-- Pass 174: an R15 avatar has RightShoulder, RightElbow and Waist, so the same five keys drive those three
-- joints by name. The grip is already shared through Pickaxe.grip (RightHand on R15, Right Arm on R6).
local function r15JointsOf(character)
	local found = {}
	for _, name in ipairs(PickaxeSwing.R15_JOINTS) do
		local joint = jointOf(character, name)
		if joint then
			found[name] = joint
		end
	end
	return found
end

local function toolOf(character)
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return child, child:FindFirstChild("Handle")
		end
	end
	return nil
end

local function shakeOn(character): boolean
	local player = Players:GetPlayerFromCharacter(character)
	return player ~= nil and player:GetAttribute("HG_CamShake") == true
end

-- Proof only: park the clip on a frame so a camera can catch the pose there. `true` means the contact frame,
-- a number means that many seconds into the clip (`HG_SwingHold = 4/30` holds the chamber).
local function holdTime(character): number?
	local player = Players:GetPlayerFromCharacter(character)
	if not player then
		return nil
	end
	local hold = player:GetAttribute("HG_SwingHold")
	local state = active[character]
	if hold == true then
		return state and state.contactTime or PickaxeClip.CONTACT_TIME
	end
	if type(hold) == "number" and hold >= 0 then
		return math.min(hold, PickaxeClip.LENGTH)
	end
	return nil
end

-- The camera shake is the one piece of screen movement a player may want, so it is off unless the player asks:
-- `/shake` sets HG_CamShake on the local player, and neither the hit nor the seam depends on it.
local function camShake(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	task.spawn(function()
		for frame = 1, 4 do
			local k = (4 - frame + 1) / 4
			humanoid.CameraOffset = Vector3.new(0, -0.09 * k, 0)
			RunService.RenderStepped:Wait()
		end
		humanoid.CameraOffset = Vector3.zero
	end)
end

-- The blow. One call per swing, on the contact frame, from the clip's own clock.
local function fireImpact(character, state)
	if state.fired then
		return
	end
	state.fired = true
	state.firedAt = state.elapsed
	local contactFrame = state.contactFrame or PickaxeClip.CONTACT_FRAME
	local stage = state.comboStage or 1
	local comboName = state.comboName or state.kind or "swing"
	local contactWall = workspace:GetServerTimeNow()
	character:SetAttribute("HG_ImpactFrame", contactFrame)
	character:SetAttribute("HG_ImpactStage", stage)
	character:SetAttribute("HG_ImpactName", comboName)
	character:SetAttribute("HG_ImpactAt", state.elapsed)
	character:SetAttribute("HG_ImpactSource", state.source)
	character:SetAttribute("HG_MarkerWall", contactWall)
	character:SetAttribute("HG_ContactFrame", contactFrame)
	character:SetAttribute("HG_ContactWall", contactWall)
	character:SetAttribute("HG_ContactDelay", if state.startedWall then contactWall - state.startedWall else state.elapsed)
	character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
	print(string.format("[Swing] contact: stage %d %s frame %d at %.4f s (%s)",
		stage, comboName, contactFrame, state.elapsed, state.source))
	if state.onImpact then
		local ok, err = pcall(state.onImpact)
		if not ok then
			print("[Swing] impact callback failed: " .. tostring(err))
		end
	end
	if shakeOn(character) then
		camShake(character)
	end
end

-- Put every joint back where it was. The Animator owns the arms again on the next frame.
-- Pass 161: ONE release, called by every way a swing can end, so nothing survives it: the track stops, the motor
-- chain and the IK control go, the shoulder returns to the pose it held at equip, and the humanoid is put back in
-- the stand it started in. A leftover sit, platform stand or camera offset is the kneel and the hidden pick.
function PickaxeSwing.release(character)
	local state = character and active[character]
	if state and state.track then
		pcall(function()
			state.track:Stop(0.05)
		end)
	end
	if character then
		if state and state.chain then
			PickaxeMotorChain.finish(character)
		else
			PickaxeMotorChain.clear(character)
		end
		PickaxeIK.clear(character)
		active[character] = nil
		local hum = character:FindFirstChildOfClass("Humanoid")
		if hum then
			hum.CameraOffset = Vector3.zero
			local startedSitting = state ~= nil and state.sit == true
			local startedFrozen = state ~= nil and state.platformStand == true
			hum.Sit = startedSitting
			hum.PlatformStand = startedFrozen
			if state and state.walkSpeed then
				hum.WalkSpeed = state.walkSpeed
			end
			if state and state.jumpPower then
				hum.JumpPower = state.jumpPower
			end
		end
		local anchor = anchors[character] or (state and state.shoulderBase)
		local joint = jointOf(character, "RightShoulder")
		if joint and anchor then
			pcall(function()
				joint.Transform = anchor
			end)
		end
		-- PASS 317: R6 writes the rest offset in C0, so put the C0 captured at swing start back on release.
		if state and state.r6 then
			if state.shoulder then
				pcall(function()
					if state.shoulderBaseC0 then
						state.shoulder.C0 = state.shoulderBaseC0
					end
					state.shoulder.Transform = state.shoulderBase or CFrame.identity
				end)
			end
			state.visiblePose = nil
		end
		if state and state.r15 then
			for name, base in pairs(state.r15Base or {}) do
				local joint = state.r15Joints and state.r15Joints[name]
				if joint and joint.Parent then
					pcall(function()
						joint.Transform = base
					end)
				end
			end
			state.visiblePose = nil
		end
	end
	return true
end

-- Bind on equip: keep the joint's own pose as the base every swing returns to.
function PickaxeSwing.attach(tool, character)
	if not character or not tool or not tool:IsA("Tool") then
		return nil
	end
	local joint = jointOf(character, "RightShoulder")
	if joint then
		anchors[character] = joint.Transform
	end
	return joint
end

-- Pass 161: an unequip in the middle of a swing used to leave the IK control on the Humanoid: the arm stayed
-- where the target was and the pick was held in a pose that never ended. Detach now releases everything.
function PickaxeSwing.detach(_tool, character)
	if character then
		PickaxeSwing.release(character)
		anchors[character] = nil
	end
	return true
end

-- The tool's own frame at rest and at the contact, for the proof: the fist, the handle centre, the head end.
local function measure(character, state, label: string)
	local _, handle = toolOf(character)
	local hand = handOf(character)
	if not handle or not hand or not handle:IsA("BasePart") then
		return
	end
	local headEnd = (handle :: BasePart).CFrame * Vector3.new((handle :: BasePart).Size.X * 0.5, 0, 0)
	character:SetAttribute("HG_Handle" .. label, (handle :: BasePart).CFrame.Position)
	character:SetAttribute("HG_Head" .. label, headEnd)
	character:SetAttribute("HG_Hand" .. label, (hand :: BasePart).CFrame.Position)
	character:SetAttribute("HG_HandToHead" .. label, ((hand :: BasePart).CFrame.Position - headEnd).Magnitude)
	if state then
		state[label] = true
	end
end

-- PASS 290: THE CLIP ROUTE IS DROPPED. The uploaded asset 74454413073147 loads with 0 keyframes, so a track has
-- a length and no poses. The arm is driven from `PickaxeClip`'s keys on the joints R6 has: `Right Shoulder` takes
-- the pitch (with the elbow fold added, because R6 has no elbow joint) and the roll, and `RootJoint` takes the
-- waist as a pitch capped at 8 degrees.
-- PASS 329: WHY THE ARM STILL READ FROZEN. Writing `Right Shoulder.C0` in PreSimulation changed the property
-- and the attributes, but two later writers put the shoulder back before the screen drew: `MoveFeel` restored
-- `Right Shoulder.C0` to its rest value every render frame while idle, and the R6 Animator writes
-- `Transform` each frame. The writer is now the same cascade the animation system uses: PreSimulation advances the
-- clip clock, and a `BindToRenderStep` callback at `Enum.RenderPriority.Character.Value + 10` writes
-- `shoulder.Transform = shoulderBase * shoulderPose` after the Animator and after `MoveFeel` (Character + 1).
-- The pickaxe follows `Right Arm` through the `HGGrip` Motor6D on `Right Arm`; the handle is never moved directly.
local writerBound = false

local function ensureWriter()
	if not writerBound and type(RunService.BindToRenderStep) == "function" then
		writerBound = true
		RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY, function()
			for who, current in pairs(active) do
				if current.r6 then
					local live = current.shoulder
					if live and live.Parent and current.visiblePose then
						live.Transform = current.shoulderBase * current.visiblePose
						if current.measureContact then
							current.measureContact = false
							measure(who, current, "Contact")
						end
					end
				elseif current.r15 and current.visiblePose then
					local pose = current.visiblePose
					for name, base in pairs(current.r15Base or {}) do
						local joint = current.r15Joints and current.r15Joints[name]
						if joint and joint.Parent then
							joint.Transform = base * (pose[name] or CFrame.identity)
						end
					end
					if current.measureContact then
						current.measureContact = false
						measure(who, current, "Contact")
					end
				end
			end
		end)
	end
end

function PickaxeSwing.playR6(character, kind, onImpact)
	-- Bare hands still swing on the same R6 arm; with no pickaxe there is no handle to measure.
	local shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)
	if not shoulder then
		print("[Swing] no Right Shoulder on this rig: no swing")
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	local stage = 1
	local requestedStage = character:GetAttribute("HG_ComboStage")
	if type(requestedStage) == "number" and requestedStage >= 1 then
		stage = math.clamp(math.floor(requestedStage), 1, PickaxeClip.COMBO_STRIKE_COUNT)
	end
	local strike = PickaxeClip.strike(stage)
	local startedWall = workspace:GetServerTimeNow()
	local state = {
		kind = kind or "swing",
		elapsed = 0,
		fired = false,
		onImpact = onImpact,
		source = "code keys on R6 joints, 20 frames at 30 fps",
		r6 = true,
		comboStage = stage,
		comboName = strike.name,
		contactFrame = strike.contactFrame,
		contactTime = strike.contactTime,
		followFrame = strike.followFrame,
		followTime = strike.followTime,
		stageFrames = strike.totalFrames,
		holdFrames = strike.holdFrames,
		startedWall = startedWall,
		shoulder = shoulder,
		shoulderBase = shoulder.Transform,
		shoulderBaseC0 = if shoulder:IsA("Motor6D") then shoulder.C0 else nil,
		visiblePose = CFrame.identity,
	}
	-- Pass 161: the stand the swing started in, kept so the release can put it back exactly.
	if hum then
		state.sit = hum.Sit
		state.platformStand = hum.PlatformStand
		state.walkSpeed = hum.WalkSpeed
		state.jumpPower = hum.JumpPower
	end
			active[character] = state
	character:SetAttribute("HG_SwingSource", state.source)
	character:SetAttribute("HG_SwingRig", "R6")
	character:SetAttribute("HG_SwingWriter", PickaxeSwing.R6_WRITER)
	character:SetAttribute("HG_SwingWriterPriority", PickaxeSwing.RENDER_PRIORITY)
	character:SetAttribute("HG_ComboStage", stage)
	character:SetAttribute("HG_ComboName", strike.name)
	character:SetAttribute("HG_ContactFrame", strike.contactFrame)
	character:SetAttribute("HG_ContactTime", strike.contactTime)
	character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
	character:SetAttribute("HG_SwingFrames", strike.frames)
	character:SetAttribute("HG_SwingHoldFrames", strike.holdFrames)
	character:SetAttribute("HG_SwingStageFrames", strike.totalFrames)
	character:SetAttribute("HG_ComboTotalFrames", PickaxeClip.COMBO_TOTAL_FRAMES)
	character:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.COMBO_TOTAL_SECONDS)
	character:SetAttribute("HG_SwingStartWall", startedWall)
	character:SetAttribute("HG_ComboFollowFrame", strike.followFrame)
	character:SetAttribute("HG_ComboFollowTime", strike.followTime)
	character:SetAttribute("HG_ComboHold", strike.holdFrames)
	character:SetAttribute("HG_ComboStageFrames", strike.totalFrames)
	measure(character, state, "Rest")
	ensureWriter()
	print(string.format("[Swing] %s stage %d %s: %s", state.kind, stage, strike.name, state.source))
	return PickaxeClip.LENGTH
end

-- Pass 174: the R15 route. The place loads some players on R15, so the same five keys and combo rows play on
-- RightShoulder, RightElbow and Waist. Base Transforms are captured at swing start and written after the Animator.
function PickaxeSwing.playR15(character, kind, onImpact)
	local joints = r15JointsOf(character)
	if not joints.RightShoulder then
		print("[Swing] no R15 RightShoulder on this rig: no swing")
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	local stage = 1
	local requestedStage = character:GetAttribute("HG_ComboStage")
	if type(requestedStage) == "number" and requestedStage >= 1 then
		stage = math.clamp(math.floor(requestedStage), 1, PickaxeClip.COMBO_STRIKE_COUNT)
	end
	local strike = PickaxeClip.strike(stage)
	local startedWall = workspace:GetServerTimeNow()
	local base = {}
	for name, joint in pairs(joints) do
		base[name] = joint.Transform
	end
	local state = {
		kind = kind or "swing",
		elapsed = 0,
		fired = false,
		onImpact = onImpact,
		source = "code keys on R15 joints, 20 frames at 30 fps",
		r6 = false,
		r15 = true,
		comboStage = stage,
		comboName = strike.name,
		contactFrame = strike.contactFrame,
		contactTime = strike.contactTime,
		followFrame = strike.followFrame,
		followTime = strike.followTime,
		stageFrames = strike.totalFrames,
		holdFrames = strike.holdFrames,
		startedWall = startedWall,
		r15Joints = joints,
		r15Base = base,
		pose = {},
		visiblePose = nil,
	}
	if hum then
		state.sit = hum.Sit
		state.platformStand = hum.PlatformStand
		state.walkSpeed = hum.WalkSpeed
		state.jumpPower = hum.JumpPower
	end
	active[character] = state
	character:SetAttribute("HG_SwingSource", state.source)
	character:SetAttribute("HG_SwingRig", "R15")
	character:SetAttribute("HG_SwingWriter", PickaxeSwing.R15_WRITER)
	character:SetAttribute("HG_SwingWriterPriority", PickaxeSwing.RENDER_PRIORITY)
	character:SetAttribute("HG_ComboStage", stage)
	character:SetAttribute("HG_ComboName", strike.name)
	character:SetAttribute("HG_ContactFrame", strike.contactFrame)
	character:SetAttribute("HG_ContactTime", strike.contactTime)
	character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
	character:SetAttribute("HG_SwingFrames", strike.frames)
	character:SetAttribute("HG_SwingHoldFrames", strike.holdFrames)
	character:SetAttribute("HG_SwingStageFrames", strike.totalFrames)
	character:SetAttribute("HG_ComboTotalFrames", PickaxeClip.COMBO_TOTAL_FRAMES)
	character:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.COMBO_TOTAL_SECONDS)
	character:SetAttribute("HG_SwingStartWall", startedWall)
	character:SetAttribute("HG_ComboFollowFrame", strike.followFrame)
	character:SetAttribute("HG_ComboFollowTime", strike.followTime)
	character:SetAttribute("HG_ComboHold", strike.holdFrames)
	character:SetAttribute("HG_ComboStageFrames", strike.totalFrames)
	measure(character, state, "Rest")
	ensureWriter()
	print(string.format("[Swing] %s stage %d %s: %s", state.kind, stage, strike.name, state.source))
	return PickaxeClip.LENGTH
end

function PickaxeSwing.play(character, kind, onImpact)
	if not character then
		return 0
	end
	-- PASS 290: the clip route (IK, the uploaded track, the motor chain) is gone from the call path: the uploaded
	-- asset loads with 0 keyframes and the motor chain was measured not to move the arm. Pass 174 adds the R15
	-- route beside the R6 route: R6 writes the shoulder, R15 writes RightShoulder, RightElbow and Waist.
	local hum = character:FindFirstChildOfClass("Humanoid")
	local r6Shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)
	local r15 = (hum ~= nil and hum.RigType == Enum.HumanoidRigType.R15)
		or (not r6Shoulder and jointOf(character, "RightShoulder") ~= nil)
	if r15 then
		return PickaxeSwing.playR15(character, kind, onImpact)
	end
	return PickaxeSwing.playR6(character, kind, onImpact)
end

-- One loop for every character, in PreSimulation: the phase where a joint write reaches the rig.
RunService.PreSimulation:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			active[character] = nil
			continue
		end
		state.elapsed += dt
		local hold = holdTime(character)
		-- PASS 289: park the pose the way a player's animation stops. The track keeps playing and its own
		-- TimePosition is set, with the speed at 0. Stopping the track snaps the rig back to rest, which is why
		-- frames 0, 7 and 14 all read the same pose in pass 288.
		if hold and state.track then
			pcall(function()
				state.track:AdjustSpeed(0)
				state.track.TimePosition = hold
			end)
			state.elapsed = hold
			if hold >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			character:SetAttribute("HG_SwingHoldAt", hold)
			local okTime, timeNow = pcall(function()
				return state.track.TimePosition
			end)
			character:SetAttribute("HG_SwingTrackTime", if okTime then timeNow else -1)
			continue
		end
		if hold and state.elapsed > hold then
			state.elapsed = hold
		end
		-- a chain can never stay on a character longer than its clip: the arm always comes back
		if state.chain and os.clock() - state.chain.startedAt > PickaxeClip.LENGTH + 0.4 then
			character:SetAttribute("HG_SwingDone", state.fired)
			PickaxeSwing.release(character)
			continue
		end
		if state.r6 then
			local pose = PickaxeClip.sampleR6(state.elapsed)
			if (state.comboStage or 1) > 1 then
				pose = PickaxeClip.sampleStrikeR6(state.comboStage, state.elapsed)
			end
			state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))
			character:SetAttribute("HG_SwingFrameNow", pose.frame)
			character:SetAttribute("HG_SwingPitch", pose.pitch)
			character:SetAttribute("HG_SwingRoll", pose.roll)
			character:SetAttribute("HG_SwingRootPitch", pose.rootPitch)
			if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then
				fireImpact(character, state)
				state.measureContact = true
			end
			if state.elapsed >= PickaxeClip.LENGTH then
				character:SetAttribute("HG_SwingDone", state.fired)
				PickaxeSwing.release(character)
			end
			continue
		end
		if state.r15 then
			local pose = state.pose or {}
			state.pose = pose
			if (state.comboStage or 1) > 1 then
				PickaxeClip.sampleStrikeInto(state.comboStage, state.elapsed, pose)
			else
				PickaxeClip.sampleInto(state.elapsed, pose)
			end
			state.visiblePose = pose
			local frameNow = math.clamp(state.elapsed * PickaxeClip.FPS, 0, PickaxeClip.LENGTH_FRAMES)
			character:SetAttribute("HG_SwingFrameNow", frameNow)
			if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then
				fireImpact(character, state)
				state.measureContact = true
			end
			if state.elapsed >= PickaxeClip.LENGTH then
				character:SetAttribute("HG_SwingDone", state.fired)
				PickaxeSwing.release(character)
			end
			continue
		end
		if state.track then
			-- the clip's own clock is the authority: the blow waits for its contact frame
			local ok, clock = pcall(function()
				return state.track.TimePosition
			end)
			if ok and type(clock) == "number" and clock >= PickaxeClip.CONTACT_TIME and not state.fired then
				state.elapsed = clock
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			local done = not ok or clock >= PickaxeClip.LENGTH - 0.001
			if done then
				character:SetAttribute("HG_SwingDone", state.fired)
				PickaxeSwing.release(character)
			end
		elseif state.ik then
			-- pass 160: the hand goes where the clip says, and the blade turns with it
			PickaxeIK.setPose(state.ik, state.elapsed)
			if state.elapsed >= 4 / 30 and not state.chamber then
				state.chamber = true
				measure(character, state, "Chamber")
			end
			if state.elapsed >= PickaxeClip.CONTACT_TIME and not state.fired then
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			if state.elapsed >= 12 / 30 and not state.follow then
				state.follow = true
				measure(character, state, "Follow")
			end
			if state.elapsed >= PickaxeClip.LENGTH then
				character:SetAttribute("HG_SwingDone", state.fired)
				PickaxeSwing.release(character)
			end
		else
			-- one table for every frame of every swing: sampleInto fills it, nothing is allocated here
			local pose = PickaxeClip.sampleInto(state.elapsed, state.pose or {})
			if state.chain then
				PickaxeMotorChain.apply(state.chain, pose, state.elapsed)
			else
				for jointName, target in pairs(pose) do
					local joint = jointOf(character, jointName)
					if joint then
						local base = state.base[jointName] or joint.Transform
						local ok, err = pcall(function()
							joint.Transform = base * target
						end)
						if not ok and not state.err then
							state.err = tostring(err)
							character:SetAttribute("HG_SwingErr", state.err)
						end
					end
				end
			end
			if state.elapsed >= PickaxeClip.CONTACT_TIME and not state.fired then
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			if state.elapsed >= PickaxeClip.LENGTH then
				character:SetAttribute("HG_SwingDone", state.fired)
				PickaxeSwing.release(character)
			end
		end
	end
end)

function PickaxeSwing.stop(character)
	local state = character and active[character]
	if state and state.chain then
		PickaxeMotorChain.finish(character)
	end
	PickaxeIK.clear(character)
	if character then
		active[character] = nil
	end
end

function PickaxeSwing.length(_kind)
	return PickaxeClip.LENGTH
end

function PickaxeSwing.idle(character)
	return PickaxeSwing.release(character)
end

local function forget(character)
	if not character then
		return
	end
	active[character] = nil
	anchors[character] = nil
	PickaxeMotorChain.clear(character)
	PickaxeIK.clear(character)
end

local function watchCharacter(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.Died:Connect(function()
			forget(character)
		end)
	end
	character.AncestryChanged:Connect(function()
		if not character.Parent then
			forget(character)
		end
	end)
end

local function watchPlayer(player)
	player.CharacterAdded:Connect(function(character)
		active[character] = nil
		anchors[character] = nil
		watchCharacter(character)
	end)
	if player.Character then
		watchCharacter(player.Character)
	end
	player.CharacterRemoving:Connect(function()
		forget(player.Character)
	end)
	Players.PlayerRemoving:Connect(function(leaving)
		if leaving == player then
			forget(player.Character)
		end
	end)
end
for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)

PickaxeSwing.Players = Players

return PickaxeSwing
