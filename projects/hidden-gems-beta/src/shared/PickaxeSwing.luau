--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- R6-only pickaxe swing. The stock R6 arm is `Right Arm`, its shoulder is the `Right Shoulder`
-- Motor6D under the Torso, and the hip/waist is `RootJoint` on the HumanoidRootPart. The five clip
-- keys drive those R6 joints on the 30 fps clock; no other rig is supported here.
-- One click plays one full swing (raise, contact on frame 7, back to rest). The click's stage picks one of
-- the three pattern swings in PickaxeClip: 1 straight down, 2 left diagonal, 3 right diagonal.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))

local PickaxeSwing = {}

PickaxeSwing.FPS = PickaxeClip.FPS
PickaxeSwing.CONTACT_FRAME = PickaxeClip.CONTACT_FRAME
PickaxeSwing.CONTACT_TIME = PickaxeClip.CONTACT_TIME
PickaxeSwing.LENGTH = PickaxeClip.LENGTH
-- Pass 335: the PreSimulation clock adds dt frame by frame, so at 30/60/90/120 fps the sum can sit one
-- floating-point step below 7/30 or 20/30 on the exact frame. The same 1e-6 tolerance as
-- PickaxeClip.patternStep keeps contact on frame 7 and the end of the clip on frame 20, not one tick late.
PickaxeSwing.CLOCK_EPS = 1e-6
PickaxeSwing.CLIP_ID = PickaxeClip.CLIP_ID
-- PASS 329: the visible shoulder write runs after the Animator and after MoveFeel's sprint arms.
PickaxeSwing.RENDER_NAME = "HG_PickaxeSwing_R6"
PickaxeSwing.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10
PickaxeSwing.R6_WRITER = "shoulder C0 in BindToRenderStep after Animator"

local active = {} -- character -> state
local anchors = {} -- character -> the joint pose at equip, so a swing cannot build on a swing
local anchorJoints = {} -- Pass 16 round 4: character -> the shoulder joint the anchor came from.

local function finiteCFrame(cf): boolean
	if typeof(cf) ~= "CFrame" then
		return false
	end
	local ok, x, y, z, r00, r01, r02, r10, r11, r12, r20, r21, r22 = pcall(function()
		return cf:GetComponents()
	end)
	if not ok then
		return false
	end
	for _, n in ipairs({ x, y, z, r00, r01, r02, r10, r11, r12, r20, r21, r22 }) do
		if type(n) ~= "number" or n ~= n or n == math.huge or n == -math.huge then
			return false
		end
	end
	return true
end

-- Pass 15 round 6: headless Luau mock CFrames are tables without GetComponents; accept finite mock CFrames too.
local function finiteJointC0(cf): boolean
	if finiteCFrame(cf) then
		return true
	end
	if type(cf) ~= "table" or not cf.Position then
		return false
	end
	local p = cf.Position
	for _, n in ipairs({ p.X, p.Y, p.Z }) do
		if type(n) ~= "number" or n ~= n or math.abs(n) == math.huge then
			return false
		end
	end
	return true
end

local function handOf(character)
	return character:FindFirstChild("Right Arm")
end

-- R6 joint lookup: the shoulder is the `Right Shoulder` Motor6D under the Torso.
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
		-- Pass 13 round 11: a disabled pickaxe cannot swing or measure as a live tool.
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" and child.Enabled ~= false then
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				-- Pass 14 round 15: a hidden handle is not a visible pickaxe in hand.
				if (handle.Transparency or 0) < 1 and (handle.LocalTransparencyModifier or 0) < 1 then
					return child, handle
				end
			end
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
local camShakeToken = {}

local function camShake(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	-- Pass 8 round 11: a newer shake, a release or a death must cancel the old camera write.
	camShakeToken[character] = (camShakeToken[character] or 0) + 1
	local token = camShakeToken[character]
	task.spawn(function()
		for frame = 1, 4 do
			local live = character:FindFirstChildOfClass("Humanoid")
			if camShakeToken[character] ~= token or not live or (type(live.Health) == "number" and not (live.Health > 0)) then
				return
			end
			-- Pass 15 round 9: a non-number or infinite Health must cancel the shake too.
			local liveHealth = live.Health
			if type(liveHealth) ~= "number" or liveHealth == math.huge or liveHealth == -math.huge then
				return
			end
			local k = (4 - frame + 1) / 4
			live.CameraOffset = Vector3.new(0, -0.09 * k, 0)
			RunService.RenderStepped:Wait()
		end
		if camShakeToken[character] == token and humanoid.Parent then
			humanoid.CameraOffset = Vector3.zero
		end
		-- Pass 15 round 10: a Humanoid replaced during the shake must also get its camera offset cleared.
		local currentHum = character:FindFirstChildOfClass("Humanoid")
		if camShakeToken[character] == token and currentHum and currentHum ~= humanoid and currentHum.Parent then
			currentHum.CameraOffset = Vector3.zero
		end
	end)
end

-- The blow. One call per swing, on the contact frame, from the clip's own clock.
local function fireImpact(character, state)
	if state.fired then
		return
	end
	state.fired = true
	-- Pass 9 round 7: under lag the elapsed clock can jump past contact; report contact time, not the late frame.
	local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME
	local impactAt = math.min(state.elapsed, contactAt)
	state.firedAt = impactAt
	local contactFrame = state.contactFrame or PickaxeClip.CONTACT_FRAME
	local stage = state.swingStage or 1
	local swingName = state.swingName or state.kind or "swing"
	local contactWall = workspace:GetServerTimeNow()
	-- Pass 16 round 6: validate the wall clock at contact and keep the delay non-negative.
	if type(contactWall) ~= "number" or contactWall ~= contactWall or math.abs(contactWall) == math.huge then
		contactWall = state.startedWall or 0
	end
	local startedWall = state.startedWall
	if type(startedWall) ~= "number" or startedWall ~= startedWall or math.abs(startedWall) == math.huge then
		startedWall = nil
	end
	if startedWall and contactWall < startedWall then
		contactWall = startedWall
	end
	character:SetAttribute("HG_ImpactFrame", contactFrame)
	character:SetAttribute("HG_ImpactStage", stage)
	character:SetAttribute("HG_ImpactName", swingName)
	character:SetAttribute("HG_ImpactAt", impactAt)
	character:SetAttribute("HG_ImpactSource", state.source)
	character:SetAttribute("HG_MarkerWall", contactWall)
	character:SetAttribute("HG_ContactFrame", contactFrame)
	character:SetAttribute("HG_ContactWall", contactWall)
	character:SetAttribute("HG_ContactDelay", if startedWall then contactWall - startedWall else impactAt)
	character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
	print(string.format("[Swing] contact: stage %d %s frame %d at %.4f s (%s)",
		stage, swingName, contactFrame, impactAt, state.source))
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
	if character then
		active[character] = nil
		-- Pass 8 round 11: a release cancels any camera shake task from the old swing.
		camShakeToken[character] = (camShakeToken[character] or 0) + 1
		character:SetAttribute("HG_SwingFrameNow", nil)
		character:SetAttribute("HG_SwingPitch", nil)
		character:SetAttribute("HG_SwingRoll", nil)
		character:SetAttribute("HG_SwingRootPitch", nil)
		character:SetAttribute("HG_SwingRootTwist", nil)
		character:SetAttribute("HG_SwingElbow", nil)
		character:SetAttribute("HG_SwingWrist", nil)
		if state then
			local hum = character:FindFirstChildOfClass("Humanoid")
			if hum then
				hum.CameraOffset = Vector3.zero
				-- R6 audit round 20: the swing writes none of these fields, so re-read them live. A stance change
				-- during the swing keeps its WalkSpeed instead of being overwritten by the start snapshot.
				-- Pass 15 round 11: keep the swing-start stance as a finite fallback before reading live values.
				local startWalk, startJump = state.walkSpeed, state.jumpPower
				state.sit = hum.Sit == true
				state.platformStand = hum.PlatformStand == true
				state.walkSpeed = hum.WalkSpeed
				state.jumpPower = hum.JumpPower
				-- Pass 15 round 11: a NaN or infinite live WalkSpeed or JumpPower must not poison the restored field.
				if type(state.walkSpeed) ~= "number" or state.walkSpeed ~= state.walkSpeed or math.abs(state.walkSpeed) == math.huge then
					state.walkSpeed = if type(startWalk) == "number" and startWalk == startWalk and math.abs(startWalk) ~= math.huge then startWalk else nil
				end
				if type(state.jumpPower) ~= "number" or state.jumpPower ~= state.jumpPower or math.abs(state.jumpPower) == math.huge then
					state.jumpPower = if type(startJump) == "number" and startJump == startJump and math.abs(startJump) ~= math.huge then startJump else nil
				end
				local startedSitting = state.sit == true
				local startedFrozen = state.platformStand == true
				hum.Sit = startedSitting
				hum.PlatformStand = startedFrozen
				if state.walkSpeed then
					hum.WalkSpeed = state.walkSpeed
				end
				if state.jumpPower then
					hum.JumpPower = state.jumpPower
				end
			end
			-- PASS 330: restore the rest C0. The swing uses joint C0 only, never .Transform.
			if state.r6 then
				if state.shoulder then
					pcall(function()
						if state.shoulderBaseC0 then
							state.shoulder.C0 = state.shoulderBaseC0
						end
					end)
				end
				if state.rootJoint and state.rootBaseC0 then
					pcall(function()
						state.rootJoint.C0 = state.rootBaseC0
					end)
				end
				state.visiblePose = nil
				state.rootPose = nil
			end
		end
	end
	return true
end

-- Bind on equip: keep the joint's own pose as the base every swing returns to.
function PickaxeSwing.attach(tool, character)
	if not character or not tool or not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	-- Pass 14 round 12: a detached or destroyed character cannot anchor a swing grip.
	if not character.Parent then
		return nil
	end
	-- Pass 14 round 11: a disabled or locked pickaxe cannot anchor the swing grip.
	if tool.Enabled == false then
		return nil
	end
	-- Pass 13 round 16: an unequipped pickaxe in the Backpack cannot anchor the swing grip.
	if tool.Parent ~= character then
		return nil
	end
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	local joint = r6JointOf(character, PickaxeClip.R6_SHOULDER)
	-- Pass 15 round 5: a hidden Handle is not a visible pickaxe and cannot anchor the swing grip.
	if (handle.Transparency or 0) >= 1 or (handle.LocalTransparencyModifier or 0) >= 1 then
		return nil
	end
	-- Pass 18 round 3: a non-number or NaN Transparency is not a visible Handle either.
	if type(handle.Transparency) ~= "number" or handle.Transparency ~= handle.Transparency or type(handle.LocalTransparencyModifier) ~= "number" or handle.LocalTransparencyModifier ~= handle.LocalTransparencyModifier then
		return nil
	end
	-- Pass 16 round 7: a dead or non-finite Health body cannot anchor a swing.
	local hum = character:FindFirstChildOfClass("Humanoid")
	if hum then
		local health = hum.Health
		if type(health) ~= "number" or not (health > 0) or health == math.huge then
			return nil
		end
	end
	-- Pass 15 round 13: sprint wind must not be captured as the swing rest anchor or the release would restore it.
	local runArms = if type(character.GetAttribute) == "function" then character:GetAttribute("HG_RunArmsWeight") else nil
	-- Pass 16 round 4: a replaced shoulder joint must not keep the old joint's rest anchor.
	if joint and anchors[character] ~= nil and anchorJoints[character] ~= joint then
		anchors[character] = nil
		anchorJoints[character] = nil
	end
	if joint and anchors[character] == nil and type(runArms) == "number" and runArms == runArms and math.abs(runArms) ~= math.huge and runArms > 0.002 then
		return nil
	end
	if joint and anchors[character] == nil then
		anchors[character] = joint.C0
		anchorJoints[character] = joint
	end
	-- Pass 14 round 13: a non-finite shoulder C0 cannot become the swing anchor or writer base.
	if joint and (not finiteCFrame(joint.C0) or not finiteCFrame(anchors[character])) then
		anchors[character] = nil
		anchorJoints[character] = nil
		return nil
	end
	return joint
end

-- Pass 161: an unequip in the middle of a swing used to leave the IK control on the Humanoid: the arm stayed
-- where the target was and the pick was held in a pose that never ended. Detach now releases everything.
function PickaxeSwing.detach(_tool, character)
	if character then
		local live = active[character]
		-- Pass 16 round 3: a stale unequip from an old tool must not release another tool's live swing.
		if _tool and live and live.tool and live.tool ~= _tool then
			return true
		end
		PickaxeSwing.release(character)
		anchors[character] = nil
		anchorJoints[character] = nil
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
	-- Pass 156 measured the mesh: head at -X, butt at +X. The proof reads the head end at -X.
	local headEnd = (handle :: BasePart).CFrame * Vector3.new(-(handle :: BasePart).Size.X * 0.5, 0, 0)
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
-- the clip's shoulder pitch and roll, and `RootJoint` takes the waist as a pitch capped at 8 degrees. PASS 330:
-- the shoulder pitch is the clip's own +60 / -30 / -30 (no elbow fold added), matching clip 8860. PASS 332:
-- `RootJoint` also takes the clip's torso twist as yaw, and the clip's elbow and wrist are published from the
-- R6 sample for the Play read-back (stock R6 has no elbow or wrist joint).
-- PASS 330: WHY THE ARM WAS INVISIBLE IN PLAY. The swing wrote `Right Shoulder.Transform`, and the R6
-- Animator overwrote it before the screen drew. The writer now drives `Right Shoulder.C0` in the render step
-- after the Animator and after `MoveFeel` (Character + 1): the rest C0 captured at swing start is the base,
-- the pose rotation is in the torso frame around the shoulder pivot, and `Transform` is left at identity.
-- The pickaxe follows `Right Arm` through the `HGGrip` Motor6D on `Right Arm`; the handle is never moved directly.
local writerBound = false

function PickaxeSwing.playR6(character, kind, onImpact)
	-- Pass 11 round 6: a nil character has no tool or rig to swing.
	if not character then
		return 0
	end
	-- Pass 15 round 7: a detached character cannot swing from the world.
	if not character.Parent then
		print("[Swing] detached character: no swing")
		return 0
	end
	-- Master's rule: a bare hand does nothing without a pickaxe in hand.
	local tool = toolOf(character)
	if not tool then
		print("[Swing] no pickaxe in hand: swing refused")
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	-- Pass 13 round 15: non-number Health cannot be compared with zero; refuse it safely.
	if hum and type(hum.Health) ~= "number" then
		print("[Swing] no living Humanoid: no swing")
		return 0
	end
	if not hum or hum.Health <= 0 then
		print("[Swing] no living Humanoid: no swing")
		return 0
	end
	-- Pass 8 round 7: NaN health is a number but not a living body.
	local liveHealth = hum.Health
	if type(liveHealth) == "number" and not (liveHealth > 0) then
		print("[Swing] no living Humanoid: no swing")
		return 0
	end
	-- Pass 14 round 8: an infinite Health is not a living body either.
	if type(liveHealth) == "number" and (liveHealth == math.huge or liveHealth == -math.huge) then
		print("[Swing] no living Humanoid: no swing")
		return 0
	end
	-- Pass 6 round 4: a seated or ragdolled body cannot swing the pickaxe.
	if hum.Sit == true or hum.PlatformStand == true then
		print("[Swing] seated or ragdolled: no swing")
		return 0
	end
	-- Pass 16 round 8: a non-nil SeatPart is seated even when Sit has not flipped yet.
	if hum.SeatPart ~= nil then
		print("[Swing] seated or ragdolled: no swing")
		return 0
	end
	local shoulder = r6JointOf(character, PickaxeClip.R6_SHOULDER)
	if not shoulder then
		print("[Swing] no Right Shoulder on this rig: no swing")
		return 0
	end
	local rootJoint = r6JointOf(character, PickaxeClip.R6_ROOT)
	-- R6 audit round 15: re-trigger from the equip rest C0, never from a posed shoulder.
	if active[character] then
		PickaxeSwing.release(character)
	end
	-- Pass 15 round 6: a non-finite shoulder or root C0 must not become the writer base or restore frame.
	if not shoulder:IsA("Motor6D") or not finiteJointC0(shoulder.C0) then
		print("[Swing] non-finite shoulder C0: no swing")
		return 0
	end
	if rootJoint and (not rootJoint:IsA("Motor6D") or not finiteJointC0(rootJoint.C0)) then
		print("[Swing] non-finite root C0: no swing")
		return 0
	end
	-- Pass 16 round 5: R6 needs a Right Arm BasePart to hold the pickaxe before a swing can anchor.
	local hand = handOf(character)
	if not hand or not hand:IsA("BasePart") then
		print("[Swing] no Right Arm: no swing")
		return 0
	end
	if anchors[character] and shoulder:IsA("Motor6D") then
		shoulder.C0 = anchors[character]
	end
	character:SetAttribute("HG_SwingDone", false)
	local stage = 1
	local requestedStage = character:GetAttribute("HG_ComboStage")
	if type(requestedStage) == "number" and requestedStage >= 1 then
		stage = math.clamp(math.floor(requestedStage), 1, PickaxeClip.PATTERN_COUNT)
	end
	-- Pass 11 round 7: a non-finite combo stage falls back to the first swing.
	if requestedStage == math.huge or requestedStage == -math.huge or requestedStage ~= requestedStage then
		stage = 1
	end
	local strike = PickaxeClip.strike(stage)
	local startedWall = workspace:GetServerTimeNow()
	-- Pass 16 round 6: a non-finite server clock must not poison swing timing or proof.
	if type(startedWall) ~= "number" or startedWall ~= startedWall or math.abs(startedWall) == math.huge then
		startedWall = nil
	end
	local state = {
		kind = kind or "swing",
		tool = tool,
		elapsed = 0,
		fired = false,
		onImpact = onImpact,
		source = "code keys on R6 joints, 20 frames at 30 fps",
		r6 = true,
		swingStage = stage,
		swingId = strike.id,
		swingName = strike.name,
		contactFrame = strike.contactFrame,
		contactTime = strike.contactTime,
		followFrame = strike.followFrame,
		followTime = strike.followTime,
		stageFrames = strike.totalFrames,
		holdFrames = strike.holdFrames,
		startedWall = startedWall,
		shoulder = shoulder,
		shoulderBaseC0 = if shoulder:IsA("Motor6D") then shoulder.C0 else nil,
		visiblePose = CFrame.identity,
		rootJoint = rootJoint,
		rootBaseC0 = if rootJoint and rootJoint:IsA("Motor6D") then rootJoint.C0 else nil,
		rootPose = CFrame.identity,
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
	character:SetAttribute("HG_SwingStage", stage)
	character:SetAttribute("HG_SwingId", strike.id)
	character:SetAttribute("HG_ContactFrame", strike.contactFrame)
	character:SetAttribute("HG_ContactTime", strike.contactTime)
	character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
	character:SetAttribute("HG_SwingFrames", strike.frames)
	character:SetAttribute("HG_SwingHoldFrames", strike.holdFrames)
	character:SetAttribute("HG_SwingStageFrames", strike.totalFrames)
	character:SetAttribute("HG_ComboTotalFrames", PickaxeClip.PATTERN_TOTAL_FRAMES)
	character:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.PATTERN_TOTAL_SECONDS)
	character:SetAttribute("HG_SwingStartWall", startedWall)
	character:SetAttribute("HG_ComboFollowFrame", strike.followFrame)
	character:SetAttribute("HG_ComboFollowTime", strike.followTime)
	character:SetAttribute("HG_ComboHold", strike.holdFrames)
	character:SetAttribute("HG_ComboStageFrames", strike.totalFrames)
	measure(character, state, "Rest")
	if not writerBound and type(RunService.BindToRenderStep) == "function" then
		writerBound = true
		-- Pass 14 round 14: a failed render bind must reset the guard so a later swing can retry.
		local ok = pcall(function()
		RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY, function()
			for who, current in pairs(active) do
				local live = current.r6 and current.shoulder
				if live and live.Parent and current.shoulderBaseC0 and current.visiblePose then
					local pivot = current.shoulderBaseC0.Position
					live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0
					if current.measureContact then
						current.measureContact = false
						measure(who, current, "Contact")
					end
				end
				local rootJoint = current.r6 and current.rootJoint
				if rootJoint and rootJoint.Parent and current.rootBaseC0 and current.rootPose then
					local rootPivot = current.rootBaseC0.Position
					rootJoint.C0 = CFrame.new(rootPivot) * current.rootPose * CFrame.new(-rootPivot) * current.rootBaseC0
				end
			end
		end)
		end)
		if not ok then
			writerBound = false
		end
	end
	print(string.format("[Swing] %s stage %d %s: %s", state.kind, stage, strike.name, state.source))
	return PickaxeClip.LENGTH
end

function PickaxeSwing.play(character, kind, onImpact)
	if not character then
		return 0
	end
	-- R6 only: `playR6` writes the five keys on the R6 shoulder in the render step.
	return PickaxeSwing.playR6(character, kind, onImpact)
end

-- One loop for every character, in PreSimulation: the phase where a joint write reaches the rig.
RunService.PreSimulation:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			PickaxeSwing.release(character)
			active[character] = nil
			anchors[character] = nil
			anchorJoints[character] = nil
			continue
		end
		-- Pass 4 round 18: a body that dies mid-swing releases the pose at once.
		-- Pass 5 round 19: a body whose Humanoid was removed also releases at once.
		local hum = character:FindFirstChildOfClass("Humanoid")
		if not hum then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 14 round 6: a non-number Health mid-swing is not a living body; release at once.
		if hum and type(hum.Health) ~= "number" then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		if hum and type(hum.Health) == "number" and hum.Health <= 0 then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 15 round 8: an infinite Health mid-swing is not a living body; release at once.
		if hum and type(hum.Health) == "number" and (hum.Health == math.huge or hum.Health == -math.huge) then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 9 round 5: NaN health mid-swing is not a living body; release at once.
		if hum and type(hum.Health) == "number" and not (hum.Health > 0) then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 10 round 4: a body that sits or ragdolls mid-swing releases the pose at once.
		if hum.Sit == true or hum.PlatformStand == true then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 16 round 8: a non-nil SeatPart ends a live swing on the next PreSimulation.
		if hum.SeatPart ~= nil then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 14 round 7: a pickaxe unequipped or disabled mid-swing cancels the swing at once.
		if not toolOf(character) then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 8 round 5: a NaN or negative dt must not poison the swing clock.
		local step = tonumber(dt)
		if not step or step ~= step or step < 0 then
			step = 0
		end
		-- Pass 10 round 5: a positive infinite dt must not poison the swing clock either.
		if step == math.huge then
			step = 0
		end
		state.elapsed += step
		local hold = holdTime(character)
		if hold and state.elapsed > hold then
			state.elapsed = hold
		end
		-- Pass 9 round 8: a lag frame that jumps more than one frame over contact shows the contact pose first.
		local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME
		if not state.fired and state.elapsed >= contactAt - PickaxeSwing.CLOCK_EPS
			and state.elapsed - contactAt > 1 / PickaxeClip.FPS then
			state.elapsed = contactAt
		end
		local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)
		state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))
		state.rootPose = CFrame.Angles(math.rad(pose.rootPitch), math.rad(pose.twist or 0), 0)
		character:SetAttribute("HG_SwingFrameNow", pose.frame)
		character:SetAttribute("HG_SwingPitch", pose.pitch)
		character:SetAttribute("HG_SwingRoll", pose.roll)
		character:SetAttribute("HG_SwingRootPitch", pose.rootPitch)
		character:SetAttribute("HG_SwingRootTwist", pose.twist or 0)
		character:SetAttribute("HG_SwingElbow", pose.elbow or 0)
		character:SetAttribute("HG_SwingWrist", pose.wrist or 0)
		if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then
			fireImpact(character, state)
			state.measureContact = true
		end
		if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then
			character:SetAttribute("HG_SwingDone", state.fired)
			PickaxeSwing.release(character)
		end
	end
end)

function PickaxeSwing.stop(character)
	if character then
		PickaxeSwing.release(character)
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
	PickaxeSwing.release(character)
	anchors[character] = nil
	anchorJoints[character] = nil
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
		anchorJoints[character] = nil
		watchCharacter(character)
	end)
	if player.Character then
		watchCharacter(player.Character)
	end
	player.CharacterRemoving:Connect(function()
		forget(player.Character)
	end)
end
for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)
Players.PlayerRemoving:Connect(function(leaving)
	forget(leaving.Character)
end)

-- PASS 337: BODY FACES THE AIM. The server accepts the blow along the camera aim vector
-- (`facing = delta:Dot(aim) > 0.1`), but the R6 root keeps its old facing while standing, so
-- the torso can face away from the seam (Play 97a3d8bf shot 11: body dot seam -0.1653, camera
-- aim dot seam 0.94). `flatAimYaw` is the pure yaw that makes the root LookVector match the
-- flat aim; `faceAim` turns the root to it on the click, before the swing starts, and moves
-- the existing `HG_Turn` AlignOrientation target too so MovePoseRunner does not pull it back.
function PickaxeSwing.flatAimYaw(aim): number?
	if type(aim) ~= "table" and typeof(aim) ~= "Vector3" then
		return nil
	end
	-- Pass 8 round 9: NaN components are numbers; reject them before Unit makes a NaN yaw.
	local ax = tonumber(aim.X)
	local az = tonumber(aim.Z)
	if not ax or not az or ax ~= ax or az ~= az then
		return nil
	end
	-- Pass 10 round 7: infinite X or Z components must not produce a NaN yaw.
	if ax == math.huge or ax == -math.huge or az == math.huge or az == -math.huge then
		return nil
	end
	local flat = Vector3.new(ax, 0, az)
	if flat.Magnitude < 0.0001 then
		return nil
	end
	-- Pass 14 round 10: huge finite components can overflow the flat magnitude; refuse before Unit makes NaN.
	if flat.Magnitude == math.huge or flat.Magnitude ~= flat.Magnitude then
		return nil
	end
	flat = flat.Unit
	return math.deg(math.atan2(-flat.X, -flat.Z))
end

function PickaxeSwing.faceAim(character, aim): boolean
	-- Pass 8 round 10: a removed, dead or ragdolled body must not be turned on a click.
	if not character or not character.Parent or not aim then
		return false
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	-- Pass 10 round 2: a character with no Humanoid is not a body to turn on a click.
	if not hum then
		return false
	end
	-- Pass 13 round 3: a non-number Health cannot be treated as a living body to turn.
	if hum and type(hum.Health) ~= "number" then
		return false
	end
	if not hum then
		return false
	end
	if hum and type(hum.Health) == "number" and not (hum.Health > 0) then
		return false
	end
	-- Pass 14 round 9: an infinite Health is not a living body to turn.
	if hum and type(hum.Health) == "number" and (hum.Health == math.huge or hum.Health == -math.huge) then
		return false
	end
	if hum and (hum.Sit == true or hum.PlatformStand == true) then
		return false
	end
	-- Pass 16 round 8: a non-nil SeatPart is seated even when Sit has not flipped yet.
	if hum and hum.SeatPart ~= nil then
		return false
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return false
	end
	-- Pass 11 round 8: a NaN or infinite root position cannot be aimed.
	local rootPos = root.Position
	if rootPos.X ~= rootPos.X or rootPos.Y ~= rootPos.Y or rootPos.Z ~= rootPos.Z
		or rootPos.X == math.huge or rootPos.X == -math.huge or rootPos.Y == math.huge or rootPos.Y == -math.huge
		or rootPos.Z == math.huge or rootPos.Z == -math.huge then
		return false
	end
	local deg = PickaxeSwing.flatAimYaw(aim)
	if deg == nil then
		return false
	end
	local rad = math.rad(deg)
	local align = root:FindFirstChild("HG_Turn")
	if align and align:IsA("AlignOrientation") then
		align.CFrame = CFrame.Angles(0, rad, 0)
	end
	root.CFrame = CFrame.new(root.Position) * CFrame.Angles(0, rad, 0)
	character:SetAttribute("HG_SwingFaceYaw", deg)
	return true
end

PickaxeSwing.Players = Players

return PickaxeSwing
