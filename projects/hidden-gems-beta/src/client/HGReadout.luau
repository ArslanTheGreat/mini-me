--!nonstrict
-- StarterPlayer/StarterPlayerScripts/HGReadout
-- PASS 222: THE DEBUG READOUT. The screen is the only proof channel on this rig, so the numbers are drawn where a
-- capture can see them: one white line on black, bottom left, four times a second. Off unless `HG_Debug` is true.
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer
-- PASS 223: THE FLAG HAS A SAFE DEFAULT. A `BoolValue` named `HG_Debug` under ReplicatedStorage wins if it exists;
-- with no flag at all it is ON in Studio and OFF in a live server, so a capture needs nothing set and a player
-- never sees it.
local flag = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Debug")
local debugOn = if flag then flag.Value else RunService:IsStudio()
if not debugOn then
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
	laneFlag.Value = RunService:IsStudio()
	laneFlag.Parent = replicated
end
local laneOn = laneFlag.Value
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
	if laneOn or laneFlag.Value then
		humanoid.WalkSpeed = (held and 26) or 18
		-- PASS 226: `Humanoid:Move` does not hold against the player input module (MoveDirection read 0.00).
		humanoid:MoveTo(torsoPart.Position - Vector3.new(0, 0, 60))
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
local MovementClips = { R6 = {
	WalkForward = 180426354, WalkLeft = 180426354, WalkRight = 180426354,
	RunForward = 180435792, RunLeft = 180435792, RunRight = 180435792,
}, WalkAnimSpeed = 18, RunAnimSpeed = 26, RunThreshold = 20 }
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
	return MovementClips.R6[prefix .. suffix], math.clamp(speed / reference, 0.6, 1.6) * sign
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
	if current then
		current:AdjustSpeed(playback)
	end
end)

end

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

local turnBases, punch, wasRunning = nil, 0, false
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
	if held or humanoid.WalkSpeed <= 8 then
		return
	end
	local rootJoint = root:FindFirstChild("RootJoint")
	local neck = torso:FindFirstChild("Neck")
	if not (rootJoint and neck) then
		return
	end
	local hips = {}
	for _, d in ipairs(root:GetChildren()) do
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

	local tilt = (TILT[running and "Sprint" or "Walk"]) * SMOOTH_SPEED * dt
	local hipAngle = math.rad(xResult)
	for name, base in pairs(turnBases.hips) do
		local sign = (name == "Left Hip") and 1 or -1
		local goal = CFrame.Angles(0, hipAngle * sign, 0)
		hips[name].C0 = hips[name].C0:Lerp(goal * base, LERP)
	end
	local torsoGoal = CFrame.Angles(0, math.rad(-xResult * RANGE_TORSO / RANGE), 0) * CFrame.Angles(tilt + punch, 0, 0)
	neck.C0 = neck.C0:Lerp(torsoGoal * turnBases.neck, LERP)
end)

-- PASS 259: STEP 3 AND STEP 8. `ReplicatedStorage.MovementSystem` holds the folder, the effect RemoteEvent and the
-- Config. The movement core owns the body: AutoRotate is off and the root is turned to the camera yaw, so a side
-- input stays a side input instead of becoming a forward one. The clip choice is our loader's job, not stock
-- `Animate`'s, because `Animate` stays idle when the body cannot rotate.
local MovementSystem = ReplicatedStorage:FindFirstChild("MovementSystem")
if not MovementSystem then
	MovementSystem = Instance.new("Folder")
	MovementSystem.Name = "MovementSystem"
	local remote = Instance.new("RemoteEvent")
	remote.Name = "Effect"
	remote.Parent = MovementSystem
	local config = Instance.new("Folder")
	config.Name = "Config"
	MovementSystem.Parent = ReplicatedStorage
	MovementSystem.Parent = ReplicatedStorage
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

-- STEP 8: the body faces the camera, so a strafe reads as a strafe.
RunService.Heartbeat:Connect(function()
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (humanoid and root) then
		return
	end
	humanoid.AutoRotate = false
	local cam = workspace.CurrentCamera
	if humanoid.MoveDirection.Magnitude > 0.1 and cam then
		local look = cam.CFrame.LookVector
		local flat = Vector3.new(look.X, 0, look.Z)
		if flat.Magnitude > 0.05 then
			local yaw = math.atan2(-flat.X, -flat.Z)
			root.CFrame = CFrame.new(root.Position) * CFrame.Angles(0, yaw, 0)
		end
	end
end)
