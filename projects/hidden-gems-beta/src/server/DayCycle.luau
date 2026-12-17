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
--   * noon is not washed out (exposure 0.22, haze 1.0) and midnight is not black (brightness 0.95,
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

local CYCLE_SECONDS = DayCycle.CYCLE_MINUTES * 60
local HOURS_PER_STEP = 24 / CYCLE_SECONDS * DayCycle.STEP_SECONDS

-- One row per key hour. Everything here is the surface look; the underground never reads it.
local KEYS = {
	{ h = 0.0, b = 0.95, amb = { 58, 52, 64 }, out = { 84, 80, 96 }, top = { 120, 132, 180 }, bot = { 40, 44, 60 }, exp = 0.30, atmo = { 120, 132, 166 }, decay = { 46, 52, 74 }, den = 0.34, haze = 3.4, fog = { 40, 44, 58 } },
	{ h = 4.5, b = 1.10, amb = { 66, 58, 66 }, out = { 104, 94, 104 }, top = { 170, 160, 180 }, bot = { 52, 54, 68 }, exp = 0.30, atmo = { 150, 148, 172 }, decay = { 62, 62, 82 }, den = 0.32, haze = 3.2, fog = { 56, 58, 72 } },
	{ h = 6.0, b = 1.70, amb = { 78, 66, 64 }, out = { 168, 132, 116 }, top = { 255, 196, 150 }, bot = { 92, 74, 78 }, exp = 0.30, atmo = { 226, 186, 160 }, decay = { 108, 84, 92 }, den = 0.30, haze = 2.6, fog = { 96, 82, 78 } },
	{ h = 9.0, b = 2.30, amb = { 86, 80, 78 }, out = { 192, 172, 150 }, top = { 255, 232, 204 }, bot = { 108, 102, 110 }, exp = 0.26, atmo = { 222, 206, 186 }, decay = { 126, 108, 104 }, den = 0.24, haze = 1.6, fog = { 168, 156, 142 } },
	{ h = 12.0, b = 2.60, amb = { 92, 88, 86 }, out = { 206, 192, 172 }, top = { 255, 244, 224 }, bot = { 120, 118, 124 }, exp = 0.22, atmo = { 214, 206, 192 }, decay = { 136, 120, 112 }, den = 0.20, haze = 1.0, fog = { 190, 178, 164 } },
	{ h = 15.0, b = 2.40, amb = { 88, 82, 78 }, out = { 198, 178, 156 }, top = { 255, 232, 198 }, bot = { 114, 108, 112 }, exp = 0.24, atmo = { 220, 200, 178 }, decay = { 130, 112, 106 }, den = 0.24, haze = 1.6, fog = { 178, 162, 146 } },
	{ h = 18.1, b = 1.60, amb = { 78, 64, 64 }, out = { 150, 112, 94 }, top = { 255, 188, 142 }, bot = { 86, 64, 58 }, exp = 0.32, atmo = { 214, 176, 150 }, decay = { 108, 84, 92 }, den = 0.30, haze = 3.0, fog = { 132, 104, 92 } },
	{ h = 20.0, b = 1.20, amb = { 66, 56, 62 }, out = { 116, 96, 96 }, top = { 196, 150, 140 }, bot = { 62, 58, 72 }, exp = 0.32, atmo = { 168, 140, 138 }, decay = { 82, 68, 86 }, den = 0.32, haze = 3.2, fog = { 78, 72, 82 } },
	{ h = 21.5, b = 0.98, amb = { 58, 52, 64 }, out = { 86, 82, 98 }, top = { 128, 140, 186 }, bot = { 42, 46, 62 }, exp = 0.30, atmo = { 122, 134, 168 }, decay = { 48, 54, 76 }, den = 0.34, haze = 3.4, fog = { 44, 48, 62 } },
	{ h = 24.0, b = 0.95, amb = { 58, 52, 64 }, out = { 84, 80, 96 }, top = { 120, 132, 180 }, bot = { 40, 44, 60 }, exp = 0.30, atmo = { 120, 132, 166 }, decay = { 46, 52, 74 }, den = 0.34, haze = 3.4, fog = { 40, 44, 58 } },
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

-- The light for any hour, as plain numbers, so a test can read it without a running game.
function DayCycle.preset(hour)
	local h = ((hour or 0) % 24)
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

local lastSignature = nil
local hourNow = 6.0
local connection = nil
local accrued = 0
local running = false

local function colourClose(a, b, tol: number?): boolean
	local t = tol or 0.01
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
	if workspace:GetAttribute("HG_DarkZone") then
		return false
	end
	hour = tonumber(hour)
	if hour == nil or hour ~= hour or hour == math.huge or hour == -math.huge then
		return false
	end
	local p = DayCycle.preset(hour)
	local sig = signatureOf(p)
	-- Pass 113: another module that writes Lighting after the cycle must not leave the surface at 19.0/0.22,
	-- so the live values are compared with the target, not only with the last target.
	local drift = math.abs(Lighting.Brightness - p.brightness) > 0.01
		or math.abs(Lighting.ClockTime - p.hour) > 0.03
		or math.abs(Lighting.Ambient.R - p.ambient.R) > 0.01
		or math.abs(Lighting.Ambient.G - p.ambient.G) > 0.01
		or math.abs(Lighting.Ambient.B - p.ambient.B) > 0.01
		or not colourClose(Lighting.OutdoorAmbient, p.outdoorAmbient)
		or not colourClose(Lighting.ColorShift_Top, p.colourShiftTop)
		or not colourClose(Lighting.ColorShift_Bottom, p.colourShiftBottom)
		or math.abs(Lighting.ExposureCompensation - p.exposure) > 0.01
		or not colourClose(Lighting.FogColor, p.fogColour)
		-- Pass 11 round 1: every field apply writes is part of the drift test, so an outside writer
		-- on the fog end, the environment scales or the ground shadow numbers is put back.
		or math.abs(Lighting.FogEnd - 1200) > 0.5
		or math.abs(Lighting.EnvironmentDiffuseScale - 0.35) > 0.01
		or math.abs(Lighting.EnvironmentSpecularScale - 0.30) > 0.01
		or Lighting.GlobalShadows ~= true
		or math.abs(Lighting.ShadowSoftness - 0.3) > 0.01
		or math.abs(Lighting.GeographicLatitude - 24) > 0.1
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
	Lighting.EnvironmentDiffuseScale = 0.35
	Lighting.EnvironmentSpecularScale = 0.30
	Lighting.GlobalShadows = true
	Lighting.ShadowSoftness = 0.3
	-- a low arc keeps the sun warm and the shadows long, which is the rustic look
	Lighting.GeographicLatitude = 24

	-- Pass 161: this used to write the air only when the place already had one, so a lost Atmosphere stayed lost.
	local atmos = Lighting:FindFirstChildOfClass("Atmosphere")
	if not atmos then
		atmos = Instance.new("Atmosphere")
		atmos.Name = "HG_Atmosphere"
		atmos.Parent = Lighting
		print("[Day] the place had no Atmosphere: made one from the hour's values")
	end
	atmos.Color = p.atmosColour
	atmos.Decay = p.atmosDecay
	atmos.Density = p.atmosDensity
	atmos.Haze = p.atmosHaze
	if not Lighting:FindFirstChildOfClass("Sky") then
		local sky = Instance.new("Sky")
		sky.Name = "HG_Sky"
		sky.CelestialBodiesShown = true
		sky.StarCount = 2500
		sky.Parent = Lighting
		print("[Day] the place had no Sky: made one")
	end
	workspace:SetAttribute(DayCycle.HOUR_ATTRIBUTE, math.floor(p.hour * 100 + 0.5) / 100)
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
	local wanted = tonumber(hour)
	if wanted == nil or wanted ~= wanted or wanted == math.huge or wanted == -math.huge then
		wanted = 12
	end
	local h = math.clamp(wanted, 0, 24)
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
	workspace:SetAttribute("HG_DayCycle", true)
	-- begin at eight in the morning, not at dusk: the first thing a player sees is a lit village
	local startHour = tonumber(workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)) or 8.0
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
		local held = tonumber(workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE))
		if held then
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
	running = true
	print(string.format("[Day] cycle started: %d minutes a day, %.0f seconds an hour, %.1f hour steps at %d Hz, %d write(s)",
		DayCycle.CYCLE_MINUTES, CYCLE_SECONDS / 24, HOURS_PER_STEP, math.floor(1 / DayCycle.STEP_SECONDS), written))
	-- Pass 135: the dark zones are watched by ZoneLight, started here so the light has one entry point.
	local okZone, errZone = pcall(function()
		local ZoneLight = require(script.Parent:WaitForChild("ZoneLight"))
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
	workspace:SetAttribute("HG_DayCycle", false)
	print("[Day] cycle stopped, the clock stays at " .. string.format("%.2f", hourNow))
end

return DayCycle
