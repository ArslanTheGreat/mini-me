--!nonstrict
-- StarterPlayerScripts/BetaClient/FootDust
-- Pass 303: foot dust and the footstep sound on one beat.
-- PASS 309: JUMP-AND-CRATER. The same landing event (drop >= 8 studs) places one of 4 pooled crater
--   decals: a fully transparent anchored Part with a Decal, 10 studs across at 8 studs of fall up to 16 at
--   30+, faded from 0 to 1 over 2.5 s and returned to the pool. Nothing is made on landing and floor
--   geometry is never moved or removed.
-- PASS 332: FOOTSTEPS. A small puff of ground dust at each footfall, and a sound on the exact contact
--   frame: walk 24 frames at 30 fps with contacts at 6 and 18 (0.400 s apart); sprint 18 frames at 30 fps
--   with contacts at 4.5 and 13.5 (0.300 s apart), and none while the body is in the air. Soft ground keeps
--   the current grass step unchanged; stone and wood use a clip-clop step. One bigger puff on landing,
--   sized by the height fallen and capped, so a long drop cannot white out the screen.
--
-- WHAT IT COSTS
--   One dust part, 1 ParticleEmitter and 2 Sounds (the soft step and the hard clip-clop) for the whole
--   client, made once and moved to the foot that is down, plus a fixed pool of 4 crater parts with one
--   Decal each, made once at start-up. No part, emitter, decal or sound is made per step or per landing.
--   The folder is `workspace.HG_FootDust` and it is local to this client: another player does not see
--   this player's dust.
--
-- WHERE THE LOOK COMES FROM
--   `server/MineAir.luau` already pools a dust emitter with the same texture and grey-tan colour, Rate 0 and
--   `:Emit(n)`, for pick hits. This file reuses that look and that pooled shape so the foot dust matches the
--   mine dust. The soft sound is Roblox's grass step `rbxassetid://9064714296`, the id pass 276 used. The
--   hard sound is Roblox's stock wood step `rbxassetid://9065052688` from the same Roblox footstep set.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer

local FootDust = {}

FootDust.CONFIG = {
	enabled = true,
	-- PASS 332: the contact frames from MoveClip. Walk is 24 frames at 30 fps with contacts at 6 and 18
	-- (0.200 s and 0.600 s, 0.400 s apart). Sprint is 18 frames at 30 fps with contacts at 4.5 and 13.5
	-- (0.150 s and 0.450 s, 0.300 s apart). Phase 0.25 is the right foot down and 0.75 is the left.
	fps = 30,
	walk = { frames = 24, contacts = { 6, 18 } },
	sprint = { frames = 18, contacts = { 4.5, 13.5 } },
	walkSpeed = 18,
	sprintSpeed = 26,
	quietSpeed = 0.8,
	-- A step only while really walking. Half the walk speed ignores a small drift or a creep, so nothing
	-- fires at rest or while pushed a little; the phase also resets there so no stale contact can land.
	minStepSpeed = 9.0,
	-- The stock GMod step assets are long multi-step clips (about 6 s). One contact plays only this short
	-- slice and stops it, and the next contact or standing still stops it sooner if needed.
	soundSeconds = 0.22,
	-- the soft step pass 276 used: grass, leafy grass and soft ground keep this sound unchanged.
	-- One Sound is reused; the pitch cycles so it does not machine-gun.
	soundId = "rbxassetid://9064714296",
	soundVolume = 0.35,
	soundRollOff = 60,
	soundPitch = { 0.92, 0.96, 1.00, 1.04 },
	-- PASS 332: hard ground (stone and wood) uses Roblox's stock wood step as the clip-clop, from the same
	-- Roblox footstep set as the grass step. Its volume stays under the sprint wind whoosh (0.25), and its
	-- pitch cycles slightly per contact so it does not sound robotic.
	hardSoundId = "rbxassetid://9065052688",
	hardSoundVolume = 0.22,
	hardPitch = { 0.95, 0.98, 1.01, 1.04 },
	hardMaterials = {
		Stone = true,
		Slate = true,
		Basalt = true,
		Granite = true,
		Marble = true,
		Limestone = true,
		Rock = true,
		Sandstone = true,
		Brick = true,
		Cobblestone = true,
		Concrete = true,
		Pavement = true,
		Asphalt = true,
		Wood = true,
		WoodPlanks = true,
	},
	-- the pooled look, the same texture and colour family as `MineAir`'s dust
	texture = "rbxasset://textures/particles/smoke_main.dds",
	-- PASS 303: paler than the sand and the slate alike, so the puff reads on both (the first grey-tan was
	-- the same colour as the ground and could not be seen in a frame)
	colour = Color3.fromRGB(246, 240, 230),
	lightEmission = 0.35,
	spread = 60,
	rise = 1.5,
	-- one step: 4 small puffs, 0.35 to 0.5 s, about a stud wide at its end so a phone still reads it
	stepCount = 5,
	stepSize = { 0.45, 1.25 },
	stepLife = { 0.40, 0.55 },
	stepSpeed = { 1.1, 2.2 },
	-- the landing: grows with the fall height up to `landCap` studs, and stops there
	landCap = 8,
	minDrop = 1.5,
	landCount = { 6, 26 },
	landSize = { 0.60, 2.60 },
	landLife = { 0.70, 1.10 },
	landSpeed = { 1.6, 3.4 },
}

local CONFIG = FootDust.CONFIG

-- A real step only when the player is on the floor and actually moving above the walk threshold.
local function canStep(speed: number, grounded: boolean): boolean
	if grounded ~= true then
		return false
	end
	if type(speed) ~= "number" and type(speed) ~= "string" then speed = 0 end; local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end; return s >= CONFIG.minStepSpeed
end

-- PASS 328: THE INDENTATION AND THE CHUNKS. The old big dark CrackedLava disc is gone. The pooled slot
-- is now a small, almost-clear earth-tinted disc with a soft smoke Decal tinted dark earth, so it reads as
-- pushed-in ground rather than a hole or a black disc. A separate fixed pool of small Slate rock chunks is
-- tossed out to both sides on landing: they arc up, fall back to the landing height, rest for a beat, and
-- fade out. Every part is anchored, non-colliding, non-querying and non-touching; no part is made after
-- start-up and no floor part is touched.
local CRATER_IMAGE = "rbxasset://textures/particles/smoke_main.dds"

FootDust.CRATER = {
	slots = 4,
	minFall = 8,
	growFrom = 8,
	growTo = 30,
	sizeAtMin = 5.0,
	sizeAtMax = 7.5,
	fade = 2.5,
	lift = 0.03,
	maxTiltDegrees = 35,
	respawnSkip = 1.0,
	thickness = 0.04,
	park = Vector3.new(0, -500, 0),
	decalFace = Enum.NormalId.Top,
	tint = Color3.fromRGB(126, 110, 90),
	startTransparency = 0.60,
	decalTint = Color3.fromRGB(70, 60, 50),
	texture = CRATER_IMAGE,
	shape = Enum.PartType.Cylinder,
	material = Enum.Material.SmoothPlastic,
	decalOpacity = 0.65,
	chunkPool = 16,
	chunkBurst = 8,
	chunkMinSize = 0.20,
	chunkMaxSize = 0.52,
	chunkSpeed = { 4.5, 7.5 },
	chunkUp = { 5.0, 8.0 },
	chunkLife = { 1.35, 1.75 },
	chunkFade = 0.55,
	chunkGravity = 24,
	chunkColour = Color3.fromRGB(92, 84, 76),
	chunkMaterial = Enum.Material.Slate,
}

local CRATER = FootDust.CRATER

local folder, host, emitter, sound, hardSound
local craterFolder, craterAt, chunkAt = nil, 0, 0
local craterSlots, craterDecals, craterTweens, craterTokens = {}, {}, {}, {}
local chunkSlots, chunkStates = {}, {}
local counts = { steps = 0, hardSteps = 0, softSteps = 0, landings = 0, emits = 0, craters = 0, craterActive = 0, chunks = 0, chunkActive = 0 }
local state = { clock = 0, phase = 0, pitch = 0, airPeak = nil, airTime = 0, wasAir = false, humanoid = nil, spawnedAt = 0, soundToken = 0, protectUntil = 0 }

local function num(min: number, max: number): NumberRange
	if type(min) ~= "number" and type(min) ~= "string" then min = 0 end; if type(max) ~= "number" and type(max) ~= "string" then max = 0 end; min = tonumber(min) or 0; max = tonumber(max) or 0; if min ~= min or math.abs(min) == math.huge then min = 0 end; if max ~= max or math.abs(max) == math.huge then max = 0 end; if max < min then max = min end
	return NumberRange.new(min, max)
end

local function seq(min: number, max: number): NumberSequence
	if type(min) ~= "number" and type(min) ~= "string" then min = 0 end; if type(max) ~= "number" and type(max) ~= "string" then max = 0 end; min = tonumber(min) or 0; max = tonumber(max) or 0; if min ~= min or math.abs(min) == math.huge then min = 0 end; if max ~= max or math.abs(max) == math.huge then max = 0 end; if max < min then max = min end
	return NumberSequence.new({
		NumberSequenceKeypoint.new(0, min),
		NumberSequenceKeypoint.new(0.5, (min + max) * 0.5),
		NumberSequenceKeypoint.new(1, max),
	})
end

-- Returns true when the contact phase crosses one of the two foot-down frames.
local function crossed(prev: number, curr: number, at: number): boolean
	if type(prev) ~= "number" or type(curr) ~= "number" or type(at) ~= "number" or prev ~= prev or curr ~= curr or at ~= at or math.abs(prev) == math.huge or math.abs(curr) == math.huge or math.abs(at) == math.huge then return false end
	if curr >= prev then
		return prev < at and curr >= at
	end
	return prev < at or curr >= at
end

-- The two contacts in one gait cycle: right foot at frame 6 of 24 (phase 0.25), left at 18 (phase 0.75).
local function contactFrames(prev: number, curr: number): (boolean, boolean)
	if type(prev) ~= "number" or prev ~= prev or math.abs(prev) == math.huge then return false, false end
	if type(curr) ~= "number" or curr ~= curr or math.abs(curr) == math.huge then return false, false end
	local rightAt = CONFIG.walk.contacts[1] / CONFIG.walk.frames
	local leftAt = CONFIG.walk.contacts[2] / CONFIG.walk.frames
	return crossed(prev, curr, rightAt), crossed(prev, curr, leftAt)
end

-- Stone and wood are hard; grass, leafy grass and every other material keep the soft step.
local function isHard(material): boolean
	if material == nil then
		return false
	end
	local ok, hard = pcall(function() return CONFIG.hardMaterials[material.Name] == true end)
	return ok and hard == true
end

-- the one part, the one emitter and the two sounds. Made once; nothing here is made again.
local function build(): boolean
	if folder and folder.Parent and host and host.Parent and sound and hardSound and craterFolder and craterFolder.Parent
		and #craterSlots == CRATER.slots then
		return true
	end
	local old = workspace:FindFirstChild("HG_FootDust")
	if old then
		old:Destroy()
	end
	folder = Instance.new("Folder")
	folder.Name = "HG_FootDust"
	folder.Parent = workspace

	host = Instance.new("Part")
	host.Name = "DustSlot"
	host.Size = Vector3.new(0.1, 0.1, 0.1)
	host.Transparency = 1
	host.Anchored = true
	host.CanCollide = false
	host.CanQuery = false
	host.CanTouch = false
	host.CastShadow = false
	host.CFrame = CFrame.new(0, -500, 0)
	host.Parent = folder

	emitter = Instance.new("ParticleEmitter")
	emitter.Name = "Dust"
	emitter.Texture = CONFIG.texture
	emitter.Color = ColorSequence.new(CONFIG.colour)
	emitter.LightEmission = CONFIG.lightEmission
	emitter.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.10),
		NumberSequenceKeypoint.new(0.45, 0.45),
		NumberSequenceKeypoint.new(1, 1),
	})
	emitter.Size = seq(CONFIG.stepSize[1], CONFIG.stepSize[2])
	emitter.Lifetime = num(CONFIG.stepLife[1], CONFIG.stepLife[2])
	emitter.Speed = num(CONFIG.stepSpeed[1], CONFIG.stepSpeed[2])
	emitter.SpreadAngle = Vector2.new(CONFIG.spread, CONFIG.spread)
	emitter.Acceleration = Vector3.new(0, CONFIG.rise, 0)
	emitter.Rate = 0
	emitter.Enabled = true
	emitter.Parent = host

	sound = Instance.new("Sound")
	sound.Name = "Step"
	sound.SoundId = CONFIG.soundId
	sound.Volume = CONFIG.soundVolume
	sound.RollOffMaxDistance = CONFIG.soundRollOff
	sound.Looped = false
	sound.PlayOnRemove = false
	sound.Parent = host

	-- PASS 332: the second pooled Sound is the hard-ground clip-clop. No Sound is made per step.
	hardSound = Instance.new("Sound")
	hardSound.Name = "HardStep"
	hardSound.SoundId = CONFIG.hardSoundId
	hardSound.Volume = CONFIG.hardSoundVolume
	hardSound.RollOffMaxDistance = CONFIG.soundRollOff
	hardSound.Looped = false
	hardSound.PlayOnRemove = false
	hardSound.Parent = host

	folder:SetAttribute("Slots", 1)
	folder:SetAttribute("Parts", 1)
	folder:SetAttribute("Emitters", 1)
	folder:SetAttribute("Sounds", 2)
	folder:SetAttribute("SoftSoundId", CONFIG.soundId)
	folder:SetAttribute("HardSoundId", CONFIG.hardSoundId)
	folder:SetAttribute("SoundSeconds", CONFIG.soundSeconds)
	folder:SetAttribute("MinStepSpeed", CONFIG.minStepSpeed)
	folder:SetAttribute("ContactWalk", string.format("%.4f", (CONFIG.walk.contacts[2] - CONFIG.walk.contacts[1]) / CONFIG.fps))
	folder:SetAttribute("ContactSprint", string.format("%.4f", (CONFIG.sprint.contacts[2] - CONFIG.sprint.contacts[1]) / CONFIG.fps))

	-- PASS 309: the crater pool. 4 parts and 4 decals, made once here and reused forever after.
	craterFolder = Instance.new("Folder")
	craterFolder.Name = "CraterPool"
	craterFolder.Parent = folder
	for index = 1, CRATER.slots do
		local slot = Instance.new("Part")
		slot.Name = "CraterSlot" .. index
		slot.Anchored = true
		slot.CanCollide = false
		slot.CanQuery = false
		slot.CanTouch = false
		slot.CastShadow = false
		slot.Massless = true
		slot.Transparency = 1
		slot.Shape = CRATER.shape
		slot.Material = CRATER.material
		slot.Color = CRATER.tint
		slot.Size = Vector3.new(CRATER.thickness, CRATER.sizeAtMin, CRATER.sizeAtMin)
		slot.CFrame = CFrame.new(CRATER.park)
		slot:SetAttribute("Active", false)
		local decal = Instance.new("Decal")
		decal.Name = "CraterDecal"
		decal.Face = CRATER.decalFace
		decal.Texture = CRATER.texture
		decal.Color3 = CRATER.tint
		decal.Transparency = 1
		decal.Parent = slot
		slot.Parent = craterFolder
		craterSlots[index] = slot
		craterDecals[index] = decal
	end
	-- PASS 328: the fixed rock-chunk pool. Small Slate blocks, parked out of sight, made once here.
	for index = 1, CRATER.chunkPool do
		local chunk = Instance.new("Part")
		chunk.Name = "RockChunk" .. index
		chunk.Anchored = true
		chunk.CanCollide = false
		chunk.CanQuery = false
		chunk.CanTouch = false
		chunk.CastShadow = false
		chunk.Massless = true
		chunk.Transparency = 1
		chunk.Material = CRATER.chunkMaterial
		chunk.Color = CRATER.chunkColour
		chunk.Size = Vector3.new(CRATER.chunkMinSize, CRATER.chunkMinSize, CRATER.chunkMinSize)
		chunk.CFrame = CFrame.new(CRATER.park)
		chunk:SetAttribute("Active", false)
		chunk.Parent = craterFolder
		chunkSlots[index] = chunk
		chunkStates[index] = {
			active = false, age = 0, life = 0, pos = CRATER.park, vel = Vector3.zero,
			ground = CRATER.park, normal = Vector3.new(0, 1, 0), rot = CFrame.identity,
			spinAxis = Vector3.xAxis, spin = 0,
		}
	end
	craterFolder:SetAttribute("Slots", CRATER.slots)
	craterFolder:SetAttribute("Parts", CRATER.slots + CRATER.chunkPool)
	craterFolder:SetAttribute("ChunkPool", CRATER.chunkPool)
	craterFolder:SetAttribute("ChunkActive", 0)
	craterFolder:SetAttribute("Chunks", 0)
	craterFolder:SetAttribute("Active", 0)
	craterFolder:SetAttribute("Craters", 0)
	folder:SetAttribute("CraterSlots", CRATER.slots)
	folder:SetAttribute("CraterParts", CRATER.slots + CRATER.chunkPool)
	folder:SetAttribute("ChunkPool", CRATER.chunkPool)
	folder:SetAttribute("ChunkActive", 0)
	folder:SetAttribute("CraterActive", 0)
	folder:SetAttribute("Craters", 0)
	return true
end

-- one puff at a point in the world, from the one emitter. No instance is made.
local function puff(at: Vector3, count: number, sizeMin: number, sizeMax: number,
	lifeMin: number, lifeMax: number, speedMin: number, speedMax: number): ()
	if not build() or not emitter then
		return
	end
	if typeof(at) ~= "Vector3" and type(at) ~= "table" then return end
	local ax, ay, az = at.X, at.Y, at.Z
	if type(ax) ~= "number" and type(ax) ~= "string" then ax = 0 end; if type(ay) ~= "number" and type(ay) ~= "string" then ay = 0 end; if type(az) ~= "number" and type(az) ~= "string" then az = 0 end
	ax, ay, az = tonumber(ax) or 0, tonumber(ay) or 0, tonumber(az) or 0
	if ax ~= ax or ay ~= ay or az ~= az or math.abs(ax) == math.huge or math.abs(ay) == math.huge or math.abs(az) == math.huge then return end
	if type(count) ~= "number" and type(count) ~= "string" then count = 1 end; count = tonumber(count) or 1; if count ~= count or math.abs(count) == math.huge then count = 1 end
	host.CFrame = CFrame.new(Vector3.new(ax, ay, az))
	emitter.Size = seq(sizeMin, sizeMax)
	emitter.Lifetime = num(lifeMin, lifeMax)
	emitter.Speed = num(speedMin, speedMax)
	emitter:Emit(math.max(1, math.floor(count + 0.5)))
	counts.emits += 1
	folder:SetAttribute("Emits", counts.emits)
end

-- the foot asked for by the contact frame (right at 0.25, left at 0.75), or the leg with the lower Y
-- when there is no contact side (a landing). Its sole is the point the dust starts from.
local function finitePosition(p)
	return p.X == p.X and p.Y == p.Y and p.Z == p.Z and math.abs(p.X) ~= math.huge and math.abs(p.Y) ~= math.huge and math.abs(p.Z) ~= math.huge
end

local function footAt(character, root, side): (Vector3, string)
	if typeof(character) ~= "Instance" then return Vector3.zero, "root" end
	if typeof(root) ~= "Instance" then root = nil end
	if type(side) ~= "string" then side = nil end
	if side then
		local wantedName = side .. " Leg"
		local wanted = character:FindFirstChild(wantedName)
		if wanted and wanted:IsA("BasePart") and finitePosition(wanted.Position) then
			return wanted.Position - Vector3.new(0, wanted.Size.Y * 0.5, 0) + Vector3.new(0, 0.08, 0), wantedName
		end
	end
	local best, name = nil, "none"
	for _, legName in ipairs({ "Left Leg", "Right Leg" }) do
		local leg = character:FindFirstChild(legName)
		if leg and leg:IsA("BasePart") and finitePosition(leg.Position) then
			if not best or leg.Position.Y < best.Position.Y then
				best, name = leg, legName
			end
		end
	end
	if best then
		return best.Position - Vector3.new(0, best.Size.Y * 0.5, 0) + Vector3.new(0, 0.08, 0), name
	end
	if root and root:IsA("BasePart") and finitePosition(root.Position) then return root.Position - Vector3.new(0, 3.0, 0), "root" end; return Vector3.zero, "root"
end

local function stopStepSounds(): ()
	if type(state.soundToken) ~= "number" and type(state.soundToken) ~= "string" then state.soundToken = 0 end; local token = tonumber(state.soundToken) or 0; if token ~= token or math.abs(token) == math.huge then token = 0 end; state.soundToken = token + 1
	if sound and sound.IsPlaying then
		sound:Stop()
	end
	if hardSound and hardSound.IsPlaying then
		hardSound:Stop()
	end
	if folder then
		folder:SetAttribute("SoundPlaying", false)
	end
end

local function playStep(hard: boolean): ()
	local chosen = if hard and hardSound then hardSound else sound
	if not chosen then
		return
	end
	-- One contact, one short sound: cut any previous slice and cut this one at the window end.
	stopStepSounds()
	local token = state.soundToken
	local pitches = if chosen == hardSound then CONFIG.hardPitch else CONFIG.soundPitch
	if type(state.pitch) ~= "number" and type(state.pitch) ~= "string" then state.pitch = 1 end; local pitch = tonumber(state.pitch) or 1; if pitch ~= pitch or math.abs(pitch) == math.huge then pitch = 1 end; state.pitch = pitch % #pitches + 1
	state.pitch = math.floor(state.pitch)
	chosen.PlaybackSpeed = pitches[state.pitch]
	chosen.TimePosition = 0
	chosen:Play()
	task.delay(CONFIG.soundSeconds, function()
		if state.soundToken == token and chosen.IsPlaying then
			chosen:Stop()
		end
	end)
	if chosen == hardSound then
		counts.hardSteps += 1
	else
		counts.softSteps += 1
	end
	if folder then
		local playsRaw = folder:GetAttribute("SoundPlays"); if type(playsRaw) ~= "number" or playsRaw ~= playsRaw or math.abs(playsRaw) == math.huge then playsRaw = 0 end; folder:SetAttribute("SoundPlays", playsRaw + 1)
		folder:SetAttribute("SoundPlaying", chosen.IsPlaying)
		folder:SetAttribute("LastSound", if chosen == hardSound then "hard" else "soft")
		folder:SetAttribute("LastPitch", chosen.PlaybackSpeed)
		folder:SetAttribute("LastSoundSeconds", CONFIG.soundSeconds)
		folder:SetAttribute("HardSteps", counts.hardSteps)
		folder:SetAttribute("SoftSteps", counts.softSteps)
	end
end

local function onStep(character, root, material, side): ()
	local at, name = footAt(character, root, side)
	local hard = isHard(material)
	puff(at, CONFIG.stepCount, CONFIG.stepSize[1], CONFIG.stepSize[2],
		CONFIG.stepLife[1], CONFIG.stepLife[2], CONFIG.stepSpeed[1], CONFIG.stepSpeed[2])
	playStep(hard)
	counts.steps += 1
	if folder then
		folder:SetAttribute("Steps", counts.steps)
		folder:SetAttribute("LastFoot", name)
		folder:SetAttribute("LastContact", side or "")
		folder:SetAttribute("LastSurface", tostring(material or "nil"))
		folder:SetAttribute("LastHard", hard)
		folder:SetAttribute("LastStepX", at.X)
		folder:SetAttribute("LastStepY", at.Y)
		folder:SetAttribute("LastStepZ", at.Z)
		folder:SetAttribute("LastStepAt", os.clock())
	end
end

-- The surface under the landing, read from one downward raycast. Never writes to the hit instance.
local function landingSurface(character, root): (Vector3?, Vector3?, Enum.Material?)
	if typeof(character) ~= "Instance" then return nil, nil, nil end
	if not root or not root:IsA("BasePart") or not finitePosition(root.Position) then
		return nil, nil, nil
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { character }
	params.RespectCanCollide = true
	params.IgnoreWater = true
	local hit = workspace:Raycast(root.Position + Vector3.new(0, 1, 0), Vector3.new(0, -8, 0), params)
	if hit and (not finitePosition(hit.Position) or not finitePosition(hit.Normal)) then return nil, nil, nil end
	if hit then
		return hit.Position, hit.Normal, hit.Material
	end
	return nil, nil, nil
end

-- PASS 328: toss the pooled rock chunks up and out to both sides of the body. No Instance.new here.
local function throwChunks(position: Vector3, normal: Vector3, root): number
	if not root or #chunkSlots == 0 then
		return 0
	end
	if typeof(root) ~= "Instance" or not root:IsA("BasePart") then return 0 end
	local right = root.CFrame.RightVector
	local forward = root.CFrame.LookVector
	if right.X ~= right.X or right.Y ~= right.Y or right.Z ~= right.Z or math.abs(right.X) == math.huge or math.abs(right.Y) == math.huge or math.abs(right.Z) == math.huge then right = Vector3.new(1, 0, 0) end
	if forward.X ~= forward.X or forward.Y ~= forward.Y or forward.Z ~= forward.Z or math.abs(forward.X) == math.huge or math.abs(forward.Y) == math.huge or math.abs(forward.Z) == math.huge then forward = Vector3.new(0, 0, -1) end
	right = right - normal * right:Dot(normal)
	if right.Magnitude < 0.001 then
		right = Vector3.new(1, 0, 0)
	end
	right = right.Unit
	forward = forward - normal * forward:Dot(normal)
	forward = if forward.Magnitude < 0.001 then Vector3.zero else forward.Unit
	local burst = math.min(CRATER.chunkBurst, #chunkSlots)
	local thrown = 0
	for n = 1, burst do
		chunkAt = chunkAt % #chunkSlots + 1
		local index = chunkAt
		local chunk = chunkSlots[index]
		local st = chunkStates[index]
		if chunk and st then
			if st.active then
				counts.chunkActive = math.max(0, counts.chunkActive - 1)
			end
			local side = if n % 2 == 1 then -1 else 1
			local lateral = (n - (burst + 1) / 2) / math.max(1, burst / 2)
			local dir = right * (side * (0.75 + 0.25 * math.abs(lateral))) + forward * (lateral * 0.45) + normal * 0.35
			dir = dir - normal * dir:Dot(normal)
			dir = if dir.Magnitude < 0.001 then right * side else dir.Unit
			local size = CRATER.chunkMinSize + (CRATER.chunkMaxSize - CRATER.chunkMinSize) * math.random()
			chunk.Size = Vector3.new(size * 1.15, size * (0.72 + math.random() * 0.35), size * 0.90)
			local start = position + normal * (0.08 + size * 0.25) + dir * (0.35 + math.random() * 0.5)
			st.active = true
			st.age = 0
			st.life = CRATER.chunkLife[1] + (CRATER.chunkLife[2] - CRATER.chunkLife[1]) * math.random()
			st.pos = start
			st.vel = dir * (CRATER.chunkSpeed[1] + (CRATER.chunkSpeed[2] - CRATER.chunkSpeed[1]) * math.random())
				+ normal * (CRATER.chunkUp[1] + (CRATER.chunkUp[2] - CRATER.chunkUp[1]) * math.random())
			st.ground = position
			st.normal = normal
			st.spinAxis = Vector3.new(math.random() - 0.5, math.random() - 0.5, math.random() - 0.5)
			st.spinAxis = if st.spinAxis.Magnitude < 0.01 then Vector3.xAxis else st.spinAxis.Unit
			st.spin = (6 + math.random() * 10) * (if math.random() < 0.5 then -1 else 1)
			st.rot = CFrame.Angles(math.random() * math.pi, math.random() * math.pi, math.random() * math.pi)
			chunk.CFrame = CFrame.new(st.pos) * st.rot
			chunk.Transparency = 0
			chunk:SetAttribute("Active", true)
			chunk:SetAttribute("Size", size)
			counts.chunkActive += 1
			counts.chunks += 1
			thrown += 1
		end
	end
	if folder then
		folder:SetAttribute("ChunksThrown", counts.chunks)
		folder:SetAttribute("ChunkActive", counts.chunkActive)
	end
	if craterFolder then
		craterFolder:SetAttribute("Chunks", counts.chunks)
		craterFolder:SetAttribute("ChunkActive", counts.chunkActive)
	end
	return thrown
end

-- One frame of the chunk arcs. Called from the one Heartbeat loop before any early return, so a chunk
-- finishes its arc and fades even when the body is idle or in the air.
local function updateChunks(dt: number): ()
	if counts.chunkActive <= 0 then
		return
	end
	if type(dt) ~= "number" and type(dt) ~= "string" then dt = 0 end; dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end
	for index = 1, #chunkSlots do
		local st = chunkStates[index]
		local chunk = chunkSlots[index]
		if chunk and st and st.active then
			st.age += dt
			if st.age >= st.life then
				st.active = false
				chunk.Transparency = 1
				chunk.CFrame = CFrame.new(CRATER.park)
				chunk:SetAttribute("Active", false)
				counts.chunkActive = math.max(0, counts.chunkActive - 1)
			else
				st.vel += Vector3.new(0, -CRATER.chunkGravity * dt, 0)
				local nextPos = st.pos + st.vel * dt
				local height = (nextPos - st.ground):Dot(st.normal)
				if height <= 0.10 and st.vel:Dot(st.normal) < 0 then
					nextPos += st.normal * (0.10 - height)
					st.vel = Vector3.zero
				end
				st.pos = nextPos
				if st.vel.Magnitude > 0.2 then
					st.rot = CFrame.fromAxisAngle(st.spinAxis, st.spin * dt) * st.rot
				end
				chunk.CFrame = CFrame.new(st.pos) * st.rot
				local left = st.life - st.age
				if left < CRATER.chunkFade then
					chunk.Transparency = math.clamp(1 - left / CRATER.chunkFade, 0, 1)
				end
			end
		end
	end
	if folder then
		folder:SetAttribute("ChunkActive", counts.chunkActive)
	end
	if craterFolder then
		craterFolder:SetAttribute("ChunkActive", counts.chunkActive)
	end
end

-- Place one pooled indentation at a landing surface, if it qualifies. No Instance.new and no tween per
-- call besides the slot/decal fade; the parts are from the pools made in build().
local function showCrater(fallHeight: number, position: Vector3?, normal: Vector3?, foot: Vector3?): boolean
	if type(fallHeight) ~= "number" or fallHeight ~= fallHeight or math.abs(fallHeight) == math.huge then return false end
	if not build() or not position or not normal then
		return false
	end
	if (type(position) ~= "userdata" and type(position) ~= "table") or (type(normal) ~= "userdata" and type(normal) ~= "table") then return false end
	local px, py, pz = position.X, position.Y, position.Z
	local nx, ny, nz = normal.X, normal.Y, normal.Z
	if type(px) ~= "number" then px = 0 end; if type(py) ~= "number" then py = 0 end; if type(pz) ~= "number" then pz = 0 end; if type(nx) ~= "number" then nx = 0 end; if type(ny) ~= "number" then ny = 0 end; if type(nz) ~= "number" then nz = 0 end
	if px ~= px or py ~= py or pz ~= pz or nx ~= nx or ny ~= ny or nz ~= nz
		or math.abs(px) == math.huge or math.abs(py) == math.huge or math.abs(pz) == math.huge
		or math.abs(nx) == math.huge or math.abs(ny) == math.huge or math.abs(nz) == math.huge then
		return false
	end
	local fvx, fvy, fvz = 0, 0, 0
	if type(foot) == "userdata" or type(foot) == "table" then
		if type(foot) == "table" then if type(foot.X) ~= "number" and type(foot.X) ~= "string" then foot.X = 0 end; if type(foot.Y) ~= "number" and type(foot.Y) ~= "string" then foot.Y = 0 end; if type(foot.Z) ~= "number" and type(foot.Z) ~= "string" then foot.Z = 0 end end
		fvx, fvy, fvz = tonumber(foot.X) or 0, tonumber(foot.Y) or 0, tonumber(foot.Z) or 0; if fvx ~= fvx or math.abs(fvx) == math.huge then fvx = 0 end; if fvy ~= fvy or math.abs(fvy) == math.huge then fvy = 0 end; if fvz ~= fvz or math.abs(fvz) == math.huge then fvz = 0 end
	end
	if fallHeight < CRATER.minFall then
		return false
	end
	if normal.Y < math.cos(math.rad(CRATER.maxTiltDegrees)) then
		return false
	end
	local spawnedAt = state.spawnedAt; if type(spawnedAt) ~= "number" or spawnedAt ~= spawnedAt or math.abs(spawnedAt) == math.huge then spawnedAt = 0 end; if os.clock() - spawnedAt < CRATER.respawnSkip then
		return false
	end
	craterAt = craterAt % CRATER.slots + 1
	local index = craterAt
	local slot = craterSlots[index]
	local decal = craterDecals[index]
	if not (slot and decal) then
		return false
	end
	craterTokens[index] = nil
	local oldTweens = craterTweens[index]
	if oldTweens then
		for _, oldTween in ipairs(oldTweens) do
			oldTween:Cancel()
		end
	end
	local wasActive = slot:GetAttribute("Active") == true
	if not wasActive then
		counts.craterActive += 1
	end
	local k = math.clamp((fallHeight - CRATER.growFrom) / (CRATER.growTo - CRATER.growFrom), 0, 1)
	local size = CRATER.sizeAtMin + (CRATER.sizeAtMax - CRATER.sizeAtMin) * k
	slot.Size = Vector3.new(CRATER.thickness, size, size)
	local point = position + normal * CRATER.lift
	local hint = if math.abs(normal.Y) > 0.99 then Vector3.new(0, 0, -1) else Vector3.new(0, 1, 0)
	local tangent = normal:Cross(hint)
	if tangent.Magnitude < 0.001 then
		tangent = Vector3.new(1, 0, 0)
	end
	-- A Cylinder's axis is X; turn it upright so the flat cracked face lies on the floor.
	slot.CFrame = CFrame.lookAt(point, point + tangent.Unit, normal) * CFrame.Angles(0, 0, math.rad(90))
	slot.Transparency = CRATER.startTransparency
	decal.Texture = CRATER.texture
	decal.Color3 = CRATER.decalTint
	decal.Transparency = CRATER.decalOpacity
	slot:SetAttribute("Active", true)
	slot:SetAttribute("Size", size)
	slot:SetAttribute("Fall", fallHeight)
	local character = player.Character
	if character and typeof(character) ~= "Instance" then character = nil end
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local thrown = throwChunks(point, normal, root)
	slot:SetAttribute("Chunks", thrown)
	local token = {}
	craterTokens[index] = token
	local info = TweenInfo.new(CRATER.fade, Enum.EasingStyle.Quad, Enum.EasingDirection.In)
	local slotTween = TweenService:Create(slot, info, { Transparency = 1 })
	local decalTween = TweenService:Create(decal, info, { Transparency = 1 })
	craterTweens[index] = { slotTween, decalTween }
	slotTween.Completed:Connect(function()
		if craterTokens[index] ~= token then
			return
		end
		craterTokens[index] = nil
		craterTweens[index] = nil
		decal.Transparency = 1
		slot.Transparency = 1
		slot.CFrame = CFrame.new(CRATER.park)
		slot:SetAttribute("Active", false)
		counts.craterActive = math.max(0, counts.craterActive - 1)
		if craterFolder then
			craterFolder:SetAttribute("Active", counts.craterActive)
		end
		if folder then
			folder:SetAttribute("CraterActive", counts.craterActive)
		end
	end)
	decalTween:Play()
	slotTween:Play()
	counts.craters += 1
	if folder then
		folder:SetAttribute("Craters", counts.craters)
		folder:SetAttribute("CraterActive", counts.craterActive)
		folder:SetAttribute("CraterLastFall", fallHeight)
		folder:SetAttribute("CraterLastSize", size)
		folder:SetAttribute("CraterLastX", point.X)
		folder:SetAttribute("CraterLastY", point.Y)
		folder:SetAttribute("CraterLastZ", point.Z)
		folder:SetAttribute("CraterLastAt", os.clock())
	end
	if craterFolder then
		craterFolder:SetAttribute("Craters", counts.craters)
		craterFolder:SetAttribute("Active", counts.craterActive)
		craterFolder:SetAttribute("LastFall", fallHeight)
		craterFolder:SetAttribute("LastSize", size)
		craterFolder:SetAttribute("LastChunks", thrown)
		craterFolder:SetAttribute("LastIndex", index)
		craterFolder:SetAttribute("LastTexture", tostring(decal.Texture))
		craterFolder:SetAttribute("LastTransparency", decal.Transparency)
	end
	local offset = point - Vector3.new(fvx, fvy, fvz)
	if folder then
		folder:SetAttribute("CraterLastTexture", tostring(decal.Texture))
		folder:SetAttribute("CraterLastTransparency", decal.Transparency)
		folder:SetAttribute("CraterLastOffsetX", offset.X)
		folder:SetAttribute("CraterLastOffsetY", offset.Y)
		folder:SetAttribute("CraterLastOffsetZ", offset.Z)
	end
	print(string.format("[FootDust] crater: fall %.2f studs, %.2f studs across indentation, %d chunks, at %.2f,%.2f,%.2f, foot offset %.2f,%.2f,%.2f, %s, decal %s transparency %.2f, slot %d of %d",
		fallHeight, size, thrown, point.X, point.Y, point.Z, offset.X, offset.Y, offset.Z,
		tostring(CRATER.material), tostring(decal.Texture), decal.Transparency, index, CRATER.slots))
	return true
end

-- One landing callback drives the dust, the sound and the crater together. No second listener.
local function landed(fallHeight: number, position: Vector3?, normal: Vector3?, material: Enum.Material?): ()
	if type(fallHeight) ~= "number" or fallHeight ~= fallHeight or math.abs(fallHeight) == math.huge or fallHeight < 0 then fallHeight = 0 end
	local character = player.Character
	if character and typeof(character) ~= "Instance" then character = nil end
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (character and root) then
		return
	end
	local at, name = footAt(character, root)
	local hard = isHard(material)
	local capped = math.min(fallHeight, CONFIG.landCap)
	local k = math.clamp(capped / CONFIG.landCap, 0, 1)
	local count = CONFIG.landCount[1] + (CONFIG.landCount[2] - CONFIG.landCount[1]) * k
	local sizeMin = CONFIG.landSize[1] + (CONFIG.landSize[2] - CONFIG.landSize[1]) * k * 0.55
	local sizeMax = CONFIG.landSize[2] * (0.35 + 0.65 * k)
	local lifeMin = CONFIG.landLife[1]
	local lifeMax = CONFIG.landLife[1] + (CONFIG.landLife[2] - CONFIG.landLife[1]) * k
	local speedMin = CONFIG.landSpeed[1]
	local speedMax = CONFIG.landSpeed[1] + (CONFIG.landSpeed[2] - CONFIG.landSpeed[1]) * k
	puff(at, count, sizeMin, sizeMax, lifeMin, lifeMax, speedMin, speedMax)
	state.protectUntil = os.clock() + CONFIG.soundSeconds
	playStep(hard)
	counts.landings += 1
	if folder then
		folder:SetAttribute("Landings", counts.landings)
		folder:SetAttribute("LandSound", if hard then "hard" else "soft")
		folder:SetAttribute("LastLandSurface", tostring(material or "nil"))
		folder:SetAttribute("LastDrop", fallHeight)
		folder:SetAttribute("LastLandFoot", name)
		folder:SetAttribute("LastLandCount", math.floor(count + 0.5))
		folder:SetAttribute("LastLandSize", sizeMax)
		folder:SetAttribute("LastLandAt", os.clock())
		folder:SetAttribute("LastLandX", at.X)
		folder:SetAttribute("LastLandY", at.Y)
		folder:SetAttribute("LastLandZ", at.Z)
	end
	-- the frame of the landing also reports the numbers so a server log or console line carries them
	print(string.format("[FootDust] landed: drop %.2f studs, %d puffs, size up to %.2f", fallHeight, math.floor(count + 0.5), sizeMax))
	showCrater(fallHeight, position, normal, at)
end

local function resetAir(): ()
	state.airPeak = nil
	state.airTime = 0
	state.wasAir = false
end

local function step(dt: number): ()
	if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end; updateChunks(dt)
	if type(state.wasAir) ~= "boolean" then state.wasAir = false end
	if not CONFIG.enabled then
		return
	end
	local character = player.Character
	if character and typeof(character) ~= "Instance" then character = nil end
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (character and humanoid and root) then
		state.clock = 0
		resetAir()
		state.humanoid = nil
		stopStepSounds()
		return
	end
	if not root:IsA("BasePart") then
		state.clock = 0
		resetAir()
		state.humanoid = nil
		stopStepSounds()
		return
	end
	if humanoid ~= state.humanoid then
		state.humanoid = humanoid
		state.clock = 0
		state.phase = 0
		state.spawnedAt = os.clock()
		state.protectUntil = 0
		resetAir()
		stopStepSounds()
	end
	if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health then
		state.clock = 0
		state.phase = 0
		resetAir()
		stopStepSounds()
		return
	end
	if math.abs(humanoid.Health) == math.huge then
		state.clock = 0
		state.phase = 0
		resetAir()
		stopStepSounds()
		return
	end
	if humanoid.Health <= 0 then
		state.clock = 0
		state.phase = 0
		resetAir()
		stopStepSounds()
		return
	end
	if type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or humanoid.Sit == true or humanoid.PlatformStand == true then
		state.clock = 0
		state.phase = 0
		resetAir()
		stopStepSounds()
		return
	end
	local hstate = humanoid:GetState()
	local onFloor = humanoid.FloorMaterial ~= Enum.Material.Air
	local air = hstate == Enum.HumanoidStateType.Jumping or hstate == Enum.HumanoidStateType.Freefall or not onFloor
	local grounded = not air and (hstate == Enum.HumanoidStateType.Running or hstate == Enum.HumanoidStateType.Landed)

	if air then
		local rootY = root.Position.Y; if rootY ~= rootY or math.abs(rootY) == math.huge then rootY = state.airPeak or 0 end
		if not state.wasAir then
			state.airPeak = rootY
			state.airTime = 0
		end
		if type(state.airPeak) ~= "number" or state.airPeak ~= state.airPeak or math.abs(state.airPeak) == math.huge then state.airPeak = rootY end
		state.airPeak = math.max(state.airPeak or rootY, rootY)
		if type(state.airTime) ~= "number" and type(state.airTime) ~= "string" then state.airTime = 0 end; state.airTime = tonumber(state.airTime) or 0; if state.airTime ~= state.airTime or math.abs(state.airTime) == math.huge or state.airTime < 0 then state.airTime = 0 end; state.airTime += dt
		state.wasAir = true
		state.clock = 0
		state.phase = 0
		stopStepSounds()
		return
	end

		if type(state.airTime) ~= "number" or state.airTime ~= state.airTime or math.abs(state.airTime) == math.huge or state.airTime < 0 then state.airTime = 0 end
		if state.airPeak ~= nil and (type(state.airPeak) ~= "number" or state.airPeak ~= state.airPeak or math.abs(state.airPeak) == math.huge) then state.airPeak = root.Position.Y end
	if state.wasAir then
		local peak = state.airPeak or root.Position.Y
		local drop = math.max(0, peak - root.Position.Y)
		if state.airTime > 0.12 and drop >= CONFIG.minDrop then
			local point, normal, material = landingSurface(character, root)
			landed(drop, point, normal, material)
		end
		resetAir()
	end

	local velocity = root.AssemblyLinearVelocity
	local speed = (velocity * Vector3.new(1, 0, 1)).Magnitude; if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge then speed = 0 end
	if not grounded or not canStep(speed, grounded) then
		state.clock = 0
		state.phase = 0
		-- Do not cut a landing sound that just started this frame; it has its own short window.
		local protectUntil = state.protectUntil; if type(protectUntil) ~= "number" or protectUntil ~= protectUntil or math.abs(protectUntil) == math.huge then protectUntil = 0 end; if os.clock() >= protectUntil then
			stopStepSounds()
		end
		return
	end
	-- PASS 332: advance the gait phase and fire only when it crosses a contact frame. Walk is 0.8 s a cycle
	-- (contacts every 0.400 s), sprint 0.6 s (every 0.300 s); burst speed 29 is clamped to the sprint cycle.
	local k = math.clamp((speed - CONFIG.walkSpeed) / (CONFIG.sprintSpeed - CONFIG.walkSpeed), 0, 1)
	local frames = CONFIG.walk.frames + (CONFIG.sprint.frames - CONFIG.walk.frames) * k
	local cycle = frames / CONFIG.fps
	if type(state.phase) ~= "number" and type(state.phase) ~= "string" then state.phase = 0 end; local prev = tonumber(state.phase) or 0; if prev ~= prev or math.abs(prev) == math.huge then prev = 0 end
	local nextPhase = (prev + dt / cycle) % 1
	state.phase = nextPhase
	local rightHit, leftHit = contactFrames(prev, nextPhase)
	if rightHit or leftHit then
		local side = if rightHit then "Right" else "Left"
		onStep(character, root, humanoid.FloorMaterial, side)
		if folder then
			folder:SetAttribute("Rate", 2 / cycle)
			folder:SetAttribute("Speed", speed)
		end
	end
end

local running = false

function FootDust.start(): ()
	if running then
		return
	end
	running = true
	build()
	RunService.Heartbeat:Connect(function(dt)
		step(dt)
	end)
	print(string.format("[FootDust] on: 1 dust part + %d crater slots + %d rock chunks, 1 emitter, 2 sounds | soft %s %.2f, hard %s %.2f on stone and wood | contacts walk %g/%g frames (%.3f s), sprint %g/%g frames (%.3f s) | land cap %d studs",
		CRATER.slots, CRATER.chunkPool, CONFIG.soundId, CONFIG.soundVolume, CONFIG.hardSoundId, CONFIG.hardSoundVolume,
		CONFIG.walk.contacts[1], CONFIG.walk.contacts[2], (CONFIG.walk.contacts[2] - CONFIG.walk.contacts[1]) / CONFIG.fps,
		CONFIG.sprint.contacts[1], CONFIG.sprint.contacts[2], (CONFIG.sprint.contacts[2] - CONFIG.sprint.contacts[1]) / CONFIG.fps,
		CONFIG.landCap))
end

function FootDust.cost()
	return {
		parts = if host and host.Parent then 1 else 0,
		craterParts = if craterFolder and craterFolder.Parent then #craterSlots + #chunkSlots else 0,
		craterActive = counts.craterActive,
		craters = counts.craters,
		chunks = counts.chunks,
		chunkActive = counts.chunkActive,
		emitters = if emitter and emitter.Parent then 1 else 0,
		sounds = (if sound and sound.Parent then 1 else 0) + (if hardSound and hardSound.Parent then 1 else 0),
		steps = counts.steps,
		hardSteps = counts.hardSteps,
		softSteps = counts.softSteps,
		landings = counts.landings,
		emits = counts.emits,
	}
end

if not _G.HG_FootDust then
	_G.HG_FootDust = true
	FootDust.start()
end

return FootDust
