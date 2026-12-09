--!strict
-- Layered local cave beds: a low wind, a water drip and a tectonic rumble. The mix
-- numbers live in Deepworks so the headless checks can pin them. Everything here is
-- client-local and cosmetic; no reward or server state reads a sound.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local SoundService = game:GetService("SoundService")
local TweenService = game:GetService("TweenService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Deepworks = require(Shared:WaitForChild("Deepworks"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))

local player = Players.LocalPlayer
local ZoneSoundscape = {}

local layerIds = {
	wind = "PickaxeSwing",
	drip = "PickaxeImpact",
	rumble = "VeinBreak",
	-- v58 ocean beds. These are local loops: no player can gain an advantage or a
	-- reward from a sound, and the server never reads them.
	ocean = "WaterLap",
	sonar = "ReefPulse",
}
local speeds = {
	wind = 0.5,
	drip = 1.45,
	rumble = 0.5,
	ocean = 0.42,
	sonar = 0.7,
}

local folder = Instance.new("Folder")
folder.Name = "HiddenGemsCinderBeds"
folder.Parent = SoundService

local beds: { [string]: Sound } = {}
local started = false
local playing = false
local mixLevel = -1

local function ensure_bed(name: string): Sound?
	local existing = beds[name]
	if existing then
		return existing
	end
	local cueName = layerIds[name]
	local cue = if cueName then SoundAssets.cue(cueName) else nil
	if not cue then
		return nil
	end
	local sound = Instance.new("Sound")
	sound.Name = "CinderBed_" .. name
	sound.SoundId = cue.id
	sound.Looped = true
	sound.PlaybackSpeed = speeds[name] or 0.5
	sound.Volume = 0
	sound.Parent = folder
	beds[name] = sound
	return sound
end

local function set_mix(level: number): ()
	local targets = Deepworks.soundscape(level)
	for name, volume in targets do
		local sound = ensure_bed(name)
		if sound then
			TweenService:Create(sound, TweenInfo.new(1.4, Enum.EasingStyle.Sine), { Volume = volume }):Play()
		end
	end
end

local function stop_beds(): ()
	for _, sound in beds do
		TweenService:Create(sound, TweenInfo.new(0.6), { Volume = 0 }):Play()
		task.delay(0.65, function()
			if not playing then
				sound:Stop()
			end
		end)
	end
end

local function enter(): ()
	if playing then
		return
	end
	for name in layerIds do
		local sound = ensure_bed(name)
		if sound then
			sound:Play()
		end
	end
	playing = true
	mixLevel = -1
end

local function leave(): ()
	if not playing then
		return
	end
	playing = false
	stop_beds()
end

local function refresh(): ()
	local cinder = player:GetAttribute("Zone") == "cinder"
	local submerged = player:GetAttribute("Submerged") == true
	if not cinder and not submerged then
		leave()
		return
	end
	enter()
	if cinder then
		for _, name in ipairs({ "ocean", "sonar" }) do
			local bed = ensure_bed(name)
			if bed then
				bed.Volume = 0
			end
		end
		local level = player:GetAttribute("DepthLevel")
		local value = if typeof(level) == "number" then math.floor(level) else 0
		if value ~= mixLevel then
			mixLevel = value
			set_mix(value)
		end
		return
	end
	-- Shallow beds are bright and busy; the trench drops to a slow, sparse pulse.
	local zone = player:GetAttribute("AbyssZone")
	local depth = if zone == "vent" or zone == "trench" then 0.12 elseif zone == "ruins" or zone == "twilight" then 0.18 else 0.24
	local ocean = ensure_bed("ocean")
	local sonar = ensure_bed("sonar")
	if ocean then
		ocean.Volume = depth
	end
	if sonar then
		sonar.Volume = depth * 0.35
	end
end

function ZoneSoundscape.start()
	if started then
		return
	end
	started = true
	player:GetAttributeChangedSignal("Zone"):Connect(refresh)
	player:GetAttributeChangedSignal("DepthLevel"):Connect(refresh)
	player:GetAttributeChangedSignal("Submerged"):Connect(refresh)
	player:GetAttributeChangedSignal("AbyssZone"):Connect(refresh)
	refresh()
end

function ZoneSoundscape.stop()
	leave()
	for _, sound in beds do
		sound:Destroy()
	end
	beds = {}
	started = false
end

return ZoneSoundscape
