--!nonstrict
-- StarterPlayerScripts/BetaClient/SprintWind (LocalScript)
-- SIMPLE SPRINT BURST WIND. One invisible anchored host part parented to the character, three
-- cheap emit points (Left, Right, Back) and one short Sound. No GUI, no camera read or write,
-- no new texture or upload, no glow, no trail, no aura.
-- Starts on the rising edge of the player's `HG_SprintBurst` attribute and stops as soon as the
-- burst ends or sprint stops. Walk 18, sprint 26 and the locked turn/HUD are untouched.
-- The burst is only a few thin quick air lines: 3 on the left side, 3 on the right side and 2
-- behind the body. Every line runs straight back parallel to the others from one chest row, so
-- the lines rush past along the sides of the body like the player is piercing through the air.
-- Gale - Long Wind still reuses these same emitters at full strength for its 6.0 s window.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

local SprintWind = {}

SprintWind.CONFIG = {
	-- A few thin quick lines: 3 left, 3 right and 2 behind. Most run along the sides of the body.
	streaks = 8,
	points = { "Left", "Right", "Back" },
	emit = { Left = 3, Right = 3, Back = 2 },
	-- One chest row beside the R6 torso (half width 1.0, half depth 0.5).
	height = 0.45,
	side = 1.15,
	back = 0.55,
	speedMin = 55,
	speedMax = 75,
	lifeMin = 0.16,
	lifeMax = 0.24,
	colour = Color3.fromRGB(240, 248, 255), -- #F0F8FF pale blue-white
	lightEmission = 0, -- flat colour, no glow
	transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0.00, 0.10),
		NumberSequenceKeypoint.new(0.35, 0.50),
		NumberSequenceKeypoint.new(0.70, 0.85),
		NumberSequenceKeypoint.new(1.00, 1.00),
	}),
	texture = "rbxasset://textures/particles/sparkles_main.dds", -- built in, no upload
	squash = -8, -- VelocityParallel with a negative Squash stretches each particle along travel
	size = NumberSequence.new({
		NumberSequenceKeypoint.new(0.00, 0.08),
		NumberSequenceKeypoint.new(0.25, 0.14),
		NumberSequenceKeypoint.new(1.00, 0.03),
	}),
	spread = 0, -- zero spread: every line travels parallel to the others
	soundId = "rbxasset://sounds/swordslash.wav",
	soundVolume = 0.25,
	soundSpeed = 0.82,
	burstFloor = 0.001,
}

local CONFIG = SprintWind.CONFIG

local host = nil
local hostDiedConn = nil
local followConn = nil
local deathConn = nil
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

local function pointOffset(point)
	if point == "Left" then
		return Vector3.new(-CONFIG.side, CONFIG.height, 0)
	elseif point == "Right" then
		return Vector3.new(CONFIG.side, CONFIG.height, 0)
	end
	return Vector3.new(0, CONFIG.height, CONFIG.back)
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
	for _, emitter in ipairs(emitters) do
		local count = tonumber(emitter:GetAttribute("Count")) or 0; if count ~= count or math.abs(count) == math.huge or count < 0 then count = 0 end
		if on then
			local life = emitter.Lifetime
			local span = math.max(0.1, (life.Min + life.Max) * 0.5)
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
	if hostDiedConn then hostDiedConn:Disconnect(); hostDiedConn = nil end
	if deathConn then
		deathConn:Disconnect()
		deathConn = nil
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
	clearHost()
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (character and root) then
		return false
	end
	local rp = root.Position; if rp.X ~= rp.X or rp.Y ~= rp.Y or rp.Z ~= rp.Z or math.abs(rp.X) == math.huge or math.abs(rp.Y) == math.huge or math.abs(rp.Z) == math.huge then return false end
	local rl = root.CFrame.LookVector; if rl.X ~= rl.X or rl.Y ~= rl.Y or rl.Z ~= rl.Z or math.abs(rl.X) == math.huge or math.abs(rl.Y) == math.huge or math.abs(rl.Z) == math.huge then return false end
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
	host:SetAttribute("Rings", 1)
	host:SetAttribute("PointsPerRing", #CONFIG.points)
	host:SetAttribute("BurstParticles", CONFIG.streaks)
	host:SetAttribute("Sound", 1)
	host:SetAttribute("Gui", 0)
	host.Parent = character

	for _, point in ipairs(CONFIG.points) do
		local count = CONFIG.emit[point] or 0
		local attachment = Instance.new("Attachment")
		attachment.Name = "Wind" .. point
		attachment.CFrame = CFrame.new(pointOffset(point))
		attachment:SetAttribute("Ring", "Body")
		attachment:SetAttribute("Point", point)
		attachment.Parent = host

		local emitter = Instance.new("ParticleEmitter")
		emitter.Name = "Wind" .. point .. "Lines"
		emitter.Texture = CONFIG.texture
		emitter.Color = ColorSequence.new(CONFIG.colour)
		emitter.LightEmission = CONFIG.lightEmission
		emitter.LightInfluence = 0
		emitter.Size = CONFIG.size
		emitter.Transparency = CONFIG.transparency
		emitter.Squash = NumberSequence.new(CONFIG.squash)
		emitter.Orientation = Enum.ParticleOrientation.VelocityParallel
		emitter.EmissionDirection = Enum.NormalId.Back
		emitter.Lifetime = NumberRange.new(CONFIG.lifeMin, CONFIG.lifeMax)
		emitter.Speed = NumberRange.new(CONFIG.speedMin, CONFIG.speedMax)
		emitter.SpreadAngle = Vector2.new(CONFIG.spread, CONFIG.spread)
		emitter.Rotation = NumberRange.new(0)
		emitter.Acceleration = Vector3.zero
		emitter.Drag = 0
		emitter.Rate = 0
		emitter.Enabled = false
		emitter:SetAttribute("Count", count)
		emitter:SetAttribute("Ring", "Body")
		emitter:SetAttribute("Point", point)
		emitter.Parent = attachment
		table.insert(emitters, emitter)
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

	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if hostDiedConn then hostDiedConn:Disconnect(); hostDiedConn = nil end
	if humanoid then
		hostDiedConn = humanoid.Died:Connect(function()
			if owner == character then
				clearHost()
				active = false
				galeActive = false
				publish()
			end
		end)
	end

	publish()
	return true
end

-- The host's LookVector follows the flat movement direction, so its Back is exactly opposite travel.
-- If the character is not moving yet, fall back to the character's own flat facing.
local function movementDirection(root)
	local velocity = root.AssemblyLinearVelocity
	local vx = velocity.X; local vz = velocity.Z; if vx ~= vx or vz ~= vz or math.abs(vx) == math.huge or math.abs(vz) == math.huge then vx, vz = 0, 0 end; local flat = Vector3.new(vx, 0, vz)
	if flat.Magnitude > 0.5 then
		return flat.Unit
	end
	local look = root.CFrame.LookVector
	local lx = look.X; local lz = look.Z; if lx ~= lx or lz ~= lz or math.abs(lx) == math.huge or math.abs(lz) == math.huge then lx, lz = 0, 0 end; local flatLook = Vector3.new(lx, 0, lz)
	if flatLook.Magnitude > 0.001 then
		return flatLook.Unit
	end
	return Vector3.new(0, 0, -1)
end

local function follow()
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if host and host.Parent == character and root then
		local rp = root.Position; if rp.X ~= rp.X or rp.Y ~= rp.Y or rp.Z ~= rp.Z or math.abs(rp.X) == math.huge or math.abs(rp.Y) == math.huge or math.abs(rp.Z) == math.huge then return end
		local dir = movementDirection(root)
		host.CFrame = CFrame.lookAt(rp, rp + dir)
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
		local count = tonumber(emitter:GetAttribute("Count")) or 0; if count ~= count or math.abs(count) == math.huge or count < 0 then count = 0 end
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
		publish()
	end
	local hum = character:FindFirstChildOfClass("Humanoid")
	if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then hum = nil end
	if not hum or not hum.Parent or not (type(hum.Health) == "number" and hum.Health > 0) or hum.Sit == true or hum.PlatformStand == true then
		if active then
			stopBurst()
		end
		if galeActive then
			galeActive = false
			setGaleRate(false)
			publish()
		end
		return
	end
	local now = os.clock()
	local rawGale = tonumber(player:GetAttribute("HG_GaleUntil")); if rawGale == nil or rawGale ~= rawGale or math.abs(rawGale) == math.huge then rawGale = 0 end
	local rawVisual = tonumber(player:GetAttribute("HG_GaleVisualUntil")); if rawVisual == nil or rawVisual ~= rawVisual or math.abs(rawVisual) == math.huge then rawVisual = 0 end
	local galeUntil = math.max(rawGale, rawVisual)
	local galeNow = galeUntil > now
	local burst = tonumber(player:GetAttribute("HG_SprintBurst")) or 0; if burst ~= burst or math.abs(burst) == math.huge then burst = 0 end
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
local function watchDeath(character)
	if deathConn then
		deathConn:Disconnect()
	end
	local hum = character and character:FindFirstChildOfClass("Humanoid")
	deathConn = if hum and hum.Died then hum.Died:Connect(evaluate) else nil
end
watchDeath(player.Character)
player.CharacterAdded:Connect(watchDeath)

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
print(string.format("[SprintWind] on: 1 part, 3 attachments, 3 emitters, 1 sound, 0 GUI | %d thin lines (3 left : 3 right : 2 back), %.0f..%.0f studs/s, %.2f..%.2f s, no glow, spread %.0f",
	CONFIG.streaks, CONFIG.speedMin, CONFIG.speedMax, CONFIG.lifeMin, CONFIG.lifeMax, CONFIG.spread))

return SprintWind
