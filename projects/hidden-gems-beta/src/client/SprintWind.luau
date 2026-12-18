--!nonstrict
-- StarterPlayerScripts/BetaClient/SprintWind (LocalScript)
-- PASS 317: THE SPRINT BURST WIND. One invisible anchored host part parented to the character and one Sound.
-- No GUI, no camera read or write, no new texture or upload. Starts on the rising edge of the player's
-- `HG_SprintBurst` attribute and stops when the burst ends. Walk 18, sprint 26, burst speed 29 and the
-- locked turn/HUD are untouched.
-- PASS 330: WIND FROM ALL AROUND THE BODY. Three rings of emit points (head, chest, waist), and each ring
-- has four points (front, left, right, back), so no side of the body is empty. The 32 streaks are split
-- across those 12 points and the host looks along the flat movement direction. Every emitter sends Back
-- with SpreadAngle 0 and Acceleration 0, so all 32 streaks run straight back parallel to one another.
-- PASS 331: SIDE-HEAVY WIND. Most streaks now come from the left and right points of each ring: 13 left
-- plus 13 right = 26 of the 32, with only 3 from the back and 3 from the front. Head 1/4/4/1, Chest
-- 1/4/4/1, Waist 1/5/5/1 (Front/Left/Right/Back). The side points run longer (52..68 studs/s over
-- 0.52..0.68 s) and a little brighter (#FFFFFF, LightEmission 1.0, more opaque); the front and back
-- points keep 42..58 studs/s over 0.42..0.58 s, #EEF8FF, LightEmission 0.95. Squash -8 and the one 0.25 s
-- burst sound at 0.25 volume and 0.82 pitch stay. FOV stays in MovePoseRunner; this file touches no camera.
-- ROUND 15: WIND ALONG THE SIDES. Every emitter was hardcoded to Back with SpreadAngle 0, so all 32 streaks ran
-- straight behind the body, parallel (Play rows: dirLocal Back, spread (0,0), angleToTravel 180 for all 32).
-- Now each point emits its own way: left points emit Left, right points emit Right (outward from the body),
-- each with a backward sweep (sideSweep 20 deg, attachment yawed so the stream runs along the side and back),
-- front points sweep out to a side and back (frontSweep 25 deg, Head/Waist left, Chest right), and only the
-- three back points keep Back. Sweep + spread 26 deg keeps the side streams in the side band. Still 32
-- streaks, 12 points (1/4/4/1, 1/4/4/1, 1/5/5/1), 3 rings, 1 part, 1 sound, 0 GUI, gale reuses the emitters.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

local SprintWind = {}

SprintWind.CONFIG = {
	-- 32 streaks total: 3 rings x 4 points (front, left, right, back). Left and right carry most of them.
	streaks = 32,
	points = { "Front", "Left", "Right", "Back" },
	sidePoints = { Left = true, Right = true },
	rings = {
		{ name = "Head", height = 1.45, front = 0.42, back = 0.42, side = 0.56, frontEmit = "Left", emit = { Front = 1, Left = 4, Right = 4, Back = 1 } },
		{ name = "Chest", height = 0.55, front = 0.50, back = 0.50, side = 0.78, frontEmit = "Right", emit = { Front = 1, Left = 4, Right = 4, Back = 1 } },
		{ name = "Waist", height = -0.20, front = 0.48, back = 0.48, side = 0.72, frontEmit = "Left", emit = { Front = 1, Left = 5, Right = 5, Back = 1 } },
	},
	-- The front and back points keep the base look.
	speedMin = 42,
	speedMax = 58,
	lifeMin = 0.42,
	lifeMax = 0.58,
	colour = Color3.fromRGB(238, 248, 255), -- #EEF8FF pale blue-white
	lightEmission = 0.95,
	transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0.00, 0.10),
		NumberSequenceKeypoint.new(0.20, 0.18),
		NumberSequenceKeypoint.new(0.76, 0.58),
		NumberSequenceKeypoint.new(1.00, 1.00),
	}),
	-- The left and right points run longer and a bit brighter: more speed, more life, white and more opaque.
	sideSpeedMin = 52,
	sideSpeedMax = 68,
	sideLifeMin = 0.52,
	sideLifeMax = 0.68,
	sideColour = Color3.fromRGB(255, 255, 255), -- #FFFFFF, a bit brighter than the base
	sideLightEmission = 1.0,
	sideTransparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0.00, 0.04),
		NumberSequenceKeypoint.new(0.20, 0.12),
		NumberSequenceKeypoint.new(0.76, 0.50),
		NumberSequenceKeypoint.new(1.00, 1.00),
	}),
	texture = "rbxasset://textures/particles/sparkles_main.dds", -- built in, no upload
	squash = -8, -- VelocityParallel with a negative Squash stretches each particle along travel
	size = NumberSequence.new({
		NumberSequenceKeypoint.new(0.00, 1.10),
		NumberSequenceKeypoint.new(0.25, 1.45),
		NumberSequenceKeypoint.new(0.70, 1.20),
		NumberSequenceKeypoint.new(1.00, 0.55),
	}),
	-- Round 15: per-point emission. The host LookVector follows travel, so Back is straight behind the body.
	-- sideSweep turns the side streams from straight out toward the back (deg); frontSweep does the same for
	-- the front point, which leaves to one side (ring.frontEmit); the back points keep Back with backSpread.
	spread = 26, -- cone half-angle (deg) for the side and front streams
	backSpread = 24, -- cone half-angle (deg) for the three back streams
	sideSweep = 20,
	frontSweep = 25,
	soundId = "rbxasset://sounds/swordslash.wav",
	soundVolume = 0.25,
	soundSpeed = 0.82,
	burstFloor = 0.001,
}

local CONFIG = SprintWind.CONFIG

local host = nil
local followConn = nil
local galeTimerAt = 0
local emitters = {}
local sound = nil
local owner = nil
local active = false
local galeActive = false
local startedAt = 0
local lastLife = 0
local starts = 0
local emitted = 0
local lastBurst = 0
local soundPlays = 0

local function ringNumber(value)
	if type(value) ~= "number" and type(value) ~= "string" then return 0 end
	local n = tonumber(value) or 0
	if n ~= n or math.abs(n) == math.huge then return 0 end
	return n
end

local function pointOffset(ring, point)
	if type(ring) ~= "table" then return Vector3.zero end
	local height = ringNumber(ring.height)
	local front = ringNumber(ring.front)
	local side = ringNumber(ring.side)
	local back = ringNumber(ring.back)
	if point == "Front" then
		return Vector3.new(0, height, -front)
	elseif point == "Left" then
		return Vector3.new(-side, height, 0)
	elseif point == "Right" then
		return Vector3.new(side, height, 0)
	end
	return Vector3.new(0, height, back)
end

local function isSidePoint(point)
	if type(point) ~= "string" then return false end
	return CONFIG.sidePoints[point] == true
end

-- Round 15: which way each point emits in the host frame (LookVector = travel, so Back = straight behind,
-- Left = out to the body's left, Right = out to the body's right) plus the attachment yaw that sweeps the
-- stream back, and the cone spread. Left: Left + sweep; Right: Right + sweep; Front: out to ring.frontEmit
-- and back; Back: Back.
local function pointEmission(ring, point)
	if type(ring) ~= "table" then ring = {} end
	if point == "Left" then
		return Enum.NormalId.Left, CONFIG.sideSweep, CONFIG.spread
	elseif point == "Right" then
		return Enum.NormalId.Right, -CONFIG.sideSweep, CONFIG.spread
	elseif point == "Front" then
		if ring.frontEmit == "Right" then
			return Enum.NormalId.Right, -CONFIG.frontSweep, CONFIG.spread
		end
		return Enum.NormalId.Left, CONFIG.frontSweep, CONFIG.spread
	end
	return Enum.NormalId.Back, 0, CONFIG.backSpread
end

local function pointStyle(point)
	if isSidePoint(point) then
		return {
			speed = NumberRange.new(CONFIG.sideSpeedMin, CONFIG.sideSpeedMax),
			life = NumberRange.new(CONFIG.sideLifeMin, CONFIG.sideLifeMax),
			colour = CONFIG.sideColour,
			lightEmission = CONFIG.sideLightEmission,
			transparency = CONFIG.sideTransparency,
		}
	end
	return {
		speed = NumberRange.new(CONFIG.speedMin, CONFIG.speedMax),
		life = NumberRange.new(CONFIG.lifeMin, CONFIG.lifeMax),
		colour = CONFIG.colour,
		lightEmission = CONFIG.lightEmission,
		transparency = CONFIG.transparency,
	}
end

local function publish()
	player:SetAttribute("HG_SprintWindActive", active)
	player:SetAttribute("HG_SprintWindStarts", starts)
	player:SetAttribute("HG_SprintWindParticles", emitted)
	player:SetAttribute("HG_SprintWindLastBurst", lastBurst)
	player:SetAttribute("HG_SprintWindBurstParticles", CONFIG.streaks)
	player:SetAttribute("HG_SprintWindSoundPlays", soundPlays)
	player:SetAttribute("HG_SprintWindLastLife", lastLife)
	player:SetAttribute("HG_SprintWindParts", if host and host.Parent then 1 else 0)
	player:SetAttribute("HG_SprintWindAttachments", if host and host.Parent then #emitters else 0)
	player:SetAttribute("HG_SprintWindEmitters", if host and host.Parent then #emitters else 0)
	player:SetAttribute("HG_SprintWindSounds", if host and host.Parent then 1 else 0)
	player:SetAttribute("HG_SprintWindGui", 0)
	player:SetAttribute("HG_SprintWindGale", galeActive)
end

-- Gale - Long Wind reuses these emitters at full strength for 6.0 s, with no second particle system.
local function setGaleRate(on: boolean)
	if type(on) ~= "boolean" then on = false end
	for _, emitter in ipairs(emitters) do
		if type(emitter:GetAttribute("Count")) ~= "number" and type(emitter:GetAttribute("Count")) ~= "string" then emitter:SetAttribute("Count", 0) end; local count = tonumber(emitter:GetAttribute("Count")) or 0
		if count ~= count or math.abs(count) == math.huge or count < 0 then count = 0 end
		if on then
			local life = emitter.Lifetime
			local rawLo, rawHi = life.Min, life.Max; if type(rawLo) ~= "number" and type(rawLo) ~= "string" then rawLo = 0 end; if type(rawHi) ~= "number" and type(rawHi) ~= "string" then rawHi = 0 end; local lo, hi = tonumber(rawLo) or 0, tonumber(rawHi) or 0
			if lo ~= lo or math.abs(lo) == math.huge then lo = 0 end
			if hi ~= hi or math.abs(hi) == math.huge then hi = 0 end
			local span = math.max(0.1, (lo + hi) * 0.5)
			emitter.Rate = count / span
			emitter.Enabled = true
		else
			emitter.Rate = 0
		end
	end
end

local function clearHost()
	if followConn then
		followConn:Disconnect()
		followConn = nil
	end
	if host then
		host:Destroy()
	end
	host = nil
	emitters = {}
	sound = nil
	owner = nil
end

local function buildHost(character)
	if typeof(character) ~= "Instance" then return false end
	clearHost()
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (character and root) or not root:IsA("BasePart") then
		return false
	end
	owner = character
	host = Instance.new("Part")
	host.Name = "HG_SprintWind"
	host.Size = Vector3.new(0.1, 0.1, 0.1)
	host.Transparency = 1
	host.Anchored = true
	host.CanCollide = false
	host.CanQuery = false
	host.CanTouch = false
	host.CastShadow = false
	host.Massless = true
	host.CFrame = root.CFrame
	host:SetAttribute("Active", false)
	host:SetAttribute("Part", 1)
	host:SetAttribute("Rings", #CONFIG.rings)
	host:SetAttribute("PointsPerRing", #CONFIG.points)
	host:SetAttribute("BurstParticles", CONFIG.streaks)
	host:SetAttribute("Sound", 1)
	host:SetAttribute("Gui", 0)
	host.Parent = character

	for _, ring in ipairs(CONFIG.rings) do
		for _, point in ipairs(CONFIG.points) do
			local label = ring.name .. point
			local count = ring.emit[point] or 0
			local style = pointStyle(point)
			local direction, yaw, spread = pointEmission(ring, point)
			local attachment = Instance.new("Attachment")
			attachment.Name = "Wind" .. label
			attachment.CFrame = CFrame.new(pointOffset(ring, point)) * CFrame.Angles(0, math.rad(yaw), 0)
			attachment:SetAttribute("Yaw", yaw)
			attachment:SetAttribute("Spread", spread)
			attachment:SetAttribute("Ring", ring.name)
			attachment:SetAttribute("Point", point)
			attachment.Parent = host

			local emitter = Instance.new("ParticleEmitter")
			emitter.Name = "Wind" .. label .. "Streaks"
			emitter.Texture = CONFIG.texture
			emitter.Color = ColorSequence.new(style.colour)
			emitter.LightEmission = style.lightEmission
			emitter.LightInfluence = 0
			emitter.Size = CONFIG.size
			emitter.Transparency = style.transparency
			emitter.Squash = NumberSequence.new(CONFIG.squash)
			emitter.Orientation = Enum.ParticleOrientation.VelocityParallel
			emitter.EmissionDirection = direction
			emitter.Lifetime = style.life
			emitter.Speed = style.speed
			emitter.SpreadAngle = Vector2.new(spread, spread)
			emitter.Rotation = NumberRange.new(0)
			emitter.Acceleration = Vector3.zero
			emitter.Drag = 0
			emitter.Rate = 0
			emitter.Enabled = false
			emitter:SetAttribute("Count", count)
			emitter:SetAttribute("Ring", ring.name)
			emitter:SetAttribute("Point", point)
			emitter:SetAttribute("Side", isSidePoint(point))
			emitter.Parent = attachment
			table.insert(emitters, emitter)
		end
	end

	host:SetAttribute("Attachments", #emitters)
	host:SetAttribute("Emitters", #emitters)

	sound = Instance.new("Sound")
	sound.Name = "WindWhoosh"
	sound.SoundId = CONFIG.soundId
	sound.Volume = CONFIG.soundVolume
	sound.PlaybackSpeed = CONFIG.soundSpeed
	sound.Looped = false
	sound.PlayOnRemove = false
	sound.Parent = host

	publish()
	return true
end

-- The host's LookVector follows the flat movement direction, so its Back is exactly opposite travel.
-- If the character is not moving yet, fall back to the character's own flat facing.
local function movementDirection(root)
	if typeof(root) ~= "Instance" then return Vector3.new(0, 0, -1) end
	if not root:IsA("BasePart") then return Vector3.new(0, 0, -1) end
	local velocity = root.AssemblyLinearVelocity
	local vx, vz = velocity.X, velocity.Z
	if type(vx) ~= "number" and type(vx) ~= "string" then vx = 0 end; if type(vz) ~= "number" and type(vz) ~= "string" then vz = 0 end; vx, vz = tonumber(vx) or 0, tonumber(vz) or 0
	if vx ~= vx or vz ~= vz or math.abs(vx) == math.huge or math.abs(vz) == math.huge then vx, vz = 0, 0 end
	local flat = Vector3.new(vx, 0, vz)
	local flatMag = flat.Magnitude
	if flatMag > 0.5 and flatMag < math.huge then
		return flat.Unit
	end
	local look = root.CFrame.LookVector
	local lx, lz = look.X, look.Z
	if type(lx) ~= "number" and type(lx) ~= "string" then lx = 0 end; if type(lz) ~= "number" and type(lz) ~= "string" then lz = 0 end; lx, lz = tonumber(lx) or 0, tonumber(lz) or 0
	if lx ~= lx or lz ~= lz or math.abs(lx) == math.huge or math.abs(lz) == math.huge then lx, lz = 0, 0 end
	local flatLook = Vector3.new(lx, 0, lz)
	local lookMag = flatLook.Magnitude
	if lookMag > 0.001 and lookMag < math.huge then
		return flatLook.Unit
	end
	return Vector3.new(0, 0, -1)
end

local function follow()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if host and host.Parent == character and root and root:IsA("BasePart") then
		local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return end
		local dir = movementDirection(root)
		host.CFrame = CFrame.lookAt(pos, pos + dir)
	end
end

-- Pass 170: the follow loop runs only while a burst or gale is on; nothing ticks when the wind is idle.
local function startFollow()
	if not followConn then
		followConn = RunService.Heartbeat:Connect(follow)
	end
end

local function stopFollow()
	if followConn then
		followConn:Disconnect()
		followConn = nil
	end
end

local function startBurst()
	local character = player.Character
	if not (host and host.Parent == character) then
		if not buildHost(character) then
			return
		end
	end
	active = true
	startedAt = os.clock()
	starts += 1
	follow()
	host:SetAttribute("Active", true)
	lastBurst = 0
	for _, emitter in ipairs(emitters) do
		if type(emitter:GetAttribute("Count")) ~= "number" and type(emitter:GetAttribute("Count")) ~= "string" then emitter:SetAttribute("Count", 0) end; local count = tonumber(emitter:GetAttribute("Count")) or 0
		if count ~= count or math.abs(count) == math.huge or count < 0 then count = 0 end
		emitter.Enabled = true
		emitter:Emit(count)
		emitted += count
		lastBurst += count
	end
	if sound then
		sound.TimePosition = 0
		sound:Play()
		soundPlays += 1
	end
	startFollow()
	publish()
end

local function stopBurst()
	active = false
	stopFollow()
	lastLife = os.clock() - startedAt
	if host and host.Parent then
		host:SetAttribute("Active", false)
		for _, emitter in ipairs(emitters) do
			emitter.Enabled = false
			emitter.Rate = 0
		end
	end
	publish()
end

local function evaluate()
	local character = player.Character
	if not character then
		if active then
			stopBurst()
		end
		return
	end
	if host and owner and (owner ~= character or not host.Parent) then
		clearHost()
		active = false
		galeActive = false
	end
	local now = os.clock()
	if type(player:GetAttribute("HG_GaleUntil")) ~= "number" and type(player:GetAttribute("HG_GaleUntil")) ~= "string" then player:SetAttribute("HG_GaleUntil", 0) end; if type(player:GetAttribute("HG_GaleVisualUntil")) ~= "number" and type(player:GetAttribute("HG_GaleVisualUntil")) ~= "string" then player:SetAttribute("HG_GaleVisualUntil", 0) end; local galeUntil = math.max(tonumber(player:GetAttribute("HG_GaleUntil")) or 0,
		tonumber(player:GetAttribute("HG_GaleVisualUntil")) or 0); if galeUntil ~= galeUntil or math.abs(galeUntil) == math.huge or galeUntil < 0 then galeUntil = 0 end
	local galeNow = galeUntil > now
	if type(player:GetAttribute("HG_SprintBurst")) ~= "number" and type(player:GetAttribute("HG_SprintBurst")) ~= "string" then player:SetAttribute("HG_SprintBurst", 0) end; local burst = tonumber(player:GetAttribute("HG_SprintBurst")) or 0; if burst ~= burst or math.abs(burst) == math.huge or burst < 0 then burst = 0 end
	if galeNow then
		if not active then
			startBurst()
		end
		follow()
		if not galeActive then
			galeActive = true
			setGaleRate(true)
			publish()
		end
		-- Gale can end when the timestamp passes or when GaleWind clears its attribute; cover both.
		if galeUntil ~= galeTimerAt then
			galeTimerAt = galeUntil
			task.delay(math.max(0.05, galeUntil - now + 0.05), evaluate)
		end
	else
		galeTimerAt = 0
		if galeActive then
			galeActive = false
			setGaleRate(false)
			publish()
		end
		if burst > CONFIG.burstFloor then
			if not active then
				startBurst()
			else
				follow()
			end
		elseif active then
			stopBurst()
		end
	end
end

-- Pass 170: no permanent Heartbeat. The wind reacts to the three player attributes PlayerMoves and GaleWind
-- write, plus character changes, and the follow loop is connected only while the wind is on.
player:GetAttributeChangedSignal("HG_SprintBurst"):Connect(evaluate)
player:GetAttributeChangedSignal("HG_GaleUntil"):Connect(evaluate)
player:GetAttributeChangedSignal("HG_GaleVisualUntil"):Connect(evaluate)
player.CharacterAdded:Connect(evaluate)

player.CharacterRemoving:Connect(function(character)
	if owner == character then
		clearHost()
		active = false
		galeActive = false
		publish()
	end
end)

publish()
evaluate()
print(string.format("[SprintWind] on: 1 part, %d attachments, %d emitters, 1 sound, 0 GUI | %d rings x %d points, %d streaks (26 side : 3 front : 3 back), sides %.0f..%.0f studs/s %.2f..%.2f s bright white, front/back %.0f..%.0f studs/s %.2f..%.2f s, emit side sweep %.0f deg, front sweep %.0f deg, spread %.0f deg (back %.0f deg)",
	#CONFIG.rings * #CONFIG.points, #CONFIG.rings * #CONFIG.points, #CONFIG.rings, #CONFIG.points,
	CONFIG.streaks, CONFIG.sideSpeedMin, CONFIG.sideSpeedMax, CONFIG.sideLifeMin, CONFIG.sideLifeMax,
	CONFIG.speedMin, CONFIG.speedMax, CONFIG.lifeMin, CONFIG.lifeMax, CONFIG.sideSweep, CONFIG.frontSweep, CONFIG.spread, CONFIG.backSpread))

return SprintWind
