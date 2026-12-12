--!nonstrict
-- ReplicatedStorage/Shared/PickaxeSwing
-- Pass 137: the swing is our own arc. No built-in slash and no uploaded clip.
-- Pass 140: the ARM carries the arc. The tool only holds on to the hand.
--
-- WHY THE SHOULDER
--   In this place an R15 character joints the arm with an AnimationConstraint named `RightShoulder` on
--   `RightUpperArm` (and a BallSocketConstraint under it). Its C0 is read only, but `Transform` is the channel
--   the Animator writes every frame, and it is writable. So the swing reads the arm's Transform once, adds our
--   pitch about the shoulder, and writes it back every PreSimulation - the one phase where the write holds, and
--   the phase the engine names for procedural offsets. Measured in Play on pass 140: the same -70 degree write
--   lifts the right hand from y -0.954 to +0.549 in torso space from PreSimulation, and moves it 0.000 from
--   RenderStepped or Heartbeat. On the last frame it writes the untouched pose back once and stops writing, so
--   the Animator owns the arm again. That is the whole return-to-idle rule: we never leave a value behind.
--
-- WHY THE TOOL CANNOT FLOAT
--   A Tool is held by the Weld `RightGrip` from the right hand to the Handle, and a weld is rigid: when the arm
--   turns, the hand turns, and the tool turns with it in the same frame. The weld's C0 is therefore kept at its
--   rest value while the arm swings. A rig with no shoulder joint falls back to the pass-137 grip arc, where the
--   weld carries the arc itself.
--
-- THE TIMING IS A TABLE, NOT A MAGIC CONSTANT
--   `PickaxeSwing.TIMING[tier]` holds the four phases in frames at 30 fps. `PickaxeSwing.ARCS[kind]` holds the
--   chamber, the contact pose and the shift for each kind of blow. The keys, the impact frame and the swing
--   length are all built from those two tables, so the owner can slow one tier by editing one row.
--
-- THE HIT LANDS ON THE IMPACT FRAME
--   Damage, dust and sound all hang off one call, fired when the pose clock reaches the impact frame. The
--   `GetMarkerReachedSignal` connection is kept for the day we own a clip: set `CLIP_ID` and it reads the clip's
--   own "Hit" marker, and the guard still makes the blow land once.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local PickaxeSwing = {}

local F = 1 / 30 -- one frame at 30 fps
PickaxeSwing.FPS = 30
PickaxeSwing.FRAME = F
PickaxeSwing.MARKER = "Hit"
PickaxeSwing.CLIP_ID = nil -- no built-in clip and no upload: the arc below is the swing
PickaxeSwing.ARM_JOINT = "RightShoulder" -- the AnimationConstraint that joints the arm to the torso
PickaxeSwing.ARM_AXIS = Vector3.new(1, 0, 0) -- pitch about the shoulder
-- The arm's local X pitch is measured, not guessed. Measured in Play on pass 140: from the tool-hold idle pose
-- (the right hand 0.81 studs above the torso centre) a +74 pitch lifted the hand to 2.22 studs and a -84 pitch
-- dropped it below the hips. The blade must rise over the shoulder at the chamber and come down at the seam on
-- contact, so the arm takes the table with the sign flipped: chamber -74 becomes an arm pitch of +74 (up and
-- back) and contact +84 becomes -84 (down and forward). The tool arc keeps its own sign.
PickaxeSwing.ARM_SIGN = -1
PickaxeSwing.SHIFT_STUDS = 0.26
PickaxeSwing.HITSTOP_FRAMES = 4 -- frames 8..11: the pose does not move
PickaxeSwing.HOLD_FRAMES = 5 -- frame 7 plus 4 stop frames
PickaxeSwing.IMPACT_FRAME = 7 -- 4 windup + 3 strike
PickaxeSwing.HOLD_END_FRAME = 12
PickaxeSwing.END_FRAME = 20
PickaxeSwing.IMPACT_AT = PickaxeSwing.IMPACT_FRAME * F
PickaxeSwing.SWING_SECONDS = PickaxeSwing.END_FRAME * F
PickaxeSwing.BREAK_SECONDS = PickaxeSwing.SWING_SECONDS
PickaxeSwing.CORE_SECONDS = 2.00

-- The four phases, one row per pickaxe tier. Change a row and that tier's swing changes; nothing else does.
PickaxeSwing.TIMING = {
	[1] = { windup = 4, strike = 3, hold = 5, recovery = 8 },
	[2] = { windup = 4, strike = 3, hold = 5, recovery = 8 },
	[3] = { windup = 4, strike = 3, hold = 5, recovery = 8 },
	[4] = { windup = 4, strike = 3, hold = 5, recovery = 8 },
	[5] = { windup = 4, strike = 3, hold = 5, recovery = 8 },
}

-- The pose of each blow, in degrees of pitch about the hand and studs along the haft: negative is the chamber
-- over the shoulder, positive is the arc down and past. `seconds` overrides the length (the core cut is 2 s).
PickaxeSwing.ARCS = {
	swing = { chamber = -74, contact = 84, hold = 84, shift = 0.26, contactShift = 0.22 },
	breaking = { chamber = -88, contact = 96, hold = 96, shift = 0.28, contactShift = 0.24 },
	coreCut = { chamber = -78, contact = 88, hold = 96, shift = 0.24, contactShift = 0.22, seconds = 2.00 },
}

local function ease(t)
	return t * t * (3 - 2 * t)
end

-- The four phases for a tier, with the impact frame and the end frame added.
local function phasesFor(tier: number?)
	local row = PickaxeSwing.TIMING[math.clamp(math.floor(tonumber(tier) or 1), 1, 5)]
	local windup, strike, hold, recovery = row.windup, row.strike, row.hold, row.recovery
	local impact = windup + strike
	return {
		windup = windup,
		strike = strike,
		hold = hold,
		recovery = recovery,
		impact = impact,
		holdEnd = impact + hold,
		finish = impact + hold + recovery,
	}
end
PickaxeSwing.phasesFor = phasesFor

-- One track built from the two tables: { duration, strike, holdEnd, keys }.
local function buildTrack(kind: string, tier: number?)
	local arc = PickaxeSwing.ARCS[kind] or PickaxeSwing.ARCS.swing
	local p = phasesFor(tier)
	if arc.seconds then
		local total = math.max(p.impact + p.hold + 1, math.floor(arc.seconds * PickaxeSwing.FPS + 0.5))
		p = { windup = p.windup, strike = p.strike, hold = p.hold, recovery = total - p.impact - p.hold,
			impact = p.impact, holdEnd = p.impact + p.hold, finish = total }
	end
	local impactAt = p.impact * F
	local holdAt = p.holdEnd * F
	local endAt = p.finish * F
	return {
		duration = endAt,
		strike = impactAt,
		holdEnd = holdAt,
		impactFrame = p.impact,
		phases = p,
		keys = {
			{ t = 0, pitch = 0, shift = 0 },
			{ t = p.windup * F, pitch = arc.chamber, shift = arc.shift }, -- the chamber, its own silhouette
			{ t = impactAt, pitch = arc.contact, shift = arc.contactShift }, -- the pick meets the seam
			{ t = holdAt, pitch = arc.hold, shift = arc.contactShift }, -- held: impact plus the hitstop
			{ t = endAt, pitch = 0, shift = 0 }, -- recover
		},
	}
end

local function sampleTrack(track, time)
	local keys = track.keys
	local t = math.clamp(time or 0, 0, track.duration)
	if t <= keys[1].t then
		return { pitch = keys[1].pitch, shift = keys[1].shift }
	end
	for i = 1, #keys - 1 do
		local a, b = keys[i], keys[i + 1]
		if t >= a.t and t <= b.t then
			local span = b.t - a.t
			local k = if span > 0 then ease((t - a.t) / span) else 1
			return {
				pitch = a.pitch + (b.pitch - a.pitch) * k,
				shift = a.shift + (b.shift - a.shift) * k,
			}
		end
	end
	local last = keys[#keys]
	return { pitch = last.pitch, shift = last.shift }
end

-- The pose at a moment of a track. Pure: no instances, so the tests and the log read the same numbers.
function PickaxeSwing.frame(kind, time, tier)
	local track = buildTrack(kind or "swing", tier)
	return sampleTrack(track, time)
end

-- The offset the weld's C0 gets: a turn about the hand, then a short push along the haft.
function PickaxeSwing.offset(pose)
	local shift = math.clamp(pose.shift or 0, -PickaxeSwing.SHIFT_STUDS, PickaxeSwing.SHIFT_STUDS)
	return CFrame.Angles(math.rad(pose.pitch or 0), 0, 0) * CFrame.new(0, 0, -shift)
end

local function handOf(character)
	return character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
end

-- The weld the tool is actually held by: RightGrip under the hand, or the first Weld on the Handle.
local function weldOf(character)
	local hand = handOf(character)
	local grip = hand and hand:FindFirstChild("RightGrip")
	if grip and grip:IsA("Weld") then
		return grip
	end
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") then
			local handle = child:FindFirstChild("Handle")
			local weld = handle and handle:FindFirstChildOfClass("Weld")
			if weld then
				return weld
			end
		end
	end
	return nil
end

-- The tool in the hand, found by walking the character, so the loop never depends on an old table.
local function toolOf(character)
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return child, child:FindFirstChild("Handle")
		end
	end
	return nil
end

-- The joint the arc rides on. R15 here: RightUpperArm.RightShoulder, an AnimationConstraint.
-- A Motor6D rig answers to the same call, because both expose Transform as the animated channel.
local function shoulderOf(character)
	local upper = character:FindFirstChild("RightUpperArm") or character:FindFirstChild("Right Arm")
	if not upper then
		return nil
	end
	local joint = upper:FindFirstChild(PickaxeSwing.ARM_JOINT) or upper:FindFirstChild("Right Shoulder")
	if not joint then
		return nil
	end
	if joint.ClassName == "AnimationConstraint" or joint:IsA("Motor6D") then
		return joint
	end
	return nil
end

-- The arm's own pose, so a proof can read an angle instead of a CFrame.
function PickaxeSwing.armPose(joint): CFrame?
	if not joint then
		return nil
	end
	local ok, value = pcall(function()
		return joint.Transform
	end)
	return if ok then value else nil
end

-- Degrees between the idle pose and the posed one: what the shoulder actually did.
function PickaxeSwing.armAngle(base, posed): number
	if not base or not posed then
		return 0
	end
	local dot = base.LookVector:Dot(posed.LookVector)
	return math.deg(math.acos(math.clamp(dot, -1, 1)))
end

-- Read the Animator's pose once, then add our pitch to it for as long as the swing runs. The base is kept, not
-- re-read, so the swing cannot stack a rotation on itself; and the last call writes the base back untouched.
-- Called from the PreSimulation loop only: every other phase loses the write before the joint is solved.
local function driveArm(character, joint, state, pose, done)
	local current = PickaxeSwing.armPose(joint)
	if not current then
		return
	end
	if not state.armBase then
		state.armBase = current
	end
	local target = state.armBase
	if not done then
		local applied = (pose.pitch or 0) * PickaxeSwing.ARM_SIGN
		target = state.armBase * CFrame.Angles(math.rad(applied), 0, 0)
		character:SetAttribute("HG_ArmPitch", applied)
	end
	local ok, err = pcall(function()
		joint.Transform = target
	end)
	if not ok and not state.armErr then
		state.armErr = tostring(err)
		character:SetAttribute("HG_ArmErr", state.armErr)
	end
end

local function tierOf(character): number
	local tool = toolOf(character)
	local tier = tool and tool:GetAttribute("Tier")
	if type(tier) == "number" then
		return math.clamp(math.floor(tier), 1, 5)
	end
	local player = Players:GetPlayerFromCharacter(character)
	local pick = player and player:GetAttribute("BETA_Pick")
	if type(pick) == "number" then
		return math.clamp(math.floor(pick), 1, 5)
	end
	return 1
end

local held = {} -- character -> { weld = Weld, rest = CFrame, tool = Tool }
local active = {} -- character -> the swing state
local streak = {} -- character -> { first = CFrame of the arm before the first swing, swings = n }
-- The arm pose at the moment the pickaxe is equipped, before any swing has touched the shoulder. This is the
-- pose every swing returns to. It is recorded once per equip, never re-sampled, so a swing cannot inherit a
-- pose that an earlier swing left behind: measured in Play on pass 140, a re-sampled base walked the hand from
-- y -0.954 to +0.806 in torso space over ten swings while every single swing looked like it had returned.
local anchors = {} -- character -> CFrame

-- The camera shake is the one piece of screen movement a player may want, so it is off unless the player asks:
-- `/shake` sets HG_CamShake on the local player, and neither the hit nor the seam depends on it.
local function shakeOn(character): boolean
	local player = Players:GetPlayerFromCharacter(character)
	return player ~= nil and player:GetAttribute("HG_CamShake") == true
end

-- Proof only: slow the swing for a still, so a camera can catch the chamber and the contact pose. The pose,
-- the marker and the arc are the real ones; only the clock runs slower. Off unless HG_SwingSlow is set.
-- Proof only: park the pose on the contact frame so a still can show the arm and the tool there.
local function holdOn(character): boolean
	local player = Players:GetPlayerFromCharacter(character)
	return player ~= nil and player:GetAttribute("HG_SwingHold") == true
end

local function slowFactor(character): number
	local player = Players:GetPlayerFromCharacter(character)
	local slow = player and player:GetAttribute("HG_SwingSlow")
	if type(slow) == "number" and slow > 0 and slow <= 1 then
		return slow
	end
	return 1
end

-- Four frames of a small camera dip, and no more: the eye reads the stop, not a shake.
local function camShake(character)
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	task.spawn(function()
		for frame = 1, PickaxeSwing.HITSTOP_FRAMES do
			local k = (PickaxeSwing.HITSTOP_FRAMES - frame + 1) / PickaxeSwing.HITSTOP_FRAMES
			humanoid.CameraOffset = Vector3.new(0, -0.09 * k, 0)
			RunService.RenderStepped:Wait()
		end
		humanoid.CameraOffset = Vector3.zero
	end)
end

-- The blow. One call per swing, from the clip's marker when CLIP_ID is set, else from the pose clock.
local function fireImpact(character, state)
	if state.fired then
		return
	end
	state.fired = true
	state.hitAt = state.elapsed
	state.hitFrame = state.track.impactFrame
	character:SetAttribute("HG_ImpactFrame", state.hitFrame)
	character:SetAttribute("HG_ImpactAt", state.hitAt)
	character:SetAttribute("HG_ImpactRenderAt", state.elapsed)
	character:SetAttribute("HG_ImpactSource", state.markerSource)
	character:SetAttribute("HG_MarkerWall", workspace:GetServerTimeNow())
	print(string.format("[Swing] marker %s: frame %d at %.4f s (%s)",
		PickaxeSwing.MARKER, state.hitFrame, state.hitAt, state.markerSource))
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

-- Read the clip's own marker when we have a clip. With CLIP_ID nil this does nothing, and the pose clock above
-- raises the same named marker at the impact frame instead.
local function connectClip(character, state)
	if not PickaxeSwing.CLIP_ID then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if not animator then
		return
	end
	local animation = Instance.new("Animation")
	animation.AnimationId = "rbxassetid://" .. tostring(PickaxeSwing.CLIP_ID)
	local ok, track = pcall(function()
		return animator:LoadAnimation(animation)
	end)
	if not ok or not track then
		return
	end
	track.Priority = Enum.AnimationPriority.Action
	track.Looped = false
	pcall(function()
		track:Play(0.03)
	end)
	local okSignal, signal = pcall(function()
		return track:GetMarkerReachedSignal(PickaxeSwing.MARKER)
	end)
	if okSignal and signal then
		state.markerConnection = signal:Connect(function()
			state.markerSource = "clip keyframe marker"
			fireImpact(character, state)
		end)
	end
	state.animation = track
end

-- Bind on equip: keep the weld the engine made, record its rest C0, and let it go on unequip.
function PickaxeSwing.attach(tool, character)
	if not character or not tool or not tool:IsA("Tool") then
		return nil
	end
	local weld = weldOf(character)
	if not weld then
		return nil
	end
	held[character] = { weld = weld, rest = weld.C0, tool = tool }
	local joint = shoulderOf(character)
	if joint then
		anchors[character] = PickaxeSwing.armPose(joint)
	end
	return weld
end

-- Unequip: put the weld back where it was and stop writing.
function PickaxeSwing.detach(tool, character)
	local record = character and held[character]
	if record and record.weld and record.weld.Parent then
		record.weld.C0 = record.rest
	end
	if character then
		local running = active[character]
		if running and running.markerConnection then
			running.markerConnection:Disconnect()
		end
		held[character] = nil
		active[character] = nil
	end
	return true
end

function PickaxeSwing.play(character, kind, onImpact)
	if not character then
		return 0
	end
	local tool = toolOf(character)
	if not tool then
		print("[Swing] no pickaxe in the hand: no swing")
		return 0
	end
	local tier = tierOf(character)
	local track = buildTrack(kind or "swing", tier)
	local state = { track = track, elapsed = 0, tier = tier, onImpact = onImpact, fired = false,
		markerSource = "pose clock, frame " .. tostring(track.impactFrame), slow = slowFactor(character),
		holdAt = nil, armBase = anchors[character] }
	active[character] = state
	connectClip(character, state)
	character:SetAttribute("HG_SwingArm", "shoulder arc, tier " .. tostring(tier))
	-- Proof recorder, on the game's own client: the handle's angle against the hand and its world position at
	-- rest, at the chamber and at the contact frame, plus how long the contact pose held.
	local _, handle = toolOf(character)
	local jointForArm = shoulderOf(character)
	local armPart = character:FindFirstChild("RightUpperArm") or character:FindFirstChild("Right Arm")
	local armRest = if armPart then armPart.CFrame else nil
	if handle and handle:IsA("BasePart") then
		task.spawn(function()
			local restCF = handle.CFrame
			local chamberAt = track.phases.windup * F
			local contactAt = track.strike
			local function moved(cf): number
				return math.deg(math.acos(math.clamp(restCF.LookVector:Dot(cf.LookVector), -1, 1)))
			end
			character:SetAttribute("HG_ToolAt0", moved(restCF))
			character:SetAttribute("HG_HandleAt0", restCF.Position)
			local t, peak = 0, 0
			local gotChamber, gotContact = false, false
			local contactCF, contactTime, holdEnd = nil, nil, nil
			local last = os.clock()
			while t < track.duration / (state.slow or 1) + 0.05 do
				RunService.RenderStepped:Wait()
				local now = os.clock()
				t += (now - last) * (state.slow or 1)
				last = now
				local ang = moved(handle.CFrame)
				if ang > peak then
					peak = ang
				end
				if t >= chamberAt and not gotChamber then
					gotChamber = true
					character:SetAttribute("HG_ToolChamber", ang)
					character:SetAttribute("HG_HandleChamber", handle.CFrame.Position)
				end
				if t >= contactAt and not gotContact then
					gotContact = true
					contactCF, contactTime = handle.CFrame, t
					character:SetAttribute("HG_ToolContact", ang)
					character:SetAttribute("HG_HandleContact", handle.CFrame.Position)
				end
				if contactCF and not holdEnd then
					local drift = math.deg(math.acos(math.clamp(contactCF.LookVector:Dot(handle.CFrame.LookVector), -1, 1)))
					if drift > 1.5 then
						holdEnd = t
					end
				end
			end
			character:SetAttribute("HG_ToolPeak", peak)
			character:SetAttribute("HG_HoldSeconds", if contactTime and holdEnd then holdEnd - contactTime else -1)
			character:SetAttribute("HG_HoldFrames", if contactTime and holdEnd then
				math.floor((holdEnd - contactTime) * PickaxeSwing.FPS + 0.5) else -1)
		end)
	end
	-- Pass 140 proof: what the shoulder did, and whether the tool stayed in the hand. Both are attributes on
	-- the character, read on the client that played the swing.
	if jointForArm and armPart and armRest and handle and handle:IsA("BasePart") then
		task.spawn(function()
			local waited = 0
			while not state.armBase and waited < 0.5 do
				RunService.RenderStepped:Wait()
				waited += 0.05
			end
			local base = state.armBase
			if not base then
				return
			end
			local s = streak[character]
			if not s then
				s = { first = armRest, swings = 0 }
				streak[character] = s
			end
			local hand = character:FindFirstChild("RightHand")
			local restGap = if hand then (handle.Position - (hand :: BasePart).Position).Magnitude else 0
			local chamberAt = track.phases.windup * F
			local contactAt = track.strike
			local t, last, peak, lag = 0, os.clock(), 0, 0
			local gotWindup, gotContact, bestDelta = nil, false, math.huge
			while t < track.duration / (state.slow or 1) + 0.05 do
				RunService.RenderStepped:Wait()
				local now = os.clock()
				t += (now - last) * (state.slow or 1)
				last = now
				local ang = PickaxeSwing.armAngle(armRest, armPart.CFrame)
				if ang > peak then
					peak = ang
				end
				if hand then
					local gap = (handle.Position - (hand :: BasePart).Position).Magnitude
					local dev = math.abs(gap - restGap)
					if dev > lag then
						lag = dev
					end
				end
				-- the chamber is a peak, not a threshold: take the frame nearest the key, so a 15 fps sample
				-- cannot read the arc halfway down and call it the windup
				local delta = math.abs(t - chamberAt)
				if delta < bestDelta then
					bestDelta = delta
					gotWindup = ang
				end
				if t >= contactAt and not gotContact then
					gotContact = true
					character:SetAttribute("HG_ArmContact", ang)
				end
			end
			character:SetAttribute("HG_ArmWindup", gotWindup or 0)
			character:SetAttribute("HG_ArmPeak", peak)
			character:SetAttribute("HG_ToolLag", lag)
			character:SetAttribute("HG_ArmRest", PickaxeSwing.armAngle(armRest, armPart.CFrame))
			s.swings += 1
			character:SetAttribute("HG_ArmSwings", s.swings)
			character:SetAttribute("HG_ArmDrift", PickaxeSwing.armAngle(s.first, armPart.CFrame))
		end)
	end
	print(string.format("[Swing] arc: tier %d, %d frames, impact frame %d at %.4f s",
		tier, math.floor(track.duration * PickaxeSwing.FPS + 0.5), track.impactFrame, track.strike))
	return track.duration
end

function PickaxeSwing.stop(character)
	active[character] = nil
end

function PickaxeSwing.length(kind)
	return buildTrack(kind or "swing", 1).duration
end

-- Put every joint we touched back where it was. No idle pose: the character's own Animate clip owns the arms.
function PickaxeSwing.release(character)
	local record = character and held[character]
	local state = character and active[character]
	if state and state.markerConnection then
		state.markerConnection:Disconnect()
	end
	if record and record.weld and record.weld.Parent and record.rest then
		pcall(function()
			record.weld.C0 = record.rest
		end)
	end
	-- and the arm goes back to the pose the Animator gave it, once
	if character then
		local joint = shoulderOf(character)
		local base = state and state.armBase
		if joint and base then
			pcall(function()
				joint.Transform = base
			end)
		end
	end
	if character then
		active[character] = nil
	end
	return true
end

function PickaxeSwing.idle(character)
	return PickaxeSwing.release(character)
end

-- A respawn releases every joint, so the swing can never hold a tool through a respawn.
local function watchPlayer(player)
	player.CharacterAdded:Connect(function(character)
		held[character] = nil
		active[character] = nil
		task.wait(0.2)
	end)
end
for _, player in ipairs(Players:GetPlayers()) do
	watchPlayer(player)
end
Players.PlayerAdded:Connect(watchPlayer)

-- One loop for every character, in PreSimulation: the phase where a Transform write reaches the shoulder.
-- It re-reads the weld each frame, so a weld rebuilt by an equip is picked up.
RunService.PreSimulation:Connect(function(dt)
	for character, state in pairs(active) do
		if not character.Parent then
			active[character] = nil
			continue
		end
		local _, handle = toolOf(character)
		local record = held[character]
		if not record or not record.weld or not record.weld.Parent then
			local weld = weldOf(character)
			if weld and handle then
				record = { weld = weld, rest = weld.C0 }
				held[character] = record
			end
		end
		state.elapsed += dt * (state.slow or 1)
		-- proof only: HG_SwingHold parks the pose on the contact frame so a camera can catch it. It is re-read
		-- every frame, so clearing the attribute lets the swing finish and the arm go back to the idle pose.
		state.holdAt = if holdOn(character) then state.track.strike else nil
		if state.holdAt and state.elapsed > state.holdAt then
			state.elapsed = state.holdAt
		end
		-- the impact frame: the blow lands here, not at the click and not at the end of the swing
		if not state.fired and state.elapsed >= state.track.strike then
			fireImpact(character, state)
		end
		local done = state.elapsed > state.track.duration
		local pose = sampleTrack(state.track, state.elapsed)
		local joint = shoulderOf(character)
		if joint then
			-- the arm is the swing
			driveArm(character, joint, state, pose, done)
			-- and the tool stays welded to the hand at its rest grip, so it cannot float or lag
			if record and record.weld and record.weld.Parent and record.weld.C0 ~= record.rest then
				record.weld.C0 = record.rest
			end
		elseif record and record.weld and record.weld.Parent and handle then
			-- no shoulder joint on this rig: the grip weld carries the arc, as it did in pass 137
			record.weld.C0 = if done then record.rest else record.rest * PickaxeSwing.offset(pose)
		end
		if done and state.markerConnection then
			state.markerConnection:Disconnect()
			state.markerConnection = nil
		end
		if done and state.animation then
			state.animation:Stop(0.05)
		end
		if done then
			active[character] = nil
		end
	end
end)

PickaxeSwing.Players = Players

return PickaxeSwing
