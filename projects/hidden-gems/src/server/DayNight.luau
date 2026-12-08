--!strict
-- Applies the shared day/night curve to Lighting. The cycle is server-owned so every
-- player sees the same time of day; only the numbers are in the pure DayCycle module.
local Lighting = game:GetService("Lighting")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local DayCycle = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("DayCycle"))

local DayNight = {}

local function rgb(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

function DayNight.apply(phase: number): ()
	local sample = DayCycle.sample(phase)
	Lighting.ClockTime = sample.clockTime
	Lighting.Brightness = sample.brightness
	Lighting.Ambient = rgb(sample.ambient)
	Lighting.OutdoorAmbient = rgb(sample.outdoorAmbient)
	Lighting.FogColor = rgb(sample.fogColor)
	Lighting.FogEnd = sample.fogEnd
	Lighting:SetAttribute("DayPhase", math.floor(DayCycle.wrap(phase) * 1000 + 0.5) / 1000)

	local atmosphere = Lighting:FindFirstChildOfClass("Atmosphere")
	if not atmosphere then
		atmosphere = Instance.new("Atmosphere")
		atmosphere.Parent = Lighting
	end
	atmosphere.Density = sample.atmosphereDensity
	atmosphere.Offset = 0.1
	atmosphere.Color = rgb(sample.atmosphereColor)
	atmosphere.Decay = rgb(sample.atmosphereDecay)
	atmosphere.Haze = sample.atmosphereHaze
	atmosphere.Glare = sample.atmosphereGlare
end

-- Start at morning so a fresh server is never thrown straight into midnight. The
-- headless inspector does not call this and keeps the static daylight applied at boot.
function DayNight.start(cycleSeconds: number, offset: number): ()
	local started = os.clock()
	task.spawn(function()
		while true do
			DayNight.apply(DayCycle.phase_at(os.clock() - started, cycleSeconds, offset))
			task.wait(1)
		end
	end)
end

return DayNight
