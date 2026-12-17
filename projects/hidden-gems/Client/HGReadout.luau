--!nonstrict
-- StarterPlayer/StarterPlayerScripts/HGReadout
-- PASS 222: THE DEBUG READOUT. The screen is the only proof channel on this rig, so the numbers are drawn where a
-- capture can see them: one white line on black, bottom left, four times a second. Off unless `HG_Debug` is true.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

-- PASS 266: THE CLIENT ERROR IS READ WHERE IT HAPPENS. Client warnings already reach the Studio log
-- this session reads (`warn('marker')` came back in it), so the error and its stack are put there
-- directly instead of being handed to the server first. The numbered marks below say how far the
-- file got at load: the last one printed is the block that ran, so the error sits in the next block.
warn("[HG] MARK 0 top of file")
pcall(function()
	local ScriptContext = game:GetService("ScriptContext")
	ScriptContext.Error:Connect(function(message, stack)
		warn("[HG-ERROR] " .. tostring(message) .. " || " .. tostring(stack))
	end)
end)
pcall(function()
	local LogService = game:GetService("LogService")
	LogService.MessageOut:Connect(function(message, kind)
		if kind == Enum.MessageType.MessageError then
			warn("[HG-LOG-ERROR] " .. tostring(message))
		end
	end)
end)

local player = Players.LocalPlayer
-- PASS 223: THE FLAG HAS A SAFE DEFAULT. A `BoolValue` named `HG_Debug` under ReplicatedStorage wins if it exists;
-- with no flag at all it is ON in Studio and OFF in a live server, so a capture needs nothing set and a player
-- never sees it.
-- PASS 288: OFF UNLESS ASKED. This file used to be on by default in Studio, and it holds the walking lane,
-- the rigid facing gyro, the scripted camera and a per-frame `WalkSpeed` write. Together they took the body
-- away from the player: the lane walked him south with `MoveTo`, the camera was locked to a side angle, and
-- `AutoRotate` was switched off every frame. A flag that is explicitly true is now the only way in, and with
-- no flag this file binds nothing at all.
local flag = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Debug")
local debugOn = flag ~= nil and flag:IsA("BoolValue") and flag.Value == true
if not debugOn then
	print("[HG] readout and test lane off: set ReplicatedStorage.HG_Debug to true to turn them on")
	return
end

local gui = Instance.new("ScreenGui")
gui.Name = "HGReadout"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.Parent = player:WaitForChild("PlayerGui")
local label = Instance.new("TextLabel")
label.Size = UDim2.fromOffset(300, 130)
label.Position = UDim2.new(1, -260, 1, -250)
label.AnchorPoint = Vector2.new(0, 0)
label.BackgroundColor3 = Color3.new(0, 0, 0)
label.BackgroundTransparency = 0.25
label.TextColor3 = Color3.new(1, 1, 1)
label.Font = Enum.Font.Code
label.TextSize = 13
label.TextWrapped = false
label.TextXAlignment = Enum.TextXAlignment.Left
label.TextYAlignment = Enum.TextYAlignment.Top
label.Text = "HG_Debug"
label.Parent = gui

-- PASS 241: THE NUMBER COMES FROM WHERE THE POSE WRITES. The swing is pre-multiplied onto each joint's C0, so the
-- angle is read from `C0 * base:Inverse()`: the label and the body cannot disagree again.
local baseC0 = {}
local function swingOf(map, name)
	local j = map[name]
	if not j then
		return 0
	end
	if not baseC0[name] then
		baseC0[name] = j.C0
	end
	local rel = j.C0 * baseC0[name]:Inverse()
	local x = select(1, rel:ToEulerAnglesXYZ())
	return math.deg(x)
end

local function joint(map, name)
	local found = map[name]
	return found and found.Transform or CFrame.identity
end

-- PASS 230: THE ANGLE IS THE PITCH THE POSE WROTE. The old function took the Euler Y and Z, which are the twist
-- and roll; a leg swings about X, so a real stride read 0.0. The pitch is X, and it is signed: forward is positive.
-- PASS 238: THE LABEL MUST READ THE AXIS THE POSE WRITES. The swing moved from the joint X to the joint Z in
-- pass 236, but this function still read X, so the label printed 0.0 while the joints were at 26 degrees. Z is read
-- now, and it is signed: one leg forward is positive, the other negative.
local function deg(cf)
	local _, _, z = cf:ToEulerAnglesXYZ()
	return math.deg(z)
end

local function slideOf(cf)
	return cf.Position.Y
end

-- PASS 224: THE WALKING LANE. With `HG_Lane` on, the humanoid is driven forward at 18 with no input at all, so a
-- capture needs nobody at the keyboard. `Humanoid:Move` is re-issued every frame; a single call does not hold.
-- PASS 225: THE SCRIPT MAKES ITS OWN FLAG AND ITS OWN CAMERA. Creating these in Edit mode needs the edit channel,
-- which is broken; a BoolValue made here needs nothing. Studio starts with the lane on, a live server with it off.
local replicated = game:GetService("ReplicatedStorage")
local laneFlag = replicated:FindFirstChild("HG_Lane")
if not laneFlag then
	laneFlag = Instance.new("BoolValue")
	laneFlag.Name = "HG_Lane"
	-- PASS 288: THE LANE STARTS OFF. It was `RunService:IsStudio()`, so every Studio Play drove the body.
	laneFlag.Value = false
	laneFlag.Parent = replicated
end
local ANGLES = {
	{ name = "side", offset = Vector3.new(-8, 2, 0) },
	{ name = "front", offset = Vector3.new(0, 2, 8) },
	{ name = "back", offset = Vector3.new(0, 2, -8) },
	{ name = "three-quarter", offset = Vector3.new(-6, 2.5, 6) },
}
local angleIndex = 0
local angleClock = 0
local camera = workspace.CurrentCamera
local wasScriptable = false
-- PASS 233: THE SLIDE RATIO. Each frame the planted foot's world step is compared with the body's world step; over
-- eight frames the mean ratio says whether the foot stays with the ground (1.0) or slips (0.0).
local slipSamples, slipFoot, slipBody, lastFootPos, lastBodyPos = {}, 0, 0, nil, nil
local clock = 0
local HIP_TURN = true -- PASS 260: step 9 is on. The turn, tilt and sprint punch apply over the clip. -- PASS 250: the real 8-way clips do this job now; the hip write stays behind the flag.
RunService.Heartbeat:Connect(function(dt)
	if not HIP_TURN then
		return
	end
	clock += dt
	if clock < 0.25 then
		return
	end
	clock = 0
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid then
		return
	end
	local map = {}
	for _, d in ipairs(character:GetDescendants()) do
		if d:IsA("Motor6D") then
			map[d.Name] = d
		end
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	local speed = root and (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude or 0
	local torso = character:FindFirstChild("Torso")
	local pitch = 0
	if torso then
		local f = torso.CFrame.LookVector
		pitch = math.deg(math.acos(math.clamp(f:Dot(Vector3.new(f.X, 0, f.Z).Unit), -1, 1)))
	end
	local leftLeg = character:FindFirstChild("Left Leg")
	local rightLeg = character:FindFirstChild("Right Leg")
	-- PASS 224: THE GROUND IS MEASURED, NOT ASSUMED. A fixed floor constant read -0.06 on a planted foot. Each foot
	-- casts a ray straight down and reports its sole above the surface it hits, so on the floor it is 0.00.
	local function soleHeight(leg)
		if not leg then
			return 0
		end
		local origin = leg.Position
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = { character }
		local hit = workspace:Raycast(origin, Vector3.new(0, -12, 0), params)
		local ground = if hit then hit.Position.Y else origin.Y - leg.Size.Y * 0.5
		return origin.Y - leg.Size.Y * 0.5 - ground
	end
	-- PASS 232: A PLANTED FOOT READS ZERO. The ray starts inside the leg and can hit its own top, so a foot on the
	-- floor read -0.10; the clearance is clamped at zero and only a lifted foot shows a positive number.
	local footL = math.max(soleHeight(leftLeg), 0)
	local footR = math.max(soleHeight(rightLeg), 0)
	-- PASS 239: THE CAMERA STAYS ON THE SIDE. Cycling four angles every 1.5 s meant a still could land on any of
	-- them, so a stride was rarely seen from the side. The side angle is pinned while the lane runs.
	angleIndex = 1
	local torsoPart = character:FindFirstChild("Torso")
	-- PASS 288: THE LANE IS READ EVERY FRAME, not once at load, so switching `HG_Lane` off stops the walk
	-- and gives the camera back on the very next frame.
	local laneOn = laneFlag.Value == true
	if laneOn and torsoPart and camera then
		if not wasScriptable then
			camera.CameraType = Enum.CameraType.Scriptable
			wasScriptable = true
		end
		local angle = ANGLES[angleIndex]
		camera.CFrame = CFrame.lookAt(torsoPart.Position + angle.offset, torsoPart.Position)
	elseif wasScriptable and camera then
		camera.CameraType = Enum.CameraType.Custom
		wasScriptable = false
	end
	-- PASS 243: THE SPRINT FLAG. `HG_Sprint` beside the lane: held, the lane drives 26 instead of 18, and the walk
	-- pose still runs because the runner picks the run clip from its own speed.
	local sprintFlag = replicated:FindFirstChild("HG_Sprint")
	local held = sprintFlag and sprintFlag.Value
	if laneOn then
		humanoid.WalkSpeed = (held and 26) or 18
		-- PASS 226: `Humanoid:Move` does not hold against the player input module (MoveDirection read 0.00).
		-- PASS 265: THE LANE CAN BE DRIVEN FROM OUTSIDE. A capture sets `HG_Drive`, and then the lane keeps
		-- the speed but stops issuing its own `MoveTo`, which otherwise fights the harness's `Move` and turns
		-- the body toward world -Z: two controllers on one humanoid made him spin. Nothing sets the flag in
		-- the game, so a player never sees a difference.
		local drive = replicated:FindFirstChild("HG_Drive")
		if not (drive and drive.Value) then
			humanoid:MoveTo(torsoPart.Position - Vector3.new(0, 0, 60))
		end
	end
	local phase = ANGLES[angleIndex] and angleIndex or 0
	local footPart = (footR > footL) and leftLeg or rightLeg
	local bodyPos = root and root.Position or Vector3.zero
	if footPart and lastFootPos and lastBodyPos then
		local footStep = (footPart.Position - lastFootPos).Magnitude
		local bodyStep = (bodyPos - lastBodyPos).Magnitude
		if bodyStep > 0.01 and footStep < bodyStep * 1.5 then
			slipFoot += footStep
			slipBody += bodyStep
			table.insert(slipSamples, 1)
			if #slipSamples > 8 then table.remove(slipSamples, 1) end
		end
	end
	lastFootPos = footPart and footPart.Position or nil
	lastBodyPos = bodyPos
	local slip = (slipBody > 0.01) and (slipFoot / slipBody) or 0
	local clipState = character:GetAttribute("HG_ClipState")
	local hipL = swingOf(map, "Left Hip")
	local hipR = swingOf(map, "Right Hip")
	local armL = swingOf(map, "Left Shoulder")
	local armR = swingOf(map, "Right Shoulder")
	local slide = math.max(math.abs(joint(map, "Left Hip").Position.Y), math.abs(joint(map, "Right Hip").Position.Y))
	-- PASS 231: TWO COLUMNS. The HUD band at the top is about 150 px deep, so the readout sits under it at y=118 and
	-- prints numbers in one column and their labels in the next, one row per measure, so no row can be cut.
	label.Text = string.format(
		"runner   %s\nstate    %s\nspeed    %.1f\npitch    %.1f\nhipL %5.1f  hipR %5.1f\narmL %5.1f  armR %5.1f\nfootL %5.2f footR %5.2f\nslide    %.2f\nphase    %.2f",
		(clipState and "on" or "off"), tostring(clipState or "-"),
		speed, pitch, hipL, hipR, armL, armR, footL, footR, slip, phase, slip
		)
end)

warn("[HG] MARK 1 label and lane block done")
-- PASS 248: THE 8-WAY HIP TURN, PORTED FROM THE DIRECTIONAL-LEGS THREAD. The wish direction and the body's facing
-- are unit vectors; the signed angle between them in the ground plane is atan2(cross.Y, dot). That angle is
-- pre-multiplied onto each hip's C0 and C1 - the same operation that fixed the stride - with the bases captured
-- once. One walk clip keeps playing underneath; only the hips turn, so the legs point where he is going. Third
-- person only: it reads Humanoid.MoveDirection, so it needs no shift-lock and no first person.
local hipBase, hipTurn = nil, 0
RunService.Heartbeat:Connect(function(dt)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		hipBase = nil
		return
	end
	local hips = {}
	for _, d in ipairs(character:GetDescendants()) do
		if d:IsA("Motor6D") and (d.Name == "Left Hip" or d.Name == "Right Hip") then
			hips[d.Name] = d
		end
	end
	if not (hips["Left Hip"] and hips["Right Hip"]) then
		return
	end
	if not hipBase then
		hipBase = {
			["Left Hip"] = { c0 = hips["Left Hip"].C0, c1 = hips["Left Hip"].C1 },
			["Right Hip"] = { c0 = hips["Right Hip"].C0, c1 = hips["Right Hip"].C1 },
		}
	end
	local wish = humanoid.MoveDirection
	local flatWish = Vector3.new(wish.X, 0, wish.Z)
	local facing = character:FindFirstChild("Torso") and character.Torso.CFrame.LookVector or Vector3.new(0, 0, -1)
	local flatFacing = Vector3.new(facing.X, 0, facing.Z)
	local target = 0
	if flatWish.Magnitude > 0.1 and flatFacing.Magnitude > 0.1 then
		flatWish = flatWish.Unit
		flatFacing = flatFacing.Unit
		local dot = flatWish:Dot(flatFacing)
		local cross = flatWish:Cross(flatFacing)
		target = math.deg(math.atan2(cross.Y, dot))
		target = math.clamp(target, -20, 20)
	end
	hipTurn += (target - hipTurn) / 60
	local half = math.rad(-hipTurn * 0.5)
	for name, base in pairs(hipBase) do
		local sign = (name == "Left Hip") and 1 or -1
		hips[name].C0 = CFrame.Angles(0, half * sign, 0) * base.c0
		hips[name].C1 = CFrame.Angles(0, -half * sign, 0) * base.c1
	end
end)

warn("[HG] MARK 2 hip turn block done")
-- PASS 251: OUR LOADER OWNS EVERY CLIP. The stock `Animate` is off for good, because two writers is what broke
-- this twice. Each id is loaded once at attach on a Movement-priority track; the chosen clip is played on a
-- 0.2 s fade and its rate set with AdjustSpeed. Ids: walk/run from MovementClips, idle/jump/fall from the
-- classic R6 set the NPCs already use.
-- PASS 252: THE IDS LIVE IN THE LOADER. No require and no WaitForChild, so nothing can hold the thread.
-- PASS 261: THE SIX IDS FROM THE REFERENCE CONFIG ARE DEAD IN THIS PLACE. A load test on the live animator
-- returned `Length = 0.00` for all six (92307926610079, 76537187704012, 125882460189284, 134323491630358,
-- 110743909266744, 133512775543647), so they are private or moderated and no code can play them. The public
-- Roblox R6 clips do load: 180426354 walk, length 0.67; 180435792 run, length 2.00.
-- Until public directional clips are found, every direction uses the stock walk and run, and the hips turn is
-- what makes a strafe read as a strafe.
-- PASS 275: ONE CLIP FOR BOTH GAITS. Master's decision: 180435792 is Roblox's old short-stride run and it
-- will never match the walk, so the sprint plays the walk clip faster instead. The walk clip is 0.75 s per
-- cycle, and `RunAnimSpeed = 18` makes the rate 26 / 18 = 1.44 at sprint, so the stride stays the one the
-- walk already has and only the tempo changes. One clip to look after, not two.
local MovementClips = { R6 = {
	WalkForward = 180426354, WalkLeft = 180426354, WalkRight = 180426354,
	RunForward = 180426354, RunLeft = 180426354, RunRight = 180426354,
-- PASS 284: THE RATE IS speed / 16, Roblox's own convention for these clips, so the cadence reads natural at
-- 18 (rate 1.125) and at 26 (rate 1.625). The rate does not plant the foot: an R6 leg is 2 studs long, so the
-- longest honest stride is about 3 to 4 studs a cycle, and at 18 the body covers 11. Foot IK is the one real
-- fix if planted feet are ever wanted. The old clamp of 1.6 cut 26 down, so it is 1.7 now.
}, WalkAnimSpeed = 16, RunAnimSpeed = 16, RunThreshold = 20 }
function MovementClips.choose(speed, wishWorld, facing)
	local running = speed >= MovementClips.RunThreshold
	local prefix = running and "Run" or "Walk"
	local reference = running and MovementClips.RunAnimSpeed or MovementClips.WalkAnimSpeed
	local flatWish = Vector3.new(wishWorld.X, 0, wishWorld.Z)
	if flatWish.Magnitude < 0.05 then
		return MovementClips.R6[prefix .. "Forward"], 1
	end
	local flatFacing = Vector3.new(facing.X, 0, facing.Z).Unit
	local dir = flatWish.Unit
	local right = flatFacing:Cross(Vector3.yAxis).Unit
	local forwardness = dir:Dot(flatFacing)
	local rightness = dir:Dot(right)
	local suffix, sign = "Forward", 1
	if forwardness < -0.4 then
		suffix, sign = "Forward", -1
	elseif rightness > 0.4 then
		suffix = "Right"
	elseif rightness < -0.4 then
		suffix = "Left"
	end
	return MovementClips.R6[prefix .. suffix], math.clamp(speed / reference, 0.6, 1.7) * sign
end
local IDLE = 507766666
local JUMP = 507765000
local FALL = 507767968

local tracks, current, currentId = {}, nil, nil
local function buildTracks(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return false
	end
	if tracks.animator == animator then
		return true
	end
	local function load(id, priority)
		local a = Instance.new("Animation")
		a.AnimationId = "rbxassetid://" .. tostring(id)
		local tr = animator:LoadAnimation(a)
		tr.Priority = priority
		tr.Looped = true
		return tr
	end
	tracks = { animator = animator }
	for name, id in pairs(MovementClips.R6) do
		tracks[name] = load(id, Enum.AnimationPriority.Action) -- PASS 262: the walk outranks the idle during a fade
	end
	tracks.Idle = load(IDLE, Enum.AnimationPriority.Idle)
	tracks.Jump = load(JUMP, Enum.AnimationPriority.Action)
	tracks.Fall = load(FALL, Enum.AnimationPriority.Action)
	current, currentId = nil, nil
	for _, tr in ipairs(animator:GetPlayingAnimationTracks()) do
		tr:Stop(0)
	end
	print("[HG] loader built tracks:", (function() local n = 0 for _ in pairs(tracks) do n += 1 end return n end)())
	return true
end

-- PASS 253: one loader instance only. Two copies would each load a full track set and play it.
-- PASS 256: FALLBACK. Our clip loader is off while the reference system is installed; it must not play or write
-- anything. The code stays behind the flag so it can be switched back on in one line.
local HG_OWN_CLIPS = true -- PASS 259: our loader is the owner again; stock Animate is not asked to choose.
if HG_OWN_CLIPS and not _G.HG_ClipLoader then
	_G.HG_ClipLoader = true
RunService.Heartbeat:Connect(function()
	local character = player.Character
	if not (character and tracks.animator) and not buildTracks(character or {}) then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local torso = character:FindFirstChild("Torso")
	if not (humanoid and torso) then
		return
	end
	local speed = humanoid.WalkSpeed
	local moving = humanoid.MoveDirection.Magnitude > 0.1
	local want, playback
	if not moving then
		want = tracks.Idle
		playback = 1
	else
		local id, rate = MovementClips.choose(speed, humanoid.MoveDirection, torso.CFrame.LookVector)
		want = nil
		for name, tr in pairs(tracks) do
			if MovementClips.R6[name] == id then
				want = tr
			end
		end
		playback = rate
	end
	if want and want ~= current then
		-- PASS 253: ONE CLIP AT A TIME. Every other loaded track is stopped, so six walk clips cannot blend
		-- into one average pose.
		-- PASS 254: stop by the ANIMATOR's own list, not our table. Nine tracks played at once, two of them not
		-- ours, so iterating our own cache could not silence them.
		-- PASS 262: stop every other track of OURS, idle included. The idle was started first and outranked
		-- the walk, so the body slid on an idle pose.
		for name, tr in pairs(tracks) do
			if name ~= "animator" and tr ~= want then
				tr:Stop(0.1)
			end
		end
		for _, tr in ipairs(tracks.animator:GetPlayingAnimationTracks()) do
			if tr ~= want and tr ~= current then
				tr:Stop(0.1)
			end
		end
		want:Play(0.2)
		current = want
	end
	-- PASS 283: THE RATE THAT PLANTS THE FOOT. A walk clip plants a foot only when its own stride matches the
	-- ground it covers: the clip is 0.75 s per cycle, so at 18 studs/s the body moves 13.5 studs a cycle and the
	-- feet must do the same. `HG_ClipRate` overrides the rate while a footprint measurement runs, and the rate
	-- that was really used is published so a still can carry it.
	local override = game:GetService("ReplicatedStorage"):FindFirstChild("HG_ClipRate")
	if override and override:IsA("NumberValue") and override.Value > 0 then
		playback = override.Value
	end
	if current then
		current:AdjustSpeed(playback)
		humanoid:SetAttribute("HG_ClipRate", playback)
	end
end)

end

warn("[HG] MARK 3 clip loader block done")
-- PASS 252: the white cuff and hand. The probe showed `Left Arm` carried only two Attachments and no glove part,
-- which is why no white ever showed at the end of an arm. A cuff band and a hand block are welded to each arm.
local gloved = false
RunService.Heartbeat:Connect(function()
	local character = player.Character
	if gloved or not character then
		return
	end
	local ok = true
	for _, side in ipairs({ "Left Arm", "Right Arm" }) do
		local arm = character:FindFirstChild(side)
		if not arm then
			ok = false
			break
		end
		if not arm:FindFirstChild("HG_Cuff") then
			local cuff = Instance.new("Part")
			cuff.Name = "HG_Cuff"
			cuff.Size = Vector3.new(1.04, 0.34, 1.04)
			cuff.Color = Color3.fromRGB(255, 255, 255)
			cuff.Material = Enum.Material.SmoothPlastic
			cuff.CanCollide = false
			cuff.Massless = true
			cuff.Parent = character
			cuff.CFrame = arm.CFrame * CFrame.new(0, -0.85, 0)
			local weld = Instance.new("WeldConstraint")
			weld.Part0 = arm
			weld.Part1 = cuff
			weld.Parent = cuff
			local hand = Instance.new("Part")
			hand.Name = "HG_Hand"
			hand.Size = Vector3.new(1, 0.46, 1)
			hand.Color = Color3.fromRGB(255, 255, 255)
			hand.Material = Enum.Material.SmoothPlastic
			hand.CanCollide = false
			hand.Massless = true
			hand.Parent = character
			hand.CFrame = arm.CFrame * CFrame.new(0, -1.25, 0)
			local weld2 = Instance.new("WeldConstraint")
			weld2.Part0 = arm
			weld2.Part1 = hand
			weld2.Parent = hand
		end
	end
	if ok then
		gloved = true
		print("[HG] gloves welded")
	end
end)

warn("[HG] MARK 4 gloves block done")
-- PASS 255: THE DIRECTIONAL TURN, PORTED. Numbers taken from `DirectionalTurn_R6.lua` in the reference folder.
-- Hips turn about Y by XResult = moveLocal.X * (RangeOfMotion - |moveLocal.Z| * RangeOfMotion / 2) with
-- RangeOfMotion = 40. The torso counter-turns by RangeOfMotionTorso = 80 - 40 and the neck counter-turns again so
-- the head stays level. A tilt table leans the root and a sprint punch adds 0.6 rad that decays at 4.0 per second.
-- Every value is lerped into C0 at LerpSpeed = 0.005. It skips entirely while a phase hold or a crouch is active.
local RANGE = 40
local RANGE_TORSO = 80 - 40
local LERP = 0.005
local PUNCH = 0.6
local PUNCH_DECAY = 4.0
local TILT = { Walk = 0.020, Sprint = 0.007, Crouch = 0.025 } -- TILT_CONFIG from the file
local SMOOTH_SPEED = 5
local ROM_XZ = 40 / 140
-- PASS 264: THE SIDEWAYS BANK. Master: the lean is a bank INTO the move direction, a bit, not a big
-- lean; left is positive about the forward axis, right is negative; walk is smaller than sprint. He
-- set the size at 4 degrees at walk and 7 at sprint, inside the range his own frames show, and the
-- neck gives back half of it so the head stays about level. Numbers from him, not from memory.
local BANK_WALK = 4
local BANK_SPRINT = 7
local BANK_HEAD = 0.5
-- PASS 275: the sprint also commits forward. 3 degrees of pitch about the root's right axis, at sprint
-- only, and the head gives back half of it so it stays about level.
local SPRINT_PITCH = 3

-- PASS 278: CROUCH AND CRAWL, WITH NO CLIPS. All six ids from the pack Master bought read Length 0.00
-- when loaded on a live animator (99310824682831, 75389389155590, 112601350268211, 73311533107544,
-- 95112663243010, 83587230625164), so crouch is built from the body alone: a shorter stance, a slower
-- speed and the stock pose. Master's numbers: crouch speed 8, crawl 5, torso 15 degrees forward crouched
-- and 60 flat on a crawl, head counter-tilted by half. The state lives in `Crouch` so the one pose writer
-- below can read it.
local CROUCH_SPEED, CRAWL_SPEED = 8, 5
local CROUCH_HIP, CRAWL_HIP = 1.2, 0.8
local CROUCH_PITCH, CRAWL_PITCH = 15, 60
local CRAWL_AFTER = 0.6
local STAND_SPEED = 18
local WALK_SPEED_RUN = 26
local Crouch = { mode = "stand", forward = 0, warned = 0 }

local turnBases, punch, wasRunning = nil, 0, false
local probeClock, probeLast = nil, nil
RunService.Heartbeat:Connect(function(dt)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local torso = character and character:FindFirstChild("Torso")
	if not (humanoid and root and torso) then
		turnBases = nil
		return
	end
	local held = game:GetService("ReplicatedStorage"):FindFirstChild("HG_PhaseHold")
	-- Crouch at speed 8 and crawl at 5 must still run the pose writer, so the old `<= 8` guard is now a
	-- guard on standing still only. A long fall still counts as standing here.
	if held or (humanoid.WalkSpeed <= 2 and Crouch.mode == "stand") then
		return
	end
	local rootJoint = root:FindFirstChild("RootJoint")
	local neck = torso:FindFirstChild("Neck")
	if not (rootJoint and neck) then
		return
	end
	-- PASS 270: THE HIPS ARE NOT UNDER THE ROOT. Measured on a live body: the root holds one joint, `RootJoint`
	-- (root/torso), and `Left Hip` (torso/left leg) and `Right Hip` (torso/right leg) are children of the TORSO.
	-- This loop used to look only inside the root, so `hips` came out empty, the guard below returned every
	-- frame, and neither the hip turn nor the bank ever ran - which is why no still ever showed a bank. The
	-- search now covers the whole character.
	local hips = {}
	for _, d in ipairs(character:GetDescendants()) do
		if d:IsA("Motor6D") and (d.Name == "Left Hip" or d.Name == "Right Hip") then
			hips[d.Name] = d
		end
	end
	if not (hips["Left Hip"] and hips["Right Hip"]) then
		return
	end
	if not turnBases then
		turnBases = {
			hips = { ["Left Hip"] = hips["Left Hip"].C0, ["Right Hip"] = hips["Right Hip"].C0 },
			neck = neck.C0,
			root = rootJoint.C0,
		}
	end

	local speed = humanoid.WalkSpeed
	local running = speed >= 20
	local moveLocal = root.CFrame:VectorToObjectSpace(humanoid.MoveDirection * speed) / math.max(speed, 1)
	local x = moveLocal.X
	local z = moveLocal.Z
	local xResult = x * (RANGE - math.abs(z) * ROM_XZ)
	xResult = math.clamp(xResult, -RANGE, RANGE)

	-- the sprint punch: 0.6 rad on the frame sprint starts, then 4.0 rad per second of decay
	if running and not wasRunning then
		punch = PUNCH
	end
	wasRunning = running
	punch = math.max(0, punch - PUNCH_DECAY * dt)

	-- the bank grows from walk to sprint with the speed, and its sign comes from the move direction:
	-- `x` is the sideways share of the move in the body's own frame, +1 right, -1 left.
	-- PASS 270: ONE FLAG, NO OTHER CHANGE. `ReplicatedStorage.HG_BankZero` set to true drops the bank to zero
	-- while the numbers 4 and 7 stay as they are, so the same build can show what the bank does with it on and
	-- with it off. `HG_Probe` set to true prints the state, the root position and the tilt ACTUALLY applied.
	local hgRs = game:GetService("ReplicatedStorage")
	local zeroFlag = hgRs:FindFirstChild("HG_BankZero")
	local bankScale = (zeroFlag and zeroFlag:IsA("BoolValue") and zeroFlag.Value) and 0 or 1
	local bankDeg = (BANK_WALK + (BANK_SPRINT - BANK_WALK) * math.clamp((speed - 18) / 8, 0, 1)) * bankScale
	local bank = math.rad(-bankDeg) * math.clamp(x, -1, 1)
	local sprintPitch = math.rad(running and SPRINT_PITCH or 0)
	if Crouch.mode == "crouch" then
		sprintPitch += math.rad(CROUCH_PITCH)
	elseif Crouch.mode == "crawl" then
		sprintPitch += math.rad(CRAWL_PITCH)
	end
	-- PASS 277: the fall pitch grows with the fall speed, up to FALL_PITCH degrees at 120 studs/s down.
	if humanoid:GetState() == Enum.HumanoidStateType.Freefall then
		sprintPitch += math.rad(FALL_PITCH) * math.clamp(-root.AssemblyLinearVelocity.Y / 120, 0, 1)
	end
	local tilt = (TILT[running and "Sprint" or "Walk"]) * SMOOTH_SPEED * dt
	local hipAngle = math.rad(xResult)
	for name, base in pairs(turnBases.hips) do
		local sign = (name == "Left Hip") and 1 or -1
		local goal = CFrame.Angles(0, hipAngle * sign, 0)
		hips[name].C0 = hips[name].C0:Lerp(goal * base, LERP)
	end
	-- Roll about the body's own forward axis: in the root's frame X is right, Y is up and Z is back,
	-- so a rotation about Z tips him sideways and nothing else. Pre-multiplying applies it there.
	rootJoint.C0 = rootJoint.C0:Lerp(CFrame.Angles(sprintPitch, 0, bank) * turnBases.root, LERP)
	-- The head takes the opposite roll at half the size, so it sits about level on a banked body.
	local torsoGoal = CFrame.Angles(-sprintPitch * BANK_HEAD, 0, -bank * BANK_HEAD)
		* CFrame.Angles(0, math.rad(-xResult * RANGE_TORSO / RANGE), 0)
		* CFrame.Angles(tilt + punch, 0, 0)
	neck.C0 = neck.C0:Lerp(torsoGoal * turnBases.neck, LERP)
	-- PASS 279: A STILL CROUCH MUST STILL BE WRITTEN. This writer used to need speed, so a body standing
	-- still in crouch kept an upright torso and only the hip height dropped. While the mode is crouch or
	-- crawl the pose is written every frame and the tilt that was really asked for is published and printed.
	if Crouch.mode ~= "stand" then
		character:SetAttribute("HG_PoseTilt", math.deg(sprintPitch))
		local written = (character:GetAttribute("HG_PoseWritten") or 0) + 1
		character:SetAttribute("HG_PoseWritten", written)
		if written % 45 == 1 then
			warn(string.format("[HG] poseWritten %s tilt %.1f deg", Crouch.mode, math.deg(sprintPitch)))
		end
	end

	-- The probe: twice a second, the state, the root where it really is, the angle asked for and the roll that
	-- the joint actually carries now. A 4 that comes out as 90 is visible here, not guessed at.
	local probe = hgRs:FindFirstChild("HG_Probe")
	if probe and probe:IsA("BoolValue") and probe.Value then
		local nowT = os.clock()
		if not probeClock or nowT - probeClock >= 0.5 then
			probeClock = nowT
			-- C0 is written as `bank * base`, so the bank alone is `C0 * base:Inverse()`. The first version had the
			-- inverse on the wrong side and printed a conjugation instead, which is why the roll read 0 while the
			-- bank was asked for.
			local rel = rootJoint.C0 * turnBases.root:Inverse()
			local ax, ay, az = rel:ToOrientation()
			local here = root.Position
			local moved = if probeLast then (here - probeLast).Magnitude else 0
			probeLast = here
			warn(string.format(
				"[HG] PROBE state %s stand %s sit %s y %.2f x %.0f z %.0f jump %.2f asked %.1f roll %.1f yaw %.1f pitch %.1f x %.2f speed %.1f",
				tostring(humanoid:GetState()), tostring(humanoid.PlatformStand), tostring(humanoid.Sit),
				here.Y, here.X, here.Z, moved, math.deg(bank), math.deg(az), math.deg(ay), math.deg(ax), x, speed))
		end
	else
		probeClock, probeLast = nil, nil
	end
end)

-- PASS 277: JUMP AND FALL. Read before writing: `ReplicatedStorage.MovementSystem.Config` holds only the
-- Walk* and Run* ids (all six of them dead private uploads), `ReplicatedStorage.Shared.Config` holds no
-- clip ids at all, and there is no `CrouchCrawl_R6` anywhere in the place. So there is no jump, fall or
-- land clip to play, and none is invented: the jump keeps the stock pose, and the only additions are the
-- physics the humanoid already gives and a pitch on the way down. `JumpPower` 50 at walk, up to 56 at
-- sprint 26, so a jump taken while running clears about a stud more than one from standing.
local JUMP_POWER = 50
local JUMP_BOOST = 6
local FALL_PITCH = 12 -- degrees of forward pitch at full fall speed, growing with the fall
local wasState, lastFall = nil, 0
RunService.Heartbeat:Connect(function(dt)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (humanoid and root) then
		return
	end
	if not humanoid.UseJumpPower then
		humanoid.UseJumpPower = true
	end
	local boost = math.clamp((humanoid.WalkSpeed - 18) / 8, 0, 1) * JUMP_BOOST
	local want = JUMP_POWER + boost
	if math.abs(humanoid.JumpPower - want) > 0.05 then
		humanoid.JumpPower = want
	end
	local state = humanoid:GetState()
	if state ~= wasState then
		if state == Enum.HumanoidStateType.Landed and wasState == Enum.HumanoidStateType.Freefall then
			warn(string.format("[HG] landed at %.1f studs/s", lastFall))
		end
		wasState = state
	end
	lastFall = math.max(0, -root.AssemblyLinearVelocity.Y)
end)

-- PASS 276: FOOTSTEPS. Two steps a second at walk 18 and 2.6 at sprint 26, so the cadence is
-- `0.65 + 0.075 * speed`: at 18 that is 2.00, at 26 it is 2.60. Played from the client on the root, with
-- the pitch nudged over four steps (0.92, 0.96, 1.00, 1.04) so it does not machine-gun. The sound is
-- Roblox's own grass footstep `rbxassetid://9064714296`, the id the default R6 footstep sets carry; no
-- upload. A counter on the character lets a run be measured, not guessed.
local FOOTSTEP_ID = "rbxassetid://9064714296"
local FOOTSTEP_PITCH = { 0.92, 0.96, 1.00, 1.04 }
local footSound, footClock, footIndex, footCount = nil, 0, 0, 0
RunService.Heartbeat:Connect(function(dt)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (humanoid and root) then
		return
	end
	if not footSound or footSound.Parent ~= root then
		footSound = root:FindFirstChild("HG_Footstep")
		if not footSound then
			footSound = Instance.new("Sound")
			footSound.Name = "HG_Footstep"
			footSound.SoundId = FOOTSTEP_ID
			footSound.Volume = 0.35
			footSound.RollOffMaxDistance = 60
			footSound.Parent = root
		end
	end
	local speed = humanoid.WalkSpeed
	if humanoid.MoveDirection.Magnitude < 0.1 or speed <= 8 then
		footClock = 0
		return
	end
	footClock += dt
	local interval = 1 / (0.65 + 0.075 * speed)
	if footClock >= interval then
		footClock -= interval
		footIndex = footIndex % #FOOTSTEP_PITCH + 1
		footSound.PlaybackSpeed = FOOTSTEP_PITCH[footIndex]
		footSound:Play()
		footCount += 1
		character:SetAttribute("HG_Footsteps", footCount)
	end
end)

-- PASS 278: THE CROUCH STATE. Held on while `ReplicatedStorage.HG_Crouch` is true. Crouch sets speed 8
-- and a shorter stance; crouching and moving forward for 0.6 s becomes a crawl at speed 5 with the body
-- lower still. A ceiling ray 3 studs up from the head stops the body standing: it stays crouched and prints
-- `blocked` once a second. Everything is undone on standing.
local crouchBase = nil
RunService.Heartbeat:Connect(function(dt)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local torso = character and character:FindFirstChild("Torso")
	local head = character and character:FindFirstChild("Head")
	if not (humanoid and root and torso and head) then
		Crouch.mode = "stand"
		return
	end
	local rs = game:GetService("ReplicatedStorage")
	local flag = rs:FindFirstChild("HG_Crouch")
	local sprintFlag = rs:FindFirstChild("HG_Sprint")
	local wantCrouch = flag and flag:IsA("BoolValue") and flag.Value
	local running = sprintFlag and sprintFlag:IsA("BoolValue") and sprintFlag.Value
	local moving = humanoid.MoveDirection.Magnitude > 0.1
	local up = RaycastParams.new()
	up.FilterType = Enum.RaycastFilterType.Exclude
	up.FilterDescendantsInstances = { character }
	local ceiling = workspace:Raycast(head.Position, Vector3.new(0, 3, 0), up)
	if wantCrouch then
		if Crouch.mode == "stand" then
			Crouch.mode = "crouch"
			Crouch.forward = 0
		end
		if Crouch.mode == "crouch" then
			if moving and humanoid.MoveDirection:Dot(root.CFrame.LookVector) > 0.5 then
				Crouch.forward += dt
			else
				Crouch.forward = 0
			end
			if Crouch.forward >= CRAWL_AFTER then
				Crouch.mode = "crawl"
			end
		end
	elseif Crouch.mode ~= "stand" then
		if ceiling then
			Crouch.warned += 1
			if Crouch.warned % 30 == 1 then
				warn(string.format("[HG] blocked: cannot stand, something is %.1f studs above the head", ceiling.Distance))
			end
		else
			Crouch.mode = "stand"
			Crouch.warned = 0
		end
	end
	if Crouch.mode == "crouch" then
		humanoid.WalkSpeed = CROUCH_SPEED
		humanoid.HipHeight = CROUCH_HIP
	elseif Crouch.mode == "crawl" then
		humanoid.WalkSpeed = CRAWL_SPEED
		humanoid.HipHeight = CRAWL_HIP
	else
		humanoid.WalkSpeed = running and WALK_SPEED_RUN or STAND_SPEED
		if crouchBase then
			humanoid.HipHeight = crouchBase.hip
		end
	end
	if not crouchBase and humanoid.HipHeight > 0 then
		crouchBase = { hip = humanoid.HipHeight }
	end
	character:SetAttribute("HG_CrouchMode", Crouch.mode)
end)

warn("[HG] MARK 5 turn block done")

-- PASS 280: PARKOUR, THREE MOVES. Config carries no parkour numbers and there is no parkour clip anywhere
-- in the pack, so all three moves are body-only with the stock pose: the root is driven, the shoulders
-- are not touched, and no new id is made up. Rise is measured from the feet to the surface in front, so the
-- move is chosen by geometry, not by name:
--   rise up to 2.5 studs  -> grab: hands to the ledge, pull up in 0.35 s
--   rise up to 3 studs    -> vault: crossed in 0.35 s with the run speed kept
--   rise 4 to 6 studs     -> mantle: held 0.2 s, then step up
local PARK_GRAB, PARK_VAULT, PARK_MANTLE = 2.5, 3, 6
local PARK_GRAB_TIME, PARK_MANTLE_HOLD, PARK_MOVE_TIME = 0.35, 0.2, 0.35
local Park = { move = nil, t = 0, from = nil, to = nil, rise = 0, speedMag = 0 }

local function parkProbe(character, root, flat)
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	-- measured on the test pad: the R6 root sits 3 studs above the floor when crouched and 5 when standing,
	-- so 3 came out 2 studs high and the probe passed over a 2 stud ledge. 5 is the real standing offset.
	local feet = root.Position.Y - 5
	-- PASS 280: a chest-height flat ray passes over a two stud ledge and under nothing else, so the probe
	-- drops straight down on the ground 2.5 studs ahead instead. That finds the top of any obstacle in front,
	-- low ledge, bar or tall wall, and the rise is measured to that top.
	local ahead = root.Position + flat * 2.5 + Vector3.new(0, 4, 0)
	local down = workspace:Raycast(ahead, Vector3.new(0, -12, 0), params)
	if not down then
		return nil
	end
	local rise = down.Position.Y - feet
	if rise < 0.5 then
		return nil
	end
	return { rise = rise, at = down.Position }
end

RunService.Heartbeat:Connect(function(dt)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (humanoid and root) then
		return
	end
	local rs = game:GetService("ReplicatedStorage")
	local flag = rs:FindFirstChild("HG_Park")
	local want = flag and flag:IsA("StringValue") and flag.Value or ""
	local f = root.CFrame.LookVector
	local flat = Vector3.new(f.X, 0, f.Z)
	if flat.Magnitude < 0.01 then
		flat = Vector3.new(0, 0, -1)
	end
	flat = flat.Unit
	if not Park.move then
		if want == "" then
			return
		end
		local probe = parkProbe(character, root, flat)
		if not probe then
			if flag then flag.Value = "" end
			warn("[HG] parkour: nothing in front within 2.6 studs")
			return
		end
		local rise = probe.rise
		local move = nil
		if rise <= PARK_GRAB then
			move = "grab"
		elseif rise <= PARK_VAULT then
			move = "vault"
		elseif rise >= 4 and rise <= PARK_MANTLE then
			move = "mantle"
		end
		if not move then
			if flag then flag.Value = "" end
			warn(string.format("[HG] parkour: rise %.2f studs is neither a vault nor a mantle", rise))
			return
		end
		Park.move, Park.t, Park.rise = move, 0, rise
		Park.from = root.Position
		-- the standing root sits 5 studs above the surface it stands on, measured on the test pad
		Park.to = Vector3.new(probe.at.X + flat.X * 1.2, probe.at.Y + 5, probe.at.Z + flat.Z * 1.2)
		Park.speedMag = Vector3.new(root.AssemblyLinearVelocity.X, 0, root.AssemblyLinearVelocity.Z).Magnitude
		humanoid.PlatformStand = true
		warn(string.format("[HG] parkour start %s: rise %.2f studs, run %.1f studs/s, target y %.1f",
			move, rise, Park.speedMag, Park.to.Y))
		return
	end
	Park.t += dt
	local hold = (Park.move == "mantle") and PARK_MANTLE_HOLD or 0
	local span = (Park.move == "grab") and PARK_GRAB_TIME or PARK_MOVE_TIME
	if Park.t < hold then
		return
	elseif Park.t < hold + span then
		local a = (Park.t - hold) / span
		a = a * a * (3 - 2 * a)
		root.CFrame = CFrame.new(Park.from:Lerp(Park.to, a))
		if Park.move == "vault" then
			root.AssemblyLinearVelocity = flat * Park.speedMag
		end
	else
		root.CFrame = CFrame.new(Park.to)
		humanoid.PlatformStand = false
		local after = Vector3.new(root.AssemblyLinearVelocity.X, 0, root.AssemblyLinearVelocity.Z).Magnitude
		warn(string.format("[HG] parkour done %s: gained %.2f studs in %.2f s, run %.1f -> %.1f studs/s",
			Park.move, Park.to.Y - Park.from.Y, Park.t, Park.speedMag, after))
		Park.move = nil
		if flag then flag.Value = "" end
	end
end)

warn("[HG] MARK 6 parkour block done")
-- PASS 259: STEP 3 AND STEP 8. `ReplicatedStorage.MovementSystem` holds the folder, the effect RemoteEvent and the
-- Config. The movement core owns the body: AutoRotate is off and the root is turned to the camera yaw, so a side
-- input stays a side input instead of becoming a forward one. The clip choice is our loader's job, not stock
-- `Animate`'s, because `Animate` stays idle when the body cannot rotate.
-- PASS 267: THE NAME THAT WAS NEVER DEFINED. This block and the two lines that follow used
-- `ReplicatedStorage`, but this file only ever made `replicated`. A nil name reads as
-- `attempt to index nil with 'FindFirstChild'` at line 567, which stopped the whole script there:
-- the clip loader flag stayed nil, `HG_Facing` was never made, and the body never turned or moved.
local MovementSystem = replicated:FindFirstChild("MovementSystem")
if not MovementSystem then
	MovementSystem = Instance.new("Folder")
	MovementSystem.Name = "MovementSystem"
	local remote = Instance.new("RemoteEvent")
	remote.Name = "Effect"
	remote.Parent = MovementSystem
	local config = Instance.new("Folder")
	config.Name = "Config"
	MovementSystem.Parent = replicated
	MovementSystem.Parent = replicated
	config.Parent = MovementSystem
	local values = {
		WalkSpeed = 18, RunSpeed = 26, RangeOfMotion = 40,
		TiltWalk = 0.020, TiltSprint = 0.007, TiltCrouch = 0.025,
		WalkForward = 92307926610079, WalkLeft = 76537187704012, WalkRight = 125882460189284,
		RunForward = 134323491630358, RunLeft = 110743909266744, RunRight = 133512775543647,
	}
	for name, v in pairs(values) do
		local n = Instance.new(typeof(v) == "number" and "NumberValue" or "StringValue")
		n.Name = name
		n.Value = v
		n.Parent = config
	end
end

-- PASS 264: THE GYRO SURVIVES A RESPAWN. `ServerGuard` gives a fresh character with
-- `player:LoadCharacter()` after a spawn death (up to MAX_FIXES times), and `FallSave` puts a body
-- that fell out of the world back in the village. Either way the model is replaced and anything
-- parented to the old root, `HG_Facing` included, goes with it. It is made here, on `CharacterAdded`,
-- as well as on every frame, so it cannot be lost.
local function ensureFacing(root)
	local gyro = root:FindFirstChild("HG_Facing")
	if not gyro then
		gyro = Instance.new("AlignOrientation")
		gyro.Name = "HG_Facing"
		gyro.Mode = Enum.OrientationAlignmentMode.OneAttachment
		gyro.RigidityEnabled = true
		gyro.Responsiveness = 200
		gyro.Parent = root
	end
	return gyro
end
player.CharacterAdded:Connect(function(character)
	local root = character:WaitForChild("HumanoidRootPart", 10)
	if root then
		ensureFacing(root)
	end
end)

-- STEP 8: the body faces the camera, so a strafe reads as a strafe.
-- PASS 263: THE TURN WAS TELEPORTING HIM, SO NOTHING COULD WALK. Writing `root.CFrame` every frame
-- while MoveDirection was set moved the root by itself and zeroed the body's speed: with the write
-- live, `MoveDirection 0.00,0.00,-1.00` but `|v| 0.0` and 0.1 studs walked in 2 s; with the same
-- write skipped (camera nil), `|v| 26.0` and 52.0 studs in the same 2 s. Every still since then read
-- `speed 0.0` for that reason. A gyro turns the body without touching its position, so the speed
-- stays. The facing still comes from the camera yaw, and only while a direction is held.
RunService.Heartbeat:Connect(function()
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (humanoid and root) then
		return
	end
	humanoid.AutoRotate = false
	local gyro = ensureFacing(root)
	local cam = workspace.CurrentCamera
	if humanoid.MoveDirection.Magnitude > 0.1 and cam then
		local look = cam.CFrame.LookVector
		local flat = Vector3.new(look.X, 0, look.Z)
		if flat.Magnitude > 0.05 then
			local yaw = math.atan2(-flat.X, -flat.Z)
			gyro.CFrame = CFrame.Angles(0, yaw, 0)
		end
	end
end)

warn("[HG] MARK 6 step 8 done, end of file")
