--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- R6 only: the pickaxe swing is one code clip - `Shared/PickaxeClip` - written on the R6 joints.
--
-- WHAT IT DOES
--   The arm is driven from `PickaxeClip`'s keys on the joints R6 has: `Right Shoulder` takes the pitch (with
--   the elbow fold added, because R6 has no elbow joint) and the roll, and `RootJoint` takes the waist as a
--   pitch capped at 8 degrees. The clip is 20 frames at 30 fps (0.667 s), contact on frame 7 (0.2333 s).
--   The blow fires once on the contact frame; damage, dust and sound use that one call.
--
-- THE WRITER
--   Writing `Right Shoulder.C0` in PreSimulation changed the property and the attributes, but two later writers
--   put the shoulder back before the screen drew: `MoveFeel` restored `Right Shoulder.C0` to its rest value
--   every render frame while idle, and the R6 Animator writes `Transform` each frame. The writer is the same
--   cascade the animation system uses: PreSimulation advances the clip clock, and a `BindToRenderStep` callback
--   at `Enum.RenderPriority.Character.Value + 10` writes `shoulder.Transform = shoulderBase * shoulderPose`
--   after the Animator and after `MoveFeel` (Character + 1).
--
-- THE TOOL CANNOT FLOAT OR LAG
--   The pickaxe is held by a Motor6D (Part0 = `Right Arm`, Part1 = Handle), installed by `Pickaxe.grip` when
--   the tool reaches the arm. A joint is rigid: the arm turns, the pickaxe turns in the same frame. Nothing
--   here writes the grip.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))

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

local active = {} -- character -> state
local anchors = {} -- character -> the joint pose at equip, so a swing cannot build on a swing

local function handOf(character)
	return character:FindFirstChild("Right Arm")
end

-- PASS 317: R6 joint lookup. The R6 arm is `Right Arm`, its shoulder is the `Right Shoulder` Motor6D under
-- the Torso, and the hip/waist is `RootJoint` on the HumanoidRootPart.
local function r6JointOf(character, name: string)
	for _, item in ipairs(character:GetDescendants()) do
		if item.Name == name and item:IsA("Motor6D") then
			return item
		end
	end
	return nil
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

-- The camera shake is one piece of screen movement a player may want, so it is off unless the player asks:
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

-- Put every R6 joint back where it was. The Animator owns the arm again on the next frame.
function PickaxeSwing.release(character)
	local state = character and active[character]
	if character then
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
		-- PASS 317: R6 writes the rest offset in C0, so put the C0 captured at swing start back on release.
		if state and state.shoulder then
			pcall(function()
				if state.shoulderBaseC0 then
					state.shoulder.C0 = state.shoulderBaseC0
				end
				state.shoulder.Transform = state.shoulderBase or CFrame.identity
			end)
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
	local shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)
	if shoulder then
		anchors[character] = shoulder.Transform
	end
	return shoulder
end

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

local writerBound = false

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
	-- The stand the swing started in, kept so the release can put it back exactly.
	if hum then
		state.sit = hum.Sit
		state.platformStand = hum.PlatformStand
		state.walkSpeed = hum.WalkSpeed
		state.jumpPower = hum.JumpPower
	end
	active[character] = state
	character:SetAttribute("HG_SwingSource", state.source)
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
	if not writerBound and type(RunService.BindToRenderStep) == "function" then
		writerBound = true
		RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY, function()
			for who, current in pairs(active) do
				local live = current.shoulder
				if live and live.Parent and current.visiblePose then
					live.Transform = current.shoulderBase * current.visiblePose
					if current.measureContact then
						current.measureContact = false
						measure(who, current, "Contact")
					end
				end
			end
		end)
	end
	print(string.format("[Swing] %s stage %d %s: %s", state.kind, stage, strike.name, state.source))
	return PickaxeClip.LENGTH
end

function PickaxeSwing.play(character, kind, onImpact)
	if not character then
		return 0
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
		if hold then
			state.elapsed = hold
			if hold >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then
				fireImpact(character, state)
				measure(character, state, "Contact")
			end
			character:SetAttribute("HG_SwingHoldAt", hold)
			continue
		end
		if state.elapsed > PickaxeClip.LENGTH then
			state.elapsed = PickaxeClip.LENGTH
		end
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
	end
end)

function PickaxeSwing.stop(character)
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
