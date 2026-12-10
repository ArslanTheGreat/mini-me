--!strict
-- Pure day/night curve for the surface. Colours stay as RGB triples so the headless
-- specs can check the cycle without Roblox globals; the server turns them into Color3.
--
-- Phase 0 is dawn, 0.25 noon, 0.5 dusk, 0.7 night, 0.85 midnight and 1 dawn again.
-- Clock times are unwrapped across midnight (24.5, 29.5) and folded back into 0..24.

export type Sample = {
	clockTime: number,
	brightness: number,
	ambient: { number },
	outdoorAmbient: { number },
	fogColor: { number },
	fogEnd: number,
	atmosphereDensity: number,
	atmosphereColor: { number },
	atmosphereDecay: { number },
	atmosphereHaze: number,
	atmosphereGlare: number,
}

type Key = Sample & { at: number }

local KEYS: { Key } = {
	{
		at = 0,
		clockTime = 5.5,
		brightness = 0.9,
		ambient = { 52, 62, 84 },
		outdoorAmbient = { 82, 92, 112 },
		fogColor = { 90, 108, 134 },
		fogEnd = 1800,
		atmosphereDensity = 0.36,
		atmosphereColor = { 150, 170, 200 },
		atmosphereDecay = { 54, 68, 96 },
		atmosphereHaze = 0.90,
		atmosphereGlare = 0.12,
	},
	{
		at = 0.25,
		clockTime = 12,
		brightness = 2.6,
		ambient = { 100, 112, 130 },
		outdoorAmbient = { 138, 152, 170 },
		fogColor = { 158, 186, 212 },
		fogEnd = 1800,
		atmosphereDensity = 0.16,
		atmosphereColor = { 180, 204, 232 },
		atmosphereDecay = { 74, 96, 128 },
		atmosphereHaze = 0.50,
		atmosphereGlare = 0.22,
	},
	{
		at = 0.5,
		clockTime = 18.5,
		brightness = 1.7,
		ambient = { 92, 72, 66 },
		outdoorAmbient = { 146, 104, 82 },
		fogColor = { 196, 132, 92 },
		fogEnd = 1500,
		atmosphereDensity = 0.26,
		atmosphereColor = { 220, 154, 112 },
		atmosphereDecay = { 104, 66, 54 },
		atmosphereHaze = 0.81,
		atmosphereGlare = 0.2,
	},
	{
		at = 0.7,
		clockTime = 21.5,
		brightness = 0.95,
		ambient = { 46, 54, 80 },
		outdoorAmbient = { 68, 78, 108 },
		fogColor = { 24, 34, 58 },
		fogEnd = 1200,
		atmosphereDensity = 0.4,
		atmosphereColor = { 74, 90, 134 },
		atmosphereDecay = { 26, 34, 58 },
		atmosphereHaze = 1.12,
		atmosphereGlare = 0.08,
	},
	{
		at = 0.85,
		clockTime = 24.5,
		brightness = 0.8,
		ambient = { 38, 46, 72 },
		outdoorAmbient = { 58, 68, 98 },
		fogColor = { 18, 26, 46 },
		fogEnd = 900,
		atmosphereDensity = 0.46,
		atmosphereColor = { 48, 62, 108 },
		atmosphereDecay = { 18, 26, 50 },
		atmosphereHaze = 1.26,
		atmosphereGlare = 0.05,
	},
	{
		at = 1,
		clockTime = 29.5,
		brightness = 0.9,
		ambient = { 52, 62, 84 },
		outdoorAmbient = { 82, 92, 112 },
		fogColor = { 90, 108, 134 },
		fogEnd = 1800,
		atmosphereDensity = 0.36,
		atmosphereColor = { 150, 170, 200 },
		atmosphereDecay = { 54, 68, 96 },
		atmosphereHaze = 0.90,
		atmosphereGlare = 0.12,
	},
}

local DayCycle = {}

local function lerp(a: number, b: number, t: number): number
	return a + (b - a) * t
end

local function lerp_rgb(a: { number }, b: { number }, t: number): { number }
	return {
		math.floor(lerp(a[1], b[1], t) + 0.5),
		math.floor(lerp(a[2], b[2], t) + 0.5),
		math.floor(lerp(a[3], b[3], t) + 0.5),
	}
end

function DayCycle.wrap(phase: number): number
	local wrapped = phase % 1
	return if wrapped < 0 then wrapped + 1 else wrapped
end

-- Normalized phase for a running clock. `offset` lets a live server start at morning
-- instead of forcing every restart to dawn.
function DayCycle.phase_at(elapsed: number, cycleSeconds: number, offset: number?): number
	assert(cycleSeconds > 0, "cycle must be positive")
	return DayCycle.wrap(elapsed / cycleSeconds + (offset or 0))
end

function DayCycle.sample(phase: number): Sample
	local at = DayCycle.wrap(phase)
	local first = KEYS[1]
	for index = 1, #KEYS - 1 do
		local a = KEYS[index]
		local b = KEYS[index + 1]
		if at >= a.at and at <= b.at then
			local span = b.at - a.at
			local t = if span <= 0 then 0 else (at - a.at) / span
			return {
				clockTime = lerp(a.clockTime, b.clockTime, t) % 24,
				brightness = lerp(a.brightness, b.brightness, t),
				ambient = lerp_rgb(a.ambient, b.ambient, t),
				outdoorAmbient = lerp_rgb(a.outdoorAmbient, b.outdoorAmbient, t),
				fogColor = lerp_rgb(a.fogColor, b.fogColor, t),
				fogEnd = lerp(a.fogEnd, b.fogEnd, t),
				atmosphereDensity = lerp(a.atmosphereDensity, b.atmosphereDensity, t),
				atmosphereColor = lerp_rgb(a.atmosphereColor, b.atmosphereColor, t),
				atmosphereDecay = lerp_rgb(a.atmosphereDecay, b.atmosphereDecay, t),
				atmosphereHaze = lerp(a.atmosphereHaze, b.atmosphereHaze, t),
				atmosphereGlare = lerp(a.atmosphereGlare, b.atmosphereGlare, t),
			}
		end
	end
	return {
		clockTime = first.clockTime,
		brightness = first.brightness,
		ambient = first.ambient,
		outdoorAmbient = first.outdoorAmbient,
		fogColor = first.fogColor,
		fogEnd = first.fogEnd,
		atmosphereDensity = first.atmosphereDensity,
		atmosphereColor = first.atmosphereColor,
		atmosphereDecay = first.atmosphereDecay,
		atmosphereHaze = first.atmosphereHaze,
		atmosphereGlare = first.atmosphereGlare,
	}
end

function DayCycle.key_count(): number
	return #KEYS
end

return DayCycle
