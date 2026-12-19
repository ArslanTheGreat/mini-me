--!strict
-- Layered local cave beds: a low wind, a water drip and a tectonic rumble, plus ocean and
-- sonar beds while submerged. The mix numbers live in Deepworks so the headless checks can
-- pin them. Everything here is client-local and cosmetic; no reward or server state reads a sound.
-- Pass 57: one active zone owns the loops. A zone change stops the old zone's beds before it
-- starts the new zone's beds once, so loops never stack and a new zone is never silent.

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
local ZONE_BEDS = {
	cinder = { "wind", "drip", "rumble" },
	abyss = { "ocean", "sonar" },
}

local folder = Instance.new("Folder")
folder.Name = "HiddenGemsCinderBeds"
folder.Parent = SoundService

local beds: { [string]: Sound } = {}
local plays: { [string]: number } = { wind = 0, drip = 0, rumble = 0, ocean = 0, sonar = 0 }
local started = false
local activeZone: string? = nil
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

local function stop_sound(name)
	local sound = beds[name]
	if not sound then
		return
	end
	sound.Volume = 0
	if sound.IsPlaying then
		sound:Stop()
	end
end

local function stop_zone(zone)
	local names = ZONE_BEDS[zone]
	if not names then
		return
	end
	for _, name in ipairs(names) do
		stop_sound(name)
	end
end

local function start_zone(zone)
	local names = ZONE_BEDS[zone]
	if not names then
		return
	end
	for _, name in ipairs(names) do
		local sound = ensure_bed(name)
		if sound and not sound.IsPlaying then
			sound:Play()
			plays[name] = (plays[name] or 0) + 1
		end
	end
end

local function refresh(): ()
	local cinder = player:GetAttribute("Zone") == "cinder"
	local submerged = player:GetAttribute("Submerged") == true
	local zone = if cinder then "cinder" elseif submerged then "abyss" else nil
	if zone ~= activeZone then
		if activeZone then
			stop_zone(activeZone)
		end
		activeZone = zone
		mixLevel = -1
		if zone then
			start_zone(zone)
		end
	end
	if not zone then
		return
	end
	if zone == "cinder" then
		for _, name in ipairs({ "ocean", "sonar" }) do
			local bed = beds[name]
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
	local abyss = player:GetAttribute("AbyssZone")
	local depth = if abyss == "vent" or abyss == "trench" then 0.12 elseif abyss == "ruins" or abyss == "twilight" then 0.18 else 0.24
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
	if activeZone then
		stop_zone(activeZone)
	end
	activeZone = nil
	mixLevel = -1
	for _, sound in beds do
		sound:Destroy()
	end
	beds = {}
	started = false
end

function ZoneSoundscape.plays(): { [string]: number }
	return plays
end

function ZoneSoundscape.zone(): string?
	return activeZone
end

return ZoneSoundscape
