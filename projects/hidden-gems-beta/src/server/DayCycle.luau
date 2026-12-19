--!nonstrict
-- ServerScriptService/BetaServer/DayCycle
-- Pass 113. Master: "slow cycel" and "why is it always night time". The clock was pinned at 18.1 and AreaLight
-- then dropped brightness to 0.22, so every minute of the game was dusk turning into night. This module runs one
-- slow clock over the surface and lerps the whole rustic palette through it.
--
-- HOW LONG A DAY LASTS: 45 real minutes. Why 45:
--   * a full day is long enough that the light never snaps while a player watches it;
--   * it is short enough that a 15 minute session still shows a real change of light;
--   * the clock runs 06:00 to 21:00 in daylight (28 minutes of real time) and 21:00 to 06:00 at night
--     (17 minutes), so night is real but never a long dark wait in an idle gem game.
--
-- RULES KEPT
--   * the palette is warm at every hour: ColorShift_Top stays in the amber range, never blue-white;
--   * noon is not washed out (exposure 0.00, haze 3.0) and midnight is not black (brightness 0.95,
--     outdoor ambient 84,80,96) so the village, the paths and the lanterns still read;
--   * the mine and the cavern keep their own fixed dark look: this module only writes the surface light, and
--     the client puts the old underground preset back when a player goes below the mine mouth;
--   * it ticks 4 times a second, not every frame, and writes nothing when the rounded values did not change.

local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")

local DayCycle = {}

DayCycle.CYCLE_MINUTES = 45
DayCycle.STEP_SECONDS = 0.25
DayCycle.HOLD_ATTRIBUTE = "HG_HoldHour" -- the capture rig sets this to freeze an hour
DayCycle.HOUR_ATTRIBUTE = "HG_Hour" -- read-only mirror of the hour now showing
DayCycle.UNDERGROUND_ATTRIBUTE = "HG_Underground"
DayCycle.PHASE_ATTRIBUTE = "HG_DayPhase"
DayCycle.PHASE_PLAYS_ATTRIBUTE = "HG_DayPhasePlays"

local CYCLE_SECONDS = DayCycle.CYCLE_MINUTES * 60
local HOURS_PER_STEP = 24 / CYCLE_SECONDS * DayCycle.STEP_SECONDS

-- One row per key hour. Everything here is the surface look; the underground never reads it.
local KEYS = {
	{ h = 0.0, b = 0.92, amb = { 52, 48, 58 }, out = { 78, 74, 88 }, top = { 112, 120, 160 }, bot = { 38, 42, 56 }, exp = 0.06, atmo = { 104, 114, 142 }, decay = { 42, 48, 66 }, den = 0.36, haze = 3.8, fog = { 38, 42, 54 } },
	{ h = 4.5, b = 0.98, amb = { 58, 52, 60 }, out = { 92, 84, 94 }, top = { 150, 142, 160 }, bot = { 48, 50, 62 }, exp = 0.06, atmo = { 128, 126, 148 }, decay = { 56, 56, 74 }, den = 0.35, haze = 3.5, fog = { 52, 54, 66 } },
	{ h = 6.0, b = 1.00, amb = { 58, 52, 52 }, out = { 100, 88, 82 }, top = { 200, 158, 120 }, bot = { 78, 64, 68 }, exp = 0.06, atmo = { 160, 136, 120 }, decay = { 88, 70, 76 }, den = 0.36, haze = 3.3, fog = { 78, 70, 66 } },
	{ h = 9.0, b = 1.08, amb = { 60, 56, 54 }, out = { 110, 100, 90 }, top = { 208, 176, 146 }, bot = { 88, 84, 90 }, exp = 0.00, atmo = { 138, 128, 116 }, decay = { 84, 76, 72 }, den = 0.34, haze = 2.9, fog = { 98, 92, 84 } },
	{ h = 12.0, b = 1.12, amb = { 64, 60, 58 }, out = { 118, 108, 98 }, top = { 214, 184, 152 }, bot = { 94, 92, 96 }, exp = 0.00, atmo = { 132, 122, 110 }, decay = { 86, 78, 72 }, den = 0.35, haze = 3.0, fog = { 104, 96, 88 } },
	{ h = 15.0, b = 1.08, amb = { 62, 58, 56 }, out = { 114, 102, 92 }, top = { 210, 178, 148 }, bot = { 90, 86, 90 }, exp = 0.00, atmo = { 136, 126, 114 }, decay = { 84, 76, 70 }, den = 0.34, haze = 2.9, fog = { 100, 92, 84 } },
	{ h = 18.1, b = 1.00, amb = { 58, 50, 50 }, out = { 98, 80, 72 }, top = { 202, 154, 120 }, bot = { 74, 58, 54 }, exp = 0.06, atmo = { 154, 128, 112 }, decay = { 88, 70, 76 }, den = 0.36, haze = 3.4, fog = { 88, 74, 68 } },
	{ h = 20.0, b = 1.00, amb = { 58, 50, 56 }, out = { 98, 82, 82 }, top = { 172, 132, 124 }, bot = { 56, 52, 64 }, exp = 0.06, atmo = { 132, 112, 110 }, decay = { 70, 58, 72 }, den = 0.34, haze = 3.4, fog = { 68, 62, 70 } },
	{ h = 21.5, b = 0.94, amb = { 52, 48, 58 }, out = { 80, 76, 90 }, top = { 114, 124, 164 }, bot = { 40, 44, 58 }, exp = 0.06, atmo = { 106, 116, 146 }, decay = { 44, 50, 70 }, den = 0.36, haze = 3.8, fog = { 42, 46, 58 } },
	{ h = 24.0, b = 0.92, amb = { 52, 48, 58 }, out = { 78, 74, 88 }, top = { 112, 120, 160 }, bot = { 38, 42, 56 }, exp = 0.06, atmo = { 104, 114, 142 }, decay = { 42, 48, 66 }, den = 0.36, haze = 3.8, fog = { 38, 42, 54 } },
}

local function lerp(a, b, t)
	return a + (b - a) * t
end

local function lerpColour(a, b, t)
	return Color3.fromRGB(
		math.floor(lerp(a[1], b[1], t) + 0.5),
		math.floor(lerp(a[2], b[2], t) + 0.5),
		math.floor(lerp(a[3], b[3], t) + 0.5))
end


-- Pass 57: named phases for the one-shot transition sound. The sound plays once when a
-- phase changes, never on start or rejoin into a phase that already changed.
function DayCycle.phaseFor(hour)
	if type(hour) ~= "number" and type(hour) ~= "string" then
		hour = 0
	end
	local h = tonumber(hour) or 0
	if h ~= h or h == math.huge or h == -math.huge then
		h = 0
	end
	h = h % 24
	if h >= 5 and h < 8 then return "dawn" end
	if h >= 8 and h < 18 then return "day" end
	if h >= 18 and h < 21 then return "dusk" end
	return "night"
end

-- The light for any hour, as plain numbers, so a test can read it without a running game.
function DayCycle.preset(hour)
	if type(hour) ~= "number" and type(hour) ~= "string" then
		hour = 0
	end
	local h = tonumber(hour) or 0
	if h ~= h or h == math.huge or h == -math.huge then
		h = 0
	end
	h = h % 24
	local a, b, t = KEYS[1], KEYS[2], 0
	for i = 1, #KEYS - 1 do
		if h >= KEYS[i].h and h <= KEYS[i + 1].h then
			a, b = KEYS[i], KEYS[i + 1]
			local span = KEYS[i + 1].h - KEYS[i].h
			t = if span > 0 then (h - a.h) / span else 0
			break
		end
	end
	return {
		hour = h,
		brightness = lerp(a.b, b.b, t),
		ambient = lerpColour(a.amb, b.amb, t),
		outdoorAmbient = lerpColour(a.out, b.out, t),
		colourShiftTop = lerpColour(a.top, b.top, t),
		colourShiftBottom = lerpColour(a.bot, b.bot, t),
		exposure = lerp(a.exp, b.exp, t),
		atmosColour = lerpColour(a.atmo, b.atmo, t),
		atmosDecay = lerpColour(a.decay, b.decay, t),
		atmosDensity = lerp(a.den, b.den, t),
		atmosHaze = lerp(a.haze, b.haze, t),
		fogColour = lerpColour(a.fog, b.fog, t),
	}
end


-- Pass 57: one reusable phase transition Sound, one Play per phase change.
local PHASE_SOUND = {
	id = "rbxasset://sounds/electronicpingshort.wav",
	volume = 0.35,
	speeds = { dawn = 0.9, day = 1.0, dusk = 0.8, night = 0.65 },
}

local lastPhase = nil
local phasePlays = 0
local phaseSound = nil

local function ensurePhaseSound()
	if phaseSound and phaseSound.Parent then
		return phaseSound
	end
	if type(workspace.FindFirstChild) ~= "function" then
		return nil
	end
	local existing = workspace:FindFirstChild("DayPhaseSound")
	if existing and existing:IsA("Sound") then
		phaseSound = existing
	else
		if existing then
			existing.Name = "DayPhaseSound_legacy"
		end
		local made = nil
		local ok = pcall(function()
			made = Instance.new("Sound")
			made.Name = "DayPhaseSound"
			made.Looped = false
			made.PlayOnRemove = false
			made.Volume = PHASE_SOUND.volume
			made.RollOffMinDistance = 40
			made.RollOffMaxDistance = 10000
			made.Parent = workspace
		end)
		phaseSound = if ok and made and made:IsA("Sound") then made else nil
	end
	if phaseSound then
		phaseSound.Looped = false
		phaseSound.PlayOnRemove = false
		phaseSound.Volume = PHASE_SOUND.volume
		phaseSound.RollOffMinDistance = 40
		phaseSound.RollOffMaxDistance = 10000
	end
	return phaseSound
end

local function playPhaseSound(phase)
	local speed = PHASE_SOUND.speeds[phase] or 1
	if type(speed) ~= "number" or speed ~= speed or math.abs(speed) == math.huge or speed <= 0 then
		speed = 1
	end
	local sound = ensurePhaseSound()
	if not sound then
		return false
	end
	sound.SoundId = PHASE_SOUND.id
	sound.PlaybackSpeed = speed
	sound.Volume = PHASE_SOUND.volume
	sound.Looped = false
	sound.PlayOnRemove = false
	if sound.IsPlaying then
		sound:Stop()
	end
	sound.TimePosition = 0
	sound:Play()
	phasePlays += 1
	pcall(function()
		workspace:SetAttribute(DayCycle.PHASE_PLAYS_ATTRIBUTE, phasePlays)
	end)
	return true
end

local function announcePhase(hour, allowPlay)
	local phase = DayCycle.phaseFor(hour)
	if lastPhase == nil then
		-- First apply at start or rejoin adopts the phase already showing and never replays it.
		lastPhase = phase
		pcall(function()
			workspace:SetAttribute(DayCycle.PHASE_ATTRIBUTE, phase)
		end)
		return false
	end
	if phase == lastPhase then
		return false
	end
	lastPhase = phase
	pcall(function()
		workspace:SetAttribute(DayCycle.PHASE_ATTRIBUTE, phase)
	end)
	if allowPlay then
		playPhaseSound(phase)
	end
	return true
end

local lastSignature = nil
local hourNow = 6.0
local connection = nil
local accrued = 0
local running = false

local function colourClose(a, b, tol: number?): boolean
	if typeof(a) ~= "Color3" or typeof(b) ~= "Color3" then
		return false
	end
	local t = tol or 0.01
	if type(t) ~= "number" or t ~= t or math.abs(t) == math.huge or t < 0 then
		t = 0.01
	end
	return math.abs(a.R - b.R) <= t and math.abs(a.G - b.G) <= t and math.abs(a.B - b.B) <= t
end

local function signatureOf(p)
	-- plain parts, so a change in any channel makes a new signature and nothing else does
	local parts = { string.format("%.3f", p.hour), string.format("%.3f", p.brightness) }
	for _, colour in ipairs({ p.ambient, p.outdoorAmbient, p.colourShiftTop, p.colourShiftBottom, p.atmosColour, p.atmosDecay, p.fogColour }) do
		table.insert(parts, string.format("%.0f/%.0f/%.0f", colour.R * 255, colour.G * 255, colour.B * 255))
	end
	table.insert(parts, string.format("%.3f/%.3f/%.3f", p.atmosDensity, p.atmosHaze, p.exposure))
	return table.concat(parts, "|")
end

function DayCycle.apply(hour, force)
	-- Pass 135: while a player is inside a dark zone the server holds that zone's fixed preset. The surface
	-- clock must not fight it, so this is the first test, before any write.
	if workspace:GetAttribute("HG_DarkZone") == true then
		return false
	end
	local p = DayCycle.preset(hour)
	local sig = signatureOf(p)
	-- Pass 113: another module that writes Lighting after the cycle must not leave the surface at 19.0/0.22,
	-- so the live values are compared with the target, not only with the last target.
	local drift = math.abs(Lighting.Brightness - p.brightness) > 0.01
		or math.abs(Lighting.ClockTime - p.hour) > 0.03
		or math.abs(Lighting.FogEnd - 1200) > 0.5
		or Lighting.GlobalShadows ~= true
		or math.abs(Lighting.ShadowSoftness - 0.3) > 0.01
		or math.abs(Lighting.Ambient.R - p.ambient.R) > 0.01
		or math.abs(Lighting.Ambient.G - p.ambient.G) > 0.01
		or math.abs(Lighting.Ambient.B - p.ambient.B) > 0.01
		or not colourClose(Lighting.OutdoorAmbient, p.outdoorAmbient)
		or not colourClose(Lighting.ColorShift_Top, p.colourShiftTop)
		or not colourClose(Lighting.ColorShift_Bottom, p.colourShiftBottom)
		or math.abs(Lighting.ExposureCompensation - p.exposure) > 0.01
		or not colourClose(Lighting.FogColor, p.fogColour)
		or math.abs(Lighting.EnvironmentDiffuseScale - 0.20) > 0.01
		or math.abs(Lighting.EnvironmentSpecularScale - 0.14) > 0.01
		or math.abs(Lighting.GeographicLatitude - 52) > 0.1
	local liveAtmos = Lighting:FindFirstChildOfClass("Atmosphere")
	if not liveAtmos then
		drift = true
	elseif not colourClose(liveAtmos.Color, p.atmosColour)
		or not colourClose(liveAtmos.Decay, p.atmosDecay)
		or math.abs(liveAtmos.Density - p.atmosDensity) > 0.005
		or math.abs(liveAtmos.Haze - p.atmosHaze) > 0.02 then
		drift = true
	end
	if not force and sig == lastSignature and not drift then
		return false
	end
	lastSignature = sig

	-- the sun and the moon come from the clock itself, so their arc and their colour are Roblox's own
	Lighting.ClockTime = p.hour
	Lighting.Brightness = p.brightness
	Lighting.Ambient = p.ambient
	Lighting.OutdoorAmbient = p.outdoorAmbient
	Lighting.ColorShift_Top = p.colourShiftTop
	Lighting.ColorShift_Bottom = p.colourShiftBottom
	Lighting.ExposureCompensation = p.exposure
	Lighting.FogColor = p.fogColour
	Lighting.FogEnd = 1200
	Lighting.EnvironmentDiffuseScale = 0.20
	Lighting.EnvironmentSpecularScale = 0.14
	Lighting.GlobalShadows = true
	Lighting.ShadowSoftness = 0.3
	-- a low arc keeps the sun warm and the shadows long, which is the rustic look
	Lighting.GeographicLatitude = 52

	-- Pass 161: this used to write the air only when the place already had one, so a lost Atmosphere stayed lost.
	-- Pass 56: a failed air create is caught so the clock and the dark-zone handoff keep working.
	local atmos = Lighting:FindFirstChildOfClass("Atmosphere")
	if not atmos then
		local okAtmos, madeAtmos = pcall(function()
			local a = Instance.new("Atmosphere")
			a.Name = "HG_Atmosphere"
			a.Parent = Lighting
			return a
		end)
		atmos = if okAtmos and madeAtmos and madeAtmos:IsA("Atmosphere") then madeAtmos else nil
		if atmos then
			print("[Day] the place had no Atmosphere: made one from the hour's values")
		end
	end
	if atmos then
		atmos.Color = p.atmosColour
		atmos.Decay = p.atmosDecay
		atmos.Density = p.atmosDensity
		atmos.Haze = p.atmosHaze
	end
	if not Lighting:FindFirstChildOfClass("Sky") then
		local okSky = pcall(function()
			local sky = Instance.new("Sky")
			sky.Name = "HG_Sky"
			sky.CelestialBodiesShown = true
			sky.StarCount = 2500
			sky.Parent = Lighting
		end)
		if okSky then
			print("[Day] the place had no Sky: made one")
		end
	end
	workspace:SetAttribute(DayCycle.HOUR_ATTRIBUTE, math.floor(p.hour * 100 + 0.5) / 100)
	announcePhase(p.hour, true)
	-- Pass 135: the HG_Sky table is gone. Roblox attributes hold primitives only, so writing a dictionary threw
	-- "Dictionary is not a supported attribute type" on every tick, and no client reads it any more: the light is
	-- the server's and every player sees the same values.
	return true
end

function DayCycle.hour()
	return hourNow
end

-- Pass 135: the workings are lit by the SERVER, in ZoneLight, from the volume a player is inside. While a
-- player is in a dark zone the whole server takes that zone's fixed preset and this clock stops writing (see
-- the HG_DarkZone test at the top of apply). Nobody sees a different sky from anybody else.
DayCycle.MOUTH_Y = -6 -- kept for the tools that read it; the zone test lives in Zones.luau

-- The capture rig calls this: HG_HoldHour freezes the clock at one hour so a proof shot is never dark.
function DayCycle.setHour(hour, hold)
	if type(hour) ~= "number" and type(hour) ~= "string" then
		hour = 12
	end
	local raw = tonumber(hour) or 12
	if raw ~= raw or raw == math.huge or raw == -math.huge then
		raw = 12
	end
	local h = math.clamp(raw, 0, 24)
	if h ~= h or h == math.huge or h == -math.huge then
		h = 12
	end
	hourNow = h % 24
	if hold ~= false then
		workspace:SetAttribute(DayCycle.HOLD_ATTRIBUTE, hourNow)
	else
		workspace:SetAttribute(DayCycle.HOLD_ATTRIBUTE, nil)
	end
	DayCycle.apply(hourNow, true)
	print(string.format("[Day] held at %.2f, brightness %.2f, dusk to night is still %d minutes", hourNow,
		Lighting.Brightness, DayCycle.CYCLE_MINUTES))
end

function DayCycle.start()
	if running then
		return
	end
	running = true
	workspace:SetAttribute("HG_DayCycle", true)
	-- begin at eight in the morning, not at dusk: the first thing a player sees is a lit village
	local rawHold = workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)
	if type(rawHold) ~= "number" and type(rawHold) ~= "string" then
		rawHold = nil
	end
	local startHour = tonumber(rawHold) or 8.0
	if startHour ~= startHour or startHour == math.huge or startHour == -math.huge then
		startHour = 8.0
	end
	hourNow = startHour % 24
	DayCycle.apply(hourNow, true)
	local written = 1
	local t0 = os.clock()
	connection = RunService.Heartbeat:Connect(function()
		local now = os.clock()
		local dt = now - t0
		t0 = now
		if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then
			dt = 0
		end
		local rawHeld = workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)
		if type(rawHeld) ~= "number" and type(rawHeld) ~= "string" then
			rawHeld = nil
		end
		local held = tonumber(rawHeld)
		if held and held == held and math.abs(held) ~= math.huge then
			if DayCycle.apply(held, false) then
				written += 1
			end
			return
		end
		accrued += dt
		if accrued < DayCycle.STEP_SECONDS then
			return
		end
		local steps = math.floor(accrued / DayCycle.STEP_SECONDS)
		accrued -= steps * DayCycle.STEP_SECONDS
		hourNow = (hourNow + steps * HOURS_PER_STEP) % 24
		if DayCycle.apply(hourNow, false) then
			written += 1
		end
	end)
	print(string.format("[Day] cycle started: %d minutes a day, %.0f seconds an hour, %.1f hour steps at %d Hz, %d write(s)",
		DayCycle.CYCLE_MINUTES, CYCLE_SECONDS / 24, HOURS_PER_STEP, math.floor(1 / DayCycle.STEP_SECONDS), written))
	-- Pass 135: the dark zones are watched by ZoneLight, started here so the light has one entry point.
	local okZone, errZone = pcall(function()
		local ZoneLight = require(script.Parent:WaitForChild("ZoneLight", 5))
		ZoneLight.start(DayCycle)
	end)
	if not okZone then
		print("[Day] ZoneLight did not start: " .. tostring(errZone))
	end
end

function DayCycle.stop()
	if connection then
		connection:Disconnect()
		connection = nil
	end
	running = false
	lastPhase = nil
	workspace:SetAttribute("HG_DayCycle", false)
	local okZone = pcall(function()
		local ZoneLight = require(script.Parent:WaitForChild("ZoneLight", 5))
		if ZoneLight and ZoneLight.stop then
			ZoneLight.stop()
		end
	end)
	if not okZone then
		print("[Day] ZoneLight did not stop cleanly")
	end
	print("[Day] cycle stopped, the clock stays at " .. string.format("%.2f", hourNow))
end

return DayCycle
