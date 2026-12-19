--!nonstrict
-- StarterPlayerScripts/BetaClient/MoveStride
-- Ground-locks the R6 walk and sprint legs to the clip stride in Shared/MovePose.
--
-- WHY THIS EXISTS
--   The real Play proof (captures/movement-r6/proof.json) measured the stock R6 clip's stance foot at
--   1.13 / 1.16 times the body speed (planted share 0.205 / 0.194, target 0.70) and stride separation
--   3.36 / 3.31 studs against the clip 4.08 / 5.02. The clip cadence did not follow the ground distance
--   and the stride was short, so the feet slid with the body.
--
-- PLAY PROOF R2 FIX
--   The second Play proof (captures/movement-play-proof-r2) measured about twice the clip swing:
--   walk separation 4.16 vs 2.04, sole 2.48 vs 1.03, planted share 0.057 (sprint 4.18 / 3.06 /
--   0.196), back contact 4.18 vs 1.53, back-diagonal 3.41 vs 1.632, lateral drift 0.878-1.058 studs
--   per stance run, and one-frame stride pop 1.29 / 0.85 studs. The cause was the stock clip's
--   Animator writing its hip Transform after this RenderStep write: the clip's hip swing was added
--   on top of the hip C0 pitch, so the legs swung to about 90-105 degrees. PreSimulation is the last
--   event before the joint Transform is applied to the parts, so `pinHips` sets the two hip
--   Transforms to identity there while the gait is active. The stride also now swings on the 2D
--   travel line (pitch plus lateral hip rotation about the leg top anchor), advances the phase by
--   the full ground distance, keeps the phase across a brief restore, and eases the swing axis over
--   AXIS_EASE so the direction-change stride pop is the recorded 0.204-0.314 studs again.
--
-- WHAT IT DOES
--   Every render frame, after the Animator, MoveFeel, PickaxeSwing and StancePoseRunner, it reads the ground
--   distance the root covered since the last frame and advances the MovePose gait phase by that distance.
--   One cycle covers one clip stride (walk 4.08, sprint 5.02); one step is half of it (2.04 / 2.51), which is
--   the contact separation between the feet. During stance the foot offset sweeps back under the body at
--   exactly the ground speed; the stock R6 leg is 2 studs (MovePose.GAIT.reach), so the drawn foot stays on
--   the same ground point. Cadence is speed / stride: 4.41 cycles a second at walk (0.227 s) and 5.18 at
--   sprint (0.193 s), matching plans/RUN-CYCLE.md section 7 (clip playback 2.16x / 2.07x); on a back
--   diagonal the full ground distance gives 5.51 walk / 6.47 sprint. The swing leg lifts up to 55 degrees
--   (MovePose.GAIT.lift), capped by MovePose.MAX_SWING_ANGLE so the sole stays inside 1.03 +/-0.15. It
--   writes only the two stock R6 hip Motor6D joints (Left Hip and Right Hip), pinning Transform to
--   identity in RenderStep and again in PreSimulation, and restores the captured base C0 on stop, death,
--   air and respawn.
--
-- DIRECTION STRIDE KEPT
--   The gait reads the published HG_PoseDirection and applies the matching MovePose.ANGLES stride kept row:
--   forward 1.00, forward diagonals 0.95, back diagonals 0.80, back 0.75 (docs/MOVE-POSE.md). Back and
--   diagonal movement no longer reuse the forward stride. An absent or unknown direction uses the named
--   forward fallback. Pure strafes never reach the gait and keep the stock clip.
--
-- WHAT IT LEAVES ALONE
--   Stance (crouch and prone) belongs to StancePoseRunner: this writer steps aside while HG_Stance is not
--   stand and never captures a base C0 from a stance-posed rig. Strafes keep the stock clip. Walk 18,
--   sprint 26, turn, walkReverse, rigidity, the walk clip id, FOV and the published pose numbers are
--   untouched. It creates no instance and loads no animation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local MovePose = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("MovePose"))

local player = Players.LocalPlayer

local MoveStride = {}
MoveStride.RENDER_NAME = "HG_StridePose_R6"
MoveStride.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 12
MoveStride.PIN_EVENT = "PreSimulation"
MoveStride.QUIET_SPEED = 0.6
MoveStride.ALONG_SHARE = 0.5
-- Named fallback when HG_PoseDirection is absent or not a MovePose.ANGLES row.
MoveStride.DIRECTION_FALLBACK = "forward"

local AIR_STATES = {
	Jumping = true,
	Freefall = true,
	Climbing = true,
	Swimming = true,
	Dead = true,
}

local state = nil
local warned = nil
local DOWN = Vector3.new(0, -1, 0)
local UP = Vector3.new(0, 1, 0)

-- The leg top anchor in the body frame: directly above the leg's centreline at the waist, one
-- half leg length above the part centre. Rotating the leg about this point keeps the swing in a
-- vertical plane through the anchor and moves the sole by exactly the leg length.
local function legAnchor(joint)
	if typeof(joint) ~= "Instance" or not joint:IsA("Motor6D") then return Vector3.zero end
	if typeof(joint.C0) ~= "CFrame" or typeof(joint.C1) ~= "CFrame" then return Vector3.zero end
	local center = (joint.C0 * joint.C1:Inverse()).Position
	return center + Vector3.new(0, MovePose.GAIT.reach * 0.5, 0)
end

local function pivotApply(base, rotation: CFrame, pivot: Vector3)
	if typeof(base) ~= "CFrame" or typeof(rotation) ~= "CFrame" or typeof(pivot) ~= "Vector3" then return CFrame.identity end
	return CFrame.new(pivot) * rotation * CFrame.new(-pivot) * base
end

-- The swing rotation that turns the leg's down direction onto `direction` in the body frame.
local function aimRotation(direction: Vector3)
	if typeof(direction) ~= "Vector3" then return CFrame.identity end; local dx, dy, dz = direction.X, direction.Y, direction.Z; if dx ~= dx or dy ~= dy or dz ~= dz or math.abs(dx) == math.huge or math.abs(dy) == math.huge or math.abs(dz) == math.huge then return CFrame.identity end
	local axis = DOWN:Cross(direction)
	local dot = math.clamp(DOWN:Dot(direction), -1, 1)
	if axis.Magnitude < 1e-6 then
		if dot >= 0 then
			return CFrame.identity
		end
		return CFrame.Angles(math.pi, 0, 0)
	end
	return CFrame.fromAxisAngle(axis.Unit, math.acos(dot))
end

local function capture(character)
	if typeof(character) ~= "Instance" then return nil end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return nil
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	local torso = character:FindFirstChild("Torso")
	if not (root and torso and root:IsA("BasePart") and torso:IsA("BasePart")) then
		return nil
	end
	local joints = {}
	for _, item in ipairs(character:GetDescendants()) do
		if item:IsA("Motor6D") then
			if item.Name == "Left Hip" then
				joints.left = item
			elseif item.Name == "Right Hip" then
				joints.right = item
			end
		end
	end
	if not (joints.left and joints.right) then
		if warned ~= character then
			warned = character
			warn(string.format("[Stride] no R6 hip joints on %s: no stride writer", tostring(character.Name)))
		end
		return nil
	end
	return {
		character = character,
		humanoid = humanoid,
		root = root,
		joints = joints,
		baseC0 = { left = joints.left.C0, right = joints.right.C0 },
		anchors = { left = legAnchor(joints.left), right = legAnchor(joints.right) },
		wrote = {},
		active = false,
		axisRight = 0,
		axisForward = 1,
		lastPos = root.Position,
	}
end

local function publish(character, active: boolean, phase: number?, separation: number?, cadence: number?, speed: number?)
	if typeof(character) ~= "Instance" or not character.Parent then
		return
	end
	if type(active) ~= "boolean" then active = false end
	character:SetAttribute("HG_StrideActive", active)
	if active then
		if type(phase) ~= "number" and type(phase) ~= "string" then phase = 0 end; phase = tonumber(phase) or 0; if phase ~= phase or math.abs(phase) == math.huge then phase = 0 end
		if type(separation) ~= "number" and type(separation) ~= "string" then separation = 0 end; separation = tonumber(separation) or 0; if separation ~= separation or math.abs(separation) == math.huge then separation = 0 end
		if type(cadence) ~= "number" and type(cadence) ~= "string" then cadence = 0 end; cadence = tonumber(cadence) or 0; if cadence ~= cadence or math.abs(cadence) == math.huge then cadence = 0 end
		if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; speed = tonumber(speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end
		character:SetAttribute("HG_StridePhase", math.floor((phase or 0) * 1000 + 0.5) / 1000)
		character:SetAttribute("HG_StrideSeparation", math.floor((separation or 0) * 100 + 0.5) / 100)
		character:SetAttribute("HG_StrideCadence", math.floor((cadence or 0) * 100 + 0.5) / 100)
		character:SetAttribute("HG_StrideSpeed", math.floor((speed or 0) * 10 + 0.5) / 10)
	else
		character:SetAttribute("HG_StrideSeparation", 0)
		character:SetAttribute("HG_StrideCadence", 0)
		character:SetAttribute("HG_StrideSpeed", 0)
		character:SetAttribute("HG_StridePhase", 0)
		character:SetAttribute("HG_StrideTarget", 0)
		character:SetAttribute("HG_StrideDirection", "forward")
		character:SetAttribute("HG_StrideScale", 0)
	end
end

-- Put the stock pose back. `writeBase` is false when a stance writer is taking the hips over this frame.
-- The phase is kept across a restore: only a fresh capture starts at phase 0, so a brief quiet frame
-- during a direction change cannot snap the feet back to contact.
local function restore(entry, writeBase: boolean)
	if type(entry) ~= "table" then return end
	if not entry then
		return
	end
	if type(writeBase) ~= "boolean" then writeBase = false end
	if type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" then entry.wrote = {}; entry.active = false; publish(entry.character, false); return end
	if writeBase then
		for _, key in ipairs({ "left", "right" }) do
			local joint = entry.joints[key]
			local base = entry.baseC0[key]
			if entry.wrote[key] and joint and joint.Parent and base then
				joint.C0 = base
				joint.Transform = CFrame.identity
			end
		end
	end
	entry.wrote = {}
	entry.active = false
	publish(entry.character, false)
end

local function stanceAllows(character): boolean
	if typeof(character) ~= "Instance" then character = nil end
	local raw = player:GetAttribute("HG_Stance")
	if type(raw) ~= "string" and character then
		raw = character:GetAttribute("HG_Stance")
	end
	if type(raw) == "string" then raw = string.match(string.lower(raw), "^%s*(.-)%s*$") or "" end
	if type(raw) == "string" and raw ~= "stand" then
		return false
	end
	if player:GetAttribute("HG_Climb") == true or (character and character:GetAttribute("HG_Climb") == true) then
		return false
	end
	if player:GetAttribute("HG_Vault") == true or (character and character:GetAttribute("HG_Vault") == true) then
		return false
	end
	return true
end

local function writeLeg(entry, key: string, offset: number, lifted: number, axisRight: number, axisForward: number)
	if type(entry) ~= "table" or type(key) ~= "string" then return end
	if type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" or (entry.anchors ~= nil and type(entry.anchors) ~= "table") then return end
	if type(offset) ~= "number" and type(offset) ~= "string" then offset = 0 end; offset = tonumber(offset) or 0; if offset ~= offset or math.abs(offset) == math.huge then offset = 0 end
	if type(lifted) ~= "number" and type(lifted) ~= "string" then lifted = 0 end; lifted = tonumber(lifted) or 0; if lifted ~= lifted or math.abs(lifted) == math.huge then lifted = 0 end
	local joint = entry.joints[key]
	local base = entry.baseC0[key]
	if not (joint and joint.Parent and base) then
		return
	end
	if type(axisRight) ~= "number" and type(axisRight) ~= "string" then axisRight = 0 end; if type(axisForward) ~= "number" and type(axisForward) ~= "string" then axisForward = 1 end; axisRight = tonumber(axisRight) or 0; if axisRight ~= axisRight or math.abs(axisRight) == math.huge then axisRight = 0 end; axisForward = tonumber(axisForward) or 1; if axisForward ~= axisForward or math.abs(axisForward) == math.huge then axisForward = 1 end
	local anchor = entry.anchors and entry.anchors[key]
	local along = 0
	if anchor then
		-- Cancel the hip anchor's offset along the travel line so the two soles split by the clip
		-- separation on the travel axis (back diagonal 1.632, not 1.632 plus the stance width).
		along = anchor.X * axisRight - anchor.Z * axisForward
	end
	local dx, dy, dz = MovePose.legDirection(offset - along, lifted, axisRight, axisForward)
	joint.C0 = pivotApply(base, aimRotation(Vector3.new(dx, dy, dz)), anchor or base.Position)
	joint.Transform = CFrame.identity
	entry.wrote[key] = true
end

local function frame(dt)
	local character = player.Character
	if not character or not character.Parent then
		if state and state.active then
			restore(state, true)
		end
		state = nil
		return
	end
	local staleRig = state and state.character == character and (not state.humanoid or not state.humanoid.Parent or state.humanoid ~= character:FindFirstChildOfClass("Humanoid") or not state.joints or not state.joints.left or not state.joints.left.Parent or not state.joints.right or not state.joints.right.Parent)
	if not state or state.character ~= character or staleRig then
		if state and state.active then
			restore(state, true)
		end
		warned = nil
		if not stanceAllows(character) then
			-- Never take the stance writer's bent hip C0 as the base; capture once the rig is back to stand.
			state = nil
			return
		end
		state = capture(character)
		if not state then
			return
		end
	end
	local humanoid = state.humanoid
	if not humanoid or not humanoid.Parent or not (type(humanoid.Health) == "number" and humanoid.Health > 0) or humanoid.Sit == true or humanoid.PlatformStand == true then
		restore(state, true)
		return
	end
	if math.abs(humanoid.Health) == math.huge then
		restore(state, true)
		return
	end
	local posture = humanoid:GetState()
	if AIR_STATES[posture.Name] then
		restore(state, true)
		return
	end
	if not stanceAllows(character) then
		if state.active or next(state.wrote) ~= nil then
			restore(state, false)
		end
		return
	end

	local root = state.root
	if not root or not root.Parent then
		restore(state, true)
		return
	end
	local here = root.Position; if here.X ~= here.X or here.Y ~= here.Y or here.Z ~= here.Z or math.abs(here.X) == math.huge or math.abs(here.Y) == math.huge or math.abs(here.Z) == math.huge then
		restore(state, true)
		state.lastPos = nil
		return
	end
	local last = state.lastPos or here
	state.lastPos = here
	local delta = here - last
	local flat = Vector3.new(delta.X, 0, delta.Z)
	local magnitude = flat.Magnitude
	if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 1 / 60 end
	local step = math.max(dt, 1 / 240)
	local speed = magnitude / step
	if speed > 60 then
		-- a teleport, not movement
		restore(state, true)
		state.lastPos = here
		return
	end
	local look = root.CFrame.LookVector; if look.X ~= look.X or look.Y ~= look.Y or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Y) == math.huge or math.abs(look.Z) == math.huge then
		restore(state, true)
		return
	end
	local flatLook = Vector3.new(look.X, 0, look.Z)
	if flatLook.Magnitude ~= flatLook.Magnitude or flatLook.Magnitude == math.huge or flatLook.Magnitude < 0.001 then
		restore(state, true)
		return
	end
	flatLook = flatLook.Unit
	local flatRight = flatLook:Cross(UP)
	local signed = flat:Dot(flatLook)
	if speed < MoveStride.QUIET_SPEED or magnitude < 0.0001 or math.abs(signed) < magnitude * MoveStride.ALONG_SHARE then
		-- standing, or a strafe that keeps the stock clip
		restore(state, true)
		return
	end
	local lateral = flat:Dot(flatRight)

	local direction = character:GetAttribute("HG_PoseDirection")
	if type(direction) ~= "string" or not MovePose.ANGLES[direction] then
		direction = MoveStride.DIRECTION_FALLBACK
	end
	local scale = MovePose.strideScaleFor(direction)
	local stride = MovePose.strideFor(speed, direction)
	local targetRight, targetForward = MovePose.travelAxis(signed, lateral)
	state.axisRight, state.axisForward = MovePose.axisStep(state.axisRight, state.axisForward, targetRight, targetForward, step)
	local progress = MovePose.lockDistance(signed, magnitude)
	local phase = MovePose.gaitPhase(state.phase or 0, progress, speed, direction)
	state.phase = phase
	local leftOffset, leftLift = MovePose.footAt(phase, speed, direction)
	local rightOffset, rightLift = MovePose.footAt((phase + 0.5) % 1, speed, direction)
	writeLeg(state, "left", leftOffset, leftLift, state.axisRight, state.axisForward)
	writeLeg(state, "right", rightOffset, rightLift, state.axisRight, state.axisForward)
	state.active = true
	publish(character, true, phase, MovePose.separationFor(speed, direction), (magnitude / step) / MovePose.cycleDistance(speed, direction), speed)
	character:SetAttribute("HG_StrideTarget", math.floor(stride * 100 + 0.5) / 100)
	character:SetAttribute("HG_StrideDirection", direction)
	character:SetAttribute("HG_StrideScale", math.floor(scale * 100 + 0.5) / 100)
end

-- PLAY PROOF R2 FIX: the stock clip's Animator writes each hip Motor6D.Transform after PreAnimation and
-- before PreSimulation. A RenderStep Transform write never reaches the joint solve (the next
-- PreAnimation replaces it), so the clip swing added to the C0 pitch and doubled the leg swing.
-- PreSimulation is the last event before Transform is applied to the parts, so pin the two hips there
-- while the gait owns them.
local function pinHips()
	if not state or not state.active then
		return
	end
	for _, key in ipairs({ "left", "right" }) do
		local joint = state.joints[key]
		if joint and joint.Parent then
			joint.Transform = CFrame.identity
		end
	end
end

local pinEvent = if MoveStride.PIN_EVENT == "PreSimulation" and RunService.PreSimulation then RunService.PreSimulation else RunService.Stepped
if pinEvent and pinEvent.Connect then
	pinEvent:Connect(pinHips)
end

player.CharacterRemoving:Connect(function(character)
	if state and state.character == character then
		restore(state, true)
		state = nil
	end
end)

RunService:BindToRenderStep(MoveStride.RENDER_NAME, MoveStride.RENDER_PRIORITY, frame)

print("[Stride] R6 ground-locked stride ready: stride 4.08/5.02, step 2.04/2.51, reach 2.0, lift 55, travel-line axis, PreSimulation hip pin, hips only, stance left to StancePoseRunner")

return MoveStride
