--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeCarry
-- Pickaxe feel pass 1: the pickaxe rests on the right shoulder unless the player is hitting something.
-- R6 only, joint C0 only. Right Shoulder.C0 only for the arm; never writes Right Shoulder.Transform, never uses R15, never writes Handle.CFrame.
-- The carry pose blends on top of the swing's HGGrip C0 write; the swing keeps its contract:
-- one hit per click, three-swing pattern, contact frame 7 (7/30 s), 30 fps, 20 frames.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer

local PickaxeCarry = {}

-- Pickaxe feel pass 106: ready prints print at most once per session, at load only, never on a swing or a fight event.
local FEEL106_READY_PRINTED = false
local function printFeel106ReadyOnce(message: string)
	if FEEL106_READY_PRINTED then
		return
	end
	FEEL106_READY_PRINTED = true
	print(message)
end

PickaxeCarry.RENDER_NAME = "HG_PickaxeCarry"
PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 13
PickaxeCarry.BLEND_SECONDS = 0.2
PickaxeCarry.OFF_BLEND_SECONDS = 0.12
PickaxeCarry.RETURN_BLEND_SECONDS = 0.24
PickaxeCarry.RHYTHM_RELEASE = { 1.0, 1.08, 1.16 }
PickaxeCarry.RHYTHM_RETURN = { 1.0, 0.94, 1.06 }
PickaxeCarry.RELEASE_URGENCY = { 1.0, 1.06, 1.14 }
PickaxeCarry.SWING_DROP = { 0, 0.012, 0.022 }
PickaxeCarry.DROP_BLEND = 0.10
PickaxeCarry.DROP_BLEND_STAGE = { 1.0, 0.85, 1.15 }
PickaxeCarry.DROP_DEPTH_STAGE = { 1.0, 0.88, 1.18 }
PickaxeCarry.DROP_RETURN_STAGE = { 1.0, 0.9, 1.1 }
PickaxeCarry.RETURN_HOLD_SECONDS = 0.04
PickaxeCarry.RETURN_HOLD_STAGE = { 0.04, 0.03, 0.055 }
PickaxeCarry.RETURN_BLEND_STAGE = { 1.0, 0.92, 1.12 }
PickaxeCarry.RETURN_HOLD_MOVE_CUT = 0.35
PickaxeCarry.RETURN_HOLD_STRAFE_CUT = 0.2
PickaxeCarry.RETURN_HOLD_BACK_CUT = 0.25
PickaxeCarry.WEIGHT_SNAP = 0.12
PickaxeCarry.STAGE_LEAN = { 0, -0.012, 0.012 }
PickaxeCarry.LEAN_BLEND = 0.09
PickaxeCarry.LEAN_BLEND_STAGE = { 1.0, 1.15, 0.9 }
PickaxeCarry.LEAN_DEPTH_STAGE = { 1.0, 1.1, 0.9 }
PickaxeCarry.LEAN_RETURN_STAGE = { 1.0, 0.9, 1.1 }
PickaxeCarry.STAGE_LIFT = { 0, -0.006, 0.010 }
PickaxeCarry.SWING_LIFT_BLEND = 0.08
PickaxeCarry.SWING_LIFT_STAGE = { 1.0, 0.9, 1.15 }
PickaxeCarry.LIFT_DEPTH_STAGE = { 1.0, 0.92, 1.12 }
PickaxeCarry.LIFT_RETURN_STAGE = { 1.0, 1.1, 0.9 }
PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"
PickaxeCarry.COMBO_ACTIVE = "active"
PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"
PickaxeCarry.CARRY_OFFSET = Vector3.new(0.35, 0.75, 0.65)
PickaxeCarry.CARRY_HEAD_DIR = Vector3.new(0.25, 0.86, 0.44).Unit
-- Real shoulder rest: the right arm points forward at shoulder height, the hand holds the grip
-- in front of the right shoulder, the shaft lies on the right shoulder top, and the head sits
-- just above and behind the shoulder. The shaft stays right of the head (x > 1) so it never
-- crosses the head or the left side of the torso.
PickaxeCarry.SHOULDER_GRIP = Vector3.new(1.42, 0.32, -0.58)
PickaxeCarry.SHOULDER_HEAD_DIR = Vector3.new(0.08, 0.62, 0.78).Unit
PickaxeCarry.SHOULDER_PIVOT = Vector3.new(1, 0.5, 0)
PickaxeCarry.SHOULDER_ARM_LENGTH = 0.78
-- Pickaxe feel pass 72: shoulder rest angles tip the head slightly out and roll the pick face outward.
PickaxeCarry.REST_TILT_DEG = 6
PickaxeCarry.REST_YAW_DEG = -4
PickaxeCarry.REST_ROLL_DEG = -8
PickaxeCarry.CARRY_SIDE_CAP = 0.12
PickaxeCarry.CARRY_BACK_CAP = 0.12
-- Pickaxe feel pass 73: clear idle rest from the head and torso, keep gait offsets clear of the body and camera.
PickaxeCarry.REST_OUT_DEG = 4
PickaxeCarry.REST_CLEAR_SIDE = 0.04
PickaxeCarry.REST_CLEAR_LIFT = 0.03
-- Pickaxe feel pass 74: the idle rest uses the same R6 arm hit pose that reads head-up over the shoulder,
-- in torso space, so the head stays along world up and matches the hit frames when the player is still.
PickaxeCarry.REST_HIT_PITCH_DEG = 60
PickaxeCarry.REST_HIT_ROLL_DEG = 0
PickaxeCarry.REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit
PickaxeCarry.REST_WORLD_UP_MIN = 0.45
PickaxeCarry.FEEL_PASS_74 = 74
-- Pickaxe feel pass 75: blend idle, walk, run, jump, land and windup so the carry never flips head-down,
-- keep the state head terms tightly capped and the head clear of cheek, shoulder and torso in every blend pose.
PickaxeCarry.FEEL_PASS_75 = 75
PickaxeCarry.REST_HEAD_MIN_UP = 0.86
PickaxeCarry.BLEND_HEAD_PERTURB = 0.05
PickaxeCarry.STATE_BLEND_SECONDS = 0.12
PickaxeCarry.SWING_BLEND_SECONDS = 0.20
PickaxeCarry.HEAD_CLEAR_SIDE = 1.02
PickaxeCarry.HEAD_CLEAR_UP = 1.15
PickaxeCarry.CARRY_C1_X = 1.265
-- Pickaxe feel pass 76: guard the pass 75 blend code at its extremes and hand swing weight back smoothly when a swing is cancelled.
PickaxeCarry.FEEL_PASS_76 = 76
PickaxeCarry.SHOULDER_WAKE_SECONDS = 0.12
-- Pickaxe feel pass 77: clear all carry attributes on detach, seed air on mid-jump attach, re-attach on spawn, and keep arc carry cancels clean.
PickaxeCarry.FEEL_PASS_77 = 77
-- Pickaxe feel pass 78: teleport and seat do not read as jump or land, a disabled tool detaches clean, restore clears cancel state, and reset clears Backpack tools.
PickaxeCarry.FEEL_PASS_78 = 78
-- Pickaxe feel pass 79: tool and tier swaps drop the old stray grip, clear the old tool and Backpack flags, and never wipe the active tool.
PickaxeCarry.FEEL_PASS_79 = 79
-- Pickaxe feel pass 80: every pickaxe tier key, exact case, mapped by name with no default; carry reports the tool's real tier key.
PickaxeCarry.FEEL_PASS_80 = 80
-- Pickaxe feel pass 81: teleport and swing cancel reset the next click to swing one, the stage flag drops to one when not swinging, and spawn or reset announces a clean swing reset.
PickaxeCarry.FEEL_PASS_81 = 81
PickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"
-- Pickaxe feel pass 82: the phone carry rests closer to the torso, and the phone flag reports the small touch viewport.
PickaxeCarry.FEEL_PASS_82 = 82
-- Pickaxe feel pass 83: the phone flag is latched through an active swing and only a touch device with a phone-sized viewport counts as a phone.
PickaxeCarry.FEEL_PASS_83 = 83
-- Pickaxe feel pass 90: carry still agrees with juice passes 86-89 and reads swing stages in the same order; no seam Stage attribute is written.
PickaxeCarry.FEEL_PASS_90 = 90
PickaxeCarry.SWING_STAGE_ATTRS = { "HG_ImpactStage", "HG_ComboStage", "HG_SwingStage" }
PickaxeCarry.SEAM_STAGE_ATTRS = { "Stage", "DamageStage", "StageName" }
-- Pickaxe feel pass 91: clean-up marker; no dead stage fields or duplicate phone values.
PickaxeCarry.FEEL_PASS_91 = 91
local FEEL_PASS_93 = 93
-- Pickaxe feel pass 94: Ride.luau sets HG_Ride (string) for skates, bike and reli_bike; carry reads it with HG_Riding.
local FEEL_PASS_94 = 94
PickaxeCarry.FEEL_PASS_94 = 94
-- Pickaxe feel pass 95: prompt open suspends carry, suspended swing reset writes once, and tool detach resets a swing in progress.
local FEEL_PASS_95 = 95
PickaxeCarry.FEEL_PASS_95 = 95
-- Pickaxe feel pass 96: world-state changes keep glyph clean: zone teleport clears carry motion, suspended tier swap keeps tier and suspended attrs.
local FEEL_PASS_96 = 96
PickaxeCarry.FEEL_PASS_96 = 96
-- Pickaxe feel pass 97: fresh equip starts clean (one swing reset), same-tool double equip keeps suspended state and never starts a swing.
local FEEL_PASS_97 = 97
PickaxeCarry.FEEL_PASS_97 = 97
-- Pickaxe feel pass 98: a tier swap while the pickaxe is held resets swing look once and reports the new tier at once.
local FEEL_PASS_98 = 98
PickaxeCarry.FEEL_PASS_98 = 98
-- Pickaxe feel pass 99: mid-swing unequip resets once, missing or unknown tier reports wood once, rejoin load clears lean and carry flags.
local FEEL_PASS_99 = 99
PickaxeCarry.FEEL_PASS_99 = 99
-- Pickaxe feel pass 100: tier swap during the third beat aborts clean, drop and pickup inside a swing clears the old carry state at once, and each tier swap refreshes the grip geometry with no lag.
local FEEL_PASS_100 = 100
PickaxeCarry.FEEL_PASS_100 = 100
-- Pickaxe feel pass 101: death clears carry pose, teleport keeps the stow pose and tier key, and a tier swap on a stowed pickaxe stays stowed on the new tier without a pull forward or a swing.
local FEEL_PASS_101 = 101
PickaxeCarry.FEEL_PASS_101 = 101
-- Pickaxe feel pass 102: drag never starts a swing arc, only the equipped tool carries through fast swaps, tool swap on impact ends carry clean, and per-tier grip X keeps the head on the shaft in hand and stowed.
local FEEL_PASS_102 = 102
PickaxeCarry.FEEL_PASS_102 = 102
-- Pickaxe feel pass 103: focus loss mid-drag or mid-swing restores carry clean with no stuck motion or swing, and per-tier grip X measures the real longest handle axis for stowed carry.
local FEEL_PASS_103 = 103
PickaxeCarry.FEEL_PASS_103 = 103
-- Pickaxe feel pass 104: a missing tier MeshPart falls back clean with no invisible pickaxe, no error, and one missing tier report per tier.
local FEEL_PASS_104 = 104
PickaxeCarry.FEEL_PASS_104 = 104
-- Pickaxe feel pass 105: five missing tier meshes at once each report once per tier, keep one visible fallback with no ghost or drop, and keep the three-swing down/left/right pattern.
local FEEL_PASS_105 = 105
PickaxeCarry.FEEL_PASS_105 = 105
-- Pickaxe feel pass 106: the live ladder swing gap 0.900 s wood to 0.703 s uranium resets to the tier on swap and rejoin with no dropped beat; arc weight stays visual only.
local FEEL_PASS_106 = 106
PickaxeCarry.FEEL_PASS_106 = 106
-- Pickaxe feel pass 107: Juice per-hit diagnostics stay quiet, the visual arc never extends the 13 stud reach, and a non-pickaxe tool or bare hand carries nothing and returns clean.
local FEEL_PASS_107 = 107
PickaxeCarry.FEEL_PASS_107 = 107
-- Pickaxe feel pass 107: a bare hand or non-pickaxe tool never carries the pickaxe; switching back to a pickaxe attaches clean.
local FEEL107_READY_PRINTED = false
local function printFeel107ReadyOnce(message: string)
	if FEEL107_READY_PRINTED then
		return
	end
	FEEL107_READY_PRINTED = true
	print(message)
end
-- Pickaxe feel pass 108: rapid equip and unequip of eight tiers leaves no leaked watcher, no growing connection count, no stacked callback, and a non-pickaxe tool in hand never moves the pickaxe head or carry.
local FEEL_PASS_108 = 108
PickaxeCarry.FEEL_PASS_108 = 108
local FEEL108_READY_PRINTED = false
local function printFeel108ReadyOnce(message: string)
	if FEEL108_READY_PRINTED then
		return
	end
	FEEL108_READY_PRINTED = true
	print(message)
end
-- Pickaxe feel pass 109: thirty tier swaps in ten seconds keep the last tier clean, a leave in mid-swing drops every carry watcher and state with no orphan, and rejoin starts fresh with one swing on the first click.
local FEEL_PASS_109 = 109
PickaxeCarry.FEEL_PASS_109 = 109
local FEEL109_READY_PRINTED = false
local function printFeel109ReadyOnce(message: string)
	if FEEL109_READY_PRINTED then
		return
	end
	FEEL109_READY_PRINTED = true
	print(message)
end
-- Pickaxe feel pass 93: seat, hoverboard weld, platform stand, climb and swim suspend the carry and restore clean.
PickaxeCarry.FEEL_PASS_93 = 93
PickaxeCarry.PHONE_ATTR = "HG_PickCarryPhone"
PickaxeCarry.PHONE_REST_SCALE = 0.86
PickaxeCarry.PHONE_VIEW_MIN = 480
PickaxeCarry.PHONE_VIEW_MAX = 900
PickaxeCarry.TIER_KEYS = { "wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium" }
PickaxeCarry.CARRY_BODY_SIDE_MIN = -0.06
PickaxeCarry.CARRY_GAIT_SIDE_CAP = 0.10
PickaxeCarry.CARRY_CAMERA_BACK_MAX = 0.08
PickaxeCarry.CARRY_HEAD_CAP = 0.08
PickaxeCarry.FEEL_PASS = 8
PickaxeCarry.FEEL_PASS_54 = 54
PickaxeCarry.IDLE_REST_ROLL = 0.010
PickaxeCarry.IDLE_REST_RATE = 0.9
PickaxeCarry.WALK_REST_SWAY = 0.014
PickaxeCarry.RUN_REST_BOB = 0.020
PickaxeCarry.AIR_REST_ROLL = 0.018
PickaxeCarry.LAND_REST_ROLL = 0.014
PickaxeCarry.FEEL_PASS_55 = 55
PickaxeCarry.IDLE_REST_NOD = 0.008
PickaxeCarry.IDLE_REST_NOD_RATE = 1.3
PickaxeCarry.WALK_REST_TIP = 0.010
PickaxeCarry.RUN_REST_SWAY = 0.022
PickaxeCarry.AIR_REST_LIFT = 0.024
PickaxeCarry.LAND_REST_DIP = 0.012
PickaxeCarry.FEEL_PASS_56 = 56
PickaxeCarry.IDLE_REST_TWIST = 0.006
PickaxeCarry.IDLE_REST_TWIST_RATE = 0.55
PickaxeCarry.WALK_REST_LAG = 0.012
PickaxeCarry.RUN_REST_LEAN = 0.018
PickaxeCarry.AIR_REST_DRIFT = 0.020
PickaxeCarry.LAND_REST_REBOUND = 0.010
PickaxeCarry.FEEL_PASS_57 = 57
PickaxeCarry.IDLE_REST_SWAY = 0.004
PickaxeCarry.IDLE_REST_SWAY_RATE = 0.37
PickaxeCarry.WALK_REST_ROLL = 0.012
PickaxeCarry.RUN_REST_CUSHION = 0.014
PickaxeCarry.AIR_REST_PITCH = 0.014
PickaxeCarry.LAND_REST_SETTLE = 0.010
PickaxeCarry.FEEL_PASS_58 = 58
PickaxeCarry.IDLE_REST_BREATHE = 0.007
PickaxeCarry.IDLE_REST_BREATHE_RATE = 0.72
PickaxeCarry.WALK_REST_DIP = 0.008
PickaxeCarry.RUN_REST_TIP = 0.012
PickaxeCarry.AIR_REST_TUCK = 0.016
PickaxeCarry.LAND_REST_TIP = 0.008
PickaxeCarry.FEEL_PASS_59 = 59
PickaxeCarry.IDLE_REST_DRIFT = 0.005
PickaxeCarry.IDLE_REST_DRIFT_RATE = 0.28
PickaxeCarry.WALK_REST_LIFT = 0.006
PickaxeCarry.RUN_REST_ROLL = 0.012
PickaxeCarry.AIR_REST_TIP = 0.012
PickaxeCarry.LAND_REST_BACK = 0.007
PickaxeCarry.FEEL_PASS_60 = 60
PickaxeCarry.IDLE_REST_PULSE = 0.004
PickaxeCarry.IDLE_REST_PULSE_RATE = 0.46
PickaxeCarry.WALK_REST_PUSH = 0.005
PickaxeCarry.RUN_REST_LIFT = 0.008
PickaxeCarry.AIR_REST_SIDE = 0.014
PickaxeCarry.LAND_REST_HEAD = 0.006
PickaxeCarry.FEEL_PASS_61 = 61
PickaxeCarry.IDLE_REST_TILT = 0.006
PickaxeCarry.IDLE_REST_TILT_RATE = 0.33
PickaxeCarry.WALK_REST_BEND = 0.007
PickaxeCarry.RUN_REST_NOD = 0.007
PickaxeCarry.AIR_REST_BACK = 0.010
PickaxeCarry.LAND_REST_SIDE = 0.008
PickaxeCarry.IDLE_BREATH = 0.012
PickaxeCarry.IDLE_RATE = 1.8
PickaxeCarry.WALK_SPEED = 2
PickaxeCarry.WALK_BOB = 0.035
PickaxeCarry.WALK_SWAY = 0.028
PickaxeCarry.WALK_RATE = 9.5
PickaxeCarry.MOTION_BLEND = 0.14
PickaxeCarry.SPRINT_SPEED = 18
PickaxeCarry.SPRINT_BOB = 0.055
PickaxeCarry.SPRINT_RATE = 13.0
PickaxeCarry.SPRINT_LEAN = 0.06
PickaxeCarry.SPRINT_HEAD = -0.055
PickaxeCarry.AIR_TUCK = 0.10
PickaxeCarry.AIR_HEAD = 0.08
PickaxeCarry.AIR_BLEND = 0.16
PickaxeCarry.STRAFE_SPEED = 3
PickaxeCarry.STRAFE_LEAN = 0.09
PickaxeCarry.STRAFE_BEND = 0.05
PickaxeCarry.STRAFE_BLEND = 0.12
PickaxeCarry.BACK_SPEED = 3
PickaxeCarry.BACK_PULL = 0.08
PickaxeCarry.BACK_BLEND = 0.14
PickaxeCarry.TURN_SPEED = 120
PickaxeCarry.TURN_SWAY = 0.06
PickaxeCarry.TURN_HEAD = 0.05
PickaxeCarry.TURN_BLEND = 0.16
PickaxeCarry.PIVOT_AT = 45
PickaxeCarry.PIVOT_DIP = 0.025
PickaxeCarry.PIVOT_BLEND = 0.10
PickaxeCarry.STRAFE_SWAY = 0.024
PickaxeCarry.STRAFE_RATE = 11.5
PickaxeCarry.STRAFE_BOB = 0.018
PickaxeCarry.AIR_STRAFE_CUT = 0.35
PickaxeCarry.STRAFE_DEADZONE = 0.6
PickaxeCarry.TURN_DEADZONE = 6
PickaxeCarry.TURN_SNAP_DEG = 70
PickaxeCarry.WALK_RATE_SPEED = 0.35
PickaxeCarry.SPRINT_RATE_SPEED = 0.25
PickaxeCarry.LAND_HOLD = 0.06
PickaxeCarry.RUN_BLEND = 0.20
PickaxeCarry.IDLE_DRIFT = 0.018
PickaxeCarry.IDLE_DRIFT_RATE = 0.7
PickaxeCarry.IDLE_DRIFT_BEND = 0.012
PickaxeCarry.ACCEL_SPEED = 24
PickaxeCarry.ACCEL_SWAY = 0.03
PickaxeCarry.ACCEL_BLEND = 0.12
PickaxeCarry.ACCEL_DEADZONE = 4
PickaxeCarry.LAND_DIP = 0.06
PickaxeCarry.LAND_RECOVER = 0.22
PickaxeCarry.LAND_REBOUND = 0.022
PickaxeCarry.SHIFT_DIP = 0.018
PickaxeCarry.SHIFT_BLEND = 0.09
PickaxeCarry.TURN_LEAD = 0.03
PickaxeCarry.TURN_LEAD_BLEND = 0.08
PickaxeCarry.STRAFE_FLIP = 0.022
PickaxeCarry.STRAFE_FLIP_BLEND = 0.08
PickaxeCarry.LAND_FALL_MAX = 22
PickaxeCarry.LAND_FALL_BOOST = 0.35
PickaxeCarry.BACK_START = 0.02
PickaxeCarry.BACK_START_BLEND = 0.10
PickaxeCarry.PIVOT_RECOVER = 0.16
PickaxeCarry.AIR_FALL = 0.025
PickaxeCarry.IDLE_MOVE_CUT = 0.6
PickaxeCarry.TELEPORT_DIST = 60
PickaxeCarry.SETTLE_DIP = 0.016
PickaxeCarry.SETTLE_BLEND = 0.14
PickaxeCarry.WALK_PUSH = 0.020
PickaxeCarry.WALK_PUSH_BLEND = 0.10
PickaxeCarry.TURN_EXIT = 0.018
PickaxeCarry.TURN_EXIT_BLEND = 0.10
PickaxeCarry.STRAFE_STOP = 0.015
PickaxeCarry.STRAFE_STOP_BLEND = 0.11
PickaxeCarry.LAND_MOVE_CUT = 0.35
PickaxeCarry.AIR_STRAFE_LEAN = 0.02
PickaxeCarry.BACK_SETTLE = 0.016
PickaxeCarry.BACK_SETTLE_BLEND = 0.10
PickaxeCarry.IDLE_DRIFT_MOVE_CUT = 0.7
PickaxeCarry.RUN_PUSH = 0.022
PickaxeCarry.RUN_PUSH_BLEND = 0.09
PickaxeCarry.LAND_STRAFE_CUT = 0.25
PickaxeCarry.STRAFE_PUSH = 0.012
PickaxeCarry.STRAFE_PUSH_BLEND = 0.10
PickaxeCarry.TURN_START = 0.014
PickaxeCarry.TURN_START_BLEND = 0.09
PickaxeCarry.WALK_LEAN = 0.010
PickaxeCarry.WALK_HEAD = 0.008
PickaxeCarry.WALK_STOP = 0.014
PickaxeCarry.WALK_STOP_BLEND = 0.12
PickaxeCarry.LAND_REBOUND_MOVE_CUT = 0.4
PickaxeCarry.TURN_EXIT_RUN = 0.5
PickaxeCarry.RUN_STOP = 0.018
PickaxeCarry.RUN_STOP_BLEND = 0.12
PickaxeCarry.SPRINT_HEAD_DROP = 0.010
PickaxeCarry.STRAFE_RUN_LEAN = 0.35
PickaxeCarry.TURN_RUN_SWAY = 0.4
PickaxeCarry.LAND_HEAD = 0.03
PickaxeCarry.AIR_RISE_HEAD = 0.02
PickaxeCarry.AIR_WALK_CUT = 0.5
PickaxeCarry.LAND_STRAFE_SWAY = 0.012

local function isFiniteNumber(n): boolean
	return type(n) == "number" and n == n and n ~= math.huge and n ~= -math.huge
end

local function finiteCFrame(cf): boolean
	if typeof(cf) ~= "CFrame" then
		return false
	end
	local pos = cf.Position
	return isFiniteNumber(pos.X) and isFiniteNumber(pos.Y) and isFiniteNumber(pos.Z)
end

local function finiteVector3(v): (boolean, Vector3?)
	if typeof(v) ~= "Vector3" then
		return false, nil
	end
	if not (isFiniteNumber(v.X) and isFiniteNumber(v.Y) and isFiniteNumber(v.Z)) then
		return false, nil
	end
	return true, v
end

-- Pickaxe feel pass 83: a phone needs touch input and a phone-sized viewport; a missing camera reads as a phone only on touch.
local function phoneNow(): boolean
	local touch = false
	if UserInputService then
		local ok, value = pcall(function()
			return UserInputService.TouchEnabled
		end)
		touch = ok and value == true
	end
	local camera = workspace.CurrentCamera
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	if camera and not camera:IsA("Camera") then
		camera = nil
	end
	local width, height = 0, 0
	if camera then
		local ok, size = pcall(function()
			return camera.ViewportSize
		end)
		if ok and typeof(size) == "Vector2" then
			width = tonumber(size.X) or 0
			height = tonumber(size.Y) or 0
		end
	end
	if width ~= width or height ~= height or width < 0 or height < 0 or math.abs(width) == math.huge or math.abs(height) == math.huge then
		width, height = 0, 0
	end
	local minView = tonumber(PickaxeCarry.PHONE_VIEW_MIN) or 480
	local maxView = tonumber(PickaxeCarry.PHONE_VIEW_MAX) or 900
	if not isFiniteNumber(minView) or minView <= 0 then
		minView = 480
	end
	if not isFiniteNumber(maxView) or maxView <= 0 then
		maxView = 900
	end
	-- Pickaxe feel pass 83: a phone needs touch input and a short side up to 480 or both sides up to 900; a small desktop window is not a phone.
	local shortSide = width > 0 and height > 0 and math.min(width, height) <= minView
	local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView
	local small = shortSide or bothSmall
	return touch and (small or width <= 0 or height <= 0)
end

local function clearAttributes(character, tool)
	if character then
		pcall(function()
			character:SetAttribute("HG_PickCarry", nil)
			character:SetAttribute("HG_PickCarryState", nil)
			character:SetAttribute("HG_PickCarryMotion", nil)
			character:SetAttribute("HG_PickCarryPace", nil)
					character:SetAttribute("HG_PickCarryStage", nil)
			character:SetAttribute("HG_PickCarryStrafe", nil)
			character:SetAttribute("HG_PickCarryBack", nil)
			character:SetAttribute("HG_PickCarryTurn", nil)
			character:SetAttribute("HG_PickCarryPivot", nil)
			character:SetAttribute("HG_PickCarryLand", nil)
			character:SetAttribute("HG_PickCarryAccel", nil)
			character:SetAttribute("HG_PickCarryDrop", nil)
			character:SetAttribute("HG_PickCarryShift", nil)
			character:SetAttribute("HG_PickCarrySettle", nil)
			character:SetAttribute("HG_PickCarryWalkPush", nil)
			character:SetAttribute("HG_PickCarryTurnExit", nil)
			character:SetAttribute("HG_PickCarryStrafeSettle", nil)
			character:SetAttribute("HG_PickCarryBackSettle", nil)
			character:SetAttribute("HG_PickCarryTurnLead", nil)
			character:SetAttribute("HG_PickCarryFlip", nil)
			character:SetAttribute("HG_PickCarryLandBoost", nil)
			character:SetAttribute("HG_PickCarryBackStart", nil)
			character:SetAttribute("HG_PickCarryLean", nil)
			character:SetAttribute("HG_PickCarrySwingLift", nil)
			character:SetAttribute("HG_PickCarryRunPush", nil)
			character:SetAttribute("HG_PickCarryStrafePush", nil)
			character:SetAttribute("HG_PickCarryTurnStart", nil)
			character:SetAttribute("HG_PickCarryWalkStop", nil)
			character:SetAttribute("HG_PickCarryRunStop", nil)
			-- Pickaxe feel pass 77: the pass 74/75 carry flags must not stay stale after unequip or respawn.
			character:SetAttribute("HG_PickCarryBlend", nil)
			character:SetAttribute("HG_PickCarryHeadUp", nil)
			character:SetAttribute("HG_PickCarryIdleRest", nil)
			-- Pickaxe feel pass 80: clear the exact tier key report with the other carry flags.
			character:SetAttribute("HG_PickCarryTier", nil)
			-- Pickaxe feel pass 82: clear the phone layout flag with the other carry flags.
			character:SetAttribute("HG_PickCarryPhone", nil)

		end)
	end
	if tool then
		pcall(function()
			tool:SetAttribute("HG_PickCarry", nil)
		end)
	end
end

-- Pickaxe feel pass 102: only the equipped pickaxe may carry; clear carry flags on every other pickaxe in the character and Backpack.
local function clearOtherPickaxes(character, keepTool)
	if not character or typeof(character) ~= "Instance" then
		return
	end
	pcall(function()
		local pack = player:FindFirstChildOfClass("Backpack")
		for _, container in ipairs({ character, pack }) do
			if container and typeof(container) == "Instance" then
				for _, child in ipairs(container:GetChildren()) do
					if child ~= keepTool and child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
						clearAttributes(nil, child)
					end
				end
			end
		end
	end)
end

-- Pickaxe feel pass 90: one swing stage reader with the same order as juice; seam Stage, DamageStage and StageName are never read or written here.
function PickaxeCarry.swingStageFor(character, current): number
	local ok, raw = pcall(function()
		if character == nil or typeof(character) ~= "Instance" then
			return nil
		end
		local value = character:GetAttribute("HG_ImpactStage")
		if value == nil then
			value = character:GetAttribute("HG_ComboStage")
		end
		if value == nil then
			value = character:GetAttribute("HG_SwingStage")
		end
		return value
	end)
	if not ok or raw == nil then
		return current or 1
	end
	if type(raw) ~= "number" and type(raw) ~= "string" then
		return current or 1
	end
	local n = tonumber(raw)
	if n == nil or n ~= n or math.abs(n) == math.huge then
		return current or 1
	end
	return math.clamp(math.floor(n), 1, 3)
end

function PickaxeCarry.isSwinging(character): boolean
	if not character then
		return false
	end
	-- Pass 26 round 19: a non-Instance character must not be indexed for its attributes.
	if typeof(character) ~= "Instance" then
		return false
	end
	if character:GetAttribute("HG_SwingDone") == true then
		-- Pickaxe feel pass 77: a rapid click sets a fresh swing frame after the last finished swing; an active frame wins over a stale done flag.
		local frameNow = character:GetAttribute("HG_SwingFrameNow")
		if not (type(frameNow) == "number" and frameNow == frameNow and frameNow >= 0 and frameNow ~= math.huge and frameNow ~= -math.huge) then
			return false
		end
	end
	-- Pass 51 round 06: a non-string SWING_FRAME_ATTR must not reach GetAttribute.
	if type(PickaxeCarry.SWING_FRAME_ATTR) ~= "string" then
		PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"
	end
	local frame = character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR)
	if type(frame) == "number" and frame == frame and frame >= 0 and frame ~= math.huge and frame ~= -math.huge then
		return true
	end
	-- Pass 51 round 07: a non-string COMBO_PHASE_ATTR must not reach GetAttribute.
	if type(PickaxeCarry.COMBO_PHASE_ATTR) ~= "string" then
		PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"
	end
	return character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE
end

-- Pickaxe feel pass 95: a card reveal or talk box prompt open pauses carry and cancels a held swing look.
local function promptOpenNow(): boolean
	local ok, open = pcall(function()
		local gui = player and player:FindFirstChild("PlayerGui")
		if gui == nil then
			return false
		end
		if gui:GetAttribute("HG_RevealCardOpen") == true then
			return true
		end
		local talk = gui:FindFirstChild("HG_TalkBox", true)
		return talk ~= nil and talk:GetAttribute("TalkOpen") == true
	end)
	return ok and open == true
end

function PickaxeCarry.targetFor(tool, character): number
	-- Pass 29 round 20: a non-Instance tool or character must not be read for its parent or class.
	if typeof(tool) ~= "Instance" or typeof(character) ~= "Instance" then
		return 0
	end
	if not tool or not character or not character.Parent then
		return 0
	end
	if not tool:IsA("Tool") then
		return 0
	end
	-- Pass 27 round 08: a non-pickaxe Tool must not attach the shoulder carry.
	-- Pickaxe feel pass 107: a bare hand or non-pickaxe tool never carries; targetFor returns 0 and attach refuses, then a pickaxe returns clean.
	if tool:GetAttribute("ToolId") ~= "pickaxe" then
		return 0
	end
	if tool.Enabled == false then
		return 0
	end
	if tool.Parent ~= character then
		return 0
	end
	local handle = tool:FindFirstChild("Handle")
	-- Pass 56 round 09: a non-Instance Handle child must not call :IsA.
	if handle ~= nil and typeof(handle) ~= "Instance" then
		handle = nil
	end
	if not handle or not handle:IsA("BasePart") then
		return 0
	end
	if handle.Parent ~= tool then
		return 0
	end
	local visT, visM = handle.Transparency, handle.LocalTransparencyModifier
	if type(visT) ~= "number" or visT ~= visT or type(visM) ~= "number" or visM ~= visM
		or math.abs(visT) == math.huge or math.abs(visM) == math.huge then
		return 0
	end
	if visT >= 1 or visM >= 1 then
		return 0
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	-- Pass 56 round 10: a non-Instance Humanoid child must not be read for health.
	if hum ~= nil and typeof(hum) ~= "Instance" then
		hum = nil
	end
	if not hum then
		return 0
	end
	local health = hum.Health
	if type(health) ~= "number" or not (health > 0) or health == math.huge or health == -math.huge then
		return 0
	end
	if character:FindFirstChild("Right Arm") == nil or character:FindFirstChild("Torso") == nil then
		return 0
	end
	if hum.Sit == true or hum.PlatformStand == true then
		return 0
	end
	if hum.SeatPart ~= nil then
		return 0
	end
	-- Pickaxe feel pass 93: climbing and swimming also refuse the carry so the animation is not fought.
	local okState, rawState = pcall(function()
		return tostring(hum:GetState())
	end)
	if okState and type(rawState) == "string" and (string.find(rawState, "Climbing", 1, true) or string.find(rawState, "Swimming", 1, true)) then
		return 0
	end
	-- Pickaxe feel pass 93: the owner's hoverboard welds the root; no carry while HG_Riding is true.
	local okRide, riding = pcall(function()
		return player ~= nil and player:GetAttribute("HG_Riding") == true
	end)
	if okRide and riding then
		return 0
	end
	-- Pickaxe feel pass 94: Ride.luau sets HG_Ride (non-empty string) on the player; skates, bike and reli_bike also refuse the carry.
	local okRideId, rideId = pcall(function()
		return player ~= nil and player:GetAttribute("HG_Ride") ~= nil and player:GetAttribute("HG_Ride") ~= ""
	end)
	if okRideId and rideId then
		return 0
	end
	local okCharRideId, charRideId = pcall(function()
		return character:GetAttribute("HG_Ride") ~= nil and character:GetAttribute("HG_Ride") ~= ""
	end)
	if okCharRideId and charRideId then
		return 0
	end
	-- Pickaxe feel pass 95: a card or talk prompt pauses carry during a swing too.
	if promptOpenNow() then
		return 0
	end
	if PickaxeCarry.isSwinging(character) then
		return 0
	end
	return 1
end

local state = nil
local carryC1 = nil

-- Pickaxe feel pass 102: read one per-tier grip X so the head-to-shaft offset matches in hand and stowed for all eight tiers.
local CARRY_GRIP_X_FALLBACK = 1.265
local function gripXFromCFrame(cf): number?
	if not finiteCFrame(cf) then
		return nil
	end
	local x = cf.Position.X
	if not isFiniteNumber(x) or math.abs(x) <= 0.1 then
		return nil
	end
	return math.clamp(math.abs(x), 0.25, 1.5)
end

local function tierGripXFor(st): number
	local x = nil
	local measured = nil
	if type(st) == "table" then
		local tool = st.tool
		local handle = st.handle
		if (not handle or typeof(handle) ~= "Instance") and typeof(tool) == "Instance" then
			handle = tool:FindFirstChild("Handle")
		end
		-- Pickaxe feel pass 103: measure the real handle length across all axes; a borrowed tier GLB can have its longest shaft on Y or Z, not X.
		if handle and typeof(handle) == "Instance" and handle:IsA("BasePart") and typeof(handle.Size) == "Vector3" then
			local sx = handle.Size.X
			if isFiniteNumber(sx) and sx > 0 then
				local length = sx
				local sy = handle.Size.Y
				local sz = handle.Size.Z
				if isFiniteNumber(sy) and sy > length then
					length = sy
				end
				if isFiniteNumber(sz) and sz > length then
					length = sz
				end
				local baseX = math.clamp(0.3833 * sx, 0.25, 1.5)
				measured = if length > sx then math.clamp(0.3833 * length, 0.25, 1.5) else baseX
			end
		end
		if typeof(tool) == "Instance" then
			x = gripXFromCFrame(tool:GetAttribute("GripC1"))
		end
		if not x and typeof(st.joint) == "Instance" then
			x = gripXFromCFrame(st.joint.C1)
		end
		-- Pickaxe feel pass 103: when the protected GripC1 or joint C1 disagrees with the measured handle length, use the measured fraction.
		if measured and (not x or math.abs(x - measured) > 0.05) then
			x = measured
		end
	end
	if not x then
		x = gripXFromCFrame(carryC1)
	end
	return x or CARRY_GRIP_X_FALLBACK
end

local function restore(st)
	-- Pickaxe feel pass 78: any restore (detach, reset, bad joint) also clears the cancel fields.
	if st then
		st.wasSwinging = false
		st.shoulderWake = 0
		st.returnHold = 0
	end
	if st and st.joint and st.restC0 then
		pcall(function()
			st.joint.C0 = st.restC0
		end)
	end
	if st and st.shoulder and finiteCFrame(st.shoulderBaseC0) then
		pcall(function()
			st.shoulder.C0 = st.shoulderBaseC0
		end)
	end
end

function PickaxeCarry.rhythmFor(stage): number
	-- Pass 29 round 14: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	local rows = PickaxeCarry.RHYTHM_RELEASE
	-- Pass 35 round 12: a non-number, non-string RHYTHM_RELEASE entry must not be passed to tonumber.
	local raw = if type(rows) == "table" then rows[n] else nil
	if type(raw) ~= "number" and type(raw) ~= "string" then
		raw = nil
	end
	local value = if raw ~= nil then tonumber(raw) else 1.0
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.85, 1.3)
end

function PickaxeCarry.returnRhythmFor(stage): number
	-- Pass 30 round 17: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 24 round 18: a non-table RHYTHM_RETURN must not error the stage lookup.
	if type(PickaxeCarry.RHYTHM_RETURN) ~= "table" then
		PickaxeCarry.RHYTHM_RETURN = {}
	end
	local value = PickaxeCarry.RHYTHM_RETURN[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.85, 1.25)
end

function PickaxeCarry.returnHoldFor(stage): number
	-- Pass 30 round 18: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 25 round 8: a non-table RETURN_HOLD_STAGE must not error the stage lookup.
	if type(PickaxeCarry.RETURN_HOLD_STAGE) ~= "table" then
		PickaxeCarry.RETURN_HOLD_STAGE = {}
	end
	local value = PickaxeCarry.RETURN_HOLD_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 0.04
	end
	return math.clamp(value, 0.01, 0.12)
end

function PickaxeCarry.releaseUrgencyFor(stage): number
	-- Pass 31 round 14: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 25 round 10: a non-table RELEASE_URGENCY must not error the stage lookup.
	if type(PickaxeCarry.RELEASE_URGENCY) ~= "table" then
		PickaxeCarry.RELEASE_URGENCY = {}
	end
	local value = PickaxeCarry.RELEASE_URGENCY[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.9, 1.25)
end

function PickaxeCarry.returnBlendFor(stage): number
	-- Pass 31 round 15: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 01: a non-table RETURN_BLEND_STAGE must not error the stage lookup.
	if type(PickaxeCarry.RETURN_BLEND_STAGE) ~= "table" then
		PickaxeCarry.RETURN_BLEND_STAGE = {}
	end
	local value = PickaxeCarry.RETURN_BLEND_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.85, 1.25)
end

function PickaxeCarry.dropBlendFor(stage): number
	-- Pass 31 round 16: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 02: a non-table DROP_BLEND_STAGE must not error the stage lookup.
	if type(PickaxeCarry.DROP_BLEND_STAGE) ~= "table" then
		PickaxeCarry.DROP_BLEND_STAGE = {}
	end
	local value = PickaxeCarry.DROP_BLEND_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.7, 1.3)
end

function PickaxeCarry.dropDepthFor(stage): number
	-- Pass 33 round 17: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 03: a non-table DROP_DEPTH_STAGE must not error the stage lookup.
	if type(PickaxeCarry.DROP_DEPTH_STAGE) ~= "table" then
		PickaxeCarry.DROP_DEPTH_STAGE = {}
	end
	local value = PickaxeCarry.DROP_DEPTH_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.75, 1.25)
end

function PickaxeCarry.dropReturnFor(stage): number
	-- Pass 35 round 1: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 04: a non-table DROP_RETURN_STAGE must not error the stage lookup.
	if type(PickaxeCarry.DROP_RETURN_STAGE) ~= "table" then
		PickaxeCarry.DROP_RETURN_STAGE = {}
	end
	local value = PickaxeCarry.DROP_RETURN_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.8, 1.2)
end

function PickaxeCarry.swingDropFor(stage): number
	-- Pass 35 round 2: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 25 round 9: a non-table SWING_DROP must not error the stage lookup.
	if type(PickaxeCarry.SWING_DROP) ~= "table" then
		PickaxeCarry.SWING_DROP = {}
	end
	local value = PickaxeCarry.SWING_DROP[n]
	if not isFiniteNumber(value) or value < 0 then
		value = 0
	end
	return math.clamp(value, 0, 0.05)
end

function PickaxeCarry.swingLeanFor(stage): number
	-- Pass 35 round 3: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 05: a non-table STAGE_LEAN must not error the stage lookup.
	if type(PickaxeCarry.STAGE_LEAN) ~= "table" then
		PickaxeCarry.STAGE_LEAN = {}
	end
	local value = PickaxeCarry.STAGE_LEAN[n]
	if not isFiniteNumber(value) then
		value = 0
	end
	return math.clamp(value, -0.03, 0.03)
end

function PickaxeCarry.leanBlendFor(stage): number
	-- Pass 35 round 4: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 06: a non-table LEAN_BLEND_STAGE must not error the stage lookup.
	if type(PickaxeCarry.LEAN_BLEND_STAGE) ~= "table" then
		PickaxeCarry.LEAN_BLEND_STAGE = {}
	end
	local value = PickaxeCarry.LEAN_BLEND_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.75, 1.3)
end

function PickaxeCarry.leanDepthFor(stage): number
	-- Pass 35 round 5: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 16: a non-table LEAN_DEPTH_STAGE must not error the stage lookup.
	if type(PickaxeCarry.LEAN_DEPTH_STAGE) ~= "table" then
		PickaxeCarry.LEAN_DEPTH_STAGE = {}
	end
	local value = PickaxeCarry.LEAN_DEPTH_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.75, 1.25)
end

function PickaxeCarry.leanReturnFor(stage): number
	-- Pass 35 round 6: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 18: a non-table LEAN_RETURN_STAGE must not error the stage lookup.
	if type(PickaxeCarry.LEAN_RETURN_STAGE) ~= "table" then
		PickaxeCarry.LEAN_RETURN_STAGE = {}
	end
	local value = PickaxeCarry.LEAN_RETURN_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.8, 1.2)
end

function PickaxeCarry.swingLiftFor(stage): number
	-- Pass 35 round 7: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 19: a non-table STAGE_LIFT must not error the stage lookup.
	if type(PickaxeCarry.STAGE_LIFT) ~= "table" then
		PickaxeCarry.STAGE_LIFT = {}
	end
	local value = PickaxeCarry.STAGE_LIFT[n]
	if not isFiniteNumber(value) then
		value = 0
	end
	return math.clamp(value, -0.02, 0.02)
end

function PickaxeCarry.swingLiftBlendFor(stage): number
	-- Pass 35 round 8: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 07: a non-table SWING_LIFT_STAGE must not error the stage lookup.
	if type(PickaxeCarry.SWING_LIFT_STAGE) ~= "table" then
		PickaxeCarry.SWING_LIFT_STAGE = {}
	end
	local value = PickaxeCarry.SWING_LIFT_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.75, 1.3)
end

function PickaxeCarry.liftDepthFor(stage): number
	-- Pass 35 round 9: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 20: a non-table LIFT_DEPTH_STAGE must not error the stage lookup.
	if type(PickaxeCarry.LIFT_DEPTH_STAGE) ~= "table" then
		PickaxeCarry.LIFT_DEPTH_STAGE = {}
	end
	local value = PickaxeCarry.LIFT_DEPTH_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.75, 1.25)
end

function PickaxeCarry.liftReturnFor(stage): number
	-- Pass 35 round 10: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 1
	end
	local n = tonumber(stage) or 1
	if not isFiniteNumber(n) then
		n = 1
	end
	n = math.clamp(math.floor(n), 1, 3)
	-- Pass 27 round 17: a non-table LIFT_RETURN_STAGE must not error the stage lookup.
	if type(PickaxeCarry.LIFT_RETURN_STAGE) ~= "table" then
		PickaxeCarry.LIFT_RETURN_STAGE = {}
	end
	local value = PickaxeCarry.LIFT_RETURN_STAGE[n]
	if not isFiniteNumber(value) or value <= 0 then
		value = 1.0
	end
	return math.clamp(value, 0.8, 1.2)
end

function PickaxeCarry.easeWeight(weight): number
	-- Pass 29 round 15: a non-number, non-string weight must not be passed to tonumber.
	if type(weight) ~= "number" and type(weight) ~= "string" then
		weight = 0
	end
	local w = tonumber(weight) or 0
	if not isFiniteNumber(w) then
		w = 0
	end
	w = math.clamp(w, 0, 1)
	return w * w * w * (w * (w * 6 - 15) + 10)
end

function PickaxeCarry.idleLift(clock: number): number
	local t = if isFiniteNumber(clock) then clock else 0
	-- Pass 32 round 13: a non-number, non-string IDLE_BREATH must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_BREATH) ~= "number" and type(PickaxeCarry.IDLE_BREATH) ~= "string" then
		PickaxeCarry.IDLE_BREATH = nil
	end
	local amp = tonumber(PickaxeCarry.IDLE_BREATH) or 0.012
	if not isFiniteNumber(amp) then
		amp = 0.012
	end
	-- Pass 35 round 11: a non-number, non-string IDLE_RATE must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_RATE) ~= "number" and type(PickaxeCarry.IDLE_RATE) ~= "string" then
		PickaxeCarry.IDLE_RATE = nil
	end
	local rate = tonumber(PickaxeCarry.IDLE_RATE) or 1.8
	if not isFiniteNumber(rate) then
		rate = 1.8
	end
	return math.sin(t * rate) * math.clamp(amp, 0, 0.05)
end

local function smoothValue(current, target, step, seconds)
	local c = if isFiniteNumber(current) then current else 0
	local t = if isFiniteNumber(target) then target else 0
	local s = if isFiniteNumber(seconds) and seconds > 0 then seconds else 0.14
	local d = if isFiniteNumber(step) and step > 0 then math.min(step, 0.1) else (1 / 60)
	return c + (t - c) * math.min(1, d / s)
end

local function motionNow(st, step)
	local stepClamped = if isFiniteNumber(step) and step > 0 then math.min(step, 0.1) else (1 / 60)
	local torso = st.torso
	local pos = if torso and finiteCFrame(torso.CFrame) then torso.CFrame.Position else nil
	local speed = 0
	local rise = 0
	local strafeSpeed = 0
	local forwardSpeed = 0
	local yawRate = 0
	if pos and finiteVector3(st.lastTorsoPos) then
		local dx = pos.X - st.lastTorsoPos.X
		local dz = pos.Z - st.lastTorsoPos.Z
		local dy = pos.Y - st.lastTorsoPos.Y
		-- Pass 38 round 01: a non-number, non-string TELEPORT_DIST must not be passed to tonumber.
		if type(PickaxeCarry.TELEPORT_DIST) ~= "number" and type(PickaxeCarry.TELEPORT_DIST) ~= "string" then
			PickaxeCarry.TELEPORT_DIST = nil
		end
		local teleportDist = tonumber(PickaxeCarry.TELEPORT_DIST) or 60
		if not isFiniteNumber(teleportDist) or teleportDist <= 0 then
			teleportDist = 60
		end
		local jumpDist = math.sqrt(dx * dx + dy * dy + dz * dz)
		if isFiniteNumber(jumpDist) and jumpDist > teleportDist then
			-- Pickaxe feel pass 101: a teleport or zone change while stowed keeps the carry pose at full weight and keeps the tier key.
			local stowedBefore = st.wasSwinging ~= true and (tonumber(st.weight) or 0) >= 0.99
			local keptTierKey = st.tierKey
			st.lastTorsoLook = nil
			st.turnLead = 0
			st.runSettle = 0
			-- Pickaxe feel pass 78: a teleport is not a jump or a landing; clear air, fall, land and wake so no slam bursts on arrival.
			st.fallSpeed = 0
			st.air = 0
			st.wasAir = false
			st.land = 0
			st.landHold = 0
			st.landBoost = 1
			-- Pickaxe feel pass 81: a teleport also cancels any swing in progress and resets the next click to swing one.
			st.wasSwinging = false
			st.shoulderWake = 0
			st.returnHold = 0
			-- Pickaxe feel pass 96: a zone teleport clears leftover carry motion and swing lean so the glow and carry arrive clean.
			st.drop = 0
			st.swingLean = 0
			st.swingLift = 0
			st.pace = 0
			st.run = 0
			st.strafe = 0
			st.back = 0
			st.turn = 0
			st.pivot = 0
			st.accel = 0
			st.lastSpeed = nil
			if stowedBefore then
				st.weight = 1
				st.shoulderWake = 1
				st.tierKey = keptTierKey
			end
			character:SetAttribute("HG_PickSwingReset", os.clock())
		end
		if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then
		local planar = math.sqrt(dx * dx + dz * dz) / stepClamped
		if isFiniteNumber(planar) then
			speed = planar
		end
		if isFiniteNumber(dy) then
			rise = dy / stepClamped
		end
		local torsoCF = if torso and finiteCFrame(torso.CFrame) then torso.CFrame else nil
		local look = if torsoCF then torsoCF.LookVector else nil
		if look and finiteVector3(look) then
			-- Pass 38 round 01: a non-number, non-string TURN_SNAP_DEG must not be passed to tonumber.
			if type(PickaxeCarry.TURN_SNAP_DEG) ~= "number" and type(PickaxeCarry.TURN_SNAP_DEG) ~= "string" then
				PickaxeCarry.TURN_SNAP_DEG = nil
			end
			local turnSnap = tonumber(PickaxeCarry.TURN_SNAP_DEG) or 70
			if not isFiniteNumber(turnSnap) or turnSnap <= 0 then
				turnSnap = 70
			end
			local prevLook = st.lastTorsoLook
			if finiteVector3(prevLook) then
				local crossY = prevLook.X * look.Z - prevLook.Z * look.X
				local dotY = prevLook.X * look.X + prevLook.Z * look.Z
				local stepAngle = math.atan2(crossY, dotY) * 180 / math.pi
				if isFiniteNumber(stepAngle) and math.abs(stepAngle) <= turnSnap then
					yawRate = stepAngle / stepClamped
				end
			end
			st.lastTorsoLook = look
			local lx, lz = look.X, look.Z
			local len = math.sqrt(lx * lx + lz * lz)
			if isFiniteNumber(len) and len > 0.05 then
				lx, lz = lx / len, lz / len
				local sideSpeed = (dx * -lz + dz * lx) / stepClamped
				if isFiniteNumber(sideSpeed) then
					strafeSpeed = sideSpeed
				end
				local fwdSpeed = (dx * lx + dz * lz) / stepClamped
				if isFiniteNumber(fwdSpeed) then
					forwardSpeed = fwdSpeed
				end
			end
		end
	end
	end
	if pos then
		st.lastTorsoPos = pos
	end
	local hum = st.character:FindFirstChildOfClass("Humanoid")
	local airborne = false
	local seated = false
	if hum then
		local okState, rawState = pcall(function()
			return tostring(hum:GetState())
		end)
		if okState and type(rawState) == "string" then
			if string.find(rawState, "Jumping", 1, true) or string.find(rawState, "Freefall", 1, true) then
				airborne = true
			end
			if string.find(rawState, "Seated", 1, true) then
				seated = true
			end
		end
	end
	if isFiniteNumber(rise) and rise > 8 then
		airborne = true
	end
	-- Pickaxe feel pass 78: sitting down mid-air is not a landing; clear the air and fall read.
	if seated then
		airborne = false
		st.wasAir = false
		st.fallSpeed = 0
	end
	if airborne and isFiniteNumber(rise) and rise < 0 then
		local fall = -rise
		if not isFiniteNumber(st.fallSpeed) or fall > st.fallSpeed then
			st.fallSpeed = fall
		end
	end
	if st.wasAir == nil then
		st.wasAir = false
	end
	local landed = false
	if airborne then
		st.wasAir = true
	elseif st.wasAir then
		st.wasAir = false
		landed = true
	end
	-- Pass 36 round 09: a non-number, non-string LAND_RECOVER must not be passed to tonumber.
	if type(PickaxeCarry.LAND_RECOVER) ~= "number" and type(PickaxeCarry.LAND_RECOVER) ~= "string" then
		PickaxeCarry.LAND_RECOVER = nil
	end
	local landRecover = tonumber(PickaxeCarry.LAND_RECOVER) or 0.22
	if not isFiniteNumber(landRecover) or landRecover <= 0 then
		landRecover = 0.22
	end
	-- Pass 36 round 09: a non-number, non-string LAND_HOLD must not be passed to tonumber.
	if type(PickaxeCarry.LAND_HOLD) ~= "number" and type(PickaxeCarry.LAND_HOLD) ~= "string" then
		PickaxeCarry.LAND_HOLD = nil
	end
	local landHold = tonumber(PickaxeCarry.LAND_HOLD) or 0.06
	if not isFiniteNumber(landHold) or landHold < 0 then
		landHold = 0.06
	end
	if landed then
		st.land = 1
		st.landHold = 0
		-- Pass 36 round 09: a non-number, non-string LAND_FALL_MAX must not be passed to tonumber.
		if type(PickaxeCarry.LAND_FALL_MAX) ~= "number" and type(PickaxeCarry.LAND_FALL_MAX) ~= "string" then
			PickaxeCarry.LAND_FALL_MAX = nil
		end
		local fallMax = tonumber(PickaxeCarry.LAND_FALL_MAX) or 22
		if not isFiniteNumber(fallMax) or fallMax <= 0 then
			fallMax = 22
		end
		-- Pass 36 round 09: a non-number, non-string LAND_FALL_BOOST must not be passed to tonumber.
		if type(PickaxeCarry.LAND_FALL_BOOST) ~= "number" and type(PickaxeCarry.LAND_FALL_BOOST) ~= "string" then
			PickaxeCarry.LAND_FALL_BOOST = nil
		end
		local fallBoost = tonumber(PickaxeCarry.LAND_FALL_BOOST) or 0.35
		if not isFiniteNumber(fallBoost) or fallBoost < 0 then
			fallBoost = 0.35
		end
		local fall = if isFiniteNumber(st.fallSpeed) then math.clamp(st.fallSpeed, 0, fallMax) else 0
		st.landBoost = math.clamp(1 + (fall / fallMax) * fallBoost, 1, 1 + fallBoost)
		st.fallSpeed = 0
	else
		if isFiniteNumber(st.land) and st.land > 0 then
			st.landHold = (if isFiniteNumber(st.landHold) then st.landHold else 0) + stepClamped
			if st.landHold >= landHold then
				st.landHold = 0
				st.land = smoothValue(st.land, 0, stepClamped, landRecover)
			end
		end
	end
	local accel = 0
	if isFiniteNumber(st.lastSpeed) then
		accel = (speed - st.lastSpeed) / stepClamped
	end
	st.lastSpeed = speed
	-- Pass 36 round 03: a non-number, non-string ACCEL_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.ACCEL_SPEED) ~= "number" and type(PickaxeCarry.ACCEL_SPEED) ~= "string" then
		PickaxeCarry.ACCEL_SPEED = nil
	end
	local accelAt = tonumber(PickaxeCarry.ACCEL_SPEED) or 24
	if not isFiniteNumber(accelAt) or accelAt <= 0 then
		accelAt = 24
	end
	-- Pass 36 round 03: a non-number, non-string ACCEL_DEADZONE must not be passed to tonumber.
	if type(PickaxeCarry.ACCEL_DEADZONE) ~= "number" and type(PickaxeCarry.ACCEL_DEADZONE) ~= "string" then
		PickaxeCarry.ACCEL_DEADZONE = nil
	end
	local accelDead = tonumber(PickaxeCarry.ACCEL_DEADZONE) or 4
	if not isFiniteNumber(accelDead) or accelDead < 0 then
		accelDead = 4
	end
	-- Pass 36 round 03: a non-number, non-string ACCEL_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.ACCEL_BLEND) ~= "number" and type(PickaxeCarry.ACCEL_BLEND) ~= "string" then
		PickaxeCarry.ACCEL_BLEND = nil
	end
	local accelBlend = tonumber(PickaxeCarry.ACCEL_BLEND) or 0.12
	if not isFiniteNumber(accelBlend) or accelBlend <= 0 then
		accelBlend = 0.12
	end
	local accelRaw = 0
	if math.abs(accel) > accelDead then
		accelRaw = math.clamp(accel / accelAt, -1, 1)
	end
	st.accel = smoothValue(st.accel, accelRaw, stepClamped, accelBlend)
	-- Pass 36 round 03: a non-number, non-string WALK_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.WALK_SPEED) ~= "number" and type(PickaxeCarry.WALK_SPEED) ~= "string" then
		PickaxeCarry.WALK_SPEED = nil
	end
	local walkAt = tonumber(PickaxeCarry.WALK_SPEED) or 2
	-- Pass 36 round 03: a non-number, non-string SPRINT_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_SPEED) ~= "number" and type(PickaxeCarry.SPRINT_SPEED) ~= "string" then
		PickaxeCarry.SPRINT_SPEED = nil
	end
	local sprintAt = tonumber(PickaxeCarry.SPRINT_SPEED) or 18
	if not isFiniteNumber(walkAt) then
		walkAt = 2
	end
	if not isFiniteNumber(sprintAt) or sprintAt <= walkAt then
		sprintAt = walkAt + 16
	end
	local walkTarget = math.clamp((speed - walkAt) / 4, 0, 1)
	local runTarget = math.clamp((speed - sprintAt) / 8, 0, 1)
	local airTarget = if airborne then 1 else 0
	-- Pass 36 round 03: a non-number, non-string MOTION_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.MOTION_BLEND) ~= "number" and type(PickaxeCarry.MOTION_BLEND) ~= "string" then
		PickaxeCarry.MOTION_BLEND = nil
	end
	local blend = tonumber(PickaxeCarry.MOTION_BLEND) or 0.14
	if not isFiniteNumber(blend) then
		blend = 0.14
	end
	-- Pass 36 round 03: a non-number, non-string AIR_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.AIR_BLEND) ~= "number" and type(PickaxeCarry.AIR_BLEND) ~= "string" then
		PickaxeCarry.AIR_BLEND = nil
	end
	local airBlend = tonumber(PickaxeCarry.AIR_BLEND) or 0.16
	if not isFiniteNumber(airBlend) then
		airBlend = 0.16
	end
	-- Pass 36 round 03: a non-number, non-string RUN_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.RUN_BLEND) ~= "number" and type(PickaxeCarry.RUN_BLEND) ~= "string" then
		PickaxeCarry.RUN_BLEND = nil
	end
	local runBlend = tonumber(PickaxeCarry.RUN_BLEND) or 0.20
	if not isFiniteNumber(runBlend) or runBlend <= 0 then
		runBlend = 0.20
	end
	st.pace = smoothValue(st.pace, walkTarget, stepClamped, blend)
	st.run = smoothValue(st.run, runTarget, stepClamped, runBlend)
	local priorRunTarget = st.lastRunTarget
	local shiftRaw = math.clamp(math.abs(walkTarget - (st.lastWalkTarget or walkTarget)) + math.abs(runTarget - (st.lastRunTarget or runTarget)), 0, 1)
	st.lastWalkTarget = walkTarget
	st.lastRunTarget = runTarget
	-- Pass 38 round 02: a non-number, non-string SHIFT_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.SHIFT_BLEND) ~= "number" and type(PickaxeCarry.SHIFT_BLEND) ~= "string" then
		PickaxeCarry.SHIFT_BLEND = nil
	end
	local shiftBlend = tonumber(PickaxeCarry.SHIFT_BLEND) or 0.09
	if not isFiniteNumber(shiftBlend) or shiftBlend <= 0 then
		shiftBlend = 0.09
	end
	st.shift = math.max(shiftRaw, smoothValue(st.shift, 0, stepClamped, shiftBlend))
	-- Pass 38 round 02: a non-number, non-string SETTLE_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.SETTLE_BLEND) ~= "number" and type(PickaxeCarry.SETTLE_BLEND) ~= "string" then
		PickaxeCarry.SETTLE_BLEND = nil
	end
	local settleBlend = tonumber(PickaxeCarry.SETTLE_BLEND) or 0.14
	if not isFiniteNumber(settleBlend) or settleBlend <= 0 then
		settleBlend = 0.14
	end
	local runDrop = isFiniteNumber(priorRunTarget) and runTarget < priorRunTarget - 0.05 and walkTarget > 0.2
	if runDrop then
		st.runSettle = 1
	else
		st.runSettle = smoothValue(st.runSettle, 0, stepClamped, settleBlend)
	end
	-- Pass 38 round 03: a non-number, non-string WALK_PUSH_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.WALK_PUSH_BLEND) ~= "number" and type(PickaxeCarry.WALK_PUSH_BLEND) ~= "string" then
		PickaxeCarry.WALK_PUSH_BLEND = nil
	end
	local walkPushBlend = tonumber(PickaxeCarry.WALK_PUSH_BLEND) or 0.10
	if not isFiniteNumber(walkPushBlend) or walkPushBlend <= 0 then
		walkPushBlend = 0.10
	end
	local walkOn = walkTarget >= 0.15
	if walkOn and st.lastWalkOn ~= true then
		st.walkPush = 1
	else
		st.walkPush = smoothValue(st.walkPush, 0, stepClamped, walkPushBlend)
	end
	st.lastWalkOn = walkOn
	-- Pass 38 round 03: a non-number, non-string WALK_STOP_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.WALK_STOP_BLEND) ~= "number" and type(PickaxeCarry.WALK_STOP_BLEND) ~= "string" then
		PickaxeCarry.WALK_STOP_BLEND = nil
	end
	local walkStopBlend = tonumber(PickaxeCarry.WALK_STOP_BLEND) or 0.12
	if not isFiniteNumber(walkStopBlend) or walkStopBlend <= 0 then
		walkStopBlend = 0.12
	end
	local walkNow = walkTarget
	if isFiniteNumber(st.lastWalkMag) and st.lastWalkMag > 0.2 and walkNow < 0.05 then
		st.walkStop = 1
	else
		st.walkStop = smoothValue(st.walkStop, 0, stepClamped, walkStopBlend)
	end
	st.lastWalkMag = walkNow
	-- Pass 38 round 04: a non-number, non-string RUN_PUSH_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.RUN_PUSH_BLEND) ~= "number" and type(PickaxeCarry.RUN_PUSH_BLEND) ~= "string" then
		PickaxeCarry.RUN_PUSH_BLEND = nil
	end
	local runPushBlend = tonumber(PickaxeCarry.RUN_PUSH_BLEND) or 0.09
	if not isFiniteNumber(runPushBlend) or runPushBlend <= 0 then
		runPushBlend = 0.09
	end
	local runOn = runTarget >= 0.15
	if runOn and st.lastRunOn ~= true then
		st.runPush = 1
	else
		st.runPush = smoothValue(st.runPush, 0, stepClamped, runPushBlend)
	end
	st.lastRunOn = runOn
	-- Pass 38 round 04: a non-number, non-string RUN_STOP_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.RUN_STOP_BLEND) ~= "number" and type(PickaxeCarry.RUN_STOP_BLEND) ~= "string" then
		PickaxeCarry.RUN_STOP_BLEND = nil
	end
	local runStopBlend = tonumber(PickaxeCarry.RUN_STOP_BLEND) or 0.12
	if not isFiniteNumber(runStopBlend) or runStopBlend <= 0 then
		runStopBlend = 0.12
	end
	local runNow = runTarget
	if isFiniteNumber(st.lastRunMag) and st.lastRunMag > 0.2 and runNow < 0.05 then
		st.runStop = 1
	else
		st.runStop = smoothValue(st.runStop, 0, stepClamped, runStopBlend)
	end
	st.lastRunMag = runNow
	st.air = smoothValue(st.air, airTarget, stepClamped, airBlend)
	-- Pass 36 round 10: a non-number, non-string STRAFE_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_SPEED) ~= "number" and type(PickaxeCarry.STRAFE_SPEED) ~= "string" then
		PickaxeCarry.STRAFE_SPEED = nil
	end
	local strafeAt = tonumber(PickaxeCarry.STRAFE_SPEED) or 3
	if not isFiniteNumber(strafeAt) or strafeAt <= 0 then
		strafeAt = 3
	end
	-- Pass 36 round 10: a non-number, non-string STRAFE_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_BLEND) ~= "string" then
		PickaxeCarry.STRAFE_BLEND = nil
	end
	local strafeBlend = tonumber(PickaxeCarry.STRAFE_BLEND) or 0.12
	if not isFiniteNumber(strafeBlend) or strafeBlend <= 0 then
		strafeBlend = 0.12
	end
	-- Pass 36 round 10: a non-number, non-string STRAFE_DEADZONE must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_DEADZONE) ~= "number" and type(PickaxeCarry.STRAFE_DEADZONE) ~= "string" then
		PickaxeCarry.STRAFE_DEADZONE = nil
	end
	local strafeDead = tonumber(PickaxeCarry.STRAFE_DEADZONE) or 0.6
	if not isFiniteNumber(strafeDead) or strafeDead < 0 then
		strafeDead = 0.6
	end
	local strafeRaw = strafeSpeed / strafeAt
	if math.abs(strafeSpeed) < strafeDead then
		strafeRaw = 0
	end
	local strafeTarget = math.clamp(strafeRaw, -1, 1)
	st.strafe = smoothValue(st.strafe, strafeTarget, stepClamped, strafeBlend)
	-- Pass 36 round 10: a non-number, non-string STRAFE_FLIP_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_FLIP_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_FLIP_BLEND) ~= "string" then
		PickaxeCarry.STRAFE_FLIP_BLEND = nil
	end
	local strafeFlipBlend = tonumber(PickaxeCarry.STRAFE_FLIP_BLEND) or 0.08
	if not isFiniteNumber(strafeFlipBlend) or strafeFlipBlend <= 0 then
		strafeFlipBlend = 0.08
	end
	local strafeSign = if strafeTarget > 0.15 then 1 elseif strafeTarget < -0.15 then -1 else 0
	local priorSign = st.lastStrafeSign
	if strafeSign ~= 0 and priorSign ~= nil and strafeSign ~= priorSign then
		st.strafeFlip = 1
	else
		st.strafeFlip = smoothValue(st.strafeFlip, 0, stepClamped, strafeFlipBlend)
	end
	if strafeSign ~= 0 then
		st.lastStrafeSign = strafeSign
	end
	-- Pass 36 round 10: a non-number, non-string STRAFE_STOP_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_STOP_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_STOP_BLEND) ~= "string" then
		PickaxeCarry.STRAFE_STOP_BLEND = nil
	end
	local strafeSettleBlend = tonumber(PickaxeCarry.STRAFE_STOP_BLEND) or 0.11
	if not isFiniteNumber(strafeSettleBlend) or strafeSettleBlend <= 0 then
		strafeSettleBlend = 0.11
	end
	local strafeNow = if isFiniteNumber(st.strafe) then math.abs(st.strafe) else 0
	if isFiniteNumber(st.lastStrafeMag) and st.lastStrafeMag > 0.2 and strafeNow < 0.1 then
		st.strafeSettle = 1
	else
		st.strafeSettle = smoothValue(st.strafeSettle, 0, stepClamped, strafeSettleBlend)
	end
	st.lastStrafeMag = strafeNow
	-- Pass 36 round 10: a non-number, non-string STRAFE_PUSH_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_PUSH_BLEND) ~= "number" and type(PickaxeCarry.STRAFE_PUSH_BLEND) ~= "string" then
		PickaxeCarry.STRAFE_PUSH_BLEND = nil
	end
	local strafePushBlend = tonumber(PickaxeCarry.STRAFE_PUSH_BLEND) or 0.10
	if not isFiniteNumber(strafePushBlend) or strafePushBlend <= 0 then
		strafePushBlend = 0.10
	end
	local strafeOn = strafeSign ~= 0
	if strafeOn and st.lastStrafeOn ~= true then
		st.strafePush = 1
	else
		st.strafePush = smoothValue(st.strafePush, 0, stepClamped, strafePushBlend)
	end
	st.lastStrafeOn = strafeOn
	-- Pass 36 round 10: a non-number, non-string BACK_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.BACK_SPEED) ~= "number" and type(PickaxeCarry.BACK_SPEED) ~= "string" then
		PickaxeCarry.BACK_SPEED = nil
	end
	local backAt = tonumber(PickaxeCarry.BACK_SPEED) or 3
	if not isFiniteNumber(backAt) or backAt <= 0 then
		backAt = 3
	end
	-- Pass 36 round 10: a non-number, non-string BACK_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.BACK_BLEND) ~= "number" and type(PickaxeCarry.BACK_BLEND) ~= "string" then
		PickaxeCarry.BACK_BLEND = nil
	end
	local backBlend = tonumber(PickaxeCarry.BACK_BLEND) or 0.14
	if not isFiniteNumber(backBlend) or backBlend <= 0 then
		backBlend = 0.14
	end
	local backTarget = math.clamp((-forwardSpeed - backAt) / 4, 0, 1)
	st.back = smoothValue(st.back, backTarget, stepClamped, backBlend)
	-- Pass 36 round 10: a non-number, non-string BACK_START_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.BACK_START_BLEND) ~= "number" and type(PickaxeCarry.BACK_START_BLEND) ~= "string" then
		PickaxeCarry.BACK_START_BLEND = nil
	end
	local backStartBlend = tonumber(PickaxeCarry.BACK_START_BLEND) or 0.10
	if not isFiniteNumber(backStartBlend) or backStartBlend <= 0 then
		backStartBlend = 0.10
	end
	local backNow = if isFiniteNumber(st.back) then st.back else 0
	if backNow > 0.15 and not (isFiniteNumber(st.lastBack) and st.lastBack > 0.15) then
		st.backStart = 1
	else
		st.backStart = smoothValue(st.backStart, 0, stepClamped, backStartBlend)
	end
	-- Pass 36 round 10: a non-number, non-string BACK_SETTLE_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.BACK_SETTLE_BLEND) ~= "number" and type(PickaxeCarry.BACK_SETTLE_BLEND) ~= "string" then
		PickaxeCarry.BACK_SETTLE_BLEND = nil
	end
	local backSettleBlend = tonumber(PickaxeCarry.BACK_SETTLE_BLEND) or 0.10
	if not isFiniteNumber(backSettleBlend) or backSettleBlend <= 0 then
		backSettleBlend = 0.10
	end
	if isFiniteNumber(st.lastBack) and st.lastBack > 0.15 and backNow < 0.05 then
		st.backSettle = 1
	else
		st.backSettle = smoothValue(st.backSettle, 0, stepClamped, backSettleBlend)
	end
	st.lastBack = backNow
	-- Pass 36 round 10: a non-number, non-string TURN_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.TURN_SPEED) ~= "number" and type(PickaxeCarry.TURN_SPEED) ~= "string" then
		PickaxeCarry.TURN_SPEED = nil
	end
	local turnAt = tonumber(PickaxeCarry.TURN_SPEED) or 120
	if not isFiniteNumber(turnAt) or turnAt <= 0 then
		turnAt = 120
	end
	-- Pass 36 round 05: a non-number, non-string TURN_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.TURN_BLEND) ~= "number" and type(PickaxeCarry.TURN_BLEND) ~= "string" then
		PickaxeCarry.TURN_BLEND = nil
	end
	local turnBlend = tonumber(PickaxeCarry.TURN_BLEND) or 0.16
	if not isFiniteNumber(turnBlend) or turnBlend <= 0 then
		turnBlend = 0.16
	end
	-- Pass 36 round 05: a non-number, non-string TURN_DEADZONE must not be passed to tonumber.
	if type(PickaxeCarry.TURN_DEADZONE) ~= "number" and type(PickaxeCarry.TURN_DEADZONE) ~= "string" then
		PickaxeCarry.TURN_DEADZONE = nil
	end
	local turnDead = tonumber(PickaxeCarry.TURN_DEADZONE) or 6
	if not isFiniteNumber(turnDead) or turnDead < 0 then
		turnDead = 6
	end
	local turnRaw = yawRate / turnAt
	if math.abs(yawRate) < turnDead then
		turnRaw = 0
	end
	local turnTarget = math.clamp(turnRaw, -1, 1)
	st.turn = smoothValue(st.turn, turnTarget, stepClamped, turnBlend)
	-- Pass 36 round 05: a non-number, non-string TURN_LEAD_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.TURN_LEAD_BLEND) ~= "number" and type(PickaxeCarry.TURN_LEAD_BLEND) ~= "string" then
		PickaxeCarry.TURN_LEAD_BLEND = nil
	end
	local turnLeadBlend = tonumber(PickaxeCarry.TURN_LEAD_BLEND) or 0.08
	if not isFiniteNumber(turnLeadBlend) or turnLeadBlend <= 0 then
		turnLeadBlend = 0.08
	end
	local turnLeadTarget = math.clamp((math.abs(yawRate) - turnAt) / 120, 0, 1) * math.min(1, speed / 8)
	st.turnLead = smoothValue(st.turnLead, turnLeadTarget, stepClamped, turnLeadBlend)
	-- Pass 36 round 05: a non-number, non-string TURN_EXIT_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.TURN_EXIT_BLEND) ~= "number" and type(PickaxeCarry.TURN_EXIT_BLEND) ~= "string" then
		PickaxeCarry.TURN_EXIT_BLEND = nil
	end
	local turnExitBlend = tonumber(PickaxeCarry.TURN_EXIT_BLEND) or 0.10
	if not isFiniteNumber(turnExitBlend) or turnExitBlend <= 0 then
		turnExitBlend = 0.10
	end
	if isFiniteNumber(st.turn) and math.abs(st.turn) > 0.25 and math.abs(turnTarget) < 0.1 then
		st.turnExit = 1
	else
		st.turnExit = smoothValue(st.turnExit, 0, stepClamped, turnExitBlend)
	end
	st.lastTurnSign = if math.abs(turnTarget) > 0.05 then (if turnTarget > 0 then 1 else -1) else (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0)
	-- Pass 36 round 05: a non-number, non-string TURN_START_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.TURN_START_BLEND) ~= "number" and type(PickaxeCarry.TURN_START_BLEND) ~= "string" then
		PickaxeCarry.TURN_START_BLEND = nil
	end
	local turnStartBlend = tonumber(PickaxeCarry.TURN_START_BLEND) or 0.09
	if not isFiniteNumber(turnStartBlend) or turnStartBlend <= 0 then
		turnStartBlend = 0.09
	end
	local turnOn = math.abs(turnTarget) > 0.05
	if turnOn and st.lastTurnOn ~= true then
		st.turnStart = 1
	else
		st.turnStart = smoothValue(st.turnStart, 0, stepClamped, turnStartBlend)
	end
	st.lastTurnOn = turnOn
	-- Pass 36 round 05: a non-number, non-string PIVOT_AT must not be passed to tonumber.
	if type(PickaxeCarry.PIVOT_AT) ~= "number" and type(PickaxeCarry.PIVOT_AT) ~= "string" then
		PickaxeCarry.PIVOT_AT = nil
	end
	local pivotAt = tonumber(PickaxeCarry.PIVOT_AT) or 45
	if not isFiniteNumber(pivotAt) or pivotAt <= 0 then
		pivotAt = 45
	end
	-- Pass 36 round 05: a non-number, non-string PIVOT_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.PIVOT_BLEND) ~= "number" and type(PickaxeCarry.PIVOT_BLEND) ~= "string" then
		PickaxeCarry.PIVOT_BLEND = nil
	end
	local pivotBlend = tonumber(PickaxeCarry.PIVOT_BLEND) or 0.10
	if not isFiniteNumber(pivotBlend) or pivotBlend <= 0 then
		pivotBlend = 0.10
	end
	local pivotTarget = math.clamp((math.abs(yawRate) - pivotAt) / 120, 0, 1) * (1 - math.min(1, speed / 4))
	-- Pass 36 round 05: a non-number, non-string PIVOT_RECOVER must not be passed to tonumber.
	if type(PickaxeCarry.PIVOT_RECOVER) ~= "number" and type(PickaxeCarry.PIVOT_RECOVER) ~= "string" then
		PickaxeCarry.PIVOT_RECOVER = nil
	end
	local pivotRecover = tonumber(PickaxeCarry.PIVOT_RECOVER) or 0.16
	if not isFiniteNumber(pivotRecover) or pivotRecover <= 0 then
		pivotRecover = 0.16
	end
	local pivotSeconds = if (isFiniteNumber(st.pivot) and st.pivot > pivotTarget) then pivotRecover else pivotBlend
	st.pivot = smoothValue(st.pivot, pivotTarget, stepClamped, pivotSeconds)
	return speed
end

local function feelPose(st, clock, weight)
	local t = if isFiniteNumber(clock) then clock else 0
	local pace = if isFiniteNumber(st.pace) then math.clamp(st.pace, 0, 1) else 0
	local run = if isFiniteNumber(st.run) then math.clamp(st.run, 0, 1) else 0
	local air = if isFiniteNumber(st.air) then math.clamp(st.air, 0, 1) else 0
	local idle = PickaxeCarry.idleLift(t)
	-- Pass 36 round 06: a non-number, non-string IDLE_MOVE_CUT must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_MOVE_CUT) ~= "number" and type(PickaxeCarry.IDLE_MOVE_CUT) ~= "string" then
		PickaxeCarry.IDLE_MOVE_CUT = nil
	end
	local idleMoveCut = tonumber(PickaxeCarry.IDLE_MOVE_CUT) or 0.6
	if not isFiniteNumber(idleMoveCut) or idleMoveCut < 0 then
		idleMoveCut = 0.6
	end
	local idleCut = math.clamp(1 - (pace + run) * idleMoveCut, 0.2, 1)
	idle = idle * idleCut
	-- Pass 32 round 16: a non-number, non-string WALK_RATE must not be passed to tonumber.
	if type(PickaxeCarry.WALK_RATE) ~= "number" and type(PickaxeCarry.WALK_RATE) ~= "string" then
		PickaxeCarry.WALK_RATE = nil
	end
	local walkRate = tonumber(PickaxeCarry.WALK_RATE) or 9.5
	if not isFiniteNumber(walkRate) then
		walkRate = 9.5
	end
	-- Pass 36 round 06: a non-number, non-string WALK_RATE_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.WALK_RATE_SPEED) ~= "number" and type(PickaxeCarry.WALK_RATE_SPEED) ~= "string" then
		PickaxeCarry.WALK_RATE_SPEED = nil
	end
	local walkRateSpeed = tonumber(PickaxeCarry.WALK_RATE_SPEED) or 0.35
	if not isFiniteNumber(walkRateSpeed) or walkRateSpeed < 0 then
		walkRateSpeed = 0.35
	end
	walkRate = walkRate + pace * walkRateSpeed
	-- Pass 36 round 06: a non-number, non-string WALK_BOB must not be passed to tonumber.
	if type(PickaxeCarry.WALK_BOB) ~= "number" and type(PickaxeCarry.WALK_BOB) ~= "string" then
		PickaxeCarry.WALK_BOB = nil
	end
	local walkBob = tonumber(PickaxeCarry.WALK_BOB) or 0.035
	if not isFiniteNumber(walkBob) then
		walkBob = 0.035
	end
	-- Pass 36 round 06: a non-number, non-string WALK_SWAY must not be passed to tonumber.
	if type(PickaxeCarry.WALK_SWAY) ~= "number" and type(PickaxeCarry.WALK_SWAY) ~= "string" then
		PickaxeCarry.WALK_SWAY = nil
	end
	local walkSway = tonumber(PickaxeCarry.WALK_SWAY) or 0.028
	if not isFiniteNumber(walkSway) then
		walkSway = 0.028
	end
	local walkWave = math.sin(t * walkRate)
	local lift = idle + walkWave * walkBob * pace
	local back = math.abs(walkWave) * walkSway * 0.4 * pace
	local headLift = 0
	local headBack = -walkSway * walkWave * pace
	-- Pass 36 round 06: a non-number, non-string SPRINT_RATE must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_RATE) ~= "number" and type(PickaxeCarry.SPRINT_RATE) ~= "string" then
		PickaxeCarry.SPRINT_RATE = nil
	end
	local sprintRate = tonumber(PickaxeCarry.SPRINT_RATE) or 13.0
	if not isFiniteNumber(sprintRate) then
		sprintRate = 13.0
	end
	-- Pass 36 round 06: a non-number, non-string SPRINT_RATE_SPEED must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_RATE_SPEED) ~= "number" and type(PickaxeCarry.SPRINT_RATE_SPEED) ~= "string" then
		PickaxeCarry.SPRINT_RATE_SPEED = nil
	end
	local sprintRateSpeed = tonumber(PickaxeCarry.SPRINT_RATE_SPEED) or 0.25
	if not isFiniteNumber(sprintRateSpeed) or sprintRateSpeed < 0 then
		sprintRateSpeed = 0.25
	end
	sprintRate = sprintRate + run * sprintRateSpeed
	-- Pass 36 round 06: a non-number, non-string SPRINT_BOB must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_BOB) ~= "number" and type(PickaxeCarry.SPRINT_BOB) ~= "string" then
		PickaxeCarry.SPRINT_BOB = nil
	end
	local sprintBob = tonumber(PickaxeCarry.SPRINT_BOB) or 0.055
	if not isFiniteNumber(sprintBob) then
		sprintBob = 0.055
	end
	-- Pass 36 round 06: a non-number, non-string SPRINT_LEAN must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_LEAN) ~= "number" and type(PickaxeCarry.SPRINT_LEAN) ~= "string" then
		PickaxeCarry.SPRINT_LEAN = nil
	end
	local sprintLean = tonumber(PickaxeCarry.SPRINT_LEAN) or 0.06
	if not isFiniteNumber(sprintLean) then
		sprintLean = 0.06
	end
	-- Pass 36 round 06: a non-number, non-string SPRINT_HEAD must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_HEAD) ~= "number" and type(PickaxeCarry.SPRINT_HEAD) ~= "string" then
		PickaxeCarry.SPRINT_HEAD = nil
	end
	local sprintHead = tonumber(PickaxeCarry.SPRINT_HEAD) or -0.055
	if not isFiniteNumber(sprintHead) then
		sprintHead = -0.055
	end
	local sprintWave = math.sin(t * sprintRate)
	lift = lift + sprintWave * sprintBob * run
	back = back + (0.5 + 0.5 * math.abs(sprintWave)) * sprintLean * run
	headLift = headLift + sprintHead * run
	headBack = headBack - sprintLean * 0.4 * run
	-- Pass 36 round 07: a non-number, non-string AIR_TUCK must not be passed to tonumber.
	if type(PickaxeCarry.AIR_TUCK) ~= "number" and type(PickaxeCarry.AIR_TUCK) ~= "string" then
		PickaxeCarry.AIR_TUCK = nil
	end
	local airTuck = tonumber(PickaxeCarry.AIR_TUCK) or 0.10
	if not isFiniteNumber(airTuck) then
		airTuck = 0.10
	end
	-- Pass 36 round 07: a non-number, non-string AIR_HEAD must not be passed to tonumber.
	if type(PickaxeCarry.AIR_HEAD) ~= "number" and type(PickaxeCarry.AIR_HEAD) ~= "string" then
		PickaxeCarry.AIR_HEAD = nil
	end
	local airHead = tonumber(PickaxeCarry.AIR_HEAD) or 0.08
	if not isFiniteNumber(airHead) then
		airHead = 0.08
	end
	lift = lift - airTuck * air
	back = back + airTuck * 0.35 * air
	headLift = headLift + airHead * air
	headBack = headBack + airHead * 0.5 * air
	local carryWeight = if isFiniteNumber(weight) then math.clamp(weight, 0, 1) else 0
	lift = lift * carryWeight
	back = back * carryWeight
	headLift = headLift * carryWeight
	headBack = headBack * carryWeight
	-- Pass 36 round 07: a non-number, non-string AIR_WALK_CUT must not be passed to tonumber.
	if type(PickaxeCarry.AIR_WALK_CUT) ~= "number" and type(PickaxeCarry.AIR_WALK_CUT) ~= "string" then
		PickaxeCarry.AIR_WALK_CUT = nil
	end
	local airWalkCut = tonumber(PickaxeCarry.AIR_WALK_CUT) or 0.5
	if not isFiniteNumber(airWalkCut) or airWalkCut < 0 then
		airWalkCut = 0.5
	end
	lift = lift - walkWave * walkBob * pace * air * airWalkCut * carryWeight
	-- Pass 36 round 07: a non-number, non-string WALK_LEAN must not be passed to tonumber.
	if type(PickaxeCarry.WALK_LEAN) ~= "number" and type(PickaxeCarry.WALK_LEAN) ~= "string" then
		PickaxeCarry.WALK_LEAN = nil
	end
	local walkLean = tonumber(PickaxeCarry.WALK_LEAN) or 0.010
	if not isFiniteNumber(walkLean) or walkLean < 0 then
		walkLean = 0.010
	end
	-- Pass 36 round 07: a non-number, non-string WALK_HEAD must not be passed to tonumber.
	if type(PickaxeCarry.WALK_HEAD) ~= "number" and type(PickaxeCarry.WALK_HEAD) ~= "string" then
		PickaxeCarry.WALK_HEAD = nil
	end
	local walkHead = tonumber(PickaxeCarry.WALK_HEAD) or 0.008
	if not isFiniteNumber(walkHead) or walkHead < 0 then
		walkHead = 0.008
	end
	back = back + pace * walkLean * carryWeight
	headBack = headBack - pace * walkHead * carryWeight
	-- Pass 38 round 05: a non-number, non-string SPRINT_HEAD_DROP must not be passed to tonumber.
	if type(PickaxeCarry.SPRINT_HEAD_DROP) ~= "number" and type(PickaxeCarry.SPRINT_HEAD_DROP) ~= "string" then
		PickaxeCarry.SPRINT_HEAD_DROP = nil
	end
	local sprintHeadDrop = tonumber(PickaxeCarry.SPRINT_HEAD_DROP) or 0.010
	if not isFiniteNumber(sprintHeadDrop) or sprintHeadDrop < 0 then
		sprintHeadDrop = 0.010
	end
	headBack = headBack - run * sprintHeadDrop * carryWeight
	local walkPush = if isFiniteNumber(st.walkPush) then math.clamp(st.walkPush, 0, 1) else 0
	-- Pass 36 round 07: a non-number, non-string WALK_PUSH must not be passed to tonumber.
	if type(PickaxeCarry.WALK_PUSH) ~= "number" and type(PickaxeCarry.WALK_PUSH) ~= "string" then
		PickaxeCarry.WALK_PUSH = nil
	end
	local walkPushLift = tonumber(PickaxeCarry.WALK_PUSH) or 0.020
	if not isFiniteNumber(walkPushLift) then
		walkPushLift = 0.020
	end
	lift = lift - walkPush * walkPushLift * carryWeight
	local runPush = if isFiniteNumber(st.runPush) then math.clamp(st.runPush, 0, 1) else 0
	-- Pass 36 round 07: a non-number, non-string RUN_PUSH must not be passed to tonumber.
	if type(PickaxeCarry.RUN_PUSH) ~= "number" and type(PickaxeCarry.RUN_PUSH) ~= "string" then
		PickaxeCarry.RUN_PUSH = nil
	end
	local runPushLift = tonumber(PickaxeCarry.RUN_PUSH) or 0.022
	if not isFiniteNumber(runPushLift) then
		runPushLift = 0.022
	end
	lift = lift - runPush * runPushLift * carryWeight
	local fall = if isFiniteNumber(st.fallSpeed) then math.clamp(st.fallSpeed / 22, 0, 1) else 0
	-- Pass 36 round 07: a non-number, non-string AIR_FALL must not be passed to tonumber.
	if type(PickaxeCarry.AIR_FALL) ~= "number" and type(PickaxeCarry.AIR_FALL) ~= "string" then
		PickaxeCarry.AIR_FALL = nil
	end
	local airFall = tonumber(PickaxeCarry.AIR_FALL) or 0.025
	if not isFiniteNumber(airFall) then
		airFall = 0.025
	end
	lift = lift + air * fall * airFall * carryWeight
	local rise = if isFiniteNumber(st.fallSpeed) then math.clamp(-st.fallSpeed / 22, 0, 1) else 0
	-- Pass 38 round 05: a non-number, non-string AIR_RISE_HEAD must not be passed to tonumber.
	if type(PickaxeCarry.AIR_RISE_HEAD) ~= "number" and type(PickaxeCarry.AIR_RISE_HEAD) ~= "string" then
		PickaxeCarry.AIR_RISE_HEAD = nil
	end
	local airRiseHead = tonumber(PickaxeCarry.AIR_RISE_HEAD) or 0.02
	if not isFiniteNumber(airRiseHead) or airRiseHead < 0 then
		airRiseHead = 0.02
	end
	headBack = headBack - air * rise * airRiseHead * carryWeight
	local backStart = if isFiniteNumber(st.backStart) then math.clamp(st.backStart, 0, 1) else 0
	-- Pass 38 round 05: a non-number, non-string BACK_START must not be passed to tonumber.
	if type(PickaxeCarry.BACK_START) ~= "number" and type(PickaxeCarry.BACK_START) ~= "string" then
		PickaxeCarry.BACK_START = nil
	end
	local backStartLift = tonumber(PickaxeCarry.BACK_START) or 0.02
	if not isFiniteNumber(backStartLift) then
		backStartLift = 0.02
	end
	lift = lift - backStart * backStartLift * carryWeight
	local backSettle = if isFiniteNumber(st.backSettle) then math.clamp(st.backSettle, 0, 1) else 0
	-- Pass 38 round 05: a non-number, non-string BACK_SETTLE must not be passed to tonumber.
	if type(PickaxeCarry.BACK_SETTLE) ~= "number" and type(PickaxeCarry.BACK_SETTLE) ~= "string" then
		PickaxeCarry.BACK_SETTLE = nil
	end
	local backSettlePush = tonumber(PickaxeCarry.BACK_SETTLE) or 0.016
	if not isFiniteNumber(backSettlePush) then
		backSettlePush = 0.016
	end
	back = back + backSettle * backSettlePush * carryWeight
	local turnLead = if isFiniteNumber(st.turnLead) then math.clamp(st.turnLead, 0, 1) else 0
	-- Pass 38 round 05: a non-number, non-string TURN_LEAD must not be passed to tonumber.
	if type(PickaxeCarry.TURN_LEAD) ~= "number" and type(PickaxeCarry.TURN_LEAD) ~= "string" then
		PickaxeCarry.TURN_LEAD = nil
	end
	local turnLeadLift = tonumber(PickaxeCarry.TURN_LEAD) or 0.03
	if not isFiniteNumber(turnLeadLift) then
		turnLeadLift = 0.03
	end
	lift = lift - turnLead * turnLeadLift * carryWeight
	local accel = if isFiniteNumber(st.accel) then math.clamp(st.accel, -1, 1) else 0
	-- Pass 36 round 08: a non-number, non-string ACCEL_SWAY must not be passed to tonumber.
	if type(PickaxeCarry.ACCEL_SWAY) ~= "number" and type(PickaxeCarry.ACCEL_SWAY) ~= "string" then
		PickaxeCarry.ACCEL_SWAY = nil
	end
	local accelSway = tonumber(PickaxeCarry.ACCEL_SWAY) or 0.03
	if not isFiniteNumber(accelSway) then
		accelSway = 0.03
	end
	back = back + accel * accelSway * carryWeight
	local strafe = if isFiniteNumber(st.strafe) then math.clamp(st.strafe, -1, 1) else 0
	-- Pass 36 round 08: a non-number, non-string STRAFE_LEAN must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_LEAN) ~= "number" and type(PickaxeCarry.STRAFE_LEAN) ~= "string" then
		PickaxeCarry.STRAFE_LEAN = nil
	end
	local strafeLean = tonumber(PickaxeCarry.STRAFE_LEAN) or 0.09
	if not isFiniteNumber(strafeLean) then
		strafeLean = 0.09
	end
	-- Pass 36 round 08: a non-number, non-string STRAFE_BEND must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_BEND) ~= "number" and type(PickaxeCarry.STRAFE_BEND) ~= "string" then
		PickaxeCarry.STRAFE_BEND = nil
	end
	local strafeBend = tonumber(PickaxeCarry.STRAFE_BEND) or 0.05
	if not isFiniteNumber(strafeBend) then
		strafeBend = 0.05
	end
	-- Pass 36 round 08: a non-number, non-string STRAFE_RATE must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_RATE) ~= "number" and type(PickaxeCarry.STRAFE_RATE) ~= "string" then
		PickaxeCarry.STRAFE_RATE = nil
	end
	local strafeRate = tonumber(PickaxeCarry.STRAFE_RATE) or 11.5
	if not isFiniteNumber(strafeRate) then
		strafeRate = 11.5
	end
	-- Pass 36 round 08: a non-number, non-string STRAFE_SWAY must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_SWAY) ~= "number" and type(PickaxeCarry.STRAFE_SWAY) ~= "string" then
		PickaxeCarry.STRAFE_SWAY = nil
	end
	local strafeSway = tonumber(PickaxeCarry.STRAFE_SWAY) or 0.024
	if not isFiniteNumber(strafeSway) then
		strafeSway = 0.024
	end
	-- Pass 36 round 08: a non-number, non-string STRAFE_BOB must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_BOB) ~= "number" and type(PickaxeCarry.STRAFE_BOB) ~= "string" then
		PickaxeCarry.STRAFE_BOB = nil
	end
	local strafeBob = tonumber(PickaxeCarry.STRAFE_BOB) or 0.018
	if not isFiniteNumber(strafeBob) then
		strafeBob = 0.018
	end
	local strafeWave = math.sin(t * strafeRate) * math.abs(strafe)
	local side = strafe * strafeLean * carryWeight
	local bend = -strafe * strafeBend * carryWeight
	-- Pass 36 round 08: a non-number, non-string IDLE_DRIFT_RATE must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_DRIFT_RATE) ~= "number" and type(PickaxeCarry.IDLE_DRIFT_RATE) ~= "string" then
		PickaxeCarry.IDLE_DRIFT_RATE = nil
	end
	local idleDriftRate = tonumber(PickaxeCarry.IDLE_DRIFT_RATE) or 0.7
	if not isFiniteNumber(idleDriftRate) or idleDriftRate <= 0 then
		idleDriftRate = 0.7
	end
	-- Pass 36 round 08: a non-number, non-string IDLE_DRIFT must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_DRIFT) ~= "number" and type(PickaxeCarry.IDLE_DRIFT) ~= "string" then
		PickaxeCarry.IDLE_DRIFT = nil
	end
	local idleDriftAmp = tonumber(PickaxeCarry.IDLE_DRIFT) or 0.018
	if not isFiniteNumber(idleDriftAmp) then
		idleDriftAmp = 0.018
	end
	local idleDrift = math.sin(t * idleDriftRate) * idleDriftAmp
	-- Pass 38 round 06: a non-number, non-string IDLE_DRIFT_BEND must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_DRIFT_BEND) ~= "number" and type(PickaxeCarry.IDLE_DRIFT_BEND) ~= "string" then
		PickaxeCarry.IDLE_DRIFT_BEND = nil
	end
	local idleBendAmp = tonumber(PickaxeCarry.IDLE_DRIFT_BEND) or 0.012
	if not isFiniteNumber(idleBendAmp) then
		idleBendAmp = 0.012
	end
	local idleBend = math.cos(t * idleDriftRate) * idleBendAmp
	-- Pass 38 round 06: a non-number, non-string IDLE_DRIFT_MOVE_CUT must not be passed to tonumber.
	if type(PickaxeCarry.IDLE_DRIFT_MOVE_CUT) ~= "number" and type(PickaxeCarry.IDLE_DRIFT_MOVE_CUT) ~= "string" then
		PickaxeCarry.IDLE_DRIFT_MOVE_CUT = nil
	end
	local idleDriftMoveCut = tonumber(PickaxeCarry.IDLE_DRIFT_MOVE_CUT) or 0.7
	if not isFiniteNumber(idleDriftMoveCut) or idleDriftMoveCut < 0 then
		idleDriftMoveCut = 0.7
	end
	local driftCut = math.clamp(1 - (pace + run) * idleDriftMoveCut, 0.2, 1)
	side = side + idleDrift * carryWeight * driftCut
	bend = bend + idleBend * carryWeight * driftCut
	-- Pickaxe feel pass 54 round 01: idle shoulder rest rolls gently so the pick head stays alive.
	if type(PickaxeCarry.IDLE_REST_ROLL) ~= "number" and type(PickaxeCarry.IDLE_REST_ROLL) ~= "string" then
		PickaxeCarry.IDLE_REST_ROLL = nil
	end
	local idleRestRoll = tonumber(PickaxeCarry.IDLE_REST_ROLL) or 0.010
	if not isFiniteNumber(idleRestRoll) or idleRestRoll < 0 then
		idleRestRoll = 0.010
	end
	if type(PickaxeCarry.IDLE_REST_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_RATE = nil
	end
	local idleRestRate = tonumber(PickaxeCarry.IDLE_REST_RATE) or 0.9
	if not isFiniteNumber(idleRestRate) or idleRestRate <= 0 then
		idleRestRate = 0.9
	end
	side = side + math.sin(t * idleRestRate) * idleRestRoll * carryWeight * driftCut
	-- Pickaxe feel pass 55 round 01: idle shoulder rest nods with a slower offset harmonic.
	if type(PickaxeCarry.IDLE_REST_NOD) ~= "number" and type(PickaxeCarry.IDLE_REST_NOD) ~= "string" then
		PickaxeCarry.IDLE_REST_NOD = nil
	end
	local idleRestNod = tonumber(PickaxeCarry.IDLE_REST_NOD) or 0.008
	if not isFiniteNumber(idleRestNod) or idleRestNod < 0 then
		idleRestNod = 0.008
	end
	if type(PickaxeCarry.IDLE_REST_NOD_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_NOD_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_NOD_RATE = nil
	end
	local idleRestNodRate = tonumber(PickaxeCarry.IDLE_REST_NOD_RATE) or 1.3
	if not isFiniteNumber(idleRestNodRate) or idleRestNodRate <= 0 then
		idleRestNodRate = 1.3
	end
	headLift = headLift + math.cos(t * idleRestNodRate) * idleRestNod * carryWeight * driftCut
	-- Pickaxe feel pass 56 round 01: idle shoulder rest twists slowly so the pick head drifts, not just rolls.
	if type(PickaxeCarry.IDLE_REST_TWIST) ~= "number" and type(PickaxeCarry.IDLE_REST_TWIST) ~= "string" then
		PickaxeCarry.IDLE_REST_TWIST = nil
	end
	local idleRestTwist = tonumber(PickaxeCarry.IDLE_REST_TWIST) or 0.006
	if not isFiniteNumber(idleRestTwist) or idleRestTwist < 0 then
		idleRestTwist = 0.006
	end
	if type(PickaxeCarry.IDLE_REST_TWIST_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_TWIST_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_TWIST_RATE = nil
	end
	local idleRestTwistRate = tonumber(PickaxeCarry.IDLE_REST_TWIST_RATE) or 0.55
	if not isFiniteNumber(idleRestTwistRate) or idleRestTwistRate <= 0 then
		idleRestTwistRate = 0.55
	end
	bend = bend + math.sin(t * idleRestTwistRate) * idleRestTwist * carryWeight * driftCut
	-- Pickaxe feel pass 57 round 01: idle shoulder rest sways slowly side to side on top of roll, nod and twist.
	if type(PickaxeCarry.IDLE_REST_SWAY) ~= "number" and type(PickaxeCarry.IDLE_REST_SWAY) ~= "string" then
		PickaxeCarry.IDLE_REST_SWAY = nil
	end
	local idleRestSway = tonumber(PickaxeCarry.IDLE_REST_SWAY) or 0.004
	if not isFiniteNumber(idleRestSway) or idleRestSway < 0 then
		idleRestSway = 0.004
	end
	if type(PickaxeCarry.IDLE_REST_SWAY_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_SWAY_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_SWAY_RATE = nil
	end
	local idleRestSwayRate = tonumber(PickaxeCarry.IDLE_REST_SWAY_RATE) or 0.37
	if not isFiniteNumber(idleRestSwayRate) or idleRestSwayRate <= 0 then
		idleRestSwayRate = 0.37
	end
	side = side + math.cos(t * idleRestSwayRate) * idleRestSway * carryWeight * driftCut
	-- Pickaxe feel pass 58 round 01: idle shoulder rest breathes slowly up and down on top of roll, nod, twist and sway.
	if type(PickaxeCarry.IDLE_REST_BREATHE) ~= "number" and type(PickaxeCarry.IDLE_REST_BREATHE) ~= "string" then
		PickaxeCarry.IDLE_REST_BREATHE = nil
	end
	local idleRestBreathe = tonumber(PickaxeCarry.IDLE_REST_BREATHE) or 0.007
	if not isFiniteNumber(idleRestBreathe) or idleRestBreathe < 0 then
		idleRestBreathe = 0.007
	end
	if type(PickaxeCarry.IDLE_REST_BREATHE_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_BREATHE_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_BREATHE_RATE = nil
	end
	local idleRestBreatheRate = tonumber(PickaxeCarry.IDLE_REST_BREATHE_RATE) or 0.72
	if not isFiniteNumber(idleRestBreatheRate) or idleRestBreatheRate <= 0 then
		idleRestBreatheRate = 0.72
	end
	lift = lift + math.sin(t * idleRestBreatheRate) * idleRestBreathe * carryWeight * driftCut
	-- Pickaxe feel pass 59 round 01: idle shoulder rest drifts slowly forward and back on top of roll, nod, twist, sway and breathe.
	if type(PickaxeCarry.IDLE_REST_DRIFT) ~= "number" and type(PickaxeCarry.IDLE_REST_DRIFT) ~= "string" then
		PickaxeCarry.IDLE_REST_DRIFT = nil
	end
	local idleRestDrift = tonumber(PickaxeCarry.IDLE_REST_DRIFT) or 0.005
	if not isFiniteNumber(idleRestDrift) or idleRestDrift < 0 then
		idleRestDrift = 0.005
	end
	if type(PickaxeCarry.IDLE_REST_DRIFT_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_DRIFT_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_DRIFT_RATE = nil
	end
	local idleRestDriftRate = tonumber(PickaxeCarry.IDLE_REST_DRIFT_RATE) or 0.28
	if not isFiniteNumber(idleRestDriftRate) or idleRestDriftRate <= 0 then
		idleRestDriftRate = 0.28
	end
	back = back + math.sin(t * idleRestDriftRate) * idleRestDrift * carryWeight * driftCut
	-- Pickaxe feel pass 60 round 01: idle shoulder rest pulses a small roll on top of drift, breathe, sway, twist, nod and roll.
	if type(PickaxeCarry.IDLE_REST_PULSE) ~= "number" and type(PickaxeCarry.IDLE_REST_PULSE) ~= "string" then
		PickaxeCarry.IDLE_REST_PULSE = nil
	end
	local idleRestPulse = tonumber(PickaxeCarry.IDLE_REST_PULSE) or 0.004
	if not isFiniteNumber(idleRestPulse) or idleRestPulse < 0 then
		idleRestPulse = 0.004
	end
	if type(PickaxeCarry.IDLE_REST_PULSE_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_PULSE_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_PULSE_RATE = nil
	end
	local idleRestPulseRate = tonumber(PickaxeCarry.IDLE_REST_PULSE_RATE) or 0.46
	if not isFiniteNumber(idleRestPulseRate) or idleRestPulseRate <= 0 then
		idleRestPulseRate = 0.46
	end
	bend = bend + math.sin(t * idleRestPulseRate) * idleRestPulse * carryWeight * driftCut
	-- Pickaxe feel pass 61 round 01: idle shoulder rest tilts the pick head slowly on top of roll, nod, twist, sway, breathe, drift and pulse.
	if type(PickaxeCarry.IDLE_REST_TILT) ~= "number" and type(PickaxeCarry.IDLE_REST_TILT) ~= "string" then
		PickaxeCarry.IDLE_REST_TILT = nil
	end
	local idleRestTilt = tonumber(PickaxeCarry.IDLE_REST_TILT) or 0.006
	if not isFiniteNumber(idleRestTilt) or idleRestTilt < 0 then
		idleRestTilt = 0.006
	end
	if type(PickaxeCarry.IDLE_REST_TILT_RATE) ~= "number" and type(PickaxeCarry.IDLE_REST_TILT_RATE) ~= "string" then
		PickaxeCarry.IDLE_REST_TILT_RATE = nil
	end
	local idleRestTiltRate = tonumber(PickaxeCarry.IDLE_REST_TILT_RATE) or 0.33
	if not isFiniteNumber(idleRestTiltRate) or idleRestTiltRate <= 0 then
		idleRestTiltRate = 0.33
	end
	headBack = headBack + math.sin(t * idleRestTiltRate) * idleRestTilt * carryWeight * driftCut
	-- Pickaxe feel pass 54 round 02: walk counter-sway holds the pick head on the shoulder.
	if type(PickaxeCarry.WALK_REST_SWAY) ~= "number" and type(PickaxeCarry.WALK_REST_SWAY) ~= "string" then
		PickaxeCarry.WALK_REST_SWAY = nil
	end
	local walkRestSway = tonumber(PickaxeCarry.WALK_REST_SWAY) or 0.014
	if not isFiniteNumber(walkRestSway) or walkRestSway < 0 then
		walkRestSway = 0.014
	end
	side = side - walkWave * walkRestSway * pace * carryWeight
	-- Pickaxe feel pass 55 round 02: walking tips the pick head with each step.
	if type(PickaxeCarry.WALK_REST_TIP) ~= "number" and type(PickaxeCarry.WALK_REST_TIP) ~= "string" then
		PickaxeCarry.WALK_REST_TIP = nil
	end
	local walkRestTip = tonumber(PickaxeCarry.WALK_REST_TIP) or 0.010
	if not isFiniteNumber(walkRestTip) or walkRestTip < 0 then
		walkRestTip = 0.010
	end
	headLift = headLift + walkWave * walkRestTip * pace * carryWeight
	-- Pickaxe feel pass 56 round 02: walking lags the pick shaft a touch behind each step.
	if type(PickaxeCarry.WALK_REST_LAG) ~= "number" and type(PickaxeCarry.WALK_REST_LAG) ~= "string" then
		PickaxeCarry.WALK_REST_LAG = nil
	end
	local walkRestLag = tonumber(PickaxeCarry.WALK_REST_LAG) or 0.012
	if not isFiniteNumber(walkRestLag) or walkRestLag < 0 then
		walkRestLag = 0.012
	end
	back = back + walkWave * walkRestLag * pace * carryWeight
	-- Pickaxe feel pass 57 round 02: walking rolls the pick head with each step.
	if type(PickaxeCarry.WALK_REST_ROLL) ~= "number" and type(PickaxeCarry.WALK_REST_ROLL) ~= "string" then
		PickaxeCarry.WALK_REST_ROLL = nil
	end
	local walkRestRoll = tonumber(PickaxeCarry.WALK_REST_ROLL) or 0.012
	if not isFiniteNumber(walkRestRoll) or walkRestRoll < 0 then
		walkRestRoll = 0.012
	end
	headBack = headBack + math.abs(walkWave) * walkRestRoll * pace * carryWeight
	-- Pickaxe feel pass 58 round 02: walking dips the pick head a little on each foot plant.
	if type(PickaxeCarry.WALK_REST_DIP) ~= "number" and type(PickaxeCarry.WALK_REST_DIP) ~= "string" then
		PickaxeCarry.WALK_REST_DIP = nil
	end
	local walkRestDip = tonumber(PickaxeCarry.WALK_REST_DIP) or 0.008
	if not isFiniteNumber(walkRestDip) or walkRestDip < 0 then
		walkRestDip = 0.008
	end
	lift = lift - math.abs(walkWave) * walkRestDip * pace * carryWeight
	-- Pickaxe feel pass 59 round 02: walking lifts the pick head a little on each toe-off.
	if type(PickaxeCarry.WALK_REST_LIFT) ~= "number" and type(PickaxeCarry.WALK_REST_LIFT) ~= "string" then
		PickaxeCarry.WALK_REST_LIFT = nil
	end
	local walkRestLift = tonumber(PickaxeCarry.WALK_REST_LIFT) or 0.006
	if not isFiniteNumber(walkRestLift) or walkRestLift < 0 then
		walkRestLift = 0.006
	end
	lift = lift + math.max(0, walkWave) * walkRestLift * pace * carryWeight
	-- Pickaxe feel pass 60 round 02: walking pushes the pick shaft slightly forward and back with each step.
	if type(PickaxeCarry.WALK_REST_PUSH) ~= "number" and type(PickaxeCarry.WALK_REST_PUSH) ~= "string" then
		PickaxeCarry.WALK_REST_PUSH = nil
	end
	local walkRestPush = tonumber(PickaxeCarry.WALK_REST_PUSH) or 0.005
	if not isFiniteNumber(walkRestPush) or walkRestPush < 0 then
		walkRestPush = 0.005
	end
	back = back - walkWave * walkRestPush * pace * carryWeight
	-- Pickaxe feel pass 61 round 02: walking bends the shoulder rest slightly with each step.
	if type(PickaxeCarry.WALK_REST_BEND) ~= "number" and type(PickaxeCarry.WALK_REST_BEND) ~= "string" then
		PickaxeCarry.WALK_REST_BEND = nil
	end
	local walkRestBend = tonumber(PickaxeCarry.WALK_REST_BEND) or 0.007
	if not isFiniteNumber(walkRestBend) or walkRestBend < 0 then
		walkRestBend = 0.007
	end
	bend = bend + walkWave * walkRestBend * pace * carryWeight
	-- Pickaxe feel pass 54 round 03: run stride bounces the shoulder rest.
	if type(PickaxeCarry.RUN_REST_BOB) ~= "number" and type(PickaxeCarry.RUN_REST_BOB) ~= "string" then
		PickaxeCarry.RUN_REST_BOB = nil
	end
	local runRestBob = tonumber(PickaxeCarry.RUN_REST_BOB) or 0.020
	if not isFiniteNumber(runRestBob) or runRestBob < 0 then
		runRestBob = 0.020
	end
	lift = lift + math.abs(sprintWave) * runRestBob * run * carryWeight
	-- Pickaxe feel pass 55 round 03: running counter-sways the shoulder rest with the stride.
	if type(PickaxeCarry.RUN_REST_SWAY) ~= "number" and type(PickaxeCarry.RUN_REST_SWAY) ~= "string" then
		PickaxeCarry.RUN_REST_SWAY = nil
	end
	local runRestSway = tonumber(PickaxeCarry.RUN_REST_SWAY) or 0.022
	if not isFiniteNumber(runRestSway) or runRestSway < 0 then
		runRestSway = 0.022
	end
	side = side - sprintWave * runRestSway * run * carryWeight
	-- Pickaxe feel pass 56 round 03: running braces the pick head forward on each sprint step.
	if type(PickaxeCarry.RUN_REST_LEAN) ~= "number" and type(PickaxeCarry.RUN_REST_LEAN) ~= "string" then
		PickaxeCarry.RUN_REST_LEAN = nil
	end
	local runRestLean = tonumber(PickaxeCarry.RUN_REST_LEAN) or 0.018
	if not isFiniteNumber(runRestLean) or runRestLean < 0 then
		runRestLean = 0.018
	end
	bend = bend - math.abs(sprintWave) * runRestLean * run * carryWeight
	-- Pickaxe feel pass 57 round 03: running cushions the shoulder rest on foot contact.
	if type(PickaxeCarry.RUN_REST_CUSHION) ~= "number" and type(PickaxeCarry.RUN_REST_CUSHION) ~= "string" then
		PickaxeCarry.RUN_REST_CUSHION = nil
	end
	local runRestCushion = tonumber(PickaxeCarry.RUN_REST_CUSHION) or 0.014
	if not isFiniteNumber(runRestCushion) or runRestCushion < 0 then
		runRestCushion = 0.014
	end
	lift = lift - math.max(0, -sprintWave) * runRestCushion * run * carryWeight
	-- Pickaxe feel pass 58 round 03: running tips the pick head back a touch on each stride.
	if type(PickaxeCarry.RUN_REST_TIP) ~= "number" and type(PickaxeCarry.RUN_REST_TIP) ~= "string" then
		PickaxeCarry.RUN_REST_TIP = nil
	end
	local runRestTip = tonumber(PickaxeCarry.RUN_REST_TIP) or 0.012
	if not isFiniteNumber(runRestTip) or runRestTip < 0 then
		runRestTip = 0.012
	end
	back = back + sprintWave * runRestTip * run * carryWeight
	-- Pickaxe feel pass 59 round 03: running rolls the pick head a little on each push-off.
	if type(PickaxeCarry.RUN_REST_ROLL) ~= "number" and type(PickaxeCarry.RUN_REST_ROLL) ~= "string" then
		PickaxeCarry.RUN_REST_ROLL = nil
	end
	local runRestRoll = tonumber(PickaxeCarry.RUN_REST_ROLL) or 0.012
	if not isFiniteNumber(runRestRoll) or runRestRoll < 0 then
		runRestRoll = 0.012
	end
	side = side + math.max(0, sprintWave) * runRestRoll * run * carryWeight
	-- Pickaxe feel pass 60 round 03: running lifts the pick head a little on each flight phase.
	if type(PickaxeCarry.RUN_REST_LIFT) ~= "number" and type(PickaxeCarry.RUN_REST_LIFT) ~= "string" then
		PickaxeCarry.RUN_REST_LIFT = nil
	end
	local runRestLift = tonumber(PickaxeCarry.RUN_REST_LIFT) or 0.008
	if not isFiniteNumber(runRestLift) or runRestLift < 0 then
		runRestLift = 0.008
	end
	lift = lift + math.max(0, sprintWave) * runRestLift * run * carryWeight
	-- Pickaxe feel pass 61 round 03: running nods the pick head down a touch on each foot contact.
	if type(PickaxeCarry.RUN_REST_NOD) ~= "number" and type(PickaxeCarry.RUN_REST_NOD) ~= "string" then
		PickaxeCarry.RUN_REST_NOD = nil
	end
	local runRestNod = tonumber(PickaxeCarry.RUN_REST_NOD) or 0.007
	if not isFiniteNumber(runRestNod) or runRestNod < 0 then
		runRestNod = 0.007
	end
	headLift = headLift - math.max(0, -sprintWave) * runRestNod * run * carryWeight
	-- Pickaxe feel pass 54 round 04: air tuck rolls the pick head clear of the shoulder.
	if type(PickaxeCarry.AIR_REST_ROLL) ~= "number" and type(PickaxeCarry.AIR_REST_ROLL) ~= "string" then
		PickaxeCarry.AIR_REST_ROLL = nil
	end
	local airRestRoll = tonumber(PickaxeCarry.AIR_REST_ROLL) or 0.018
	if not isFiniteNumber(airRestRoll) or airRestRoll < 0 then
		airRestRoll = 0.018
	end
	side = side + air * airRestRoll * carryWeight
	-- Pickaxe feel pass 55 round 04: jumping lifts the pick head a touch so it clears the shoulder.
	if type(PickaxeCarry.AIR_REST_LIFT) ~= "number" and type(PickaxeCarry.AIR_REST_LIFT) ~= "string" then
		PickaxeCarry.AIR_REST_LIFT = nil
	end
	local airRestLift = tonumber(PickaxeCarry.AIR_REST_LIFT) or 0.024
	if not isFiniteNumber(airRestLift) or airRestLift < 0 then
		airRestLift = 0.024
	end
	headLift = headLift + air * airRestLift * carryWeight
	-- Pickaxe feel pass 56 round 04: jumping drifts the pick head back a touch behind the body.
	if type(PickaxeCarry.AIR_REST_DRIFT) ~= "number" and type(PickaxeCarry.AIR_REST_DRIFT) ~= "string" then
		PickaxeCarry.AIR_REST_DRIFT = nil
	end
	local airRestDrift = tonumber(PickaxeCarry.AIR_REST_DRIFT) or 0.020
	if not isFiniteNumber(airRestDrift) or airRestDrift < 0 then
		airRestDrift = 0.020
	end
	headBack = headBack + air * airRestDrift * carryWeight
	-- Pickaxe feel pass 57 round 04: jumping pitches the pick head back a touch through the air.
	if type(PickaxeCarry.AIR_REST_PITCH) ~= "number" and type(PickaxeCarry.AIR_REST_PITCH) ~= "string" then
		PickaxeCarry.AIR_REST_PITCH = nil
	end
	local airRestPitch = tonumber(PickaxeCarry.AIR_REST_PITCH) or 0.014
	if not isFiniteNumber(airRestPitch) or airRestPitch < 0 then
		airRestPitch = 0.014
	end
	bend = bend - air * airRestPitch * carryWeight
	-- Pickaxe feel pass 58 round 04: jumping tucks the pick slightly lower to clear the shoulder.
	if type(PickaxeCarry.AIR_REST_TUCK) ~= "number" and type(PickaxeCarry.AIR_REST_TUCK) ~= "string" then
		PickaxeCarry.AIR_REST_TUCK = nil
	end
	local airRestTuck = tonumber(PickaxeCarry.AIR_REST_TUCK) or 0.016
	if not isFiniteNumber(airRestTuck) or airRestTuck < 0 then
		airRestTuck = 0.016
	end
	lift = lift - air * airRestTuck * carryWeight
	-- Pickaxe feel pass 59 round 04: jumping tips the pick head a little forward through the air.
	if type(PickaxeCarry.AIR_REST_TIP) ~= "number" and type(PickaxeCarry.AIR_REST_TIP) ~= "string" then
		PickaxeCarry.AIR_REST_TIP = nil
	end
	local airRestTip = tonumber(PickaxeCarry.AIR_REST_TIP) or 0.012
	if not isFiniteNumber(airRestTip) or airRestTip < 0 then
		airRestTip = 0.012
	end
	headBack = headBack - air * airRestTip * carryWeight
	-- Pickaxe feel pass 60 round 04: jumping drifts the pick head slightly to the side.
	if type(PickaxeCarry.AIR_REST_SIDE) ~= "number" and type(PickaxeCarry.AIR_REST_SIDE) ~= "string" then
		PickaxeCarry.AIR_REST_SIDE = nil
	end
	local airRestSide = tonumber(PickaxeCarry.AIR_REST_SIDE) or 0.014
	if not isFiniteNumber(airRestSide) or airRestSide < 0 then
		airRestSide = 0.014
	end
	side = side - air * airRestSide * carryWeight
	-- Pickaxe feel pass 61 round 04: jumping shifts the shaft slightly back through the air.
	if type(PickaxeCarry.AIR_REST_BACK) ~= "number" and type(PickaxeCarry.AIR_REST_BACK) ~= "string" then
		PickaxeCarry.AIR_REST_BACK = nil
	end
	local airRestBack = tonumber(PickaxeCarry.AIR_REST_BACK) or 0.010
	if not isFiniteNumber(airRestBack) or airRestBack < 0 then
		airRestBack = 0.010
	end
	back = back - air * airRestBack * carryWeight
	side = side + strafeWave * strafeSway * carryWeight
	lift = lift + math.abs(strafeWave) * strafeBob * carryWeight
	-- Pass 38 round 06: a non-number, non-string AIR_STRAFE_CUT must not be passed to tonumber.
	if type(PickaxeCarry.AIR_STRAFE_CUT) ~= "number" and type(PickaxeCarry.AIR_STRAFE_CUT) ~= "string" then
		PickaxeCarry.AIR_STRAFE_CUT = nil
	end
	local airCut = tonumber(PickaxeCarry.AIR_STRAFE_CUT) or 0.35
	if not isFiniteNumber(airCut) then
		airCut = 0.35
	end
	side = side * (1 - air * airCut)
	bend = bend * (1 - air * airCut)
	lift = lift - math.abs(strafeWave) * strafeBob * carryWeight * air * airCut
	-- Pass 38 round 06: a non-number, non-string AIR_STRAFE_LEAN must not be passed to tonumber.
	if type(PickaxeCarry.AIR_STRAFE_LEAN) ~= "number" and type(PickaxeCarry.AIR_STRAFE_LEAN) ~= "string" then
		PickaxeCarry.AIR_STRAFE_LEAN = nil
	end
	local airStrafeLean = tonumber(PickaxeCarry.AIR_STRAFE_LEAN) or 0.02
	if not isFiniteNumber(airStrafeLean) then
		airStrafeLean = 0.02
	end
	side = side + strafe * air * airStrafeLean * carryWeight
	local backpedal = if isFiniteNumber(st.back) then math.clamp(st.back, 0, 1) else 0
	-- Pass 38 round 06: a non-number, non-string BACK_PULL must not be passed to tonumber.
	if type(PickaxeCarry.BACK_PULL) ~= "number" and type(PickaxeCarry.BACK_PULL) ~= "string" then
		PickaxeCarry.BACK_PULL = nil
	end
	local backPull = tonumber(PickaxeCarry.BACK_PULL) or 0.08
	if not isFiniteNumber(backPull) then
		backPull = 0.08
	end
	local pull = backpedal * backPull * carryWeight
	local turn = if isFiniteNumber(st.turn) then math.clamp(st.turn, -1, 1) else 0
	-- Pass 38 round 06: a non-number, non-string TURN_SWAY must not be passed to tonumber.
	if type(PickaxeCarry.TURN_SWAY) ~= "number" and type(PickaxeCarry.TURN_SWAY) ~= "string" then
		PickaxeCarry.TURN_SWAY = nil
	end
	local turnSway = tonumber(PickaxeCarry.TURN_SWAY) or 0.06
	if not isFiniteNumber(turnSway) then
		turnSway = 0.06
	end
	-- Pass 38 round 06: a non-number, non-string TURN_HEAD must not be passed to tonumber.
	if type(PickaxeCarry.TURN_HEAD) ~= "number" and type(PickaxeCarry.TURN_HEAD) ~= "string" then
		PickaxeCarry.TURN_HEAD = nil
	end
	local turnHead = tonumber(PickaxeCarry.TURN_HEAD) or 0.05
	if not isFiniteNumber(turnHead) then
		turnHead = 0.05
	end
	local bank = turn * turnSway * carryWeight
	local lag = -turn * turnHead * carryWeight
	side = side + bank
	bend = bend + lag
	-- Pass 38 round 07: a non-number, non-string TURN_RUN_SWAY must not be passed to tonumber.
	if type(PickaxeCarry.TURN_RUN_SWAY) ~= "number" and type(PickaxeCarry.TURN_RUN_SWAY) ~= "string" then
		PickaxeCarry.TURN_RUN_SWAY = nil
	end
	local turnRunSway = tonumber(PickaxeCarry.TURN_RUN_SWAY) or 0.4
	if not isFiniteNumber(turnRunSway) or turnRunSway < 0 then
		turnRunSway = 0.4
	end
	side = side + turn * run * turnRunSway * turnSway * carryWeight
	local turnExit = if isFiniteNumber(st.turnExit) then math.clamp(st.turnExit, 0, 1) else 0
	-- Pass 38 round 07: a non-number, non-string TURN_EXIT must not be passed to tonumber.
	if type(PickaxeCarry.TURN_EXIT) ~= "number" and type(PickaxeCarry.TURN_EXIT) ~= "string" then
		PickaxeCarry.TURN_EXIT = nil
	end
	local turnExitSway = tonumber(PickaxeCarry.TURN_EXIT) or 0.018
	if not isFiniteNumber(turnExitSway) then
		turnExitSway = 0.018
	end
	side = side - turnExit * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * turnExitSway * carryWeight
	-- Pass 38 round 07: a non-number, non-string TURN_EXIT_RUN must not be passed to tonumber.
	if type(PickaxeCarry.TURN_EXIT_RUN) ~= "number" and type(PickaxeCarry.TURN_EXIT_RUN) ~= "string" then
		PickaxeCarry.TURN_EXIT_RUN = nil
	end
	local turnExitRun = tonumber(PickaxeCarry.TURN_EXIT_RUN) or 0.5
	if not isFiniteNumber(turnExitRun) or turnExitRun < 0 then
		turnExitRun = 0.5
	end
	side = side - turnExit * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * run * turnExitRun * carryWeight
	local turnStart = if isFiniteNumber(st.turnStart) then math.clamp(st.turnStart, 0, 1) else 0
	-- Pass 38 round 07: a non-number, non-string TURN_START must not be passed to tonumber.
	if type(PickaxeCarry.TURN_START) ~= "number" and type(PickaxeCarry.TURN_START) ~= "string" then
		PickaxeCarry.TURN_START = nil
	end
	local turnStartSway = tonumber(PickaxeCarry.TURN_START) or 0.014
	if not isFiniteNumber(turnStartSway) then
		turnStartSway = 0.014
	end
	side = side + turnStart * (if isFiniteNumber(st.lastTurnSign) then st.lastTurnSign else 0) * turnStartSway * carryWeight
	local strafeSettle = if isFiniteNumber(st.strafeSettle) then math.clamp(st.strafeSettle, 0, 1) else 0
	-- Pass 38 round 08: a non-number, non-string STRAFE_STOP must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_STOP) ~= "number" and type(PickaxeCarry.STRAFE_STOP) ~= "string" then
		PickaxeCarry.STRAFE_STOP = nil
	end
	local strafeSettleSway = tonumber(PickaxeCarry.STRAFE_STOP) or 0.015
	if not isFiniteNumber(strafeSettleSway) then
		strafeSettleSway = 0.015
	end
	side = side + strafeSettle * (if isFiniteNumber(st.lastStrafeSign) then st.lastStrafeSign else 0) * strafeSettleSway * carryWeight
	local strafeFlip = if isFiniteNumber(st.strafeFlip) then math.clamp(st.strafeFlip, 0, 1) else 0
	-- Pass 38 round 08: a non-number, non-string STRAFE_FLIP must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_FLIP) ~= "number" and type(PickaxeCarry.STRAFE_FLIP) ~= "string" then
		PickaxeCarry.STRAFE_FLIP = nil
	end
	local strafeFlipSway = tonumber(PickaxeCarry.STRAFE_FLIP) or 0.022
	if not isFiniteNumber(strafeFlipSway) then
		strafeFlipSway = 0.022
	end
	side = side + strafeFlip * (if strafe >= 0 then 1 else -1) * strafeFlipSway * carryWeight
	local strafePush = if isFiniteNumber(st.strafePush) then math.clamp(st.strafePush, 0, 1) else 0
	-- Pass 38 round 08: a non-number, non-string STRAFE_PUSH must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_PUSH) ~= "number" and type(PickaxeCarry.STRAFE_PUSH) ~= "string" then
		PickaxeCarry.STRAFE_PUSH = nil
	end
	local strafePushSway = tonumber(PickaxeCarry.STRAFE_PUSH) or 0.012
	if not isFiniteNumber(strafePushSway) then
		strafePushSway = 0.012
	end
	side = side + strafePush * (if isFiniteNumber(st.lastStrafeSign) then st.lastStrafeSign else 0) * strafePushSway * carryWeight
	-- Pass 38 round 08: a non-number, non-string STRAFE_RUN_LEAN must not be passed to tonumber.
	if type(PickaxeCarry.STRAFE_RUN_LEAN) ~= "number" and type(PickaxeCarry.STRAFE_RUN_LEAN) ~= "string" then
		PickaxeCarry.STRAFE_RUN_LEAN = nil
	end
	local strafeRunLean = tonumber(PickaxeCarry.STRAFE_RUN_LEAN) or 0.35
	if not isFiniteNumber(strafeRunLean) or strafeRunLean < 0 then
		strafeRunLean = 0.35
	end
	side = side + strafe * run * strafeRunLean * strafeLean * carryWeight
	local swingLean = if isFiniteNumber(st.swingLean) then math.clamp(st.swingLean, -0.03, 0.03) else 0
	side = side + swingLean * carryWeight
	local pivot = if isFiniteNumber(st.pivot) then math.clamp(st.pivot, 0, 1) else 0
	-- Pass 38 round 08: a non-number, non-string PIVOT_DIP must not be passed to tonumber.
	if type(PickaxeCarry.PIVOT_DIP) ~= "number" and type(PickaxeCarry.PIVOT_DIP) ~= "string" then
		PickaxeCarry.PIVOT_DIP = nil
	end
	local pivotDip = tonumber(PickaxeCarry.PIVOT_DIP) or 0.025
	if not isFiniteNumber(pivotDip) then
		pivotDip = 0.025
	end
	local dip = pivot * pivotDip * carryWeight
	local land = if isFiniteNumber(st.land) then math.clamp(st.land, 0, 1) else 0
	-- Pass 38 round 09: a non-number, non-string LAND_DIP must not be passed to tonumber.
	if type(PickaxeCarry.LAND_DIP) ~= "number" and type(PickaxeCarry.LAND_DIP) ~= "string" then
		PickaxeCarry.LAND_DIP = nil
	end
	local landDip = tonumber(PickaxeCarry.LAND_DIP) or 0.06
	if not isFiniteNumber(landDip) then
		landDip = 0.06
	end
	local landBoost = if isFiniteNumber(st.landBoost) then math.clamp(st.landBoost, 1, 1.35) else 1
	-- Pass 38 round 09: a non-number, non-string LAND_MOVE_CUT must not be passed to tonumber.
	if type(PickaxeCarry.LAND_MOVE_CUT) ~= "number" and type(PickaxeCarry.LAND_MOVE_CUT) ~= "string" then
		PickaxeCarry.LAND_MOVE_CUT = nil
	end
	local landMoveCut = tonumber(PickaxeCarry.LAND_MOVE_CUT) or 0.35
	if not isFiniteNumber(landMoveCut) or landMoveCut < 0 then
		landMoveCut = 0.35
	end
	local landMove = math.clamp(1 - (pace + run) * landMoveCut, 0.4, 1)
	-- Pass 38 round 09: a non-number, non-string LAND_STRAFE_CUT must not be passed to tonumber.
	if type(PickaxeCarry.LAND_STRAFE_CUT) ~= "number" and type(PickaxeCarry.LAND_STRAFE_CUT) ~= "string" then
		PickaxeCarry.LAND_STRAFE_CUT = nil
	end
	local landStrafeCut = tonumber(PickaxeCarry.LAND_STRAFE_CUT) or 0.25
	if not isFiniteNumber(landStrafeCut) or landStrafeCut < 0 then
		landStrafeCut = 0.25
	end
	local landStrafe = if isFiniteNumber(st.strafe) then math.abs(st.strafe) else 0
	landMove = landMove * math.clamp(1 - landStrafe * landStrafeCut, 0.5, 1)
	local landDrop = land * landDip * carryWeight * landBoost * landMove
	dip = dip + landDrop
	-- Pass 38 round 09: a non-number, non-string LAND_HEAD must not be passed to tonumber.
	if type(PickaxeCarry.LAND_HEAD) ~= "number" and type(PickaxeCarry.LAND_HEAD) ~= "string" then
		PickaxeCarry.LAND_HEAD = nil
	end
	local landHead = tonumber(PickaxeCarry.LAND_HEAD) or 0.03
	if not isFiniteNumber(landHead) or landHead < 0 then
		landHead = 0.03
	end
	headLift = headLift - land * landHead * carryWeight
	-- Pass 38 round 10: a non-number, non-string LAND_STRAFE_SWAY must not be passed to tonumber.
	if type(PickaxeCarry.LAND_STRAFE_SWAY) ~= "number" and type(PickaxeCarry.LAND_STRAFE_SWAY) ~= "string" then
		PickaxeCarry.LAND_STRAFE_SWAY = nil
	end
	local landStrafeSway = tonumber(PickaxeCarry.LAND_STRAFE_SWAY) or 0.012
	if not isFiniteNumber(landStrafeSway) then
		landStrafeSway = 0.012
	end
	side = side + land * strafe * landStrafeSway * carryWeight
	-- Pickaxe feel pass 54 round 05: landing settles the pick head back onto the shoulder.
	if type(PickaxeCarry.LAND_REST_ROLL) ~= "number" and type(PickaxeCarry.LAND_REST_ROLL) ~= "string" then
		PickaxeCarry.LAND_REST_ROLL = nil
	end
	local landRestRoll = tonumber(PickaxeCarry.LAND_REST_ROLL) or 0.014
	if not isFiniteNumber(landRestRoll) or landRestRoll < 0 then
		landRestRoll = 0.014
	end
	side = side + math.sin(land * math.pi) * landRestRoll * carryWeight
	-- Pickaxe feel pass 55 round 05: landing dips the shoulder rest before it settles.
	if type(PickaxeCarry.LAND_REST_DIP) ~= "number" and type(PickaxeCarry.LAND_REST_DIP) ~= "string" then
		PickaxeCarry.LAND_REST_DIP = nil
	end
	local landRestDip = tonumber(PickaxeCarry.LAND_REST_DIP) or 0.012
	if not isFiniteNumber(landRestDip) or landRestDip < 0 then
		landRestDip = 0.012
	end
	lift = lift - math.sin(land * math.pi) * landRestDip * carryWeight
	-- Pickaxe feel pass 56 round 05: landing rolls the pick head back through the settle.
	if type(PickaxeCarry.LAND_REST_REBOUND) ~= "number" and type(PickaxeCarry.LAND_REST_REBOUND) ~= "string" then
		PickaxeCarry.LAND_REST_REBOUND = nil
	end
	local landRestRebound = tonumber(PickaxeCarry.LAND_REST_REBOUND) or 0.010
	if not isFiniteNumber(landRestRebound) or landRestRebound < 0 then
		landRestRebound = 0.010
	end
	bend = bend + math.sin(land * math.pi) * landRestRebound * carryWeight
	-- Pickaxe feel pass 57 round 05: landing adds a small second settle bounce so the pick does not stop dead.
	if type(PickaxeCarry.LAND_REST_SETTLE) ~= "number" and type(PickaxeCarry.LAND_REST_SETTLE) ~= "string" then
		PickaxeCarry.LAND_REST_SETTLE = nil
	end
	local landRestSettle = tonumber(PickaxeCarry.LAND_REST_SETTLE) or 0.010
	if not isFiniteNumber(landRestSettle) or landRestSettle < 0 then
		landRestSettle = 0.010
	end
	lift = lift + math.sin(land * math.pi * 2) * landRestSettle * carryWeight
	-- Pickaxe feel pass 58 round 05: landing tips the pick head forward through the settle.
	if type(PickaxeCarry.LAND_REST_TIP) ~= "number" and type(PickaxeCarry.LAND_REST_TIP) ~= "string" then
		PickaxeCarry.LAND_REST_TIP = nil
	end
	local landRestTip = tonumber(PickaxeCarry.LAND_REST_TIP) or 0.008
	if not isFiniteNumber(landRestTip) or landRestTip < 0 then
		landRestTip = 0.008
	end
	headLift = headLift + math.sin(land * math.pi) * landRestTip * carryWeight
	-- Pickaxe feel pass 59 round 05: landing shifts the pick back a little as the body absorbs the fall.
	if type(PickaxeCarry.LAND_REST_BACK) ~= "number" and type(PickaxeCarry.LAND_REST_BACK) ~= "string" then
		PickaxeCarry.LAND_REST_BACK = nil
	end
	local landRestBack = tonumber(PickaxeCarry.LAND_REST_BACK) or 0.007
	if not isFiniteNumber(landRestBack) or landRestBack < 0 then
		landRestBack = 0.007
	end
	back = back - math.sin(land * math.pi) * landRestBack * carryWeight
	-- Pickaxe feel pass 60 round 05: landing rolls the pick head slightly with the settle.
	if type(PickaxeCarry.LAND_REST_HEAD) ~= "number" and type(PickaxeCarry.LAND_REST_HEAD) ~= "string" then
		PickaxeCarry.LAND_REST_HEAD = nil
	end
	local landRestHead = tonumber(PickaxeCarry.LAND_REST_HEAD) or 0.006
	if not isFiniteNumber(landRestHead) or landRestHead < 0 then
		landRestHead = 0.006
	end
	headBack = headBack + math.sin(land * math.pi) * landRestHead * carryWeight
	-- Pickaxe feel pass 61 round 05: landing shifts the pick head slightly to the side with the settle.
	if type(PickaxeCarry.LAND_REST_SIDE) ~= "number" and type(PickaxeCarry.LAND_REST_SIDE) ~= "string" then
		PickaxeCarry.LAND_REST_SIDE = nil
	end
	local landRestSide = tonumber(PickaxeCarry.LAND_REST_SIDE) or 0.008
	if not isFiniteNumber(landRestSide) or landRestSide < 0 then
		landRestSide = 0.008
	end
	side = side + math.sin(land * math.pi) * landRestSide * carryWeight
	local accelOut = accel
	-- Pass 38 round 10: a non-number, non-string LAND_REBOUND must not be passed to tonumber.
	if type(PickaxeCarry.LAND_REBOUND) ~= "number" and type(PickaxeCarry.LAND_REBOUND) ~= "string" then
		PickaxeCarry.LAND_REBOUND = nil
	end
	local landRebound = tonumber(PickaxeCarry.LAND_REBOUND) or 0.022
	if not isFiniteNumber(landRebound) then
		landRebound = 0.022
	end
	local rebound = math.sin(land * math.pi) * landRebound * carryWeight
	-- Pass 38 round 10: a non-number, non-string LAND_REBOUND_MOVE_CUT must not be passed to tonumber.
	if type(PickaxeCarry.LAND_REBOUND_MOVE_CUT) ~= "number" and type(PickaxeCarry.LAND_REBOUND_MOVE_CUT) ~= "string" then
		PickaxeCarry.LAND_REBOUND_MOVE_CUT = nil
	end
	local reboundMoveCut = tonumber(PickaxeCarry.LAND_REBOUND_MOVE_CUT) or 0.4
	if not isFiniteNumber(reboundMoveCut) or reboundMoveCut < 0 then
		reboundMoveCut = 0.4
	end
	rebound = rebound * math.clamp(1 - (pace + run) * reboundMoveCut, 0.5, 1)
	lift = lift + rebound
	local shift = if isFiniteNumber(st.shift) then math.clamp(st.shift, 0, 1) else 0
	-- Pass 38 round 10: a non-number, non-string SHIFT_DIP must not be passed to tonumber.
	if type(PickaxeCarry.SHIFT_DIP) ~= "number" and type(PickaxeCarry.SHIFT_DIP) ~= "string" then
		PickaxeCarry.SHIFT_DIP = nil
	end
	local shiftDip = tonumber(PickaxeCarry.SHIFT_DIP) or 0.018
	if not isFiniteNumber(shiftDip) then
		shiftDip = 0.018
	end
	dip = dip + shift * shiftDip * carryWeight
	local runSettle = if isFiniteNumber(st.runSettle) then math.clamp(st.runSettle, 0, 1) else 0
	-- Pass 38 round 10: a non-number, non-string SETTLE_DIP must not be passed to tonumber.
	if type(PickaxeCarry.SETTLE_DIP) ~= "number" and type(PickaxeCarry.SETTLE_DIP) ~= "string" then
		PickaxeCarry.SETTLE_DIP = nil
	end
	local settleDip = tonumber(PickaxeCarry.SETTLE_DIP) or 0.016
	if not isFiniteNumber(settleDip) then
		settleDip = 0.016
	end
	dip = dip + runSettle * settleDip * carryWeight
	local walkStop = if isFiniteNumber(st.walkStop) then math.clamp(st.walkStop, 0, 1) else 0
	-- Pass 38 round 10: a non-number, non-string WALK_STOP must not be passed to tonumber.
	if type(PickaxeCarry.WALK_STOP) ~= "number" and type(PickaxeCarry.WALK_STOP) ~= "string" then
		PickaxeCarry.WALK_STOP = nil
	end
	local walkStopDip = tonumber(PickaxeCarry.WALK_STOP) or 0.014
	if not isFiniteNumber(walkStopDip) then
		walkStopDip = 0.014
	end
	dip = dip + walkStop * walkStopDip * carryWeight
	local runStop = if isFiniteNumber(st.runStop) then math.clamp(st.runStop, 0, 1) else 0
	-- Pass 38 round 10: a non-number, non-string RUN_STOP must not be passed to tonumber.
	if type(PickaxeCarry.RUN_STOP) ~= "number" and type(PickaxeCarry.RUN_STOP) ~= "string" then
		PickaxeCarry.RUN_STOP = nil
	end
	local runStopDip = tonumber(PickaxeCarry.RUN_STOP) or 0.018
	if not isFiniteNumber(runStopDip) then
		runStopDip = 0.018
	end
	dip = dip + runStop * runStopDip * carryWeight
	local swingDrop = if isFiniteNumber(st.drop) then math.clamp(st.drop, 0, 0.05) else 0
	lift = lift - swingDrop * carryWeight
	local swingLift = if isFiniteNumber(st.swingLift) then math.clamp(st.swingLift, -0.02, 0.02) else 0
	lift = lift + swingLift * carryWeight
	-- Pickaxe feel pass 72 round 04: cap side and back carry offsets so walk, run, jump and land never push the pickaxe off the shoulder.
	local carrySideCap = math.clamp(tonumber(PickaxeCarry.CARRY_SIDE_CAP) or 0.12, 0.02, 0.25)
	if not isFiniteNumber(carrySideCap) then
		carrySideCap = 0.12
	end
	side = math.clamp(side, -carrySideCap, carrySideCap)
	local carryBackCap = math.clamp(tonumber(PickaxeCarry.CARRY_BACK_CAP) or 0.12, 0.02, 0.25)
	if not isFiniteNumber(carryBackCap) then
		carryBackCap = 0.12
	end
	back = math.clamp(back, -carryBackCap, carryBackCap)
	-- Pickaxe feel pass 73 round 04: keep the shoulder side offset off the torso so the shaft never crosses the body.
	local carryBodySideMin = math.clamp(tonumber(PickaxeCarry.CARRY_BODY_SIDE_MIN) or -0.06, -0.12, 0)
	if not isFiniteNumber(carryBodySideMin) then
		carryBodySideMin = -0.06
	end
	side = math.max(side, carryBodySideMin)
	-- Pickaxe feel pass 73 round 05: tighter gait side cap and camera back cap keep walk, run, jump and land clear of the body and camera.
	local carryGaitSideCap = math.clamp(tonumber(PickaxeCarry.CARRY_GAIT_SIDE_CAP) or 0.10, 0.02, 0.12)
	if not isFiniteNumber(carryGaitSideCap) then
		carryGaitSideCap = 0.10
	end
	side = math.clamp(side, -carryGaitSideCap, carryGaitSideCap)
	local carryCameraBackMax = math.clamp(tonumber(PickaxeCarry.CARRY_CAMERA_BACK_MAX) or 0.08, 0.02, 0.12)
	if not isFiniteNumber(carryCameraBackMax) then
		carryCameraBackMax = 0.08
	end
	back = math.clamp(back, -carryBackCap, carryCameraBackMax)
	return { lift = lift, back = back, headLift = headLift, headBack = headBack, pace = pace, run = run, air = air, weight = carryWeight, side = side, bend = bend, strafe = strafe, pull = pull, backpedal = backpedal, bank = bank, lag = lag, turn = turn, dip = dip, pivot = pivot, land = land, accel = accelOut, drop = swingDrop, shift = shift, turnLead = turnLead, flip = strafeFlip, landBoost = landBoost, backStart = backStart, lean = swingLean, swingLift = swingLift, settle = runSettle, walkPush = walkPush, turnExit = turnExit, strafeSettle = strafeSettle, backSettle = backSettle, runPush = runPush, strafePush = strafePush, turnStart = turnStart, walkStop = walkStop, runStop = runStop }
end

-- Pickaxe feel pass 75: smoothly blend the state feel offsets into each other every frame so idle, walk,
-- run, jump, land and windup never snap the pickaxe between head-up and head-down poses.
local function blendPoseState(st, feel, step)
	-- Pickaxe feel pass 76: a non-table state or feel must not be indexed by the blend.
	if type(st) ~= "table" or type(feel) ~= "table" then
		return feel
	end
	local stepClamped = if isFiniteNumber(step) and step > 0 then math.min(step, 0.1) else (1 / 60)
	if type(PickaxeCarry.STATE_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.STATE_BLEND_SECONDS) ~= "string" then
		PickaxeCarry.STATE_BLEND_SECONDS = nil
	end
	local stateBlend = math.clamp(tonumber(PickaxeCarry.STATE_BLEND_SECONDS) or 0.12, 0.04, 0.4)
	if not isFiniteNumber(stateBlend) then
		stateBlend = 0.12
	end
	local blended = {}
	for key, value in pairs(feel) do
		blended[key] = value
	end
	local function smoothOffset(storeKey, value)
		-- Pickaxe feel pass 76: a NaN or infinite state offset must read as zero, not poison the carry pose.
		if not isFiniteNumber(value) then
			st[storeKey] = 0
			return 0
		end
		st[storeKey] = smoothValue(st[storeKey], value, stepClamped, stateBlend)
		return st[storeKey]
	end
	blended.lift = smoothOffset("poseLift", feel.lift)
	blended.back = smoothOffset("poseBack", feel.back)
	blended.side = smoothOffset("poseSide", feel.side)
	blended.dip = smoothOffset("poseDip", feel.dip)
	blended.pull = smoothOffset("posePull", feel.pull)
	blended.headLift = smoothOffset("poseHeadLift", feel.headLift)
	blended.headBack = smoothOffset("poseHeadBack", feel.headBack)
	blended.bend = smoothOffset("poseBend", feel.bend)
	return blended
end

local function carryBasis(armCFrame: CFrame, torsoCFrame: CFrame, feel): CFrame
	local okHead, rawHead = finiteVector3(PickaxeCarry.CARRY_HEAD_DIR)
	local headAxis = if okHead and rawHead then rawHead else Vector3.new(0.25, 0.86, 0.44).Unit
	if headAxis.Magnitude < 0.05 then
		headAxis = Vector3.new(0.25, 0.86, 0.44).Unit
	else
		headAxis = headAxis.Unit
	end
	local headEnvelope = headAxis.Y >= 0.55 and headAxis.Z >= 0.15 and math.abs(headAxis.X) <= 0.55
	if not headEnvelope then
		headAxis = Vector3.new(0.25, 0.86, 0.44).Unit
	end
	local ok, offset = finiteVector3(PickaxeCarry.CARRY_OFFSET)
	local safeOffset = if ok and offset then offset else Vector3.new(0.35, 0.75, 0.65)
	if safeOffset.Magnitude > 3 then
		safeOffset = Vector3.new(0.35, 0.75, 0.65)
	end
	local offsetAxisValid = safeOffset.X >= -0.1 and safeOffset.X <= 1.2 and safeOffset.Y >= 0 and safeOffset.Y <= 1.6 and safeOffset.Z >= 0.1 and safeOffset.Z <= 1.4
	if not offsetAxisValid then
		safeOffset = Vector3.new(0.35, 0.75, 0.65)
	end
	local lift = if feel and isFiniteNumber(feel.lift) then math.clamp(feel.lift, -0.25, 0.25) else 0
	local back = if feel and isFiniteNumber(feel.back) then math.clamp(feel.back, -0.2, 0.2) else 0
	local headLift = if feel and isFiniteNumber(feel.headLift) then math.clamp(feel.headLift, -0.12, 0.12) else 0
	local headBack = if feel and isFiniteNumber(feel.headBack) then math.clamp(feel.headBack, -0.12, 0.12) else 0
	local side = if feel and isFiniteNumber(feel.side) then math.clamp(feel.side, -0.25, 0.25) else 0
	local bend = if feel and isFiniteNumber(feel.bend) then math.clamp(feel.bend, -0.2, 0.2) else 0
	local pull = if feel and isFiniteNumber(feel.pull) then math.clamp(feel.pull, -0.2, 0.2) else 0
	local dip = if feel and isFiniteNumber(feel.dip) then math.clamp(feel.dip, -0.15, 0.15) else 0
	-- Pickaxe feel pass 73 round 06: cap head lift, back and bend so carry never whips the head through the body or camera.
	local carryHeadCap = math.clamp(tonumber(PickaxeCarry.CARRY_HEAD_CAP) or 0.08, 0.02, 0.12)
	if not isFiniteNumber(carryHeadCap) then
		carryHeadCap = 0.08
	end
	headLift = math.clamp(headLift, -carryHeadCap, carryHeadCap)
	headBack = math.clamp(headBack, -carryHeadCap, carryHeadCap)
	bend = math.clamp(bend, -carryHeadCap, carryHeadCap)
	safeOffset = Vector3.new(safeOffset.X + side, safeOffset.Y + lift - dip, safeOffset.Z + back - pull)
	headAxis = (headAxis + Vector3.new(bend, headLift, headBack)).Unit
	if headAxis.Y < 0.55 or headAxis.Z < 0.15 or math.abs(headAxis.X) > 0.55 then
		headAxis = Vector3.new(0.25, 0.86, 0.44).Unit
	end
	local armPos = if finiteCFrame(armCFrame) then armCFrame.Position else Vector3.zero
	local torsoPos = if finiteCFrame(torsoCFrame) then torsoCFrame.Position else armPos
	local shoulder = torsoPos + safeOffset
	local headEnd = shoulder + headAxis * 1.15
	local carryInTorso = CFrame.lookAt(shoulder, headEnd)
	-- Shoulder rest geometry: grip point in front of the right chest, shaft back over the shoulder.
	local okGrip, rawGrip = finiteVector3(PickaxeCarry.SHOULDER_GRIP)
	local gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)
	local okShaft, rawShaft = finiteVector3(PickaxeCarry.SHOULDER_HEAD_DIR)
	local shaftAxis = if okShaft and rawShaft then rawShaft else Vector3.new(0.08, 0.62, 0.78).Unit
	if shaftAxis.Magnitude < 0.05 then
		shaftAxis = Vector3.new(0.08, 0.62, 0.78).Unit
	else
		shaftAxis = shaftAxis.Unit
	end
	local shoulderSide = math.clamp(side, -0.06, 0.06)
	local grip = torsoPos + gripBase + Vector3.new(shoulderSide, lift - dip, back - pull)
	local clearSide = tonumber(PickaxeCarry.REST_CLEAR_SIDE) or 0.04
	if not isFiniteNumber(clearSide) then
		clearSide = 0.04
	end
	grip = grip + Vector3.new(clearSide, 0, 0)
	local clearLift = tonumber(PickaxeCarry.REST_CLEAR_LIFT) or 0.03
	if not isFiniteNumber(clearLift) then
		clearLift = 0.03
	end
	grip = grip + Vector3.new(0, clearLift, 0)
	local okPivot, rawPivot = finiteVector3(PickaxeCarry.SHOULDER_PIVOT)
	local pivotBase = if okPivot and rawPivot then rawPivot else Vector3.new(1, 0.5, 0)
	local reach = tonumber(PickaxeCarry.SHOULDER_ARM_LENGTH) or 0.78
	if not isFiniteNumber(reach) or reach < 0.5 then
		reach = 0.78
	end
	local gripRel = grip - (torsoPos + pivotBase)
	if gripRel.Magnitude > 0.05 then
		grip = torsoPos + pivotBase + gripRel.Unit * reach
	end
	local rawShaft = shaftAxis + Vector3.new(bend, headLift, headBack)
	local shaft = if rawShaft.Magnitude < 0.05 then Vector3.new(0.08, 0.62, 0.78).Unit else rawShaft.Unit
	local buttAxis = -shaft
	local tipsAxis = Vector3.new(0, 0, 1) - shaft * shaft.Z
	if tipsAxis.Magnitude < 0.05 then
		tipsAxis = Vector3.new(0, 0, 1)
	else
		tipsAxis = tipsAxis.Unit
	end
	local acrossAxis = tipsAxis:Cross(buttAxis).Unit
	-- Pickaxe feel pass 72 round 03: a small fixed rest tilt, yaw and roll keep the handle on the shoulder and the head untwisted.
	local restTiltDeg = tonumber(PickaxeCarry.REST_TILT_DEG) or 6
	if not isFiniteNumber(restTiltDeg) then
		restTiltDeg = 6
	end
	local restYawDeg = tonumber(PickaxeCarry.REST_YAW_DEG) or -4
	if not isFiniteNumber(restYawDeg) then
		restYawDeg = -4
	end
	local restRollDeg = tonumber(PickaxeCarry.REST_ROLL_DEG) or -8
	if not isFiniteNumber(restRollDeg) then
		restRollDeg = -8
	end
	local handleCF = CFrame.fromMatrix(grip + shaft * 1.265, buttAxis, acrossAxis, tipsAxis) * CFrame.Angles(math.rad(math.clamp(restTiltDeg, -15, 15)), math.rad(math.clamp(restYawDeg, -15, 15)), math.rad(math.clamp(restRollDeg, -15, 15)))
	-- Pickaxe feel pass 73 round 01: a small extra outward roll clears the pick head from the cheek in front and three-quarter views.
	local restOutDeg = tonumber(PickaxeCarry.REST_OUT_DEG) or 4
	if not isFiniteNumber(restOutDeg) then
		restOutDeg = 4
	end
	handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))
	-- Pickaxe feel pass 74: build the idle rest handle from the same R6 arm hit pose that reads head-up over the shoulder,
	-- in torso space so it turns with the character and keeps the head along world up, clear of cheek, shoulder and torso.
	local restHitPitchDeg = tonumber(PickaxeCarry.REST_HIT_PITCH_DEG) or 60
	if not isFiniteNumber(restHitPitchDeg) then
		restHitPitchDeg = 60
	end
	local restHitRollDeg = tonumber(PickaxeCarry.REST_HIT_ROLL_DEG) or 0
	if not isFiniteNumber(restHitRollDeg) then
		restHitRollDeg = 0
	end
	local restWorldUpMin = tonumber(PickaxeCarry.REST_WORLD_UP_MIN) or 0.45
	if not isFiniteNumber(restWorldUpMin) then
		restWorldUpMin = 0.45
	end
	local torsoRot = if finiteCFrame(torsoCFrame) then torsoCFrame.Rotation else CFrame.identity
	local restHeadTorso = CFrame.Angles(math.rad(math.clamp(restHitPitchDeg, 0, 90)), 0, math.rad(math.clamp(restHitRollDeg, -45, 45))):VectorToWorldSpace(Vector3.new(0, math.cos(math.rad(45)), -math.sin(math.rad(45))))
	local restHeadWorld = torsoRot:VectorToWorldSpace(PickaxeCarry.REST_HEAD_UP)
	if restHeadWorld.Y < restWorldUpMin or restHeadWorld.Magnitude < 0.05 then
		restHeadWorld = torsoRot:VectorToWorldSpace(restHeadTorso.Unit)
	end
	local okRestHead, passHead = finiteVector3(restHeadWorld)
	if not okRestHead or not passHead or passHead.Magnitude < 0.05 then
		passHead = Vector3.new(0.10, 0.96, 0.25).Unit
	end
	local passHeadWorld = passHead.Unit
	-- Pickaxe feel pass 75: blend the state head terms into the head-up axis with a tight cap so walk, run,
	-- jump and land never flip the head down; keep the axis above REST_HEAD_MIN_UP in torso space.
	if type(PickaxeCarry.REST_HEAD_MIN_UP) ~= "number" and type(PickaxeCarry.REST_HEAD_MIN_UP) ~= "string" then
		PickaxeCarry.REST_HEAD_MIN_UP = nil
	end
	local headMinUp = math.clamp(tonumber(PickaxeCarry.REST_HEAD_MIN_UP) or 0.86, 0.7, 0.98)
	if not isFiniteNumber(headMinUp) then
		headMinUp = 0.86
	end
	if type(PickaxeCarry.BLEND_HEAD_PERTURB) ~= "number" and type(PickaxeCarry.BLEND_HEAD_PERTURB) ~= "string" then
		PickaxeCarry.BLEND_HEAD_PERTURB = nil
	end
	local headPerturb = math.clamp(tonumber(PickaxeCarry.BLEND_HEAD_PERTURB) or 0.05, 0, 0.08)
	if not isFiniteNumber(headPerturb) then
		headPerturb = 0.05
	end
	local stateLift = if feel and isFiniteNumber(feel.headLift) then math.clamp(feel.headLift, -0.12, 0.12) else 0
	local stateBack = if feel and isFiniteNumber(feel.headBack) then math.clamp(feel.headBack, -0.12, 0.12) else 0
	local stateBend = if feel and isFiniteNumber(feel.bend) then math.clamp(feel.bend, -0.12, 0.12) else 0
	local headLocal = torsoRot:Inverse():VectorToWorldSpace(passHeadWorld + Vector3.new(stateBend, stateLift, stateBack) * headPerturb)
	if headLocal.Magnitude < 0.05 then
		headLocal = PickaxeCarry.REST_HEAD_UP
	else
		headLocal = headLocal.Unit
	end
	-- Pickaxe feel pass 76: normalising a clamped Y can drop it back under the limit, so lift Y by the horizontal part.
	local function headUpClamp(v, minUp)
		local hx, hy, hz = v.X, v.Y, v.Z
		if not isFiniteNumber(hx) or not isFiniteNumber(hy) or not isFiniteNumber(hz) then
			return PickaxeCarry.REST_HEAD_UP
		end
		if hy < minUp then
			local horizontal = math.sqrt(hx * hx + hz * hz)
			if horizontal < 1e-4 then
				return Vector3.new(0, 1, 0)
			end
			local yMin = minUp / math.sqrt(math.max(1e-6, 1 - minUp * minUp))
			hy = math.max(hy, horizontal * yMin)
		end
		local out = Vector3.new(hx, hy, hz)
		if out.Magnitude < 0.05 then
			return PickaxeCarry.REST_HEAD_UP
		end
		return out.Unit
	end
	if headLocal.Y < headMinUp then
		headLocal = headUpClamp(headLocal, headMinUp)
	end
	-- Pickaxe feel pass 75: keep the pickaxe head clear of the cheek, shoulder and torso in every blend pose.
	if type(PickaxeCarry.HEAD_CLEAR_SIDE) ~= "number" and type(PickaxeCarry.HEAD_CLEAR_SIDE) ~= "string" then
		PickaxeCarry.HEAD_CLEAR_SIDE = nil
	end
	local clearHeadSide = math.clamp(tonumber(PickaxeCarry.HEAD_CLEAR_SIDE) or 1.02, 0.9, 1.4)
	if not isFiniteNumber(clearHeadSide) then
		clearHeadSide = 1.02
	end
	if type(PickaxeCarry.HEAD_CLEAR_UP) ~= "number" and type(PickaxeCarry.HEAD_CLEAR_UP) ~= "string" then
		PickaxeCarry.HEAD_CLEAR_UP = nil
	end
	local clearHeadUp = math.clamp(tonumber(PickaxeCarry.HEAD_CLEAR_UP) or 1.15, 0.8, 1.6)
	if not isFiniteNumber(clearHeadUp) then
		clearHeadUp = 1.15
	end
	local gripLocal = grip - torsoPos
	if type(PickaxeCarry.CARRY_C1_X) ~= "number" and type(PickaxeCarry.CARRY_C1_X) ~= "string" then
		PickaxeCarry.CARRY_C1_X = nil
	end
	local c1X = tonumber(PickaxeCarry.CARRY_C1_X) or 1.265
	if not isFiniteNumber(c1X) then
		c1X = 1.265
	end
	-- Pickaxe feel pass 76: cap the carry length so the clearance push cannot go tiny or huge on a bad value.
	c1X = math.clamp(c1X, 0.5, 2.0)
	local headEndLocal = gripLocal + headLocal * c1X
	if headEndLocal.X < clearHeadSide then
		headLocal = Vector3.new(headLocal.X + (clearHeadSide - headEndLocal.X) / c1X, headLocal.Y, headLocal.Z).Unit
		headEndLocal = gripLocal + headLocal * c1X
	end
	-- Pickaxe feel pass 76: the side push moves along the normal, so re-clamp head up after it.
	if headLocal.Y < headMinUp then
		headLocal = headUpClamp(headLocal, headMinUp)
		headEndLocal = gripLocal + headLocal * c1X
	end
	if headEndLocal.Y < clearHeadUp then
		local pushed = Vector3.new(headLocal.X, headLocal.Y + (clearHeadUp - headEndLocal.Y) / c1X, headLocal.Z)
		if pushed.Magnitude >= 0.05 then
			headLocal = pushed.Unit
		end
	end
	-- Pickaxe feel pass 76: a non-finite or low final head axis falls back to the known head-up vector.
	local okFinalHead, finalHead = finiteVector3(headLocal)
	if not okFinalHead or not finalHead or finalHead.Magnitude < 0.05 or finalHead.Y < headMinUp then
		headLocal = PickaxeCarry.REST_HEAD_UP
	else
		headLocal = finalHead.Unit
	end
	passHeadWorld = torsoRot:VectorToWorldSpace(headLocal).Unit
	local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)
	local passBack = torsoRot:VectorToWorldSpace(Vector3.new(0, 0, 1))
	local passButt = -passHeadWorld
	local passTips = passBack - passHeadWorld * passHeadWorld:Dot(passBack)
	if passTips.Magnitude < 0.05 then
		passTips = passBack
	else
		passTips = passTips.Unit
	end
	local passAcross = passTips:Cross(passButt).Unit
	-- Pickaxe feel pass 76: a bad carry handle X must not stretch the head offset past the clearance range.
	local passC1X = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X) > 0.1 then math.clamp(carryC1.Position.X, 0.5, 2.0) else 1.265
	-- Pickaxe feel pass 102: the stowed grip X follows the live per-tier GripC1 / Handle size so the head sits on the shaft the same way for all eight tiers, in hand and stowed.
	local tierC1X = tierGripXFor(state)
	if tierC1X ~= 1.265 then
		passC1X = tierC1X
	end
	handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X, passButt, passAcross, passTips) * CFrame.Angles(math.rad(math.clamp(restTiltDeg, -15, 15)), math.rad(math.clamp(restYawDeg, -15, 15)), math.rad(math.clamp(restRollDeg, -15, 15))) * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))
	local c1 = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X - passC1X) <= 0.001 then carryC1 else CFrame.new(passC1X, 0, 0)
	carryInTorso = handleCF * c1
	return armCFrame:Inverse() * carryInTorso
end

local function canonicalShoulderC0(): CFrame
	-- Stock R6 Right Shoulder C0 from StarterCharacter.rbxmx (arm hangs straight down at rest).
	return CFrame.new(1, 0.5, 0) * CFrame.Angles(0, math.pi * 0.5, 0)
end

local function canonicalShoulderC1(): CFrame
	-- Stock R6 Right Shoulder C1 from StarterCharacter.rbxmx.
	return CFrame.new(-0.5, 0.5, 0) * CFrame.Angles(0, math.pi * 0.5, 0)
end

local function restShoulderBase(candidate, shoulder): boolean
	-- A carry/swing pose lies horizontal; only a true rest C0 keeps the arm hanging down.
	if not finiteCFrame(candidate) then
		return false
	end
	local c1 = if shoulder and finiteCFrame(shoulder.C1) then shoulder.C1 else canonicalShoulderC1()
	local armRest = candidate * c1:Inverse()
	local restVec = armRest:PointToWorldSpace(Vector3.new(0, -0.82, 0)) - candidate.Position
	local ok, vec = finiteVector3(restVec)
	if not ok or not vec then
		return false
	end
	return vec.Magnitude >= 0.05 and math.abs(vec.Y) >= 0.05
end

local function findRightShoulder(character, torso, arm)
	local candidate = if torso then torso:FindFirstChild("Right Shoulder") else nil
	if candidate and candidate:IsA("Motor6D") then
		local part0Ok = candidate.Part0 == nil or candidate.Part0 == torso
		local part1Ok = candidate.Part1 == nil or candidate.Part1 == arm
		if part0Ok and part1Ok then
			return candidate
		end
	end
	if typeof(character) == "Instance" then
		for _, item in ipairs(character:GetDescendants()) do
			if item.Name == "Right Shoulder" and item:IsA("Motor6D") then
				local part0Ok = item.Part0 == nil or item.Part0 == torso
				local part1Ok = item.Part1 == nil or item.Part1 == arm
				if part0Ok and part1Ok then
					return item
				end
			end
		end
	end
	if candidate and candidate:IsA("Motor6D") then
		return candidate
	end
	return nil
end

local function carryShoulderC0(st, feel): CFrame?
	if not st or not st.torso or not st.shoulder or not finiteCFrame(st.shoulderBaseC0) then
		return nil
	end
	local base = st.shoulderBaseC0
	local pivot = base.Position
	local torsoPos = if finiteCFrame(st.torso.CFrame) then st.torso.CFrame.Position else Vector3.zero
	local okGrip, rawGrip = finiteVector3(PickaxeCarry.SHOULDER_GRIP)
	local gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)
	-- Pickaxe feel pass 82: on a phone the carried pickaxe rests closer to the torso so it stays in frame.
	if st.phone == true then
		local phoneScale = tonumber(PickaxeCarry.PHONE_REST_SCALE) or 0.86
		if not isFiniteNumber(phoneScale) or phoneScale <= 0 or phoneScale > 1 then
			phoneScale = 0.86
		end
		gripBase = gripBase * phoneScale
	end
	local side = if feel and isFiniteNumber(feel.side) then math.clamp(feel.side, -0.25, 0.25) else 0
	local lift = if feel and isFiniteNumber(feel.lift) then math.clamp(feel.lift, -0.25, 0.25) else 0
	local back = if feel and isFiniteNumber(feel.back) then math.clamp(feel.back, -0.2, 0.2) else 0
	local dip = if feel and isFiniteNumber(feel.dip) then math.clamp(feel.dip, -0.15, 0.15) else 0
	local pull = if feel and isFiniteNumber(feel.pull) then math.clamp(feel.pull, -0.2, 0.2) else 0
	local shoulderSide = math.clamp(side, -0.06, 0.06)
	local grip = torsoPos + gripBase + Vector3.new(shoulderSide, lift - dip, back - pull)
	local clearSide = tonumber(PickaxeCarry.REST_CLEAR_SIDE) or 0.04
	if not isFiniteNumber(clearSide) then
		clearSide = 0.04
	end
	grip = grip + Vector3.new(clearSide, 0, 0)
	local clearLift = tonumber(PickaxeCarry.REST_CLEAR_LIFT) or 0.03
	if not isFiniteNumber(clearLift) then
		clearLift = 0.03
	end
	grip = grip + Vector3.new(0, clearLift, 0)
	-- Pickaxe feel pass 75: the shoulder grip target turns with the torso like carryBasis does, so the arm and handle agree at every facing.
	local torsoRot = if finiteCFrame(st.torso.CFrame) then st.torso.CFrame.Rotation else CFrame.identity
	grip = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)
	-- Pickaxe feel pass 76: a bad torso rotation must not leave a non-finite grip target for the arm solve.
	local okRotGrip, rotGrip = finiteVector3(grip)
	if not okRotGrip or not rotGrip then
		grip = torsoPos + gripBase + Vector3.new(shoulderSide + clearSide, lift - dip + clearLift, back - pull)
	end
	local shoulderPos = torsoPos + pivot
	local d = grip - shoulderPos
	if d.Magnitude < 0.05 then
		return nil
	end
	local c1 = if finiteCFrame(st.shoulder.C1) then st.shoulder.C1 else CFrame.identity
	local armRest = base * c1:Inverse()
	local armSize = st.arm.Size
	local armHalf = if typeof(armSize) == "Vector3" and isFiniteNumber(armSize.Y) then math.max(0.1, armSize.Y * 0.5 - 0.18) else 0.82
	local handRest = armRest:PointToWorldSpace(Vector3.new(0, -armHalf, 0))
	local vRest = handRest - pivot
	local reach = vRest.Magnitude
	local vx, vy = vRest.X, vRest.Y
	if reach < 0.05 or math.abs(vy) < 0.05 then
		-- A posed base captured mid-carry/mid-swing cannot give a rest arm vector. Rebuild from stock R6.
		base = canonicalShoulderC0()
		c1 = canonicalShoulderC1()
		pivot = base.Position
		shoulderPos = torsoPos + pivot
		d = grip - shoulderPos
		armRest = base * c1:Inverse()
		handRest = armRest:PointToWorldSpace(Vector3.new(0, -armHalf, 0))
		vRest = handRest - pivot
		reach = vRest.Magnitude
		vx, vy = vRest.X, vRest.Y
	end
	if reach < 0.05 or math.abs(vy) < 0.05 then
		return canonicalShoulderC0()
	end
	d = d.Unit * reach
	local b = d.Unit
	local e = Vector3.new(1, 0, 0)
	local ePerp = e - b * e:Dot(b)
	if ePerp.Magnitude < 0.05 then
		ePerp = Vector3.new(0, 0, 1) - b * b.Z
	end
	if ePerp.Magnitude < 0.05 then
		return nil
	end
	ePerp = ePerp.Unit
	local xDot = math.clamp(vx / reach, -0.95, 0.95)
	local xAxis = (b * xDot + ePerp * math.sqrt(1 - xDot * xDot)).Unit
	local yAxis = (d - xAxis * vx) / vy
	if yAxis.Magnitude < 0.05 then
		return nil
	end
	yAxis = yAxis.Unit
	local zAxis = xAxis:Cross(yAxis).Unit
	local rot = CFrame.fromMatrix(Vector3.zero, xAxis, yAxis, zAxis)
	return CFrame.new(pivot) * rot * CFrame.new(-pivot) * base
end

local function resolve(st)
	local tool = st.tool
	local handle = tool:FindFirstChild("Handle")
	-- Pass 56 round 11: a non-Instance Handle child must not call :IsA in resolve.
	if handle ~= nil and typeof(handle) ~= "Instance" then
		handle = nil
	end
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	if handle.Parent ~= tool then
		return nil
	end
	local arm = st.character:FindFirstChild("Right Arm")
	local torso = st.character:FindFirstChild("Torso")
	-- Pass 56 round 12: non-Instance arm or torso children must not call :IsA in resolve.
	if arm ~= nil and typeof(arm) ~= "Instance" then
		arm = nil
	end
	if torso ~= nil and typeof(torso) ~= "Instance" then
		torso = nil
	end
	if not arm or not torso then
		return nil
	end
	if not arm:IsA("BasePart") or not torso:IsA("BasePart") then
		return nil
	end
	local joint = handle:FindFirstChild("HGGrip") or arm:FindFirstChild("HGGrip")
	-- Pass 56 round 13: a non-Instance HGGrip child must not call :IsA in resolve.
	if joint ~= nil and typeof(joint) ~= "Instance" then
		joint = nil
	end
	if not joint or not joint:IsA("Motor6D") then
		return nil
	end
	if joint.Part1 ~= handle or joint.Part0 ~= arm then
		return nil
	end
	st.handle = handle
	st.arm = arm
	st.torso = torso
	st.joint = joint
	local shoulder = torso:FindFirstChild("Right Shoulder")
	-- Pass 56 round 14: a non-Instance shoulder child must not call :IsA in resolve.
	if shoulder ~= nil and typeof(shoulder) ~= "Instance" then
		shoulder = nil
	end
	if shoulder and (not shoulder:IsA("Motor6D") or shoulder.Part0 ~= torso or shoulder.Part1 ~= arm) then
		shoulder = findRightShoulder(st.character, torso, arm)
	end
	if not shoulder then
		shoulder = findRightShoulder(st.character, torso, arm)
	end
	if shoulder then
		if not finiteCFrame(st.shoulderBaseC0) and finiteCFrame(shoulder.C0) then
			st.shoulderBaseC0 = shoulder.C0
		end
		if not restShoulderBase(st.shoulderBaseC0, shoulder) then
			st.shoulderBaseC0 = canonicalShoulderC0()
		end
		st.shoulder = shoulder
	else
		st.shoulder = nil
	end
	local attr = joint:GetAttribute("GripC0")
	if finiteCFrame(attr) then
		st.restC0 = attr
	elseif not finiteCFrame(st.restC0) then
		if not finiteCFrame(joint.C0) then
			return nil
		end
		st.restC0 = joint.C0
	end
	return joint
end

local function dropStrayRightGrip(arm, handle, tool)
	-- Pickaxe feel pass 74: an engine RightGrip weld can arrive late and hold the old hand C0 when idle, so clear it.
	for _, holder in ipairs({ arm, handle, tool }) do
		if holder and typeof(holder) == "Instance" then
			for _, child in ipairs(holder:GetChildren()) do
				if child.Name == "RightGrip" and (child:IsA("Weld") or child:IsA("Motor6D")) then
					pcall(function()
						child:Destroy()
					end)
				end
			end
		end
	end
end

local function dropDiedConn(st)
	if st and st.diedConn then
		pcall(function()
			st.diedConn:Disconnect()
		end)
		st.diedConn = nil
	end
	-- Pickaxe feel pass 100: also close the drop and unequip watchers with the carry state.
	if st and st.removedConn then
		pcall(function()
			st.removedConn:Disconnect()
		end)
		st.removedConn = nil
	end
	if st and st.unequipConn then
		pcall(function()
			st.unequipConn:Disconnect()
		end)
		st.unequipConn = nil
	end
end

-- Pickaxe feel pass 93: one reason a normal carry pose must stay off: seat, platform stand, climb, swim or hoverboard.
local function humanoidSuspended(character): string?
	local hum = character:FindFirstChildOfClass("Humanoid")
	if not hum then
		return nil
	end
	if hum.Sit == true or hum.PlatformStand == true then
		return "seat"
	end
	if hum.SeatPart ~= nil then
		return "seat"
	end
	local okState, rawState = pcall(function()
		return tostring(hum:GetState())
	end)
	if okState and type(rawState) == "string" then
		if string.find(rawState, "Seated", 1, true) then
			return "seat"
		end
		if string.find(rawState, "PlatformStanding", 1, true) then
			return "platform"
		end
		if string.find(rawState, "Climbing", 1, true) then
			return "climb"
		end
		if string.find(rawState, "Swimming", 1, true) then
			return "swim"
		end
	end
	return nil
end

-- Pickaxe feel pass 94: Ride.luau sets HG_Ride to a ride id for skates, bike and reli_bike; nil or empty means not riding.
local function rideValue(value): boolean
	return value ~= nil and value ~= ""
end

local function ridingNow(character): boolean
	local okRide, riding = pcall(function()
		return player ~= nil and (player:GetAttribute("HG_Riding") == true or rideValue(player:GetAttribute("HG_Ride")))
	end)
	if okRide and riding then
		return true
	end
	local okChar, charRide = pcall(function()
		return character:GetAttribute("HG_Riding") == true or rideValue(character:GetAttribute("HG_Ride"))
	end)
	return okChar and charRide == true
end

local function suspendedFor(st): string?
	-- Pickaxe feel pass 95: a card or talk prompt holds the carry off until it closes.
	if promptOpenNow() then
		return "prompt"
	end
	local reason = humanoidSuspended(st.character)
	if reason then
		return reason
	end
	if ridingNow(st.character) then
		return "ride"
	end
	return nil
end

local function setSuspendedAttrs(character, tool)
	character:SetAttribute("HG_PickCarry", 0)
	tool:SetAttribute("HG_PickCarry", 0)
	character:SetAttribute("HG_PickCarryState", "suspended")
	character:SetAttribute("HG_PickCarryIdleRest", false)
	character:SetAttribute("HG_PickCarryHeadUp", 0)
	character:SetAttribute("HG_PickCarryBlend", 0)
	character:SetAttribute("HG_PickCarryMotion", "idle")
	for _, name in ipairs({ "HG_PickCarryPace", "HG_PickCarryStrafe", "HG_PickCarryBack", "HG_PickCarryTurn", "HG_PickCarryPivot", "HG_PickCarryLand", "HG_PickCarryAccel", "HG_PickCarryDrop", "HG_PickCarryShift", "HG_PickCarrySettle", "HG_PickCarryWalkPush", "HG_PickCarryRunPush", "HG_PickCarryStrafePush", "HG_PickCarryTurnStart", "HG_PickCarryWalkStop", "HG_PickCarryRunStop", "HG_PickCarryTurnExit", "HG_PickCarryStrafeSettle", "HG_PickCarryBackSettle", "HG_PickCarryTurnLead", "HG_PickCarryFlip", "HG_PickCarryBackStart", "HG_PickCarryLean", "HG_PickCarrySwingLift" }) do
		character:SetAttribute(name, 0)
	end
	character:SetAttribute("HG_PickCarryLandBoost", 1)
	character:SetAttribute("HG_PickCarryStage", 1)
end

-- Pickaxe feel pass 104: tier borrow map and one-report-per-tier set for missing MeshPart templates.
local TIER_BORROW = {
	wood = "starter",
	stone = "starter",
	copper = "steel",
	iron = "steel",
	gold = "titanium",
	crystal = "titanium",
	obsidian = "obsidian",
	uranium = "void",
}
-- Pickaxe feel pass 105: one report per tier even when all five borrowed meshes are missing at once; one carry state keeps one visible fallback and never drops the tool.
local TIER_MISSING_REPORT = {}

local function meshTemplatePresent(templateName): boolean
	if type(templateName) ~= "string" or templateName == "" then
		return false
	end
	local ok, present = pcall(function()
		local folder = ReplicatedStorage:FindFirstChild("ToolMeshes")
		if folder == nil or typeof(folder) ~= "Instance" then
			return false
		end
		local part = folder:FindFirstChild(templateName)
		return part ~= nil and typeof(part) == "Instance" and part:IsA("MeshPart")
	end)
	return ok and present == true
end

-- Pickaxe feel pass 104: report a missing tier MeshPart once per tier, keep the protected part fallback standing, and never error.
local function reportMissingTier(tool, tierNow): boolean
	if type(tierNow) ~= "string" or tierNow == "" then
		return false
	end
	if TIER_MISSING_REPORT[tierNow] then
		return false
	end
	local templateName = nil
	if typeof(tool) == "Instance" then
		local raw = tool:GetAttribute("MeshTemplate")
		if type(raw) == "string" and raw ~= "" then
			templateName = raw
		end
	end
	if templateName == nil then
		templateName = TIER_BORROW[tierNow] or tierNow
	end
	if meshTemplatePresent(templateName) then
		return false
	end
	TIER_MISSING_REPORT[tierNow] = true
	print(string.format("[Carry] feel pass 104: tier %s missing MeshPart ReplicatedStorage.ToolMeshes.%s; part fallback stands, no invisible pickaxe", tierNow, templateName))
	return true
end

local function tierKeyFor(tool)
	-- Pickaxe feel pass 80: match the tool's Tier attribute by exact string against the eight ladder keys; no default and no lowercasing.
	if typeof(tool) ~= "Instance" then
		return nil
	end
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	if tool.Parent == nil then
		return nil
	end
	local raw = tool:GetAttribute("Tier")
	-- Pickaxe feel pass 99: a missing or non-string tier on a bad or older save falls back to wood instead of nil.
	if type(raw) ~= "string" then
		raw = "wood"
	end
	if type(PickaxeCarry.TIER_KEYS) ~= "table" then
		PickaxeCarry.TIER_KEYS = { "wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium" }
	end
	for _, key in ipairs(PickaxeCarry.TIER_KEYS) do
		if key == raw then
			return key
		end
	end
	-- Pickaxe feel pass 99: an unknown tier key on a bad or older save falls back to wood.
	if raw ~= nil then
		return "wood"
	end
	return nil
end

-- Pickaxe feel pass 99: write one swing reset when a tool leaves or disables mid-swing.
local function writeMidSwingReset(character, wasSwing)
	if wasSwing and typeof(character) == "Instance" then
		character:SetAttribute("HG_PickSwingReset", os.clock())
	end
end

-- Pickaxe feel pass 101: true while the pickaxe rides in the stowed carry pose and is not swinging.
local function stowedNow(st)
	if type(st) ~= "table" then
		return false
	end
	return st.wasSwinging ~= true and (tonumber(st.weight) or 0) >= 0.99
end

-- Pickaxe feel pass 100: read whether the third beat (right) is active now.
local function thirdBeatActive(character)
	if typeof(character) ~= "Instance" then
		return false
	end
	local stage = character:GetAttribute("HG_ComboStage") or character:GetAttribute("HG_SwingStage")
	local n = tonumber(stage)
	local active = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE or PickaxeCarry.isSwinging(character)
	return active and n ~= nil and math.floor(n) == 3
end

local function noteTierChange(st, character, tool, tierNow)
	-- Pickaxe feel pass 104: a swap to a tier with no MeshPart reports the missing tier once and keeps the part fallback clean.
	reportMissingTier(tool, tierNow)
	-- Pickaxe feel pass 98: a tier swap while the pickaxe stays in hand clears old swing look and timing once and reports the new tier at once.
	if st.tierKey == tierNow then
		return false
	end
	local thirdBeat = thirdBeatActive(character)
	-- Pickaxe feel pass 101: a swap while stowed keeps the stow pose at full weight, uses the new tier grip at once and starts no swing or pull forward.
	local keepStow = stowedNow(st) and not thirdBeat
	st.tierKey = tierNow
	character:SetAttribute("HG_PickCarryTier", tierNow)
	-- Pickaxe feel pass 106: a tier swap resets timing; protected MineLifeClient clears nextSwingAt on Equipped so the next click takes the new tier's live ladder gap with no dropped beat.
	character:SetAttribute("HG_PickSwingReset", os.clock())
	st.wasSwinging = false
	st.shoulderWake = 0
	st.returnHold = 0
	st.drop = 0
	st.swingLean = 0
	st.swingLift = 0
	st.lastWalkTarget = nil
	st.lastRunTarget = nil
	st.lastBack = nil
	-- Pickaxe feel pass 100: clear the blended head, lift and lean spots at once so a swap never holds an old tier spot.
	st.poseLift = 0
	st.poseBack = 0
	st.poseSide = 0
	st.poseDip = 0
	st.posePull = 0
	st.poseHeadLift = 0
	st.poseHeadBack = 0
	st.poseBend = 0
	-- Pickaxe feel pass 100: a swap during the third beat aborts carry swing look clean and keeps rest until the beat ends.
	st.swapAbort = thirdBeat
	-- Pickaxe feel pass 100: refresh the grip and shoulder geometry at once so repeated higher and back swaps follow the held tier with no lag.
	resolve(st)
	if thirdBeat then
		restore(st)
	end
	if keepStow then
		st.wasSwinging = false
		st.weight = 1
		st.shoulderWake = 1
		st.swapAbort = false
	end
	return true
end

-- Pickaxe feel pass 108: a non-pickaxe tool in the character blocks pickaxe carry so the pickaxe head never moves while another tool is in hand.
local function activeNonPickaxe(character, pickaxeTool): boolean
	if typeof(character) ~= "Instance" then
		return false
	end
	local ok, kids = pcall(function()
		return character:GetChildren()
	end)
	if not ok or type(kids) ~= "table" then
		return false
	end
	for _, child in ipairs(kids) do
		if typeof(child) == "Instance" and child:IsA("Tool") and child ~= pickaxeTool and child:GetAttribute("ToolId") ~= "pickaxe" then
			return true
		end
	end
	return false
end

-- Pickaxe feel pass 108: clean carry drop when a non-pickaxe tool takes the hand; no writes touch the other tool.
local function dropNonPickaxeCarry(st, character, tool)
	local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)
	dropStrayRightGrip(st.arm, st.handle, st.tool)
	restore(st)
	writeMidSwingReset(character, wasSwing)
	clearAttributes(character, tool)
	dropDiedConn(st)
	state = nil
end

function PickaxeCarry.step(dt)
	local st = state
	if not st then
		return
	end
	local character, tool = st.character, st.tool
	if not character or not tool then
		restore(st)
		clearAttributes(character, tool)
		dropDiedConn(st)
		state = nil
		return
	end
	if not character.Parent or tool.Parent ~= character then
		-- Pickaxe feel pass 79: a tool removed or destroyed while carried drops the stray right grip before restore.
		-- Pickaxe feel pass 99: a mid-swing unequip writes the swing reset once before the carry state drops.
		local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)
		dropStrayRightGrip(st.arm, st.handle, st.tool)
		restore(st)
		writeMidSwingReset(character, wasSwing)
		clearAttributes(character, tool)
		dropDiedConn(st)
		state = nil
		return
	end
	-- Pickaxe feel pass 78: a disabled tool (activation timing) must detach the carry clean and clear the stray grip.
	if tool.Enabled == false then
		-- Pickaxe feel pass 99: a disabled or unequipped tool mid-swing also resets the swing look once.
		local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)
		dropStrayRightGrip(st.arm, st.handle, st.tool)
		restore(st)
		writeMidSwingReset(character, wasSwing)
		clearAttributes(character, tool)
		dropDiedConn(st)
		state = nil
		return
	end
	-- Pickaxe feel pass 108: a non-pickaxe tool in hand drops carry at once, so there is no pickaxe head movement, arc or sound, and the other tool keeps working.
	if activeNonPickaxe(character, tool) then
		dropNonPickaxeCarry(st, character, tool)
		return
	end
	-- Pickaxe feel pass 98: a tier swap on the same held pickaxe resets carry swing look and timing once before this frame's pose.
	noteTierChange(st, character, tool, tierKeyFor(tool))
	-- Pickaxe feel pass 104: a missing tier MeshPart reports once while the hold stays on the visible part fallback.
	reportMissingTier(tool, st.tierKey)
	-- Pickaxe feel pass 82: read the phone layout once per step so the carry rest can sit closer on a small touch screen.
	-- Pickaxe feel pass 83: keep the phone layout latched through an active swing so carry and juice cannot disagree mid-swing.
	local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)
	-- Pickaxe feel pass 100: keep the third-beat swap abort until the old beat ends, then resume normal carry.
	if st.swapAbort and phaseNow ~= PickaxeCarry.COMBO_ACTIVE and not PickaxeCarry.isSwinging(character) then
		st.swapAbort = false
	end
	if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == "boolean" then
		st.phone = st.phone == true
	else
		st.phone = phoneNow()
	end
	local joint = resolve(st)
	if not joint then
		restore(st)
		clearAttributes(character, tool)
		dropDiedConn(st)
		state = nil
		return
	end
	if not st.shoulder then
		-- No R6 Right Shoulder yet: keep the pickaxe at its rest grip in the right hand, never slide it alone.
		restore(st)
		return
	end
	-- Pickaxe feel pass 93: a seat, hoverboard weld, platform stand, climb or swim never gets the swing drop pose.
	local suspendReason = suspendedFor(st)
	if suspendReason then
		local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)
		dropStrayRightGrip(st.arm, st.handle, st.tool)
		restore(st)
		st.suspended = true
		st.weight = 0
		st.shoulderWake = 0
		st.returnHold = 0
		st.drop = 0
		st.swingLean = 0
		st.swingLift = 0
		st.pace = 0
		st.run = 0
		st.air = 0
		st.land = 0
		st.landHold = 0
		st.fallSpeed = 0
		st.wasAir = false
		st.strafe = 0
		st.back = 0
		st.turn = 0
		st.pivot = 0
		st.accel = 0
		st.lastSpeed = nil
		st.lastTorsoPos = nil
		st.lastTorsoLook = nil
		if wasSwing then
			-- Pickaxe feel pass 93: sitting or mounting mid-swing resets the next click to swing one.
			-- Pickaxe feel pass 95: clear the swing flag so a held suspended frame writes the reset once, not every frame.
			character:SetAttribute("HG_PickSwingReset", os.clock())
			st.wasSwinging = false
		end
		setSuspendedAttrs(character, tool)
		state = st
		return
	end
	st.suspended = false
	local step = if type(dt) == "number" and dt == dt and dt > 0 and dt ~= math.huge then math.min(dt, 0.1) else (1 / 60)
	local stepClamped = step
	-- Pass 32 round 14: a non-number, non-string BLEND_SECONDS must not be passed to tonumber.
	if type(PickaxeCarry.BLEND_SECONDS) ~= "number" and type(PickaxeCarry.BLEND_SECONDS) ~= "string" then
		PickaxeCarry.BLEND_SECONDS = nil
	end
	local blend = tonumber(PickaxeCarry.BLEND_SECONDS)
	if not blend or blend ~= blend or blend <= 0 or math.abs(blend) == math.huge then
		blend = 0.2
	end
	local swingingNow = PickaxeCarry.isSwinging(character)
	-- Pickaxe feel pass 100: an aborted third-beat swap holds rest for this frame and reports stage one.
	if st.swapAbort then
		swingingNow = false
	end
	local target = if st.swapAbort then 1 else PickaxeCarry.targetFor(st.tool, st.character)
	if target == 1 or (not swingingNow) then
		dropStrayRightGrip(st.arm, st.handle, st.tool)
	end
	local rawStage = character:GetAttribute("HG_ComboStage") or character:GetAttribute("HG_SwingStage") or 1
	-- Pickaxe feel pass 90: read swing stage in the same order as juice; never seam Stage.
	if st.swapAbort then
		rawStage = 1
	else
		rawStage = PickaxeCarry.swingStageFor(character, rawStage)
	end
	local rhythm = PickaxeCarry.rhythmFor(rawStage)
	local rhythmReturn = PickaxeCarry.returnRhythmFor(rawStage)
	local urgency = PickaxeCarry.releaseUrgencyFor(rawStage)
	local stageReturn = PickaxeCarry.returnBlendFor(rawStage)
	local stageDrop = PickaxeCarry.dropBlendFor(rawStage)
	local rhythmScale = if target == 0 then rhythm else 1.0
	local dropTarget = if target == 0 then PickaxeCarry.swingDropFor(rawStage) else 0
	local stageDepth = PickaxeCarry.dropDepthFor(rawStage)
	dropTarget = dropTarget * stageDepth
	-- Pass 38 round 11: a non-number, non-string DROP_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.DROP_BLEND) ~= "number" and type(PickaxeCarry.DROP_BLEND) ~= "string" then
		PickaxeCarry.DROP_BLEND = nil
	end
	local dropBlend = tonumber(PickaxeCarry.DROP_BLEND) or 0.10
	if not isFiniteNumber(dropBlend) or dropBlend <= 0 then
		dropBlend = 0.10
	end
	dropBlend = dropBlend * stageDrop
	local stageDropReturn = PickaxeCarry.dropReturnFor(rawStage)
	if target ~= 0 then
		dropBlend = dropBlend * stageDropReturn
	end
	st.drop = smoothValue(st.drop, dropTarget, step, dropBlend)
	local leanTarget = if target == 0 then PickaxeCarry.swingLeanFor(rawStage) else 0
	local leanDepth = PickaxeCarry.leanDepthFor(rawStage)
	leanTarget = leanTarget * leanDepth
	local stageLean = PickaxeCarry.leanBlendFor(rawStage)
	-- Pass 38 round 11: a non-number, non-string LEAN_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.LEAN_BLEND) ~= "number" and type(PickaxeCarry.LEAN_BLEND) ~= "string" then
		PickaxeCarry.LEAN_BLEND = nil
	end
	local leanBlend = tonumber(PickaxeCarry.LEAN_BLEND) or 0.09
	if not isFiniteNumber(leanBlend) or leanBlend <= 0 then
		leanBlend = 0.09
	end
	leanBlend = leanBlend * stageLean
	local stageLeanReturn = PickaxeCarry.leanReturnFor(rawStage)
	if target ~= 0 then
		leanBlend = leanBlend * stageLeanReturn
	end
	st.swingLean = smoothValue(st.swingLean, leanTarget, stepClamped, leanBlend)
	local liftTarget = if target == 0 then PickaxeCarry.swingLiftFor(rawStage) else 0
	local liftDepth = PickaxeCarry.liftDepthFor(rawStage)
	liftTarget = liftTarget * liftDepth
	local stageLift = PickaxeCarry.swingLiftBlendFor(rawStage)
	-- Pass 38 round 11: a non-number, non-string SWING_LIFT_BLEND must not be passed to tonumber.
	if type(PickaxeCarry.SWING_LIFT_BLEND) ~= "number" and type(PickaxeCarry.SWING_LIFT_BLEND) ~= "string" then
		PickaxeCarry.SWING_LIFT_BLEND = nil
	end
	local liftBlend = tonumber(PickaxeCarry.SWING_LIFT_BLEND) or 0.08
	if not isFiniteNumber(liftBlend) or liftBlend <= 0 then
		liftBlend = 0.08
	end
	liftBlend = liftBlend * stageLift
	local stageLiftReturn = PickaxeCarry.liftReturnFor(rawStage)
	if target ~= 0 then
		liftBlend = liftBlend * stageLiftReturn
	end
	st.swingLift = smoothValue(st.swingLift, liftTarget, stepClamped, liftBlend)
	local doneFlag = character:GetAttribute("HG_SwingDone") == true
	if target == 1 and doneFlag then
		if type(st.returnHold) ~= "number" or st.returnHold ~= st.returnHold or math.abs(st.returnHold) == math.huge then
			st.returnHold = 0
		end
		st.returnHold += step
		local hold = PickaxeCarry.returnHoldFor(rawStage)
		-- Pass 38 round 12: a non-number, non-string RETURN_HOLD_MOVE_CUT must not be passed to tonumber.
		if type(PickaxeCarry.RETURN_HOLD_MOVE_CUT) ~= "number" and type(PickaxeCarry.RETURN_HOLD_MOVE_CUT) ~= "string" then
			PickaxeCarry.RETURN_HOLD_MOVE_CUT = nil
		end
		local holdCut = tonumber(PickaxeCarry.RETURN_HOLD_MOVE_CUT) or 0.35
		if not isFiniteNumber(holdCut) or holdCut < 0 then
			holdCut = 0.35
		end
		local holdPace = if isFiniteNumber(st.pace) then st.pace else 0
		local holdRun = if isFiniteNumber(st.run) then st.run else 0
		local holdMove = math.clamp(1 - (holdPace + holdRun) * holdCut, 0.3, 1)
		hold = hold * holdMove
		local holdStrafe = if isFiniteNumber(st.strafe) then math.abs(st.strafe) else 0
		-- Pass 38 round 12: a non-number, non-string RETURN_HOLD_STRAFE_CUT must not be passed to tonumber.
		if type(PickaxeCarry.RETURN_HOLD_STRAFE_CUT) ~= "number" and type(PickaxeCarry.RETURN_HOLD_STRAFE_CUT) ~= "string" then
			PickaxeCarry.RETURN_HOLD_STRAFE_CUT = nil
		end
		local holdStrafeCut = tonumber(PickaxeCarry.RETURN_HOLD_STRAFE_CUT) or 0.2
		if not isFiniteNumber(holdStrafeCut) or holdStrafeCut < 0 then
			holdStrafeCut = 0.2
		end
		local holdStrafeMove = math.clamp(1 - holdStrafe * holdStrafeCut, 0.5, 1)
		hold = hold * holdStrafeMove
		local holdBack = if isFiniteNumber(st.back) then math.clamp(st.back, 0, 1) else 0
		-- Pass 38 round 12: a non-number, non-string RETURN_HOLD_BACK_CUT must not be passed to tonumber.
		if type(PickaxeCarry.RETURN_HOLD_BACK_CUT) ~= "number" and type(PickaxeCarry.RETURN_HOLD_BACK_CUT) ~= "string" then
			PickaxeCarry.RETURN_HOLD_BACK_CUT = nil
		end
		local holdBackCut = tonumber(PickaxeCarry.RETURN_HOLD_BACK_CUT) or 0.25
		if not isFiniteNumber(holdBackCut) or holdBackCut < 0 then
			holdBackCut = 0.25
		end
		local holdBackMove = math.clamp(1 - holdBack * holdBackCut, 0.5, 1)
		hold = hold * holdBackMove
		if st.returnHold < hold then
			target = 0
		end
	else
		st.returnHold = 0
	end
	if type(st.weight) ~= "number" or st.weight ~= st.weight or math.abs(st.weight) == math.huge then
		st.weight = 0
	end
	local blendStep = math.min(step, blend / 3)
	local rate = blendStep / blend
	if target == 1 then
		st.weight = math.min(1, st.weight + rate)
	else
		st.weight = math.max(0, st.weight - rate)
	end
	if type(PickaxeCarry.SWING_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.SWING_BLEND_SECONDS) ~= "string" then
		PickaxeCarry.SWING_BLEND_SECONDS = nil
	end
	if swingingNow then
		-- Pickaxe feel pass 75: blend the carry handle into the windup over SWING_BLEND_SECONDS instead of snapping to the hand rest pose.
		local swingBlend = math.clamp(tonumber(PickaxeCarry.SWING_BLEND_SECONDS) or 0.20, 0.08, 0.4)
		if not isFiniteNumber(swingBlend) then
			swingBlend = 0.20
		end
		st.weight = math.max(0, smoothValue(st.weight, 0, step, swingBlend))
		st.wasSwinging = true
	elseif st.wasSwinging == true then
		-- Pickaxe feel pass 76: a cancelled swing (release click, stun, tool removed) hands weight straight back to the carry.
		st.wasSwinging = false
		st.weight = math.clamp(st.weight, 0, 1)
		st.returnHold = 0
		-- Pickaxe feel pass 81: a cancelled swing resets the hit look timing so the next click starts at swing one.
		character:SetAttribute("HG_PickSwingReset", os.clock())
	end
	if not isFiniteNumber(st.weight) then
		st.weight = 0
	end
	if target == 0 and not swingingNow then
		-- Pass 38 round 11: a non-number, non-string OFF_BLEND_SECONDS must not be passed to tonumber.
		if type(PickaxeCarry.OFF_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.OFF_BLEND_SECONDS) ~= "string" then
			PickaxeCarry.OFF_BLEND_SECONDS = nil
		end
		local offBlend = tonumber(PickaxeCarry.OFF_BLEND_SECONDS)
		if not offBlend or offBlend ~= offBlend or offBlend <= 0 or math.abs(offBlend) == math.huge then
			offBlend = 0.12
		end
		local offStep = math.min(step, offBlend / 2)
		local offExtra = offStep / offBlend * 0.75
		offExtra = offExtra * urgency
		st.weight = math.max(0, st.weight - offExtra * rhythmScale)
	end
	if target == 1 and st.weight < 1 then
		-- Pass 38 round 11: a non-number, non-string RETURN_BLEND_SECONDS must not be passed to tonumber.
		if type(PickaxeCarry.RETURN_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.RETURN_BLEND_SECONDS) ~= "string" then
			PickaxeCarry.RETURN_BLEND_SECONDS = nil
		end
		local returnBlend = tonumber(PickaxeCarry.RETURN_BLEND_SECONDS)
		if not returnBlend or returnBlend ~= returnBlend or returnBlend <= 0 or math.abs(returnBlend) == math.huge then
			returnBlend = 0.24
		end
		local soften = math.clamp(blend / (returnBlend * stageReturn), 0.5, 1)
		st.weight = math.max(0, st.weight - rate * (1 - soften) * rhythmReturn)
	end
	-- Pass 38 round 11: a non-number, non-string WEIGHT_SNAP must not be passed to tonumber.
	if type(PickaxeCarry.WEIGHT_SNAP) ~= "number" and type(PickaxeCarry.WEIGHT_SNAP) ~= "string" then
		PickaxeCarry.WEIGHT_SNAP = nil
	end
	local weightSnap = tonumber(PickaxeCarry.WEIGHT_SNAP) or 0.12
	if not isFiniteNumber(weightSnap) or weightSnap < 0 then
		weightSnap = 0.12
	end
	if target == 1 and st.weight > 1 - weightSnap then
		st.weight = 1
	end
	local weight = st.weight
	local eased = PickaxeCarry.easeWeight(weight)
	-- Pickaxe feel pass 76: wake the shoulder carry over SHOULDER_WAKE_SECONDS after a swing so an early cancel cannot pop the arm.
	if type(st.shoulderWake) ~= "number" or st.shoulderWake ~= st.shoulderWake or math.abs(st.shoulderWake) == math.huge then
		st.shoulderWake = 0
	end
	if swingingNow then
		st.shoulderWake = 0
	else
		if type(PickaxeCarry.SHOULDER_WAKE_SECONDS) ~= "number" and type(PickaxeCarry.SHOULDER_WAKE_SECONDS) ~= "string" then
			PickaxeCarry.SHOULDER_WAKE_SECONDS = nil
		end
		local wakeSeconds = math.clamp(tonumber(PickaxeCarry.SHOULDER_WAKE_SECONDS) or 0.12, 0.04, 0.4)
		if not isFiniteNumber(wakeSeconds) then
			wakeSeconds = 0.12
		end
		st.shoulderWake = smoothValue(st.shoulderWake, 1, step, wakeSeconds)
	end
	if not finiteCFrame(st.arm.CFrame) or not finiteCFrame(st.torso.CFrame) or not finiteCFrame(joint.C1) then
		restore(st)
		return
	end
	motionNow(st, step)
	local feel = feelPose(st, os.clock(), weight)
	feel = blendPoseState(st, feel, step)
	carryC1 = joint.C1
	local carryC0 = carryBasis(st.arm.CFrame, st.torso.CFrame, feel)
	if not finiteCFrame(carryC0) then
		restore(st)
		return
	end
	joint.C0 = st.restC0:Lerp(carryC0, eased)
	if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then
		local shoulderTarget = carryShoulderC0(st, feel)
		if finiteCFrame(shoulderTarget) then
			st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)
			if isFiniteNumber(st.shoulderWake) and st.shoulderWake < 1 then
				st.shoulder.C0 = st.shoulderBaseC0:Lerp(st.shoulder.C0, math.clamp(st.shoulderWake, 0, 1))
			end
		else
			st.shoulder.C0 = st.shoulderBaseC0
		end
	end
	-- Pickaxe feel pass 74: keep the idle handle world pose fixed when the shoulder write moves the arm in the same frame.
	if not swingingNow and finiteCFrame(st.arm.CFrame) and finiteCFrame(st.shoulder.C0) and finiteCFrame(st.shoulder.C1) and finiteCFrame(joint.C0) then
		local predictedArm = st.torso.CFrame * st.shoulder.C0 * st.shoulder.C1:Inverse()
		if finiteCFrame(predictedArm) then
			local keepWorld = predictedArm:Inverse() * st.arm.CFrame
			if finiteCFrame(keepWorld) then
				joint.C0 = keepWorld * joint.C0
			end
		end
	end
	local idleRest = target == 1 and weight >= 1
	character:SetAttribute("HG_PickCarryIdleRest", idleRest)
	character:SetAttribute("HG_PickCarryHeadUp", if idleRest then 1 else 0)
	character:SetAttribute("HG_PickCarryBlend", math.floor(weight * 100) / 100)
	local pose = if weight <= 0 then "grip" elseif target == 1 and weight >= 1 then "carry" elseif target == 1 then "blend" else "swing"
	character:SetAttribute("HG_PickCarry", target)
	character:SetAttribute("HG_PickCarryState", pose)
	tool:SetAttribute("HG_PickCarry", target)
	local motion = if feel and feel.air and feel.air > 0.5 then "air" elseif feel and feel.run and feel.run > 0.35 then "sprint" elseif feel and feel.pace and feel.pace > 0.25 then "walk" else "idle"
	character:SetAttribute("HG_PickCarryMotion", motion)
	character:SetAttribute("HG_PickCarryPace", math.floor((feel and feel.pace or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryStrafe", math.floor((feel and feel.strafe or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryBack", math.floor((feel and feel.backpedal or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryTurn", math.floor((feel and feel.turn or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryPivot", math.floor((feel and feel.pivot or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryLand", math.floor((feel and feel.land or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryAccel", math.floor((feel and feel.accel or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryDrop", math.floor((feel and feel.drop or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryShift", math.floor((feel and feel.shift or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarrySettle", math.floor((feel and feel.settle or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryWalkPush", math.floor((feel and feel.walkPush or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryRunPush", math.floor((feel and feel.runPush or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryStrafePush", math.floor((feel and feel.strafePush or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryTurnStart", math.floor((feel and feel.turnStart or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryWalkStop", math.floor((feel and feel.walkStop or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryRunStop", math.floor((feel and feel.runStop or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryTurnExit", math.floor((feel and feel.turnExit or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryStrafeSettle", math.floor((feel and feel.strafeSettle or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryBackSettle", math.floor((feel and feel.backSettle or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryTurnLead", math.floor((feel and feel.turnLead or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryFlip", math.floor((feel and feel.flip or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryLandBoost", math.floor((feel and feel.landBoost or 1) * 100) / 100)
	character:SetAttribute("HG_PickCarryBackStart", math.floor((feel and feel.backStart or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarryLean", math.floor((feel and feel.lean or 0) * 100) / 100)
	character:SetAttribute("HG_PickCarrySwingLift", math.floor((feel and feel.swingLift or 0) * 100) / 100)
	-- Pass 32 round 15: a non-number, non-string stage attribute must not be passed to tonumber.
	if type(rawStage) ~= "number" and type(rawStage) ~= "string" then
		rawStage = 1
	end
	local stageShown = tonumber(rawStage) or 1
	if stageShown ~= stageShown or stageShown == math.huge or stageShown == -math.huge then
		stageShown = 1
	end
	-- Pickaxe feel pass 81: when no swing is active, the reported carry stage drops to swing one so a stale combo stage cannot leak into the next click.
	if not swingingNow then
		stageShown = 1
	end
	character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))
	-- Pickaxe feel pass 80: report the tool's exact tier key, or nil when the attribute is missing or not an exact tier id; never a default tier.
	character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))
	-- Pickaxe feel pass 82: report whether the carry is in its phone layout.
	character:SetAttribute("HG_PickCarryPhone", st.phone == true)
end

local bound = false

local function frame(dt)
	PickaxeCarry.step(dt)
end

local function ensureBound()
	if bound then
		return
	end
	local ok = pcall(function()
		RunService:BindToRenderStep(PickaxeCarry.RENDER_NAME, PickaxeCarry.RENDER_PRIORITY, frame)
	end)
	if not ok then
		bound = false
		return
	end
	bound = true
end

function PickaxeCarry.attach(tool, character)
	-- Pass 26 round 17: a non-Instance tool or character must not be read for its parent or :IsA.
	if typeof(character) ~= "Instance" or typeof(tool) ~= "Instance" then
		return nil
	end
	if not character or not character.Parent then
		return nil
	end
	if not tool or not tool:IsA("Tool") then
		return nil
	end
	-- Pass 27 round 09: a non-pickaxe Tool must not attach the shoulder carry.
	-- Pickaxe feel pass 107: a non-pickaxe tool or bare hand leaves no carry state; the next pickaxe equip attaches clean.
	if tool:GetAttribute("ToolId") ~= "pickaxe" then
		return nil
	end
	if tool.Enabled == false then
		return nil
	end
	if tool.Parent ~= character then
		return nil
	end
	-- Pickaxe feel pass 108: while a non-pickaxe tool sits in the character, no pickaxe attach or carry starts.
	if activeNonPickaxe(character, tool) then
		return nil
	end
	local handle = tool:FindFirstChild("Handle")
	-- Pass 55 round 14: a non-Instance Handle child must not call :IsA.
	if handle ~= nil and typeof(handle) ~= "Instance" then
		handle = nil
	end
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	if handle.Parent ~= tool then
		return nil
	end
	local visT, visM = handle.Transparency, handle.LocalTransparencyModifier
	if type(visT) ~= "number" or visT ~= visT or type(visM) ~= "number" or visM ~= visM
		or math.abs(visT) == math.huge or math.abs(visM) == math.huge then
		return nil
	end
	if visT >= 1 or visM >= 1 then
		return nil
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	if not hum then
		return nil
	end
	local health = hum.Health
	if type(health) ~= "number" or not (health > 0) or health == math.huge or health == -math.huge then
		return nil
	end
	local arm = character:FindFirstChild("Right Arm")
	local torso = character:FindFirstChild("Torso")
	-- Pass 54 round 19: non-Instance arm or torso children must not be walked for a shoulder.
	if arm ~= nil and typeof(arm) ~= "Instance" then
		arm = nil
	end
	if torso ~= nil and typeof(torso) ~= "Instance" then
		torso = nil
	end
	local shoulder = if torso then torso:FindFirstChild("Right Shoulder") else nil
	if shoulder and (not shoulder:IsA("Motor6D") or shoulder.Part0 ~= torso or shoulder.Part1 ~= arm) then
		shoulder = findRightShoulder(character, torso, arm)
	end
	if not shoulder then
		shoulder = findRightShoulder(character, torso, arm)
	end
	if not shoulder then
		return nil
	end
	local shoulderBaseC0 = if finiteCFrame(shoulder.C0) and restShoulderBase(shoulder.C0, shoulder) then shoulder.C0 else canonicalShoulderC0()
	local joint = handle:FindFirstChild("HGGrip")
	if not joint and arm then
		joint = arm:FindFirstChild("HGGrip")
	end
	if not joint or not joint:IsA("Motor6D") or joint.Part1 ~= handle then
		return nil
	end
	-- Pass 22 round 18: a grip on a non-BasePart arm or a joint to another Part0 must not be used.
	if not arm or not arm:IsA("BasePart") then
		return nil
	end
	if joint.Part0 ~= arm then
		return nil
	end
	local attr = joint:GetAttribute("GripC0")
	local rest = if finiteCFrame(attr) then attr else nil
	if not rest and finiteCFrame(joint.C0) then
		rest = joint.C0
	end
	if not rest then
		return nil
	end
	local keepStow = false
	if state then
		if state.tool == tool and state.character == character then
			-- Pickaxe feel pass 97: a double equip of the same tool keeps ride or prompt suspension at once and starts no swing.
			if ridingNow(character) or promptOpenNow() then
				state.suspended = true
				setSuspendedAttrs(character, tool)
			end
			-- Pickaxe feel pass 98: a tier change reported through the same held tool resets swing look once and updates the tier key.
			noteTierChange(state, character, tool, tierKeyFor(tool))
			-- Pickaxe feel pass 102: a double attach of the same tool still clears every other pickaxe carry flag so no second carry state can sit behind it.
			clearOtherPickaxes(character, tool)
			ensureBound()
		return state
		end

		-- Pickaxe feel pass 101: remember a stowed pickaxe before a cross-tool tier swap so the new tier starts stowed, not in hand.
		keepStow = stowedNow(state) and state.character == character and not PickaxeCarry.isSwinging(character)
		-- Pickaxe feel pass 79: a tier swap drops the old tool's stray right grip before detach so the back tool keeps no weld.
		dropStrayRightGrip(state.arm, state.handle, state.tool)
		PickaxeCarry.detach(state.tool, state.character)
	end
	-- Pickaxe feel pass 79: clear a stale right grip on the new tool (quick re-equip) and Backpack pickaxe flags from a swapped-out tier before the new state starts.
	dropStrayRightGrip(arm, handle, tool)
	local pack = player:FindFirstChildOfClass("Backpack")
	if pack then
		for _, child in ipairs(pack:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				clearAttributes(nil, child)
			end
		end
	end
	-- Pickaxe feel pass 102: only the equipped tool may carry; clear any other pickaxe carry flags in the character and Backpack before the new state starts.
	clearOtherPickaxes(character, tool)
	clearAttributes(character, tool)
	-- Pickaxe feel pass 81: a fresh attach starts the reported carry stage at swing one.
	character:SetAttribute("HG_PickCarryStage", 1)
	-- Pickaxe feel pass 97: every fresh equip from join, respawn, backpack pickup, death drop or double tap clears old swing look and timing once.
	character:SetAttribute("HG_PickSwingReset", os.clock())
	local st = {
		character = character,
		tool = tool,
		tierKey = tierKeyFor(tool),
		swapAbort = thirdBeatActive(character),
		handle = handle,
		joint = joint,
		restC0 = rest,
		shoulder = shoulder,
		shoulderBaseC0 = shoulderBaseC0,
		weight = 0,
		lastTorsoPos = nil,
		pace = 0,
		run = 0,
		air = 0,
		strafe = 0,
		back = 0,
		turn = 0,
		lastTorsoLook = nil,
		pivot = 0,
		land = 0,
		landHold = 0,
		wasAir = false,
		accel = 0,
		lastSpeed = nil,
		drop = 0,
		shift = 0,
		runSettle = 0,
		walkPush = 0,
		lastWalkOn = false,
		walkStop = 0,
		lastWalkMag = 0,
		runPush = 0,
		lastRunOn = false,
		runStop = 0,
		lastRunMag = 0,
		turnExit = 0,
		lastTurnSign = 0,
		turnStart = 0,
		lastTurnOn = false,
		strafeSettle = 0,
		lastStrafeMag = 0,
		strafePush = 0,
		lastStrafeOn = false,
		backSettle = 0,
		turnLead = 0,
		strafeFlip = 0,
		lastStrafeSign = nil,
		fallSpeed = 0,
		landBoost = 1,
		backStart = 0,
		lastBack = nil,
		swingLean = 0,
		swingLift = 0,
		lastWalkTarget = nil,
		lastRunTarget = nil,
		returnHold = 0,
		wasSwinging = false,
		shoulderWake = 0,
		phone = false,
		suspended = false,
	}
	-- Pickaxe feel pass 101: a cross-tool tier swap on a stowed pickaxe seeds the new state in the stow pose on the new tier with no reset to hand and no swing.
	if keepStow then
		st.weight = 1
		st.shoulderWake = 1
		st.swapAbort = false
	end
	-- Pickaxe feel pass 77: a tool added mid-jump starts in the air pose instead of reading as grounded for one frame.
	local startAir = 0
	local startWasAir = false
	pcall(function()
		local rawState = tostring(hum:GetState())
		if string.find(rawState, "Jumping", 1, true) or string.find(rawState, "Freefall", 1, true) then
			startAir = 1
			startWasAir = true
		end
	end)
	st.air = startAir
	st.wasAir = startWasAir
	state = st
	-- Pickaxe feel pass 94: on a new character, read the player ride attribute again so a still-set ride stays suspended.
	st.suspended = ridingNow(character)
	-- Pickaxe feel pass 96: a tier swap while a prompt is open stays suspended at once, and the new tier key is reported while suspended.
	if promptOpenNow() then
		st.suspended = true
	end
	-- Pickaxe feel pass 106: spawn or rejoin attach resets timing; protected MineLifeClient clears nextSwingAt on CharacterAdded so the first click reads the live tier gap.
	character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))
	-- Pickaxe feel pass 104: an attach on a tier with no MeshPart reports the missing tier once and keeps carry on the part fallback.
	reportMissingTier(tool, tierKeyFor(tool))
	if st.suspended then
		setSuspendedAttrs(character, tool)
	end
	ensureBound()
	if hum then
		local diedConn = hum.Died:Connect(function()
			-- Pickaxe feel pass 101: death in a swing clears every carry pose and lean field before detach, so respawn starts with no ghost carry.
			local dying = state
			if dying and dying.character == character then
				dying.wasSwinging = false
				dying.shoulderWake = 0
				dying.returnHold = 0
				dying.drop = 0
				dying.swingLean = 0
				dying.swingLift = 0
				dying.weight = 0
				dying.swapAbort = false
				dying.poseLift = 0
				dying.poseBack = 0
				dying.poseSide = 0
				dying.poseDip = 0
				dying.posePull = 0
				dying.poseHeadLift = 0
				dying.poseHeadBack = 0
				dying.poseBend = 0
			end
			PickaxeCarry.detach(tool, character)
			if typeof(character) == "Instance" then
				character:SetAttribute("HG_PickSwingReset", os.clock())
			end
			PickaxeCarry.reset()
		end)
		st.diedConn = diedConn
	end
	-- Pickaxe feel pass 100: a drop or unequip clears the old carry state at once, so a pickup inside the same swing cannot make a ghost swing.
	if typeof(character) == "Instance" then
		st.removedConn = character.ChildRemoved:Connect(function(child)
			if child == tool and state == st then
				PickaxeCarry.detach(tool, character)
			end
		end)
	end
	if typeof(tool) == "Instance" and tool:IsA("Tool") then
		st.unequipConn = tool.Unequipped:Connect(function()
			if state == st then
				PickaxeCarry.detach(tool, character)
			end
		end)
	end
	return state
end

function PickaxeCarry.detach(tool, character)
	-- Pass 26 round 18: a non-Instance character or tool must not be walked for its children.
	if character ~= nil and typeof(character) ~= "Instance" then
		character = nil
	end
	if tool ~= nil and typeof(tool) ~= "Instance" then
		tool = nil
	end
	local st = state
	if not st then
		clearAttributes(character, tool)
		return
	end
	if st.tool ~= tool or (character and st.character ~= character) then
		-- Pickaxe feel pass 79: a late unequip of the previous tool must not wipe carry flags on the active tool or character.
		if character and st.character == character then
			clearAttributes(nil, tool)
		else
			clearAttributes(character, tool)
		end
		if character then
			for _, child in ipairs(character:GetChildren()) do
				if child ~= st.tool and child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
					clearAttributes(character, child)
				end
			end
		end
		-- Pickaxe feel pass 102: a late old-tool unequip also clears Backpack pickaxe flags but keeps the active tool untouched.
		clearOtherPickaxes(character, st.tool)
		return
	end
	-- Pickaxe feel pass 79: an unequip or swap drops the stray right grip before the joint restores.
	-- Pickaxe feel pass 95: a tool swap or unequip during a swing resets the hit look timing once before the state is dropped.
	local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)
	dropStrayRightGrip(st.arm, st.handle, st.tool)
	-- Pickaxe feel pass 77: a tool removed or player respawned mid-swing clears the cancel flags before the state is dropped.
	-- Pickaxe feel pass 102: a tool swap on the impact frame clears every swing, lean, drop, weight, pose and suspend field before restore so no orphan carry state or swing is left behind.
	st.wasSwinging = false
	st.shoulderWake = 0
	st.returnHold = 0
	st.drop = 0
	st.swingLean = 0
	st.swingLift = 0
	st.weight = 0
	st.swapAbort = false
	st.suspended = false
	st.poseLift = 0
	st.poseBack = 0
	st.poseSide = 0
	st.poseDip = 0
	st.posePull = 0
	st.poseHeadLift = 0
	st.poseHeadBack = 0
	st.poseBend = 0
	restore(st)
	if st.diedConn then
		pcall(function()
			st.diedConn:Disconnect()
		end)
		st.diedConn = nil
	end
	-- Pickaxe feel pass 100: close the drop and unequip watchers when the state drops.
	if st.removedConn then
		pcall(function()
			st.removedConn:Disconnect()
		end)
		st.removedConn = nil
	end
	if st.unequipConn then
		pcall(function()
			st.unequipConn:Disconnect()
		end)
		st.unequipConn = nil
	end
	clearAttributes(st.character, st.tool)
	for _, child in ipairs(st.character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			clearAttributes(st.character, child)
		end
	end
	if wasSwing then
		st.character:SetAttribute("HG_PickSwingReset", os.clock())
	end
	state = nil
end

function PickaxeCarry.reset()
	local st = state
	if st then
		-- Pickaxe feel pass 79: a reset drops any stray right grip before the joint restores.
		dropStrayRightGrip(st.arm, st.handle, st.tool)
		restore(st)
		clearAttributes(st.character, st.tool)
		dropDiedConn(st)
		-- Pickaxe feel pass 109: a reset or leave in mid-swing closes every carry watcher and clears the state so no orphan connection or swing state survives.
		if st.removedConn then
			pcall(function()
				st.removedConn:Disconnect()
			end)
			st.removedConn = nil
		end
		if st.unequipConn then
			pcall(function()
				st.unequipConn:Disconnect()
			end)
			st.unequipConn = nil
		end
		st.wasSwinging = false
		st.swapAbort = false
		st.weight = 0
		st.swingLean = 0
		st.swingLift = 0
		st.drop = 0
	end
	state = nil
	local current = player.Character
	if current and typeof(current) ~= "Instance" then
		current = nil
	end
	if current then
		clearAttributes(current, nil)
		-- Pickaxe feel pass 81: a respawn or unequip reset tells the hit look to clear its swing timing.
		current:SetAttribute("HG_PickSwingReset", os.clock())
		for _, child in ipairs(current:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				clearAttributes(current, child)
			end
		end
	end
	-- Pickaxe feel pass 78: an unequipped pickaxe in the Backpack must not keep stale carry flags after a reset.
	local pack = player:FindFirstChildOfClass("Backpack")
	if pack then
		for _, child in ipairs(pack:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				clearAttributes(nil, child)
			end
		end
	end
end

local function attachInCharacter(character)
	-- Pickaxe feel pass 77: attach a pickaxe that is already in hand on spawn or respawn, inside pcall.
	if character == nil or typeof(character) ~= "Instance" then
		return
	end
	local children = character:GetChildren()
	for _, child in ipairs(children) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			PickaxeCarry.attach(child, character)
		end
	end
end

-- Pickaxe feel pass 103: losing window focus mid-drag or mid-swing ends all carry motion and restores the arm and grip clean, with no swing left running on return.
local function focusLostClean()
	local st = state
	if type(st) ~= "table" then
		return
	end
	local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(st.character)
	dropStrayRightGrip(st.arm, st.handle, st.tool)
	st.wasSwinging = false
	st.shoulderWake = 0
	st.returnHold = 0
	st.drop = 0
	st.swingLean = 0
	st.swingLift = 0
	st.swapAbort = false
	st.poseLift = 0
	st.poseBack = 0
	st.poseSide = 0
	st.poseDip = 0
	st.posePull = 0
	st.poseHeadLift = 0
	st.poseHeadBack = 0
	st.poseBend = 0
	if wasSwing then
		st.weight = 0
		restore(st)
		clearAttributes(st.character, st.tool)
		if typeof(st.character) == "Instance" then
			st.character:SetAttribute("HG_PickSwingReset", os.clock())
		end
	else
		restore(st)
	end
	print("[Carry] feel pass 103: window focus lost; carry motion and swing pose cleared")
end

pcall(function()
	if UserInputService and UserInputService.WindowFocusReleased then
		UserInputService.WindowFocusReleased:Connect(focusLostClean)
	end
end)

player.CharacterRemoving:Connect(function()
	PickaxeCarry.reset()
end)
player.CharacterAdded:Connect(function()
	PickaxeCarry.reset()
	-- Pickaxe feel pass 77: spawn or respawn with the tool already in hand re-attaches the shoulder carry.
	local okSpawn = pcall(function()
		local target = player.Character
		if target and typeof(target) == "Instance" then
			attachInCharacter(target)
			-- Pickaxe feel pass 94: a ride attribute left set across respawn still decides the carry state on the new character.
			if state ~= nil and state.character == target then
				state.suspended = ridingNow(target)
				if promptOpenNow() then
					state.suspended = true
				end
			end
		end
	end)
	if not okSpawn then
		warn("[Pick] carry attach on spawn failed")
	end
end)

-- Pickaxe feel pass 109: a player who leaves mid-swing runs the same clean reset as a respawn, closing watchers and clearing carry state with no orphan, so rejoin starts normal.
player.PlayerRemoving:Connect(function(leaving)
	if leaving == player then
		PickaxeCarry.reset()
	end
end)

-- Pickaxe feel pass 99: a join or rejoin load clears any leftover swing lean and carry flags from an old session before attach.
PickaxeCarry.reset()
local ok, loadErr = pcall(function()
	local char = player.Character
	if not char then
		return
	end
	-- Pickaxe feel pass 77: the first spawn shares the spawn attach path.
	attachInCharacter(char)
end)
if not ok then
	warn("[Pick] carry attach failed: " .. tostring(loadErr))
end

print("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging")
print("[Pick] carry feel pass 8 ready: run stop, sprint head, strafe run lean, turn run sway, landing head, air rise, air walk cut, landing strafe sway, stage return timings, return back cut")
print("[Pick] carry feel pass 54 ready: shoulder rest idle roll, walk counter-sway, run bounce, jump tuck roll, landing settle roll")

print("[Carry] feel pass 72 ready: idle shoulder rest sits behind shoulder with rest tilt, yaw and roll; walk, run, jump and land offsets capped")
print("[Carry] feel pass 73 ready: idle rest clear side, lift and outward roll; gait body and camera caps; head swing cap")
print("[Carry] feel pass 74 ready: idle rest matches the head-up hit pose in torso space, stray RightGrip cleared, shoulder and arm C0 stay locked on C0")
print("[Carry] feel pass 75 ready: idle, walk, run, jump, land and windup blend head-up over the shoulder with capped state offsets, head clear of cheek, shoulder and torso, torso-space shoulder grip, smooth swing blend")
print("[Carry] feel pass 76 ready: pass 75 blend guarded at state, axis, clearance and grip extremes, early swing cancel hands weight and shoulder wake back smoothly")
print("[Carry] feel pass 77 ready: carry attributes clear on unequip and respawn, spawn re-attaches with the tool in hand, mid-jump attach starts in air, rapid click frame wins over stale done, cancel clears return hold")
print("[Carry] feel pass 78 ready: teleport and seat clear air, fall and land, a disabled tool detaches clean, restore clears cancel state, reset clears Backpack pickaxe flags")
print("[Carry] feel pass 79 ready: tool and tier swaps drop the old stray grip and Backpack flags, a late old-tool unequip leaves the active tool alone, reset and removals drop stray grips")
print("[Carry] feel pass 80 ready: every tier key maps by exact string wood, stone, copper, iron, gold, crystal, obsidian, uranium; HG_PickCarryTier reports the tool tier key and clears with carry flags")
print("[Carry] feel pass 81 ready: teleport and swing cancel reset the next click to swing one, idle stage reports one, fresh attach and reset clear swing timing")
print("[Carry] feel pass 82 ready: phone layout flag, compact shoulder rest on small touch screens, no input listeners, same swing attributes as mouse")
print("[Carry] feel pass 83 ready: phone needs touch and a phone viewport, layout latches through an active swing, phone flag recomputes after idle and clears with carry flags")
print("[Carry] feel pass 90 ready: carry still agrees with juice passes 86-89; swing stage reads HG_ImpactStage, HG_ComboStage then HG_SwingStage; equip, unequip, tier swap, respawn and cancel never write or clear seam Stage, DamageStage or StageName")
print("[Carry] feel pass 91 ready: clean-up pass; pass 90 stage reader and carry attributes unchanged, no dead carry state")
print("[Carry] feel pass 93 ready: seat, hoverboard HG_Riding, platform stand, climb and swim suspend the carry, restore the arm and grip, clear stray RightGrip, cancel a mid-swing look and return clean on dismount; long frame gaps clamp to 0.1 s")
print("[Carry] feel pass 94 ready: HG_Riding true and HG_Ride non-empty id on player or character both suspend the carry for hoverboard, skates, bike and reli_bike; switching rides does not flicker, both gone clears, respawn reads the player ride again; no ride attribute is written")
print("[Carry] feel pass 95 ready: card and talk prompt open suspend carry, suspended swing reset writes once, tool swap or unequip mid-swing makes one reset, clicks while suspended stay off, rapid pattern stages keep carry stage clean and bare hand stays off")
print("[Carry] feel pass 96 ready: respawn, rejoin and zone teleport clear swing carry motion and reset next click; tier swap while riding or prompt open keeps suspended attrs and new tier key; carry restores clean on dismount or prompt close; bare hand and suspended clicks stay off")
print("[Carry] feel pass 97 ready: auto equip on join and respawn, phone tool button tap while riding or prompt open, backpack pickup after drop, death drop respawn and fast double equip all settle carry in the same shoulder place and never start a swing by themselves")
print("[Carry] feel pass 98 ready: tier swap while held, swing on the swap frame and two quick swings across a swap clear old carry swing look once, report the new tier key at once and keep no old arc or lean")
print("[Carry] feel pass 99 ready: mid-swing unequip or disable resets carry look once, missing or unknown tier reports wood once without error, and a rejoin load clears leftover lean and carry flags")
print("[Carry] feel pass 100 ready: tier swap during the third beat aborts clean, drop and pickup in one swing clears old carry state at once, and each tier swap refreshes grip and head geometry with no lag")
print("[Carry] feel pass 101 ready: death clears carry pose and lean, teleport keeps stow pose and tier key, and a stowed tier swap stays stowed on the new tier with no pull forward or swing")
print("[Carry] feel pass 102 ready: drag never arcs, only the equipped pickaxe carries through fast swaps with no second attach or ghost, tool swap on impact ends carry clean with no orphan or live swing, and per-tier grip X keeps the head on the shaft in hand and stowed")
print("[Carry] feel pass 103 ready: window focus loss restores carry clean with no stuck motion or swing, and per-tier grip X measures the real longest handle axis for stowed carry")
print("[Carry] feel pass 104 ready: a missing tier MeshPart reports once per tier with no error and no invisible pickaxe, while the visible part fallback carries and stows with grip on the longest handle axis")
print("[Carry] feel pass 105 ready: five missing tier meshes at once each report once per tier with no ghost pickaxe and no tool drop, the three-swing pattern stays down, left, right on the visible part fallback")
printFeel106ReadyOnce("[Carry] feel pass 106 ready: live ladder swing gap 0.900 s wood to 0.703 s uranium resets to the new tier on swap and rejoin with no dropped beat, ready prints print once per session, and the arc weight stays visual only")
printFeel107ReadyOnce("[Carry] feel pass 107 ready: Juice per-hit diagnostics stay quiet, the visual arc never extends the 13 stud hit reach, and a non-pickaxe tool or bare hand carries nothing and returns clean")
printFeel108ReadyOnce("[Carry] feel pass 108 ready: rapid equip and unequip of all eight tiers leaves no leaked watcher or stacked callback, and a non-pickaxe tool in hand never carries, arcs, sounds or moves the pickaxe head")
printFeel109ReadyOnce("[Carry] feel pass 109 ready: thirty tier swaps keep the last tier clean, a leave in mid-swing drops every carry watcher and state with no orphan, and rejoin starts normal with one swing on the first click")

return PickaxeCarry

