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

local HarvestPose = require(script.Parent:WaitForChild("HarvestPose"))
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
PickaxeSwing.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 16
PickaxeSwing.R6_WRITER = "two-hand harvest after carry"

local active = {} -- character -> state
local anchors = {} -- character -> the joint pose at equip, so a swing cannot build on a swing

local function handOf(character)
	-- Pass 40 round 12: a non-Instance character must not be read for its arm.
	if typeof(character) ~= "Instance" then
		return nil
	end
	return character:FindFirstChild("Right Arm")
end

-- R6 joint lookup: the shoulder is the `Right Shoulder` Motor6D under the Torso.
local function r6JointOf(character, name: string)
	-- Pass 40 round 13: a non-Instance character must not be walked for its joints.
	if typeof(character) ~= "Instance" then
		return nil
	end
	for _, item in ipairs(character:GetDescendants()) do
		if item.Name == name and item:IsA("Motor6D") then
			return item
		end
	end
	return nil
end

local function canonicalShoulderC0(): CFrame
	return CFrame.new(1, 0.5, 0) * CFrame.Angles(0, math.pi * 0.5, 0)
end

local function canonicalShoulderC1(): CFrame
	return CFrame.new(-0.5, 0.5, 0) * CFrame.Angles(0, math.pi * 0.5, 0)
end

local function restShoulderBase(candidate, shoulder): boolean
	if typeof(candidate) ~= "CFrame" then
		return false
	end
	local pos = candidate.Position
	if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z then
		return false
	end
	local c1 = canonicalShoulderC1()
	if shoulder and typeof(shoulder.C1) == "CFrame" then
		local cp = shoulder.C1.Position
		if cp.X == cp.X and cp.Y == cp.Y and cp.Z == cp.Z then
			c1 = shoulder.C1
		end
	end
	local armRest = candidate * c1:Inverse()
	local restVec = armRest:PointToWorldSpace(Vector3.new(0, -0.82, 0)) - pos
	return restVec.Magnitude >= 0.05 and math.abs(restVec.Y) >= 0.05
end

local function toolOf(character)
	-- Pass 40 round 11: a non-Instance character must not be walked for tools.
	if typeof(character) ~= "Instance" then
		return nil
	end
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				return child, handle
			end
		end
	end
	return nil
end

local function shakeOn(character): boolean
	-- Pass 46 round 04: a non-Instance character must not be passed to GetPlayerFromCharacter.
	if typeof(character) ~= "Instance" then
		return false
	end
	local player = Players:GetPlayerFromCharacter(character)
	return player ~= nil and player:GetAttribute("HG_CamShake") == true
end

-- Proof only: park the clip on a frame so a camera can catch the pose there. `true` means the contact frame,
-- a number means that many seconds into the clip (`HG_SwingHold = 4/30` holds the chamber).
local function holdTime(character): number?
	-- Pass 46 round 05: a non-Instance character must not be passed to GetPlayerFromCharacter.
	if typeof(character) ~= "Instance" then
		return nil
	end
	local player = Players:GetPlayerFromCharacter(character)
	if not player then
		return nil
	end
	local hold = player:GetAttribute("HG_SwingHold")
	local state = active[character]
	if hold == true then
		-- Pass 55 round 03: malformed active contactTime or CONTACT_TIME must not reach the hold return.
		local contact = state and state.contactTime
		if type(contact) ~= "number" or contact ~= contact or contact < 0 or math.abs(contact) == math.huge then
			contact = PickaxeClip.CONTACT_TIME
		end
		if type(contact) ~= "number" or contact ~= contact or contact < 0 or math.abs(contact) == math.huge then
			PickaxeClip.CONTACT_TIME = 7 / 30
			contact = PickaxeClip.CONTACT_TIME
		end
		return contact
	end
	-- Pass 27 round 14: a non-finite hold time must not pin the proof pose at the clip end.
	if type(hold) == "number" and hold == hold and hold >= 0 and math.abs(hold) ~= math.huge then
		-- Pass 50 round 05: a malformed LENGTH must not error in the hold clamp.
		if type(PickaxeClip.LENGTH) ~= "number" or PickaxeClip.LENGTH ~= PickaxeClip.LENGTH or PickaxeClip.LENGTH <= 0 or math.abs(PickaxeClip.LENGTH) == math.huge then
			PickaxeClip.LENGTH = 20 / 30
		end
		return math.min(hold, PickaxeClip.LENGTH)
	end
	return nil
end

-- The camera shake is the one piece of screen movement a player may want, so it is off unless the player asks:
-- `/shake` sets HG_CamShake on the local player, and neither the hit nor the seam depends on it.
local camShakeToken = {}

local function camShake(character)
	-- Pass 28 round 14: a non-Instance character must not be read for a Humanoid.
	if typeof(character) ~= "Instance" then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	-- Pass 52 round 09: a malformed shake token map value must not error the next token.
	local previous = camShakeToken[character]
	if type(previous) ~= "number" or previous ~= previous or math.abs(previous) == math.huge then
		camShakeToken[character] = 0
	end
	-- Pass 8 round 11: a newer shake, a release or a death must cancel the old camera write.
	camShakeToken[character] = (camShakeToken[character] or 0) + 1
	local token = camShakeToken[character]
	task.spawn(function()
		for frame = 1, 4 do
			local live = character:FindFirstChildOfClass("Humanoid")
			-- Pass 29 round 1: a non-number, NaN or infinite Health must stop the shake loop too.
			local liveHealth = live and live.Health
			if camShakeToken[character] ~= token or not live or type(liveHealth) ~= "number" or liveHealth ~= liveHealth or math.abs(liveHealth) == math.huge or not (liveHealth > 0) then
				return
			end
			local k = (4 - frame + 1) / 4
			live.CameraOffset = Vector3.new(0, -0.09 * k, 0)
			RunService.RenderStepped:Wait()
		end
		if camShakeToken[character] == token and humanoid.Parent then
			humanoid.CameraOffset = Vector3.zero
		end
	end)
end

-- The blow. One call per swing, on the contact frame, from the clip's own clock.
local function fireImpact(character, state)
	-- Pass 46 round 06: a non-Instance character or non-table state must not reach attributes or state.fired.
	if typeof(character) ~= "Instance" or type(state) ~= "table" then
		return
	end
	if state.fired then
		return
	end
	state.fired = true
	-- Pass 52 round 07: malformed elapsed or contactTime fields must not error math.min.
	if type(state.elapsed) ~= "number" or state.elapsed ~= state.elapsed or math.abs(state.elapsed) == math.huge then
		state.elapsed = 0
	end
	if type(state.contactTime) ~= "number" or state.contactTime ~= state.contactTime or state.contactTime < 0 or math.abs(state.contactTime) == math.huge then
		state.contactTime = 7 / 30
	end
	-- Pass 52 round 08: malformed impact fields must not reach the %d or %s format.
	if type(state.contactFrame) ~= "number" or state.contactFrame ~= state.contactFrame or math.abs(state.contactFrame) == math.huge then
		state.contactFrame = 7
	end
	if type(state.swingStage) ~= "number" or state.swingStage ~= state.swingStage or math.abs(state.swingStage) == math.huge then
		state.swingStage = 1
	end
	if state.swingName ~= nil and type(state.swingName) ~= "string" then
		state.swingName = nil
	end
	if state.kind ~= nil and type(state.kind) ~= "string" then
		state.kind = nil
	end
	-- Pass 55 round 05: malformed source or startedWall must not reach %s, SetAttribute or subtraction.
	if type(state.source) ~= "string" then
		state.source = "swing"
	end
	if state.startedWall ~= nil and (type(state.startedWall) ~= "number" or state.startedWall ~= state.startedWall or math.abs(state.startedWall) == math.huge) then
		state.startedWall = nil
	end
	-- Pass 9 round 7: under lag the elapsed clock can jump past contact; report contact time, not the late frame.
	local contactAt = state.contactTime or PickaxeClip.CONTACT_TIME
	local impactAt = math.min(state.elapsed, contactAt)
	state.firedAt = impactAt
	local contactFrame = state.contactFrame or PickaxeClip.CONTACT_FRAME
	local stage = state.swingStage or 1
	local swingName = state.swingName or state.kind or "swing"
	local contactWall = workspace:GetServerTimeNow()
	character:SetAttribute("HG_ImpactFrame", contactFrame)
	character:SetAttribute("HG_ImpactStage", stage)
	character:SetAttribute("HG_ImpactName", swingName)
	character:SetAttribute("HG_ImpactAt", impactAt)
	character:SetAttribute("HG_ImpactSource", state.source)
	character:SetAttribute("HG_MarkerWall", contactWall)
	character:SetAttribute("HG_ContactFrame", contactFrame)
	character:SetAttribute("HG_ContactWall", contactWall)
	character:SetAttribute("HG_ContactDelay", if state.startedWall then contactWall - state.startedWall else impactAt)
	character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
	print(string.format("[Swing] contact: stage %d %s frame %d at %.4f s (%s)",
		stage, swingName, contactFrame, impactAt, state.source))
	if state.onImpact then
		local ok, err = pcall(state.onImpact)
		if not ok then
			print("[Swing] impact callback failed: " .. tostring(err))
		end
	end
	if character == (Players.LocalPlayer and Players.LocalPlayer.Character) and shakeOn(character) then
		camShake(character)
	end
end

-- Put every joint back where it was. The Animator owns the arms again on the next frame.
-- Pass 161: ONE release, called by every way a swing can end, so nothing survives it: the track stops, the motor
-- chain and the IK control go, the shoulder returns to the pose it held at equip, and the humanoid is put back in
-- the stand it started in. A leftover sit, platform stand or camera offset is the kneel and the hidden pick.
function PickaxeSwing.release(character)
	-- Pass 26 round 7: a non-Instance character must not reach SetAttribute.
	if typeof(character) ~= "Instance" then
		return true
	end
	local state = character and active[character]
	if character then
		active[character] = nil
		-- Pass 8 round 11: a release cancels any camera shake task from the old swing.
		-- Pass 53 round 11: a malformed cancel token must not error the release bump.
		local previousToken = camShakeToken[character]
		if type(previousToken) ~= "number" or previousToken ~= previousToken or math.abs(previousToken) == math.huge then
			camShakeToken[character] = 0
		end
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
				state.sit = hum.Sit == true
				state.platformStand = hum.PlatformStand == true
				state.walkSpeed = hum.WalkSpeed
				state.jumpPower = hum.JumpPower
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
				if state.harvest then HarvestPose.finish(state.harvest) end
				state.visiblePose = nil
				state.rootPose = nil
			end
		end
	end
	return true
end

-- Bind on equip: keep the joint's own pose as the base every swing returns to.
function PickaxeSwing.attach(tool, character)
	-- Pass 26 round 5: a non-Instance tool or character must not be cast for :IsA.
	if typeof(character) ~= "Instance" or typeof(tool) ~= "Instance" then
		return nil
	end
	if not character or not tool or not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	local joint = r6JointOf(character, PickaxeClip.R6_SHOULDER)
	if joint and anchors[character] == nil then
		anchors[character] = joint.C0
		if not restShoulderBase(anchors[character], joint) then
			anchors[character] = canonicalShoulderC0()
		end
	end
	return joint
end

-- Pass 161: an unequip in the middle of a swing used to leave the IK control on the Humanoid: the arm stayed
-- where the target was and the pick was held in a pose that never ended. Detach now releases everything.
function PickaxeSwing.detach(_tool, character)
	-- Pass 30 round 02: a non-Instance character must not index the anchor table.
	if typeof(character) ~= "Instance" then
		return true
	end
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
	-- Pass 19 round 6: a non-BasePart hand named Right Arm must not be cast to a BasePart.
	if not handle or not hand or not handle:IsA("BasePart") or not hand:IsA("BasePart") then
		return
	end
	-- Pass 22 round 3: a non-finite Handle Size must not write NaN proof attributes.
	local size = (handle :: BasePart).Size
	if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then
		return
	end
	-- Pass 24 round 6: a non-finite Handle or hand CFrame must not write NaN proof attributes.
	local handlePos = (handle :: BasePart).CFrame.Position
	local handPos = (hand :: BasePart).CFrame.Position
	if handlePos.X ~= handlePos.X or handlePos.Y ~= handlePos.Y or handlePos.Z ~= handlePos.Z
		or handPos.X ~= handPos.X or handPos.Y ~= handPos.Y or handPos.Z ~= handPos.Z
		or math.abs(handlePos.X) == math.huge or math.abs(handlePos.Y) == math.huge or math.abs(handlePos.Z) == math.huge
		or math.abs(handPos.X) == math.huge or math.abs(handPos.Y) == math.huge or math.abs(handPos.Z) == math.huge then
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
	-- Pass 26 round 6: a non-Instance character must not be walked for tools.
	if typeof(character) ~= "Instance" then
		print("[Swing] no character: swing refused")
		return 0
	end
	-- Master's rule: a bare hand does nothing without a pickaxe in hand.
	local tool = toolOf(character)
	if not tool then
		print("[Swing] no pickaxe in hand: swing refused")
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	-- Pass 56 round 16: a non-Instance Humanoid child must not be read for health in playR6.
	if hum ~= nil and typeof(hum) ~= "Instance" then
		hum = nil
	end
	-- Pass 23 round 7: a non-number raw Health must not reach the dead compare.
	if hum and type(hum.Health) ~= "number" then
		print("[Swing] no living Humanoid: no swing")
		return 0
	end
	-- Pass 20 round 14: a non-number Health must not error at the dead compare; a bad body cannot swing.
	local humHealth = hum and tonumber(hum.Health)
	if hum and (not humHealth or humHealth ~= humHealth or not (humHealth > 0) or math.abs(humHealth) == math.huge) then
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
	-- Pass 6 round 4: a seated or ragdolled body cannot swing the pickaxe.
	if hum.Sit == true or hum.PlatformStand == true then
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
	-- Shoulder rest blend: remember the pose the arm is in before the swing resets to the stock base.
	local startC0 = if shoulder:IsA("Motor6D") then shoulder.C0 else nil
	if anchors[character] == nil then
		anchors[character] = canonicalShoulderC0()
	end
	if anchors[character] and shoulder:IsA("Motor6D") then
		shoulder.C0 = anchors[character]
	end
	character:SetAttribute("HG_SwingDone", false)
	local stage = 1
	-- Pass 48 round 14: a malformed PATTERN_COUNT must not break the stage clamp.
	if type(PickaxeClip.PATTERN_COUNT) ~= "number" or PickaxeClip.PATTERN_COUNT ~= PickaxeClip.PATTERN_COUNT or math.abs(PickaxeClip.PATTERN_COUNT) == math.huge or PickaxeClip.PATTERN_COUNT < 1 then
		PickaxeClip.PATTERN_COUNT = 3
	end
	local requestedStage = character:GetAttribute("HG_ComboStage")
	if type(requestedStage) == "number" and requestedStage >= 1 then
		stage = math.clamp(math.floor(requestedStage), 1, PickaxeClip.PATTERN_COUNT)
	end
	-- Pass 21 round 6: an infinite combo stage must read as stage 1, not the last pattern swing.
	if type(requestedStage) == "number" and math.abs(requestedStage) == math.huge then
		stage = 1
	end
	-- Pass 22 round 4: a non-string kind must not reach the %s log format.
	local swingKind = if type(kind) == "string" and kind ~= "" then kind else "swing"
	local strike = PickaxeClip.strike(stage)
	-- Pass 48 round 13: a missing strike row must refuse the swing before reading its fields.
	if type(strike) ~= "table" then
		print("[Swing] no strike row: swing refused")
		return 0
	end
	-- Pass 54 round 12: malformed strike fields must not reach swing state attributes.
	local strikeDefaults = { frames = 20, contactFrame = 7, contactTime = 7 / 30, followFrame = 12, followTime = 12 / 30, holdFrames = 20, totalFrames = 20 }
	for field, fallback in pairs(strikeDefaults) do
		if type(strike[field]) ~= "number" or strike[field] ~= strike[field] or math.abs(strike[field]) == math.huge or strike[field] < 0 then
			strike[field] = fallback
		end
	end
	if type(strike.name) ~= "string" then
		strike.name = "swing"
	end
	if type(strike.id) ~= "number" then
		strike.id = stage
	end
	local startedWall = workspace:GetServerTimeNow()
	local state = {
		kind = swingKind,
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
		startC0 = startC0,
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
	state.harvest = HarvestPose.begin(character,tool,shoulder,rootJoint,startC0)
	if state.harvest then state.source = "two-hand harvest, 20 frames at 30 fps" end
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
	-- Pass 55 round 04: malformed pattern totals must not reach the character attributes.
	if type(PickaxeClip.PATTERN_TOTAL_FRAMES) ~= "number" or PickaxeClip.PATTERN_TOTAL_FRAMES ~= PickaxeClip.PATTERN_TOTAL_FRAMES or math.abs(PickaxeClip.PATTERN_TOTAL_FRAMES) == math.huge then
		PickaxeClip.PATTERN_TOTAL_FRAMES = 20
	end
	if type(PickaxeClip.PATTERN_TOTAL_SECONDS) ~= "number" or PickaxeClip.PATTERN_TOTAL_SECONDS ~= PickaxeClip.PATTERN_TOTAL_SECONDS or math.abs(PickaxeClip.PATTERN_TOTAL_SECONDS) == math.huge then
		PickaxeClip.PATTERN_TOTAL_SECONDS = 20 / 30
	end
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
		RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY, function()
			for who, current in pairs(active) do
				if current.harvest then
					if current.harvest.tool.Parent ~= who then
						PickaxeSwing.release(who)
						continue
					end
					HarvestPose.apply(current.harvest,current.elapsed*PickaxeClip.FPS,current.swingStage)
					if current.measureContact then
						current.measureContact=false
						measure(who,current,"Contact")
					end
					continue
				end
				local live = current.r6 and current.shoulder
				if live and live.Parent and current.shoulderBaseC0 and current.visiblePose then
					local pivot = current.shoulderBaseC0.Position
					live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0
					if current.startC0 and current.elapsed < 0.1 then
						local targetC0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0
						live.C0 = current.startC0:Lerp(targetC0, math.clamp(current.elapsed / 0.1, 0, 1))
					end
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
			continue
		end
		-- Pass 4 round 18: a body that dies mid-swing releases the pose at once.
		-- Pass 5 round 19: a body whose Humanoid was removed also releases at once.
		if state.harvest and state.harvest.tool.Parent ~= character then
			PickaxeSwing.release(character)
			continue
		end
		local hum = character:FindFirstChildOfClass("Humanoid")
		if not hum then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		-- Pass 20 round 15: a non-number, NaN or infinite Health mid-swing releases the pose at once.
		if hum and (type(hum.Health) ~= "number" or hum.Health ~= hum.Health or math.abs(hum.Health) == math.huge) then
			PickaxeSwing.release(character)
			active[character] = nil
			continue
		end
		if hum and type(hum.Health) == "number" and hum.Health <= 0 then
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
		-- Pass 8 round 5: a NaN or negative dt must not poison the swing clock.
		-- Pass 35 round 20: a non-number, non-string dt must not be passed to tonumber.
		if type(dt) ~= "number" and type(dt) ~= "string" then
			dt = 0
		end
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
		-- Pass 50 round 06: a malformed FPS must not break the lag-frame contact clamp.
		if type(PickaxeClip.FPS) ~= "number" or PickaxeClip.FPS ~= PickaxeClip.FPS or PickaxeClip.FPS <= 0 or math.abs(PickaxeClip.FPS) == math.huge then
			PickaxeClip.FPS = 30
		end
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
		-- Pass 50 round 07: a malformed LENGTH must not break the swing end check.
		if type(PickaxeClip.LENGTH) ~= "number" or PickaxeClip.LENGTH ~= PickaxeClip.LENGTH or PickaxeClip.LENGTH <= 0 or math.abs(PickaxeClip.LENGTH) == math.huge then
			PickaxeClip.LENGTH = 20 / 30
		end
		if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then
			character:SetAttribute("HG_SwingDone", state.fired)
			PickaxeSwing.release(character)
		end
	end
end)

function PickaxeSwing.stop(character)
	-- Pass 30 round 03: a non-Instance character must not index the active table.
	if typeof(character) ~= "Instance" then
		return
	end
	if character then
		PickaxeSwing.release(character)
		active[character] = nil
	end
end

function PickaxeSwing.length(_kind)
	-- Pass 50 round 08: a malformed LENGTH must not be returned to timing callers.
	if type(PickaxeClip.LENGTH) ~= "number" or PickaxeClip.LENGTH ~= PickaxeClip.LENGTH or PickaxeClip.LENGTH <= 0 or math.abs(PickaxeClip.LENGTH) == math.huge then
		PickaxeClip.LENGTH = 20 / 30
	end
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
end

local function watchCharacter(character)
	-- Pass 28 round 13: a non-Instance character must not be read for a Humanoid.
	if typeof(character) ~= "Instance" then
		return
	end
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
	-- Pass 46 round 07: a non-Instance player must not connect CharacterAdded or read a Character.
	if typeof(player) ~= "Instance" then
		return
	end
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
end
for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)
-- Pass 54 round 13: a minimal place may not expose PlayerRemoving.
if Players.PlayerRemoving then
	Players.PlayerRemoving:Connect(function(leaving)
		forget(leaving.Character)
	end)
end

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
	-- Pass 30 round 01: non-number, non-string aim components must not be passed to tonumber.
	if (type(aim.X) ~= "number" and type(aim.X) ~= "string") or (type(aim.Z) ~= "number" and type(aim.Z) ~= "string") then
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
	flat = flat.Unit
	return math.deg(math.atan2(-flat.X, -flat.Z))
end

function PickaxeSwing.faceAim(character, aim): boolean
	-- Pass 26 round 8: a non-Instance character must not be read for its parent.
	if typeof(character) ~= "Instance" then
		return false
	end
	-- Pass 8 round 10: a removed, dead or ragdolled body must not be turned on a click.
	if not character or not character.Parent or not aim then
		return false
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	-- Pass 56 round 15: a non-Instance Humanoid child must not be read for health in faceAim.
	if hum ~= nil and typeof(hum) ~= "Instance" then
		hum = nil
	end
	-- Pass 10 round 2: a character with no Humanoid is not a body to turn on a click.
	if not hum then
		return false
	end
	if hum and type(hum.Health) == "number" and not (hum.Health > 0) then
		return false
	end
	-- Pass 21 round 4: an infinite Health body is not a living body to turn on a click.
	if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then
		return false
	end
	-- Pass 25 round 19: a non-number Health body is not a living body to turn on a click.
	if hum and type(hum.Health) ~= "number" then
		return false
	end
	if hum and (hum.Sit == true or hum.PlatformStand == true) then
		return false
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	-- Pass 55 round 02: a non-Instance HumanoidRootPart child must not call :IsA.
	if root ~= nil and typeof(root) ~= "Instance" then
		root = nil
	end
	if not root or not root:IsA("BasePart") then
		return false
	end
	-- Pass 21 round 5: a non-finite root position must not be written into a NaN CFrame.
	local pos = root.Position
	if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then
		return false
	end
	local deg = PickaxeSwing.flatAimYaw(aim)
	if deg == nil then
		return false
	end
	local rad = math.rad(deg)
	local align = root:FindFirstChild("HG_Turn")
	-- Pass 54 round 11: a non-Instance HG_Turn child must not call :IsA.
	if align ~= nil and typeof(align) ~= "Instance" then
		align = nil
	end
	if align and align:IsA("AlignOrientation") then
		align.CFrame = CFrame.Angles(0, rad, 0)
	end
	root.CFrame = CFrame.new(pos) * CFrame.Angles(0, rad, 0)
	character:SetAttribute("HG_SwingFaceYaw", deg)
	return true
end

-- Prompts already have a server handler. This path is visual only and
-- cannot cancel the input callback of an in-progress physical strike.
if RunService:IsClient() then
	game:GetService("ProximityPromptService").PromptTriggered:Connect(function(prompt,player)
		if player ~= Players.LocalPlayer then return end
		local model=prompt:FindFirstAncestorOfClass("Model")
		local ch=player.Character
		if not model or not model.Parent or model.Parent.Name~="BETA_Nodes" then return end
		if not ch or active[ch] or not toolOf(ch) then return end
		local root=ch:FindFirstChild("HumanoidRootPart")
		if root then PickaxeSwing.faceAim(ch,model:GetPivot().Position-root.Position) end
		PickaxeSwing.play(ch,"prompt")
	end)
	local function observe(player)
		if player==Players.LocalPlayer then return end
		player:GetAttributeChangedSignal("Mine_HitWall"):Connect(function()
			local ch=player.Character
			if ch and toolOf(ch) then PickaxeSwing.play(ch,"observer") end
		end)
	end
	for _,p in Players:GetPlayers() do observe(p) end
	Players.PlayerAdded:Connect(observe)
end

PickaxeSwing.Players = Players

return PickaxeSwing
