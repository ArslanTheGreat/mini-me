--!strict
-- Layered local cave beds: a low wind, a water drip and a tectonic rumble, plus ocean and
-- sonar beds while submerged. The mix numbers live in Deepworks so the headless checks can
-- pin them. Everything here is client-local and cosmetic; no reward or server state reads a sound.
-- Pass 57: one active zone owns the loops. A zone change stops the old zone's beds before it
-- starts the new zone's beds once, so loops never stack and a new zone is never silent.
-- Pass 58: a border conflict resolves to the zone under the player, the Cutting House bench
-- fades the street bed out into a quieter indoor bed, and a respawn refreshes without stopping
-- or duplicating the bed already playing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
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
	street = "SkyWind",
	indoor = "ForestBirds",
}
local speeds = {
	wind = 0.5,
	drip = 1.45,
	rumble = 0.5,
	ocean = 0.42,
	sonar = 0.7,
	street = 0.35,
	indoor = 0.9,
}
local ZONE_BEDS = {
	cinder = { "wind", "drip", "rumble" },
	abyss = { "ocean", "sonar" },
	street = { "street" },
	indoor = { "indoor" },
}
local STREET_VOLUME = 0.2
local INDOOR_VOLUME = 0.06
local FADE_SECONDS = 0.8
local INDOOR_RADIUS = 12
local CINDER_RADIUS = 220
local RESPAWN_REFRESH = 0.2

local folder = Instance.new("Folder")
folder.Name = "HiddenGemsCinderBeds"
folder.Parent = SoundService

local beds: { [string]: Sound } = {}
local plays: { [string]: number } = { wind = 0, drip = 0, rumble = 0, ocean = 0, sonar = 0 }
local started = false
local activeZone: string? = nil
local mixLevel = -1
local respawnHold = false
local travelMuted = false
local connections = {}
local heartbeat = nil
local heartbeatAccum = 0

local function ensure_bed(name: string): Sound?
	-- Pass 59: one bed per name. A respawn or old folder cannot leave a duplicate bed.
	local existing = beds[name]
	local want = "CinderBed_" .. name
	local keep = nil
	if folder and folder.GetChildren then
		for _, child in ipairs(folder:GetChildren()) do
			if child.Name == want and child:IsA("Sound") then
				if keep == nil then keep = child else child:Destroy() end
			end
		end
	end
	if keep then
		existing = keep
		beds[name] = keep
	end
	if existing then
		return existing
	end
	local cueName = layerIds[name]
	local cue = if cueName then SoundAssets.cue(cueName) else nil
	if not cue then
		return nil
	end
	local sound = Instance.new("Sound")
	sound.Name = want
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

local function finite_position(root)
	if not root or not root:IsA("BasePart") then
		return nil
	end
	local p = root.Position
	if typeof(p) ~= "Vector3" then
		return nil
	end
	if p.X ~= p.X or p.Y ~= p.Y or p.Z ~= p.Z then
		return nil
	end
	if math.abs(p.X) == math.huge or math.abs(p.Y) == math.huge or math.abs(p.Z) == math.huge then
		return nil
	end
	return p
end

local function root_position()
	local character = player and player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return finite_position(root)
end

local function bench_position()
	local house = workspace:FindFirstChild("HG_CuttingHouse")
	if not house then
		return nil
	end
	local bench = house:FindFirstChild("Cutting bench", true)
	if bench and bench:IsA("BasePart") then
		return finite_position(bench)
	end
	return nil
end

local function inside_bench(point)
	if not point then
		return false
	end
	local bench = bench_position()
	if not bench then
		return false
	end
	local dx = point.X - bench.X
	local dy = point.Y - bench.Y
	local dz = point.Z - bench.Z
	return dx * dx + dy * dy + dz * dz <= INDOOR_RADIUS * INDOOR_RADIUS
end

local function near_cinder(point)
	if not point then
		return nil
	end
	local base = Deepworks.base()
	if type(base) ~= "table" or type(base.x) ~= "number" or type(base.z) ~= "number" then
		return nil
	end
	if base.x ~= base.x or base.z ~= base.z or math.abs(base.x) == math.huge or math.abs(base.z) == math.huge then
		return nil
	end
	local dx = point.X - base.x
	local dz = point.Z - base.z
	return dx * dx + dz * dz <= CINDER_RADIUS * CINDER_RADIUS
end

local function border_zone(point)
	local near = near_cinder(point)
	if near == true then return "cinder" end
	if near == false then return "abyss" end
	return if player:GetAttribute("AbyssZone") == "cinder" then "cinder" else "abyss"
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

local function tween_volume(sound, volume, seconds)
	if not sound then
		return nil
	end
	local tween = TweenService:Create(sound, TweenInfo.new(seconds, Enum.EasingStyle.Sine, Enum.EasingDirection.Out), { Volume = volume })
	if tween then
		local ok = pcall(function()
			tween:Play()
		end)
		if not ok then
			sound.Volume = volume
		end
	end
	return tween
end

local function fade_street_out()
	local sound = beds["street"]
	if not sound then
		return
	end
	local tween = tween_volume(sound, 0, FADE_SECONDS)
	if tween and tween.Completed then
		tween.Completed:Connect(function()
			if activeZone ~= "street" then
				stop_sound("street")
			end
		end)
	end
end

local function surface_volume(zone)
	return if zone == "indoor" then INDOOR_VOLUME else STREET_VOLUME
end

local function apply_surface_volume(zone)
	local name = if zone == "indoor" then "indoor" else "street"
	local sound = beds[name]
	if not sound then
		return
	end
	tween_volume(sound, surface_volume(zone), FADE_SECONDS)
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

local function stop_all_beds()
	for _, sound in pairs(beds) do
		if sound then
			sound.Volume = 0
			if sound.IsPlaying then
				sound:Stop()
			end
		end
	end
end

local function refresh(): ()
	if respawnHold then
		return
	end
	if travelMuted then
		return
	end
	local cinder = player:GetAttribute("Zone") == "cinder"
	local submerged = player:GetAttribute("Submerged") == true
	local zone = if cinder then "cinder" elseif submerged then "abyss" else nil
	local point = root_position()
	if cinder and submerged then
		zone = border_zone(point)
	elseif not zone then
		zone = if inside_bench(point) then "indoor" else "street"
	end
	if zone ~= activeZone then
		local previous = activeZone
		if activeZone and not (activeZone == "street" and zone == "indoor") then
			stop_zone(activeZone)
		end
		activeZone = zone
		mixLevel = -1
		if previous == "street" and zone == "indoor" then
			fade_street_out()
		end
		if zone then
			start_zone(zone)
			if zone == "street" or zone == "indoor" then
				apply_surface_volume(zone)
			end
		end
	end
	if not zone then
		return
	end
	if zone == "cinder" then
		for _, name in ipairs({ "ocean", "sonar", "street", "indoor" }) do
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
	if zone ~= "abyss" then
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

-- Pass 62: travel starts in TravelDoors (BETA_TravelState trying or asked). Stop every old
-- zone bed at once so no loop can carry into the new place. If the pass is refused and the
-- player stays, refresh starts the standing zone bed once. A new place starts its own bed once.
local function on_travel_state()
	local state = player:GetAttribute("BETA_TravelState")
	local traveling = state == "trying" or state == "asked"
	if traveling then
		if not travelMuted then
			travelMuted = true
			activeZone = nil
			mixLevel = -1
			stop_all_beds()
		end
	elseif travelMuted then
		travelMuted = false
		refresh()
	end
end

function ZoneSoundscape.start()
	if started then
		return
	end
	started = true
	connections = {}
	local function connect(signal, fn)
		if signal and signal.Connect then
			local connection = signal:Connect(fn)
			if connection then
				table.insert(connections, connection)
			end
		end
	end
	connect(player:GetAttributeChangedSignal("Zone"), refresh)
	connect(player:GetAttributeChangedSignal("DepthLevel"), refresh)
	connect(player:GetAttributeChangedSignal("Submerged"), refresh)
	connect(player:GetAttributeChangedSignal("AbyssZone"), refresh)
	connect(player:GetAttributeChangedSignal("BETA_TravelState"), on_travel_state)
	connect(player.CharacterRemoving, function()
		respawnHold = true
	end)
	connect(player.CharacterAdded, function()
		respawnHold = false
		heartbeatAccum = 0
		refresh()
	end)
	heartbeat = RunService.Heartbeat:Connect(function(dt)
		if respawnHold then
			return
		end
		heartbeatAccum += dt
		if heartbeatAccum < RESPAWN_REFRESH then
			return
		end
		heartbeatAccum = 0
		refresh()
	end)
	refresh()
end

function ZoneSoundscape.stop()
	if activeZone then
		stop_zone(activeZone)
	end
	if travelMuted then
		travelMuted = false
	end
	stop_all_beds()
	activeZone = nil
	mixLevel = -1
	respawnHold = false
	heartbeatAccum = 0
	for _, connection in ipairs(connections) do
		if connection and connection.Disconnect then
			pcall(function()
				connection:Disconnect()
			end)
		end
	end
	connections = {}
	if heartbeat then
		heartbeat:Disconnect()
		heartbeat = nil
	end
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
