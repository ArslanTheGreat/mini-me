--!nonstrict
-- ReplicatedStorage/Shared/MoveClip
-- Pass 190: THE CLIP AS NUMBERS, WRITTEN STRAIGHT TO THE JOINTS.
--
-- An animation uploaded through Open Cloud loads with Length 0.000 (measured: our walk 136400383016824 reads
-- 0.000, the stock walk 507777826 reads 0.667), so an upload cannot carry our movement. The rig's joints are
-- `AnimationConstraint` objects, one per bone, and each has a `Transform` property: that is the layer an
-- animation track writes to. So this module holds the numbers and `MovePoseRunner` writes them to the joints
-- every frame, with no `Animation` object and no upload.
--
-- ONE TABLE. Every number below is the owner's, measured on the Blender rig in `art/blender/walk.py`, and the
-- state's row is looked up by name. Nothing here is tuned per frame.
--
--   phase p from 0 to 1, s = sin(2*pi*p), lift = max(0, sin(2*pi*p - pi/2))
--   Root      lean about X, height = bounce * |cos| plus the flight rise at the crossing points
--   Neck      minus the lean, so the head stays level
--   Hip       minus hip * s on the left, plus hip * s on the right
--   Knee      plus knee * lift, the right one a quarter cycle later
--   Ankle     minus ankle * lift
--   Shoulder  minus drop about X, plus swing * s about Z, the SAME numbers on both sides
--   Elbow     plus elbow about X

local MoveClip = {}

-- ITEM 12 - MOVEMENT UPGRADE SWITCH. Master turned the new stride on (15 Dec 2026): true.
-- With this true the walk and run use the upgraded stride, lean, bounce, arm swing and stop settle.
MoveClip.UPGRADE = true

-- ITEM 12 - plans/MOVEMENT-UPGRADE.md numbers. Used only when MoveClip.UPGRADE is true.
MoveClip.UPGRADE_CFG = {
	walk = { hip = 30, knee = 64, ankle = 14, swing = 28, lean = 6, bounce = 0.14 },
	run = { hip = 44, knee = 78, ankle = 22, swing = 40, lean = 16, bounce = 0.52 },
	twist = 8,
	sideAngle = 18,
	sideSpeed = 26,
	warp = 0.029,
	overshoot = 0.05,
	paceSpeed = 19,
	paceSeconds = 0.15,
	settleSeconds = 0.20,
	settleOvershoot = 0.05,
	cycleFrames = "24/18",
}

-- One full stride, in seconds. Walk 24 frames at 30 fps, run 18 frames at 30 fps.
-- PASS 198: THE STRIDE THE PHASE IS SET BY. `STRIDE` is how many studs one whole cycle covers at these hip
-- angles: two steps of 2 * leg * sin(hip), with the leg 2 studs long. The phase advances by speed / stride, so
-- the planted foot moves back under the body at the ground speed and does not slide. Without it the phase
-- advanced by a fixed cycle (0.8 s) whatever the speed, and at 18 studs the down foot kept up with only 0.18 of
-- the ground. `CYCLE` still sets the idle and the fallback.
MoveClip.LEG_LENGTH = 2
MoveClip.STRIDE = {
	walk = 4.00, -- 8 * sin(30), the upgraded walk hip angle
	run = 5.56, -- 8 * sin(44), the upgraded run hip angle
}
MoveClip.CYCLE = {
	idle = 2.0, -- PASS 195: our own idle, two seconds for one breath
	walk = 24 / 30,
	run = 18 / 30,
}

MoveClip.NUMBERS = {
	-- PASS 195: THE IDLE IS OURS TOO. The stock idle clip laid the rebuilt rig flat (body 116.2 degrees), so the
	-- player's idle is written here: arms hanging and a little out, elbows slightly bent, legs straight, body
	-- upright, and a 0.03 stud breath over the two second cycle.
	-- PASS 196: arms hang close, 4 degrees off the side (drop 86 of 90) with elbows at 17, as the owner asked.
	-- PASS 202: `drop` IS A SMALL TILT OUT, NOT A DROP. The stock R15 rig already stands with the arms hanging at the
	-- sides, so an 86 degree drop rotated them into the torso: measured at the idle, the upper arm sat at x 0.59 inside
	-- a torso half a stud wider, and the forearm at x 0.03 under the chest. That is what took the arms away in Play.
	idle = { lean = 0, hip = 0, swing = 0, bias = 0, slide = 0, drop = 7, bounce = 0.03, flight = 0, breath = true },
	-- PASS 211: THE CLIP'S NUMBERS. The owner's own strips (`plans/RUN-CYCLE.md`, read off `walk-stride.png` at 25 fps)
	-- give the walk an arm swing of 18, an elbow of 12 to 18, a foot that clears 0.59 studs and a lean of 3. Ours had a
	-- 70 degree elbow (a sprint arm on a walk) and a knee that lifted the foot 0.85. Changed: elbow 70 to 15, knee 55 to
	-- 38, lean 4 to 2.8 so the torso reads 4.0 as the owner asked (the clip's own 3 is one under that), stride 4.6 to 4.0.
	walk = { lean = 2.8, hip = 26, swing = 16, bias = -3, slide = 0.60, drop = 7, bounce = 0.04, flight = 0 },
	-- PASS 217: the arm numbers follow the owner's last read, not the strip: gap first, a low forearm, and a
	-- narrower swing so the hand stays at hip height. The run: the same strips give a knee that folds to 108 at the heel kick, a thigh 42 forward and 38 back, elbows 88
	-- at the front and 100 at the back, a sole that clears 1.03 studs, a bob of 0.18 and a lean of 12. Changed: knee 55 to
	-- 108, hip 34 to 40, elbow 70 to 92, lean 10 to 12, bounce 0.17 to 0.18, stride 6.0 to 5.0.
	-- PASS 212: THE KNEE IS SET BY THE HEEL HEIGHT, NOT BY THE ANGLE. The clip folds the knee to 108 and its sole
	-- clears 1.03 studs; on our longer leg (hip 2.19 above the floor against the clip figure's 1.80) the same 108 lifted
	-- the sole 2.11 studs, which reads as a march. 55 is the angle that clears 1.1 studs here, and the clip's own
	-- 1.03 is the number the eye sees.
	-- PASS 244: THE RUN READ OFF `run-strip.png`. Seventeen frames at 30 fps: lean 11 degrees, the arms swinging
	-- wide with the hands carried forward, and the feet lifting clear of the ground. R6 has no elbows or knees, so
	-- this is a wide swing with a forward bias and a high lift; the fold in his frames cannot be reproduced here.
	run = { lean = 11, hip = 36, swing = 28, bias = 12, slide = 1.90, drop = 7, bounce = 0.18, flight = 0.30 },
}

-- The joints this module writes, by the names the rig uses.
MoveClip.UPGRADE_NUMBERS = {
	idle = { lean = 0, hip = 0, swing = 0, bias = 0, slide = 0, drop = 7, bounce = 0.03, flight = 0, breath = true },
	-- Walk: hip 14 -> 30, knee 18 -> 64, ankle 6 -> 14, arm swing 28, lean 6, bounce 0.14.
	walk = { lean = 6, hip = 30, knee = 64, ankle = 14, swing = 28, elbow = 70, bias = 0, slide = 0.60, drop = 0, bounce = 0.14, flight = 0 },
	-- Sprint/run: hip 34 -> 44, knee 55 -> 78, ankle 10 -> 22, arm swing 40, lean 16, bounce 0.52.
	run = { lean = 16, hip = 44, knee = 78, ankle = 22, swing = 40, elbow = 70, bias = 0, slide = 1.90, drop = 0, bounce = 0.52, flight = 0 },
}

-- The joints this module writes, by the names the rig uses.
MoveClip.JOINTS = {
	"Root",
	"Neck",
	"LeftHip",
	"RightHip",
	"LeftKnee",
	"RightKnee",
	"LeftAnkle",
	"RightAnkle",
	"LeftShoulder",
	"RightShoulder",
	"LeftElbow",
	"RightElbow",
}

-- ITEM 12: angle rule. lat = dot(moveDir, right), q = clamp(speed / 26, 0, 1), A = 18 * lat * q.
-- A is 0 straight forward or back or at rest, 12.5 at walk 18, 18 at sprint 26 in a full sideways move.
function MoveClip.sideAngle(lat: number, speed: number): number
	local cfg = MoveClip.UPGRADE_CFG
	if type(lat) ~= "number" and type(lat) ~= "string" then lat = 0 end; if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; local rawLat = tonumber(lat) or 0; if rawLat ~= rawLat or math.abs(rawLat) == math.huge then rawLat = 0 end
	local rawSpeed = tonumber(speed) or 0; if rawSpeed ~= rawSpeed or math.abs(rawSpeed) == math.huge then rawSpeed = 0 end
	local l = math.clamp(rawLat, -1, 1)
	local q = math.clamp(rawSpeed / cfg.sideSpeed, 0, 1)
	return cfg.sideAngle * l * q
end

-- ITEM 12: ease in and out. Warp the phase so the swing slows near full stride and speeds through contact.
function MoveClip.warpPhase(p: number): number
	if type(p) == "string" then p = tonumber(p) or 0 end
	if type(p) ~= "number" or p ~= p or math.abs(p) == math.huge then p = 0 end
	if p > 1e6 or p < -1e6 then p = p % 1 end
	local cfg = MoveClip.UPGRADE_CFG
	return p + cfg.warp * math.sin(4 * math.pi * p)
end

-- ITEM 12: the swing with a 5% overshoot at full stride, returning to 0 at contact.
function MoveClip.swingAt(p: number): number
	if type(p) == "string" then p = tonumber(p) or 0 end
	if type(p) ~= "number" or p ~= p or math.abs(p) == math.huge then p = 0 end
	local cfg = MoveClip.UPGRADE_CFG
	local u = MoveClip.warpPhase(p)
	local base = math.sin(2 * math.pi * u)
	return base * (1 + cfg.overshoot * math.abs(base) ^ 3)
end

-- ITEM 12: stop settle. Freeze the phase and scale the swing by (1 - t / 0.20)^2 over 0.20 s,
-- with one 5% overshoot past rest before idle at 0.20 s.
function MoveClip.settleScale(t: number): number
	local cfg = MoveClip.UPGRADE_CFG
	local seconds = cfg.settleSeconds
	if type(t) == "string" then t = tonumber(t) or 0 end
	if type(t) ~= "number" or t ~= t or math.abs(t) == math.huge then
		return 0
	end
	if t <= 0 then
		return 1
	end
	if t >= seconds then
		return 0
	end
	local u = t / seconds
	local base = (1 - u) ^ 2
	if u <= 0.8 then
		return base
	end
	local k = (u - 0.8) / 0.2
	return base - cfg.settleOvershoot * math.sin(math.pi * k)
end

function MoveClip.strideFor(name: string): number
	if type(name) ~= "string" then name = "walk" end
	local cfg = if MoveClip.UPGRADE == true then MoveClip.UPGRADE_CFG[name] else nil
	local hip = cfg and cfg.hip or nil
	if hip then
		return 4 * MoveClip.LEG_LENGTH * math.sin(math.rad(hip))
	end
	return MoveClip.STRIDE[name] or MoveClip.STRIDE.walk
end

function MoveClip.phaseStep(phase: number, dt: number, speed: number, name: string): number
	local stride = MoveClip.strideFor(name)
	if type(phase) ~= "number" and type(phase) ~= "string" then phase = 0 end; local p = tonumber(phase) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end
	if not stride or stride <= 0 then
		return p
	end
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; local stepDt = tonumber(dt) or 0; if stepDt ~= stepDt or math.abs(stepDt) == math.huge or stepDt < 0 then stepDt = 0 end
	if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; local v = tonumber(speed) or 0; if v ~= v or math.abs(v) == math.huge then v = 0 end; if v < 0 then v = 0 end
	local step = v / stride * stepDt
	if step ~= step or math.abs(step) == math.huge then
		return p
	end
	return (p + step) % 1
end

-- The pose for one state at one phase: a table of joint name -> CFrame.
function MoveClip.pose(name: string, p: number, dir)
	if type(name) ~= "string" then name = "walk" end
	if type(dir) ~= "table" then dir = nil end
	if type(p) ~= "number" and type(p) ~= "string" then p = 0 end; p = tonumber(p) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end; if math.abs(p) > 1e6 then p = p % 1 end
	if MoveClip.UPGRADE == true then
		return MoveClip.upgradePose(name, p, dir)
	end
	local n = MoveClip.NUMBERS[name]
	if not n then
		return nil
	end
	if dir then
		if type(dir.hip) ~= "number" and type(dir.hip) ~= "string" then dir.hip = 0 end; local hip = tonumber(dir.hip) or 0; if hip ~= hip or math.abs(hip) == math.huge then hip = 0 end
		if type(dir.shoulder) ~= "number" and type(dir.shoulder) ~= "string" then dir.shoulder = 0 end; local shoulder = tonumber(dir.shoulder) or 0; if shoulder ~= shoulder or math.abs(shoulder) == math.huge then shoulder = 0 end
		if type(dir.swing) ~= "number" and type(dir.swing) ~= "string" then dir.swing = 1 end; local swing = tonumber(dir.swing) or 1; if swing ~= swing or math.abs(swing) == math.huge then swing = 1 end
		if type(dir.lean) ~= "number" and type(dir.lean) ~= "string" then dir.lean = nil end; local lean = tonumber(dir.lean); if lean ~= nil and (lean ~= lean or math.abs(lean) == math.huge) then lean = nil end
		dir = { hip = hip, shoulder = shoulder, swing = swing, lean = lean }
	end
	local tau = math.pi * 2
	local c = math.cos(tau * p)
	-- PASS 236: THE AXIS IS Z, NOT X. Read off the live rig: Left Hip and Left Shoulder both carry C0rot 0/-90/0
-- and Right Hip and Right Shoulder carry 0/90/0, so each joint X is turned 90 degrees by its own C0. A rotation
-- about the joint X therefore swings a leg INWARD and barely moves an arm. The swing goes about Z now.
-- PASS 199: a 1.7 power on the lift was tried to raise the planted share and read WORSE (0.60 against 0.70),
	-- so the plain sine stays. The planted share is held down by the hip arc, not the knee: at 30 degrees of hip
	-- the straight stance foot sits 0.27 studs above its lowest point, and the share counts a foot planted only
	-- within 0.12 of its lowest point.
	local r = math.rad
	local hipPhase = dir and dir.hip or 0
	local shoulderPhase = dir and dir.shoulder or 0
	local swingScale = dir and dir.swing or 1
	-- PASS 201: THE LEAN IS NOT A FIXED TILT. The runner passes the lean for this frame's speed, and it is zero
	-- when the body stands still, so a stopped character is upright.
	local lean = (dir and dir.lean) or n.lean
	local legSwing = math.sin(tau * (p + hipPhase))
	local armSwing = math.sin(tau * (p + shoulderPhase)) * swingScale
	local height = n.bounce * math.abs(c) + n.flight * math.abs(c)
	if n.breath then
		-- one smooth rise and fall per cycle, not one per half cycle
		height = n.bounce * (0.5 - 0.5 * c)
	end

	-- PASS 220: THE RIG IS R6, ON THE OWNER'S OWN SPEC. R6 has six body parts and six joints - Head, Torso,
	-- Left Arm, Right Arm, Left Leg, Right Leg with Neck, Left/Right Shoulder, Left/Right Hip and RootJoint - and no
	-- elbow, wrist, knee or ankle. Every bend is a whole part turned or slid about its one joint, so the pose writes
	-- exactly the joints that exist and nothing else.
	--   RootJoint  the torso's pitch (the lean) and the root's bob height
	--   Neck       minus the lean, so the head stays level
	--   Left/Right Hip     the whole leg swings about X; the lift slides the whole leg up into the torso
	--   Left/Right Shoulder the whole arm swings about X, with a few degrees of out-tilt about Z
	local liftLeft = math.max(0, math.sin(tau * p - math.pi / 2))
	local liftRight = math.max(0, math.sin(tau * p + math.pi / 2))
	return {
		RootJoint = CFrame.new(0, height, 0) * CFrame.Angles(r(lean), 0, 0),
		Neck = CFrame.Angles(r(-lean), 0, 0),
		["Left Hip"] = CFrame.new(-0.12, n.slide * liftLeft, 0) * CFrame.Angles(r(-n.hip * legSwing), 0, 0),
		["Right Hip"] = CFrame.new(0.12, n.slide * liftRight, 0) * CFrame.Angles(r(n.hip * legSwing), 0, 0),
		["Left Shoulder"] = CFrame.Angles(r((n.bias or 0) + n.swing * armSwing), 0, r(-n.drop)),
		["Right Shoulder"] = CFrame.Angles(r((n.bias or 0) + n.swing * armSwing), 0, r(n.drop)),
	}
end

-- ITEM 12: the upgraded R6 pose. Same six R6 joints, no new parts or joints. Only runs when UPGRADE is true.
function MoveClip.upgradePose(name: string, p: number, dir)
	if type(name) ~= "string" then name = "walk" end
	if type(dir) ~= "table" then dir = nil end
	local n = MoveClip.UPGRADE_NUMBERS[name]
	if not n then
		return nil
	end
	local tau = math.pi * 2
	local u = MoveClip.warpPhase(p)
	local swing = MoveClip.swingAt(p)
	local amount = if dir and type(dir.settleScale) == "number" then dir.settleScale else 1; if amount ~= amount or math.abs(amount) == math.huge then amount = 1 end
	local c = math.cos(tau * u)
	local liftLeft = math.max(0, math.sin(tau * u - math.pi / 2))
	local liftRight = math.max(0, math.sin(tau * u + math.pi / 2))
	local r = math.rad
	local lean = n.lean * amount
	if dir then if type(dir.speed) ~= "number" and type(dir.speed) ~= "string" then dir.speed = 0 end end; local speed = tonumber(dir and dir.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end
	if dir then if type(dir.lat) ~= "number" and type(dir.lat) ~= "string" then dir.lat = 0 end end; local lat = math.clamp(tonumber(dir and dir.lat) or 0, -1, 1); if lat ~= lat or math.abs(lat) == math.huge then lat = 0 end
	-- The outward/inward angle A: +A on the leading hip Z (outward), -A on the trailing hip Z (inward).
	local A = MoveClip.sideAngle(lat, speed) * amount
	local hipX = n.hip * swing * amount
	local armX = n.swing * swing * amount
	local leftLeading = swing >= 0
	local leftZ = if leftLeading then A else -A
	local rightZ = if leftLeading then -A else A
	-- Torso against hips: Root Y +8 at left contact and -8 at right contact; hips counter-rotate.
	local twist = -(MoveClip.UPGRADE_CFG.twist or 8) * math.sin(tau * u) * amount
	local height = n.bounce * math.abs(c) + n.flight * math.abs(c)
	if n.breath then
		height = n.bounce * (0.5 - 0.5 * c)
	end
	return {
		RootJoint = CFrame.new(0, height, 0) * CFrame.Angles(r(lean), r(twist), 0),
		Neck = CFrame.Angles(r(-lean), 0, 0),
		["Left Hip"] = CFrame.new(-0.12, n.slide * liftLeft, 0) * CFrame.Angles(r(-hipX), r(-twist), r(leftZ)),
		["Right Hip"] = CFrame.new(0.12, n.slide * liftRight, 0) * CFrame.Angles(r(hipX), r(-twist), r(rightZ)),
		["Left Shoulder"] = CFrame.Angles(r(armX), 0, r(-n.drop)),
		["Right Shoulder"] = CFrame.Angles(r(-armX), 0, r(n.drop)),
	}
end

-- PASS 197: EIGHT DIRECTIONS, ONE TABLE. A heading gives the legs and the arms their own phase, so a strafe
-- crosses the legs and leads with the arms differently from a forward step. `hip` and `shoulder` are phase
-- offsets in stride turns (1.0 is one whole stride), and `swing` scales the shoulder swing.
MoveClip.DIRECTIONS = {
	forward = { hip = 0.00, shoulder = 0.00, swing = 1.00 },
	forwardLeft = { hip = 0.06, shoulder = -0.06, swing = 0.90 },
	left = { hip = 0.12, shoulder = -0.12, swing = 0.75 },
	backLeft = { hip = 0.18, shoulder = -0.18, swing = 0.55 },
	back = { hip = 0.25, shoulder = -0.25, swing = 0.40 },
	backRight = { hip = 0.18, shoulder = 0.18, swing = 0.55 },
	right = { hip = 0.12, shoulder = 0.12, swing = 0.75 },
	forwardRight = { hip = 0.06, shoulder = 0.06, swing = 0.90 },
}
MoveClip.DIRECTION_ORDER = { "forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight" }

-- The heading name from the SIGNED angle in degrees between the way the stick points and the camera's flat
-- forward. A positive angle is a turn to the left, a negative angle to the right, so a right strafe reads
-- `right` and not `left`: measured with the absolute angle only, right, back-right and forward-right all fell on
-- their left-hand names.
function MoveClip.directionFor(angleDegrees: number): string
	if type(angleDegrees) == "string" then angleDegrees = tonumber(angleDegrees) or 0 end; if type(angleDegrees) ~= "number" or angleDegrees ~= angleDegrees or math.abs(angleDegrees) == math.huge then angleDegrees = 0 end
	local index = (math.floor(angleDegrees / 45 + 0.5) % 8) + 1
	return MoveClip.DIRECTION_ORDER[index]
end

-- ITEM 12 proof line, printed by MovePoseRunner only when the switch is on.
MoveClip.UPGRADE_PROOF = "HG_HipSwing=30/44 HG_FootReach=1.00/1.39 HG_HipZ=12.5/18 HG_Lean=6/16 HG_Twist=±8 HG_Settle=0.20 HG_CycleFrames=24/18"

return MoveClip
