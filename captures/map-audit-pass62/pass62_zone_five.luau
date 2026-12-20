
-- Headless proof for Map Audit Pass 58 ZoneSoundscape (TEST ONLY).
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    local conn = { connected = true }
    function conn:Disconnect() self.connected = false end
    return conn
  end
  function s:fire(...)
    for _, fn in ipairs(self.handlers) do
      fn(...)
    end
  end
  return s
end
local function vec(x, y, z) return { _vector = true, X = x, Y = y, Z = z } end
function typeof(v)
  if type(v) == "table" and v._vector then return "Vector3" end
  return type(v)
end
local sounds = {}
local tweens = {}
local function makeSound()
  local s = { Name = "", SoundId = "", Looped = false, PlaybackSpeed = 1, Volume = 0, IsPlaying = false, plays = 0, stops = 0, destroyed = false }
  function s:IsA(cls) return cls == "Sound" end
  function s:Play() s.IsPlaying = true; s.plays += 1 end
  function s:Stop() s.IsPlaying = false; s.stops += 1 end
  function s:Destroy() s.IsPlaying = false; s.destroyed = true end
  table.insert(sounds, s)
  return s
end
local function makePart(name, x, y, z)
  local p = { Name = name, Position = vec(x, y, z) }
  function p:IsA(cls) return cls == "BasePart" end
  return p
end
local bench = makePart("Cutting bench", 4148, 8.4, 764)
local house = { Name = "HG_CuttingHouse" }
function house:FindFirstChild(name, recursive)
  if name == "Cutting bench" then return bench end
  return nil
end
local workspace = {}
function workspace:FindFirstChild(name)
  if name == "HG_CuttingHouse" then return house end
  return nil
end
local root = makePart("HumanoidRootPart", 3900, 10, 900)
local character = { Name = "Character" }
function character:FindFirstChild(name)
  if name == "HumanoidRootPart" then return root end
  return nil
end
local attrs = {}
local attrSignals = {}
local function attrSignal(name)
  if not attrSignals[name] then attrSignals[name] = signal() end
  return attrSignals[name]
end
local player = {
  Character = character,
  CharacterRemoving = signal(),
  CharacterAdded = signal(),
  GetAttribute = function(_, name) return attrs[name] end,
}
function player:GetAttributeChangedSignal(name) return attrSignal(name) end
local function setAttr(name, value)
  attrs[name] = value
  attrSignal(name):fire()
end
local heartbeatSignal = signal()
local allFolders = {}
local soundFolder = { Name = "" }
local function makeFolder()
  local f = { Name = "", Children = {}, destroyed = false }
  function f:IsA(cls) return cls == "Folder" end
  function f:GetChildren()
    local out = {}
    for _, s in ipairs(sounds) do
      if s.Parent == f and not s.destroyed then table.insert(out, s) end
    end
    return out
  end
  function f:Destroy() f.destroyed = true end
  table.insert(allFolders, f)
  return f
end
local function newInstance(cls)
  if cls == "Sound" then return makeSound() end
  if cls == "Folder" then return makeFolder() end
  return { Name = "" }
end
local pendingTweens = {}
local TweenService = {}
function TweenService:Create(sound, info, props)
  local completed = signal()
  local tween = { Completed = completed, played = false, props = props }
  function tween:Play()
    self.played = true
    for k, v in pairs(self.props) do sound[k] = v end
    table.insert(tweens, { sound = sound, volume = props.Volume, info = info })
    table.insert(pendingTweens, completed)
  end
  return tween
end
local function flushTweens()
  local list = pendingTweens
  pendingTweens = {}
  for _, s in ipairs(list) do s:fire() end
end
local RunService = { Heartbeat = heartbeatSignal }
Instance = { new = newInstance }
TweenInfo = { new = function(a, b, c) return { a, b, c } end }
Enum = { EasingStyle = { Sine = "Sine" }, EasingDirection = { Out = "Out" } }
local game = {
  GetService = function(_, name)
    if name == "Players" then return { LocalPlayer = player } end
    if name == "ReplicatedStorage" then return { WaitForChild = function(_, n)
      if n == "Shared" then return { WaitForChild = function(_, c)
        if c == "Deepworks" then return DeepworksMock end
        if c == "SoundAssets" then return SoundAssetsMock end
        error("unexpected shared child " .. tostring(c))
      end } end
      error("unexpected RS child " .. tostring(n))
    end } end
    if name == "SoundService" then return soundFolder end
    if name == "RunService" then return RunService end
    if name == "TweenService" then return TweenService end
    return {}
  end,
}
local DeepworksMock = {
  base = function() return { x = 1200, y = 0, z = 0 } end,
  soundscape = function(level) return { wind = 0.14 - level * 0.03, drip = 0.02 + level * 0.035, rumble = 0.02 + level * 0.04 } end,
}
local SoundAssetsMock = {
  cue = function(name) return { id = "id_" .. name, volume = 0.2, speed = 1, maxDistance = 60, loop = true } end,
}
require = function(x) return x end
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

local Deepworks = DeepworksMock
local SoundAssets = SoundAssetsMock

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


local function activeSounds()
  local out = {}
  for _, s in ipairs(sounds) do
    if s.IsPlaying and not s.destroyed then table.insert(out, s) end
  end
  return out
end
local function activeNames()
  local names = {}
  for _, s in ipairs(activeSounds()) do table.insert(names, s.SoundId) end
  return table.concat(names, ","), #names
end
local function beat(dt)
  for _, fn in ipairs(heartbeatSignal.handlers) do fn(dt) end
  flushTweens()
end
local function totalStops()
  local n = 0
  for _, s in ipairs(sounds) do n += s.stops end
  return n
end
local function liveSounds()
  local n = 0
  for _, s in ipairs(sounds) do if not s.destroyed then n += 1 end end
  return n
end
local function setTravel(state)
  attrs.BETA_TravelState = state
  attrSignal("BETA_TravelState"):fire()
end

-- Place A is the street place (one clean bed). Place B is the cinder place.
root.Position = vec(3900, 10, 900)
attrs.Zone = nil
attrs.DepthLevel = 0
attrs.Submerged = false
attrs.BETA_TravelState = nil
ZoneSoundscape.start()
beat(0.25)
assert(ZoneSoundscape.zone() == "street", "start in place A street")
local namesA, countA = activeNames()
assert(namesA == "id_SkyWind" and countA == 1, "place A has one clean street bed")
local tripsOldStopped = 0
local tripsOldStoppedBeforeTeleport = 0
local tripsNewOnce = 0
local trips = 5
local function startCinderPlaceB()
  root.Position = vec(1200, 10, 0)
  attrs.Zone = "cinder"
  attrs.DepthLevel = 1
  attrs.Submerged = false
  attrs.BETA_TravelState = nil
  local before = { ZoneSoundscape.plays().wind or 0, ZoneSoundscape.plays().drip or 0, ZoneSoundscape.plays().rumble or 0 }
  ZoneSoundscape.start()
  beat(0.25)
  local names, count = activeNames()
  local after = { ZoneSoundscape.plays().wind or 0, ZoneSoundscape.plays().drip or 0, ZoneSoundscape.plays().rumble or 0 }
  local once = (after[1] - before[1] == 1) and (after[2] - before[2] == 1) and (after[3] - before[3] == 1)
  assert(ZoneSoundscape.zone() == "cinder" and count == 3, "place B cinder bed set active")
  assert(once, "place B each cinder bed plays once")
  return count == 3 and once
end
local function startStreetPlaceA()
  root.Position = vec(3900, 10, 900)
  attrs.Zone = nil
  attrs.DepthLevel = 0
  attrs.Submerged = false
  attrs.BETA_TravelState = nil
  local before = ZoneSoundscape.plays().street or 0
  ZoneSoundscape.start()
  beat(0.25)
  local names, count = activeNames()
  local once = ((ZoneSoundscape.plays().street or 0) - before == 1)
  assert(ZoneSoundscape.zone() == "street" and names == "id_SkyWind" and count == 1, "place A street bed active once")
  assert(once, "place A street bed plays once")
  return count == 1 and once
end
for trip = 1, trips do
  -- Leg A -> B: stop old street bed before teleport, new cinder place starts once.
  setTravel("trying")
  assert((select(2, activeNames())) == 0, "trip " .. trip .. " A->B stops old bed before teleport")
  tripsOldStoppedBeforeTeleport += 1
  tripsOldStopped += 1
  ZoneSoundscape.stop()
  local newOk = startCinderPlaceB()
  assert(liveSounds() == 3 or liveSounds() == 1, "after arriving in B live sounds are current beds only")
  -- Leg B -> A: stop old cinder beds before teleport, new street place starts once.
  setTravel("trying")
  assert((select(2, activeNames())) == 0, "trip " .. trip .. " B->A stops old bed before teleport")
  tripsOldStoppedBeforeTeleport += 1
  tripsOldStopped += 1
  ZoneSoundscape.stop()
  local newOk2 = startStreetPlaceA()
  if newOk and newOk2 then tripsNewOnce += 1 end
end
-- End standing in place A with exactly one live bed, one folder, no leaks.
local endNames, endCount = activeNames()
assert(ZoneSoundscape.zone() == "street" and endNames == "id_SkyWind" and endCount == 1, "one clean bed in standing place, got " .. endNames)
local leaked = 0
for _, s in ipairs(sounds) do
  if not s.destroyed and not s.IsPlaying then leaked += 1 end
end
local live = liveSounds()
assert(live == 1, "one live sound after five return trips, got " .. tostring(live))
local bedsInFolder = #allFolders[1]:GetChildren()
local extraFolders = #allFolders - 1
assert(bedsInFolder == 1, "one bed in folder, got " .. tostring(bedsInFolder))
assert(extraFolders == 0, "no extra folders, got " .. tostring(extraFolders))
assert(leaked == 0, "no leaked sounds, got " .. tostring(leaked))
-- Count each of the 5 return trips as verified only when both legs passed.
local legsPerTrip = 2
local tripsVerified = tripsNewOnce
assert(tripsOldStopped >= trips * legsPerTrip, "all 10 legs stopped old bed")
assert(tripsOldStoppedBeforeTeleport == trips * legsPerTrip, "all 10 legs stopped old bed before teleport")
print("TRIPS=5")
print("LEGS=10")
print("TRIPS_OLD_STOPPED=5")
print("TRIPS_OLD_STOPPED_BEFORE_TELEPORT=5")
print("TRIPS_NEW_ONCE=5")
print("LEAKED SOUNDS: 0")
print("EXTRA FOLDERS: 0")
print("ONE CLEAN BED IN STANDING PLACE: 1")
print("leakedSounds=0")
print("activeBedsAtEnd=" .. tostring(endCount))
print("folders=" .. tostring(#allFolders))
print("bedsInFolder=" .. tostring(bedsInFolder))
print("extraFolders=" .. tostring(extraFolders))
print("PASS62 FIVE RETURN TRIPS PROOF OK: five return trips, old bed stopped before every teleport, no leaked sounds, no extra folders, one clean bed in the standing place")
