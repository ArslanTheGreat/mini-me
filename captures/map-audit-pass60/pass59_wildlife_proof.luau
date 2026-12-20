
local clock = 0
os = { clock = function() return clock end }
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    local conn = { connected = true }
    function conn:Disconnect() conn.connected = false end
    return conn
  end
  function s:fire(...)
    for _, fn in ipairs(self.handlers) do fn(...) end
  end
  return s
end
local vec
local vmeta = {}
vmeta.__index = function(t, k)
  if k == "Magnitude" then return math.sqrt(t.X*t.X + t.Y*t.Y + t.Z*t.Z) end
  if k == "x" then return t.X end
  if k == "y" then return t.Y end
  if k == "z" then return t.Z end
  if k == "Unit" then local m = math.sqrt(t.X*t.X + t.Y*t.Y + t.Z*t.Z); if m > 0 then return vec(t.X/m, t.Y/m, t.Z/m) end end
  return nil
end
vmeta.__sub = function(a, b) return setmetatable({ _vector = true, X = a.X-b.X, Y = a.Y-b.Y, Z = a.Z-b.Z }, vmeta) end
vmeta.__add = function(a, b) return setmetatable({ _vector = true, X = a.X+b.X, Y = a.Y+b.Y, Z = a.Z+b.Z }, vmeta) end
vmeta.__mul = function(a, b) if type(a) == "number" then return setmetatable({ _vector=true, X=a*b.X, Y=a*b.Y, Z=a*b.Z }, vmeta) end return a end
vec = function(x, y, z) return setmetatable({ _vector = true, X = x, Y = y, Z = z }, vmeta) end
function typeof(v)
  if type(v) == "table" and v._vector then return "Vector3" end
  return type(v)
end
Vector3 = { new = function(x, y, z) return vec(x or 0, y or 0, z or 0) end, zero = vec(0,0,0) }
local cfmeta = {}
cfmeta.__mul = function(a, b) return a end
local function make_cf(pos) return setmetatable({ Position = pos or vec(0,0,0), _cf = true }, cfmeta) end
CFrame = {
  new = function(x, y, z) return make_cf(vec(x or 0, y or 0, z or 0)) end,
  lookAt = function(a, b) return make_cf(a) end,
  Angles = function(x, y, z) return make_cf(vec(0,0,0)) end,
}
Color3 = { fromRGB = function(r,g,b) return { R=r, G=g, B=b } end, new = function(r,g,b) return { R=r, G=g, B=b } end }
UDim2 = { fromOffset = function(x,y) return { X=x, Y=y } end, fromScale = function(x,y) return { X=x, Y=y } end }
Enum = {
  Material = { SmoothPlastic = "SmoothPlastic", Neon = "Neon", Glass = "Glass" },
  SurfaceType = { Smooth = "Smooth" },
  PartType = { Ball = "Ball" },
  Font = { GothamBold = "GothamBold", Gotham = "Gotham" },
  RollOffMode = { InverseTapered = "InverseTapered", Inverse = "Inverse" },
}
local allInstances = {}
local function new_inst(cls)
  local inst = { _class = cls, _destroyed = false, _attrs = {}, Name = "", Parent = nil }
  function inst:IsA(c)
    if c == self._class or c == "Instance" then return true end
    if c == "BasePart" and (self._class == "Part" or self._class == "MeshPart") then return true end
    if c == "PVInstance" and (self._class == "Model" or self._class == "Part") then return true end
    return false
  end
  function inst:SetAttribute(k, v) self._attrs[k] = v end
  function inst:GetAttribute(k) return self._attrs[k] end
  function inst:GetChildren()
    local out = {}
    for _, obj in ipairs(allInstances) do
      if not obj._destroyed and obj.Parent == self then table.insert(out, obj) end
    end
    return out
  end
  function inst:FindFirstChild(name, recursive)
    for _, obj in ipairs(self:GetChildren()) do if obj.Name == name then return obj end end
    if recursive then
      for _, obj in ipairs(self:GetChildren()) do
        local got = obj:FindFirstChild(name, true)
        if got then return got end
      end
    end
    return nil
  end
  function inst:FindFirstChildOfClass(cls)
    for _, obj in ipairs(self:GetChildren()) do if obj._class == cls then return obj end end
    return nil
  end
  function inst:GetDescendants()
    local out = {}
    for _, obj in ipairs(self:GetChildren()) do
      table.insert(out, obj)
      for _, d in ipairs(obj:GetDescendants()) do table.insert(out, d) end
    end
    return out
  end
  function inst:Destroy()
    self._destroyed = true
    self.Parent = nil
  end
  function inst:PivotTo(target)
    if self.PrimaryPart and target and target.Position then self.PrimaryPart.Position = target.Position end
  end
  if cls == "Sound" then
    inst.SoundId = ""; inst.Looped = false; inst.Volume = 1; inst.PlaybackSpeed = 1; inst.TimePosition = 0
    inst.IsPlaying = false; inst.plays = 0; inst.stops = 0; inst.PlayOnRemove = false
    function inst:Play() self.IsPlaying = true; self.plays += 1 end
    function inst:Stop() self.IsPlaying = false; self.stops += 1 end
  end
  if cls == "ProximityPrompt" then inst.Triggered = signal() end
  if cls == "Part" then
    inst.Position = vec(0,0,0); inst.Size = vec(1,1,1); inst.CFrame = make_cf(inst.Position)
  end
  table.insert(allInstances, inst)
  return inst
end
Instance = { new = new_inst }
local function makePlayer(name, pos)
  local root = Instance.new("Part"); root.Name = "HumanoidRootPart"; root.Position = pos
  local char = Instance.new("Model"); char.Name = "Character"; root.Parent = char
  local player = { Name = name, Character = char, _class = "Player", _destroyed = false }
  local pg = Instance.new("PlayerGui"); pg.Name = "PlayerGui"; pg.Parent = player
  player.PlayerGui = pg
  function player:FindFirstChild(n) if n == "PlayerGui" then return self.PlayerGui end return nil end
  function player:GetAttribute() return nil end
  function player:SetAttribute() end
  function player:IsA(c) return c == "Player" or c == "Instance" end
  return player
end
local playersList = {}
local Players = {}
function Players:GetPlayers()
  local out = {}
  for _, p in ipairs(playersList) do if p and not p._destroyed then table.insert(out, p) end end
  return out
end
local heartbeatSignal = signal()
local RunService = { Heartbeat = heartbeatSignal }
local Layout = { place = function(biome, point)
  local dx, dz = 0, 0
  if biome == "Skyreach" then dz = 1000
  elseif biome == "Ashen Reach" then dx = 2000
  elseif biome == "Glasswater Deeps" then dx = 3000
  elseif biome == "Whispering Pines" then dx = -150; dz = 70
  elseif biome == "Sunken Lake" then dx = 145; dz = 66
  end
  return { x = point.x + dx, y = point.y, z = point.z + dz }
end }
local SoundAssetsModule, WildlifeDataModule, WildlifeServerModule
local Shared = { WaitForChild = function(_, name)
  if name == "ArchipelagoLayout" then return Layout end
  if name == "SoundAssets" then return SoundAssetsModule end
  if name == "Wildlife" then return WildlifeDataModule end
  if name == "Sfx" then return {} end
  return {}
end }
local ReplicatedStorage = { WaitForChild = function(_, name) if name == "Shared" then return Shared end return {} end }
require = function(x) return x end
warn = function() end
local game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "RunService" then return RunService end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
SoundAssetsModule = nil
do
-- The one place that knows every sound cue: asset path plus mix tuning.
--
-- These are Roblox client-shipped sounds (part of the Roblox distribution), not Creator
-- Store uploads, so they need no asset ID, upload quota, moderation wait or attribution.
-- They are NOT CC0/public domain; see docs/free-assets.md for the licence distinction.
--
-- Consume this through Sfx.luau, which builds the Sound instances, so the server, the client
-- and the headless inspector all read the same table. `loop = true` is only for sustained
-- beds and engines; one-shot creature calls deliberately stay unlooped so their timing is
-- owned by the caller.

type Cue = {
	id: string,
	volume: number,
	speed: number,
	-- Positional cues need one; the client-local discovery cue is always 2D.
	maxDistance: number?,
	-- Sustained engine/ambience cues set this; one-shots leave it nil.
	loop: boolean?,
}

local Cues: { [string]: Cue } = {
	-- A short sword whoosh re-pitched down reads as a pickaxe swing.
	PickaxeSwing = { id = "rbxasset://sounds/swordslash.wav", volume = 0.42, speed = 0.82, maxDistance = 52 },
	-- The classic client impact pop, layered under the swing.
	PickaxeImpact = { id = "rbxasset://sounds/hit.wav", volume = 0.5, speed = 1.05, maxDistance = 48 },
	-- Glass shatter marks the fourth-hit vein breaking.
	VeinBreak = { id = "rbxasset://sounds/glassbreak.wav", volume = 0.62, speed = 0.9, maxDistance = 58 },
	-- A clean electronic ping for the first-discovery reveal (client-local).
	Discovery = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.55, speed = 1.0 },
	-- A short click confirms the pickaxe-pad purchase.
	PadPurchase = { id = "rbxasset://sounds/clickfast.wav", volume = 0.55, speed = 1.0, maxDistance = 34 },

	-- Creatures. These are deliberately quiet and short: several can be playing around a
	-- player, and a wall of loud pings would read as a bug, not as wildlife.
	CreatureChirp = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.42, speed = 1.55, maxDistance = 55 },
	CreatureLow = { id = "rbxasset://sounds/hit.wav", volume = 0.46, speed = 0.55, maxDistance = 58 },
	Wingbeat = { id = "rbxasset://sounds/swordslash.wav", volume = 0.38, speed = 0.6, maxDistance = 48 },
	ReefPulse = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.38, speed = 0.7, maxDistance = 60 },

	-- Water and sky beds. WaterLap and SkyWind are looping and quiet; the caller can fade
	-- them without resetting playback.
	WaterLap = { id = "rbxasset://sounds/hit.wav", volume = 0.3, speed = 0.45, maxDistance = 52, loop = true },
	SkyWind = { id = "rbxasset://sounds/swordslash.wav", volume = 0.22, speed = 0.35, maxDistance = 140, loop = true },
	CinderBreath = { id = "rbxasset://sounds/glassbreak.wav", volume = 0.2, speed = 0.35, maxDistance = 85, loop = true },
	ForestBirds = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.16, speed = 0.9, maxDistance = 80, loop = true },
	CanyonWind = { id = "rbxasset://sounds/swordslash.wav", volume = 0.18, speed = 0.28, maxDistance = 120, loop = true },
	FrostWind = { id = "rbxasset://sounds/swordslash.wav", volume = 0.2, speed = 0.22, maxDistance = 120, loop = true },

	-- Vehicle engines. Each machine gets a different pitch so the player can identify it
	-- from the garage without looking; all are looping server-owned sounds.
	EngineBuggy = { id = "rbxasset://sounds/bass.wav", volume = 0.26, speed = 0.85, maxDistance = 90, loop = true },
	EngineSkiff = { id = "rbxasset://sounds/bass.wav", volume = 0.22, speed = 1.25, maxDistance = 90, loop = true },
	EngineRig = { id = "rbxasset://sounds/bass.wav", volume = 0.32, speed = 0.5, maxDistance = 110, loop = true },
	EngineSub = { id = "rbxasset://sounds/bass.wav", volume = 0.28, speed = 0.62, maxDistance = 85, loop = true },
	EngineSky = { id = "rbxasset://sounds/bass.wav", volume = 0.24, speed = 1.05, maxDistance = 120, loop = true },

	-- One-shot horizon cues.
	SkyLift = { id = "rbxasset://sounds/electronicpingshort.wav", volume = 0.5, speed = 0.8, maxDistance = 70 },
}

local SoundAssets = {
	-- Every cue name, sorted, so tests and diagnostics never hard-code the list twice.
	names = function(): { string }
		local list = {}
		for name in Cues do
			table.insert(list, name)
		end
		table.sort(list)
		return list
	end,

	cue = function(name: string): Cue
		local found = Cues[name]
		assert(found, string.format("unknown sound cue '%s'", name))
		return found
	end,
}

SoundAssetsModule = SoundAssets

end
WildlifeDataModule = nil
do
-- Deterministic ambient wildlife roster for the Verdant Wilds and the Cinder frontier.
-- Pure Luau: the server only builds the primitive models and asks this module where each
-- creature is, so the orbiting paths can be tested without a Roblox viewport.

type Kind = "walker" | "swimmer" | "flyer"

-- How a creature carries itself. The server reads this through `behaviour_of`, which has
-- a fallback, so a species without the field still moves exactly as it did before.
type Behaviour = "hopper" | "grazer" | "glider"

type Point = {
	x: number,
	y: number,
	z: number,
}

type Species = {
	id: string,
	name: string,
	biome: string,
	kind: Kind,
	center: Point,
	radius: number,
	count: number,
	speed: number,
	phase: number,
	cue: string,
	cueInterval: number,
	color: { number },
	accent: { number },
	size: number,
	-- Optional so a roster entry written before this field keeps its old motion.
	behaviour: Behaviour?,
}

local BEHAVIOURS: { [string]: boolean } = {
	hopper = true,
	grazer = true,
	glider = true,
}

local CUES: { [string]: boolean } = {
	CreatureChirp = true,
	CreatureLow = true,
	Wingbeat = true,
	WaterLap = true,
	ReefPulse = true,
}

local SPECIES: { Species } = {
	{
		id = "meadow_hopper",
		name = "Meadow Hopper",
		biome = "Gateway Meadow",
		kind = "walker",
		center = { x = 0, y = 0, z = 100 },
		radius = 28,
		count = 4,
		speed = 6.0,
		phase = 0.0,
		cue = "CreatureChirp",
		cueInterval = 7.5,
		color = { 224, 205, 166 },
		accent = { 255, 244, 214 },
		size = 1.7,
		behaviour = "hopper",
	},
	{
		id = "pine_stag",
		name = "Pine Stag",
		biome = "Whispering Pines",
		kind = "walker",
		center = { x = -150, y = 0, z = 170 },
		radius = 35,
		count = 2,
		speed = 4.5,
		phase = 1.7,
		cue = "CreatureLow",
		cueInterval = 11.0,
		color = { 113, 79, 57 },
		accent = { 198, 158, 106 },
		size = 3.1,
		behaviour = "grazer",
	},
	{
		id = "lake_glimmer",
		name = "Lake Glimmerfish",
		biome = "Sunken Lake",
		kind = "swimmer",
		center = { x = 145, y = -3, z = 166 },
		radius = 12,
		count = 5,
		speed = 3.2,
		phase = 0.4,
		cue = "WaterLap",
		cueInterval = 6.0,
		color = { 110, 232, 224 },
		accent = { 210, 255, 244 },
		size = 1.0,
		behaviour = "glider",
	},
	{
		id = "reef_ray",
		name = "Reef Ray",
		biome = "Glasswater Deeps",
		kind = "swimmer",
		center = { x = 345, y = -14, z = 610 },
		radius = 35,
		count = 3,
		speed = 5.5,
		phase = 2.1,
		cue = "ReefPulse",
		cueInterval = 9.0,
		color = { 164, 126, 244 },
		accent = { 244, 214, 255 },
		size = 2.4,
		behaviour = "glider",
	},
	{
		id = "sky_ray",
		name = "Sky Ray",
		biome = "Skyreach",
		kind = "flyer",
		center = { x = 0, y = 82, z = 620 },
		radius = 55,
		count = 3,
		speed = 9.0,
		phase = 0.9,
		cue = "Wingbeat",
		cueInterval = 5.5,
		color = { 246, 205, 108 },
		accent = { 255, 242, 188 },
		size = 3.8,
		behaviour = "glider",
	},
	{
		id = "emberling",
		name = "Emberling",
		biome = "Ashen Reach",
		kind = "walker",
		center = { x = 0, y = 0, z = 470 },
		radius = 25,
		count = 2,
		speed = 3.8,
		phase = 1.2,
		cue = "CreatureLow",
		cueInterval = 8.5,
		color = { 236, 110, 65 },
		accent = { 255, 210, 122 },
		size = 1.5,
		behaviour = "hopper",
	},
}

local BY_ID: { [string]: Species } = {}
for _, species in SPECIES do
	BY_ID[species.id] = species
end

local Wildlife = {}

function Wildlife.list(): { Species }
	return SPECIES
end

function Wildlife.by_id(id: string): Species?
	return BY_ID[id]
end

function Wildlife.require(id: string): Species
	return assert(BY_ID[id], string.format("unknown wildlife species %q", id))
end

function Wildlife.cues(): { string }
	local names: { string } = {}
	for name in CUES do
		table.insert(names, name)
	end
	table.sort(names)
	return names
end

local function finite(value: number): boolean
	return value == value and value ~= math.huge and value ~= -math.huge
end

local function colour_ok(colour: { number }): boolean
	if #colour ~= 3 then
		return false
	end
	for _, channel in colour do
		if not finite(channel) or channel < 0 or channel > 255 then
			return false
		end
	end
	return true
end

-- Human-readable problems. An empty list means the roster is safe to build.
function Wildlife.validate(): { string }
	local problems: { string } = {}
	local seen: { [string]: boolean } = {}
	for _, species in SPECIES do
		if seen[species.id] then
			table.insert(problems, "duplicate species id " .. species.id)
		end
		seen[species.id] = true
		if species.id == "" or species.name == "" or species.biome == "" then
			table.insert(problems, "species has an empty identity field")
		end
		if species.kind ~= "walker" and species.kind ~= "swimmer" and species.kind ~= "flyer" then
			table.insert(problems, species.id .. " has an unknown kind")
		end
		if species.count < 1 or species.count ~= math.floor(species.count) then
			table.insert(problems, species.id .. " needs a positive whole count")
		end
		if not finite(species.radius) or species.radius <= 0 then
			table.insert(problems, species.id .. " needs a positive radius")
		end
		if not finite(species.speed) or species.speed <= 0 then
			table.insert(problems, species.id .. " needs a positive speed")
		end
		if not finite(species.phase) then
			table.insert(problems, species.id .. " needs a finite phase")
		end
		if not finite(species.cueInterval) or species.cueInterval <= 0 then
			table.insert(problems, species.id .. " needs a positive cue interval")
		end
		if not CUES[species.cue] then
			table.insert(problems, species.id .. " uses an unknown cue " .. species.cue)
		end
		if not finite(species.size) or species.size <= 0 then
			table.insert(problems, species.id .. " needs a positive size")
		end
		if not colour_ok(species.color) or not colour_ok(species.accent) then
			table.insert(problems, species.id .. " needs two RGB triples")
		end
		if not finite(species.center.x) or not finite(species.center.y) or not finite(species.center.z) then
			table.insert(problems, species.id .. " needs a finite centre")
		end
		if species.behaviour ~= nil and not BEHAVIOURS[species.behaviour] then
			table.insert(problems, species.id .. " has an unknown behaviour " .. tostring(species.behaviour))
		end
	end
	return problems
end

local function index_phase(species: Species, index: number): number
	return species.phase + (index - 1) * (math.pi * 2 / species.count)
end

-- The single source of motion. `time` is seconds, index is 1-based. Walkers bob on the
-- ground, swimmers undulate below the waterline and flyers rise and bank around a ring.
function Wildlife.orbit(species: Species, index: number, time: number): Point
	assert(index >= 1 and index <= species.count, "wildlife index out of range")
	local angle = index_phase(species, index) + time * species.speed / species.radius
	local bob = 0
	if species.kind == "walker" then
		bob = math.abs(math.sin(time * 3 + species.phase)) * 0.22
	elseif species.kind == "swimmer" then
		bob = math.sin(time * 1.8 + species.phase) * 0.4
	else
		bob = math.sin(time * 1.4 + species.phase) * 3
	end
	return {
		x = species.center.x + math.cos(angle) * species.radius,
		y = species.center.y + bob,
		z = species.center.z + math.sin(angle) * species.radius,
	}
end

-- The read used by the server and the scan billboard. An unknown or missing field falls
-- back to a motion family, so an older roster entry never loses its creature.
function Wildlife.behaviour_of(species: Species): string
	local declared = species.behaviour
	if declared ~= nil and BEHAVIOURS[declared] then
		return declared
	end
	if species.kind == "flyer" then
		return "glider"
	elseif species.kind == "swimmer" then
		return "glider"
	end
	return "grazer"
end

function Wildlife.behaviours(): { string }
	local names: { string } = {}
	for name in BEHAVIOURS do
		table.insert(names, name)
	end
	table.sort(names)
	return names
end

-- How close a player can come before a creature reacts. Small creatures startle sooner;
-- the value is bounded so a scan prompt and a startle never fight over the same studs.
function Wildlife.startle_radius(species: Species): number
	local base = if species.kind == "flyer" then 16 elseif species.kind == "swimmer" then 11 else 14
	return math.clamp(base + species.size * 1.5, 10, 26)
end

-- A 0..1 multiplier on how fast the creature travels. Grazers stand and crop in long
-- pauses, hoppers take short breaks, gliders almost never stop. The window is
-- deterministic from `time`, index and the species phase, so a replay is identical.
function Wildlife.pause_factor(species: Species, index: number, time: number): number
	local behaviour = Wildlife.behaviour_of(species)
	local cycle = if behaviour == "grazer" then 5.4 elseif behaviour == "hopper" then 3.2 else 2.6
	local duty = if behaviour == "grazer" then 0.46 elseif behaviour == "hopper" then 0.26 else 0.16
	local idle = cycle * duty
	local shifted = (time + species.phase + index * 1.37) % cycle
	if shifted >= idle then
		return 1
	end
	-- Ease in and out of the pause: full speed at both edges, still in the middle.
	local u = shifted / idle
	return math.clamp(1 - math.sin(u * math.pi), 0, 1)
end

-- Ground clearance of the idle bob, in studs. Hoppers bounce, grazers sway, gliders drift.
-- Never negative and never taller than the creature, so a rig cannot leave its body behind.
function Wildlife.hop(species: Species, index: number, time: number): number
	local behaviour = Wildlife.behaviour_of(species)
	local amplitude = if behaviour == "hopper"
		then species.size * 0.55
		elseif behaviour == "grazer" then species.size * 0.06
		else species.size * 0.12
	local rate = if behaviour == "hopper" then 4.2 elseif behaviour == "grazer" then 1.6 else 1.9
	local wave = 0.5 - 0.5 * math.cos(time * rate + species.phase + index * 0.61)
	return math.clamp(amplitude * wave, 0, species.size * 0.75)
end

-- Bank into the turn, in degrees. Positive banks one way, negative the other; the value
-- is bounded so a fast orbit never rolls the model onto its side.
function Wildlife.lean(species: Species, index: number, time: number): number
	local amplitude = if species.kind == "flyer" then 14 elseif species.kind == "swimmer" then 9 else 5
	local rate = species.speed / math.max(1, species.radius)
	return math.clamp(math.sin((time + index * 0.7) * rate) * amplitude, -14, 14)
end

-- The startled jump that follows a player walking too close. `elapsed` is seconds since
-- the reaction; it returns to 0 within 1.1 s so the creature settles instead of hanging.
function Wildlife.startle_hop(species: Species, elapsed: number): number
	if elapsed < 0 or elapsed > 1.1 then
		return 0
	end
	local u = elapsed / 1.1
	return math.clamp(species.size * 0.8 * math.sin(u * math.pi) * (1 - u), 0, species.size * 0.8)
end

-- The scurry away from a threat, as an offset on X/Z in studs. `awayX` and `awayZ` are a
-- unit direction (or anything close to it); a zero vector becomes no offset. It decays to
-- zero by 0.9 s and never moves further than 2.2 creature lengths.
function Wildlife.scurry(species: Species, elapsed: number, awayX: number, awayZ: number): Point
	local length = math.sqrt(awayX * awayX + awayZ * awayZ)
	if elapsed < 0 or elapsed > 0.9 or length < 0.001 then
		return { x = 0, y = 0, z = 0 }
	end
	local u = elapsed / 0.9
	local reach = species.size * 2.2 * (1 - u) * (1 - u)
	return {
		x = (awayX / length) * reach,
		y = 0,
		z = (awayZ / length) * reach,
	}
end

-- A stable pitch offset in 0.9..1.1, so two hoppers never sound like one duplicated
-- clip and the same creature always sounds like itself.
function Wildlife.pitch_drift(species: Species, index: number): number
	local seed = math.floor(index) * 7
	for position = 1, #species.id do
		seed += string.byte(species.id, position) * position
	end
	return 0.9 + (math.abs(seed) % 21) / 100
end

-- The one line the near-player billboard shows. Short enough to read while moving.
function Wildlife.scan_label(species: Species): string
	return string.upper(species.name) .. "  ·  " .. string.upper(Wildlife.behaviour_of(species))
end

WildlifeDataModule = Wildlife

end
WildlifeServerModule = nil
do
-- Server-built ambient wildlife. Every creature is a small anchored primitive model;
-- the server owns its orbit and pulse cue, so clients cannot spawn or teleport fauna.
-- This is intentionally cosmetic: no rewards, collisions or mining state depend on it.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Layout = require(Shared:WaitForChild("ArchipelagoLayout"))
local Sfx = require(Shared:WaitForChild("Sfx"))
local SoundAssets = require(Shared:WaitForChild("SoundAssets"))
local WildlifeData = require(Shared:WaitForChild("Wildlife"))

local TAPERED = Enum.RollOffMode.InverseTapered

type State = {
	species: WildlifeData.Species,
	model: Model,
	root: BasePart,
	index: number,
	cueAt: number,
	sound: any,
	-- Pass 58: the cue max distance, so a creature never calls into an unloaded or far zone.
	range: number,
	-- Travelled time, not wall clock: a pause slows this, so the creature idles in place
	-- without the orbit changing shape.
	progress: number,
	-- Wall clock at the last startle, and the direction it scurried.
	startleAt: number,
	startleX: number,
	startleZ: number,
	-- The cue's own speed multiplied by the per-creature drift.
	pitch: number,
	label: BillboardGui?,
}

type Context = {
	notify: ((player: Player, message: string) -> ())?,
}

local folder: Folder? = nil
local states: { State } = {}
local connection: RBXScriptConnection? = nil
local context: Context? = nil

local function new_sound(): Sound
	return Instance.new("Sound")
end

-- Pass 58: the cue carries its own audible range; a bad cue falls back to 80 studs.
local function cue_range(species): number
	local ok, cue = pcall(SoundAssets.cue, species.cue)
	local max = if ok and type(cue) == "table" then cue.maxDistance else nil
	if type(max) == "number" and max == max and max > 0 and max ~= math.huge then
		return max
	end
	return 80
end

local function part(
	model: Model,
	name: string,
	size: Vector3,
	position: Vector3,
	color: Color3,
	material: Enum.Material
): Part
	local item = Instance.new("Part")
	item.Name = name
	item.Size = size
	item.Position = position
	item.Color = color
	item.Material = material
	item.Anchored = true
	item.CanCollide = false
	item.CanQuery = false
	item.CanTouch = false
	item.TopSurface = Enum.SurfaceType.Smooth
	item.BottomSurface = Enum.SurfaceType.Smooth
	item.Parent = model
	return item
end

local function build_walker(species: WildlifeData.Species, model: Model, color: Color3, accent: Color3): BasePart
	local scale = species.size
	local body = part(model, "Body", Vector3.new(scale * 0.8, scale * 0.62, scale * 1.45), Vector3.zero, color, Enum.Material.SmoothPlastic)
	body.Shape = Enum.PartType.Ball
	part(model, "Head", Vector3.new(scale * 0.48, scale * 0.46, scale * 0.55), Vector3.new(0, scale * 0.42, scale * 0.82), accent, Enum.Material.SmoothPlastic)
	for _, x in { -1, 1 } do
		part(
			model,
			"Eye",
			Vector3.new(scale * 0.09, scale * 0.09, scale * 0.07),
			Vector3.new(x * scale * 0.17, scale * 0.48, scale * 1.08),
			Color3.fromRGB(22, 28, 34),
			Enum.Material.Neon
		)
	end
	if species.id == "pine_stag" then
		for _, x in { -1, 1 } do
			local antler = part(
				model,
				"Antler",
				Vector3.new(scale * 0.07, scale * 0.62, scale * 0.07),
				Vector3.new(x * scale * 0.3, scale * 0.8, scale * 0.78),
				accent,
				Enum.Material.SmoothPlastic
			)
			antler.CFrame = antler.CFrame * CFrame.Angles(0, 0, math.rad(x * -22))
		end
	elseif species.id == "meadow_hopper" then
		for _, x in { -1, 1 } do
			local ear = part(
				model,
				"Ear",
				Vector3.new(scale * 0.1, scale * 0.55, scale * 0.1),
				Vector3.new(x * scale * 0.18, scale * 0.95, scale * 0.8),
				accent,
				Enum.Material.SmoothPlastic
			)
			ear.CFrame = ear.CFrame * CFrame.Angles(math.rad(x * -8), 0, 0)
		end
	elseif species.id == "emberling" then
		local glow = part(model, "EmberCore", Vector3.new(scale * 0.38, scale * 0.22, scale * 0.38), Vector3.new(0, scale * 0.35, 0), accent, Enum.Material.Neon)
		local light = Instance.new("PointLight")
		light.Range = scale * 8
		light.Brightness = 0.9
		light.Color = accent
		light.Parent = glow
	end
	for _, x in { -1, 1 } do
		for _, z in { -0.42, 0.42 } do
			part(
				model,
				"Leg",
				Vector3.new(scale * 0.16, scale * 0.7, scale * 0.16),
				Vector3.new(x * scale * 0.27, -scale * 0.52, z * scale),
				color,
				Enum.Material.SmoothPlastic
			)
		end
	end
	part(model, "Tail", Vector3.new(scale * 0.2, scale * 0.2, scale * 0.55), Vector3.new(0, scale * 0.18, -scale * 0.86), accent, Enum.Material.SmoothPlastic)
	return body
end

local function build_swimmer(species: WildlifeData.Species, model: Model, color: Color3, accent: Color3): BasePart
	local scale = species.size
	local body = part(model, "Body", Vector3.new(scale * 1.2, scale * 0.34, scale * 1.55), Vector3.zero, color, Enum.Material.SmoothPlastic)
	body.Shape = Enum.PartType.Ball
	part(model, "TailFin", Vector3.new(scale * 0.9, scale * 0.08, scale * 0.65), Vector3.new(0, 0, -scale * 1.02), accent, Enum.Material.Neon)
	for _, x in { -1, 1 } do
		part(model, "Eye", Vector3.new(scale * 0.08, scale * 0.08, scale * 0.06), Vector3.new(x * scale * 0.3, scale * 0.08, scale * 0.68), Color3.fromRGB(16, 24, 30), Enum.Material.Neon)
	end
	for _, x in { -1, 1 } do
		local fin = part(model, "Fin", Vector3.new(scale * 0.75, scale * 0.07, scale * 0.32), Vector3.new(x * scale * 0.62, 0, -scale * 0.16), accent, Enum.Material.SmoothPlastic)
		fin.CFrame = fin.CFrame * CFrame.Angles(0, 0, math.rad(x * 18))
	end
	return body
end

local function build_flyer(species: WildlifeData.Species, model: Model, color: Color3, accent: Color3): BasePart
	local scale = species.size
	local body = part(model, "Body", Vector3.new(scale * 1.05, scale * 0.34, scale * 1.7), Vector3.zero, color, Enum.Material.SmoothPlastic)
	body.Shape = Enum.PartType.Ball
	for _, x in { -1, 1 } do
		local wing = part(
			model,
			"Wing",
			Vector3.new(scale * 1.75, scale * 0.07, scale * 0.7),
			Vector3.new(x * scale * 1.08, 0, -scale * 0.06),
			accent,
			Enum.Material.Neon
		)
		wing.CFrame = wing.CFrame * CFrame.Angles(0, math.rad(x * 16), math.rad(x * -9))
	end
	part(model, "Tail", Vector3.new(scale * 0.18, scale * 0.16, scale * 0.7), Vector3.new(0, 0, -scale * 0.94), accent, Enum.Material.SmoothPlastic)
	for _, x in { -1, 1 } do
		part(model, "Eye", Vector3.new(scale * 0.08, scale * 0.08, scale * 0.06), Vector3.new(x * scale * 0.32, scale * 0.06, scale * 0.68), Color3.fromRGB(20, 24, 28), Enum.Material.Neon)
	end
	return body
end

local function placed(species: WildlifeData.Species, point: WildlifeData.Point): Vector3
	local mapped = Layout.place(species.biome, point)
	-- The sky rays used to circle the small Y 82 islands. Keep them above the new Y 330
	-- island's grass instead of at its surface.
	local lift = if species.biome == "Skyreach" then 18 else 0
	return Vector3.new(mapped.x, mapped.y + lift, mapped.z)
end

local function make_label(root: BasePart, species: WildlifeData.Species, height: number): BillboardGui?
	local ok, built = pcall(function()
		local billboard = Instance.new("BillboardGui")
		billboard.Name = "ScanLabel"
		billboard.Size = UDim2.fromOffset(190, 22)
		billboard.StudsOffset = Vector3.new(0, height, 0)
		billboard.AlwaysOnTop = false
		billboard.MaxDistance = 34
		billboard.Enabled = false
		local text = Instance.new("TextLabel")
		text.Name = "Line"
		text.Size = UDim2.fromScale(1, 1)
		text.BackgroundTransparency = 1
		text.Font = Enum.Font.GothamBold
		text.Text = WildlifeData.scan_label(species)
		text.TextColor3 = Color3.fromRGB(238, 246, 250)
		text.TextStrokeColor3 = Color3.fromRGB(8, 12, 18)
		text.TextStrokeTransparency = 0.35
		text.TextSize = 11
		text.TextScaled = false
		text.Parent = billboard
		billboard.Parent = root
		return billboard
	end)
	if ok and built then
		return built
	end
	warn(string.format("[wildlife] label for %s unavailable: %s", species.id, tostring(built)))
	return nil
end

-- Pass 59: each listener hears a cue in their own PlayerGui folder only while that listener
-- is inside the cue range. One player cannot hear the other player's zone, and a respawn
-- never stacks a second folder or cue sound.
local WILDLIFE_AUDIO_FOLDER = "HiddenGemsWildlifeAudio"

local function listener_position(player): Vector3?
	if not player then
		return nil
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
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

local function listener_folder(player): Folder?
	if not player then
		return nil
	end
	local gui = player:FindFirstChild("PlayerGui")
	if not (gui and gui:IsA("PlayerGui")) then
		return nil
	end
	local keep = nil
	for _, child in ipairs(gui:GetChildren()) do
		if child.Name == WILDLIFE_AUDIO_FOLDER and child:IsA("Folder") then
			if keep then child:Destroy() else keep = child end
		end
	end
	if not keep then
		keep = Instance.new("Folder")
		keep.Name = WILDLIFE_AUDIO_FOLDER
		keep.Parent = gui
	end
	return keep
end

local function make_listener_router(species, cue, pitch, range): any
	local router = { active = {}, position = nil, range = range }
	local function sound_for(player)
		local existing = router.active[player]
		local folder = listener_folder(player)
		if not folder then
			return nil
		end
		local targetName = "WildlifeCue_" .. species.id
		local keep = nil
		for _, child in ipairs(folder:GetChildren()) do
			if child:IsA("Sound") and child.Name == targetName then
				if keep == nil then keep = child else child:Destroy() end
			end
		end
		if keep == nil then
			keep = new_sound()
			keep.Name = targetName
			keep.Looped = false
			keep.PlayOnRemove = false
			keep.Parent = folder
		elseif existing and existing ~= keep then
			existing:Destroy()
		end
		keep.SoundId = cue.id
		keep.PlaybackSpeed = cue.speed * pitch
		router.active[player] = keep
		return keep
	end
	function router:Play()
		local position = self.position
		if not position then
			return
		end
		for _, player in ipairs(Players:GetPlayers()) do
			local p = listener_position(player)
			if p then
				local distance = (position - p).Magnitude
				if distance <= self.range then
					local sound = sound_for(player)
					if sound then
						local gain = math.clamp(1 - (distance / self.range) * 0.8, 0.05, 1)
						sound.Volume = cue.volume * gain
						if sound.IsPlaying then sound:Stop() end
						sound.TimePosition = 0
						sound:Play()
					end
				else
					local stale = self.active[player]
					if stale and stale.IsPlaying then stale:Stop() end
				end
			end
		end
	end
	function router:Stop()
		for _, sound in pairs(self.active) do
			if sound and sound.IsPlaying then sound:Stop() end
		end
	end
	function router:Sync(position, range)
		self.position = position
		self.range = range
		for player, sound in pairs(self.active) do
			local p = listener_position(player)
			if (not p or (position - p).Magnitude > range) and sound and sound.IsPlaying then
				sound:Stop()
			end
		end
	end
	setmetatable(router, { __index = function(t, key)
		if key == "IsPlaying" then
			for _, sound in pairs(t.active) do
				if sound and sound.IsPlaying then return true end
			end
			return false
		end
	end })
	return router
end

local function build_one(species: WildlifeData.Species, index: number): State?
	local model = Instance.new("Model")
	model.Name = string.format("%s_%02d", species.name, index)
	model:SetAttribute("Wildlife", true)
	model:SetAttribute("SpeciesId", species.id)
	model:SetAttribute("Biome", species.biome)

	local color = Color3.fromRGB(species.color[1], species.color[2], species.color[3])
	local accent = Color3.fromRGB(species.accent[1], species.accent[2], species.accent[3])
	local body = if species.kind == "walker"
		then build_walker(species, model, color, accent)
		elseif species.kind == "swimmer"
		then build_swimmer(species, model, color, accent)
		else
			build_flyer(species, model, color, accent)
	model.PrimaryPart = body
	model.Parent = folder

	local start = placed(species, WildlifeData.orbit(species, index, 0))
	local baseY = start.y + (if species.kind == "walker" then species.size * 0.88 else 0)
	model:PivotTo(CFrame.new(start.x, baseY, start.z))

	local pitch = WildlifeData.pitch_drift(species, index)
	local sound = nil
	local okCue, cue = pcall(SoundAssets.cue, species.cue)
	if okCue and type(cue) == "table" then
		-- Pass 59: the cue is a listener router, not one world Sound heard by every client.
		sound = make_listener_router(species, cue, pitch, cue_range(species))
	else
		-- A missing cue must not take the whole world down; the creature remains visible.
		warn(string.format("[wildlife] cue %s unavailable: %s", species.cue, tostring(cue)))
		sound = nil
	end

	local state: State = {
		species = species,
		model = model,
		root = body,
		index = index,
		cueAt = os.clock() + species.cueInterval * (0.35 + index / species.count),
		sound = sound,
		range = cue_range(species),
		progress = 0,
		startleAt = -math.huge,
		startleX = 0,
		startleZ = 0,
		pitch = pitch,
		label = make_label(body, species, species.size * 1.35),
	}
	-- A scan is a cosmetic interaction: it plays the creature call and shows a toast.
	-- The server owns the prompt, so a client cannot spawn or move the creature.
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "ScanPrompt"
	prompt.ActionText = "Scan"
	prompt.ObjectText = species.name
	prompt.HoldDuration = 0.35
	prompt.MaxActivationDistance = 10
	prompt.RequiresLineOfSight = false
	prompt.Parent = body
	prompt.Triggered:Connect(function(player)
		local scans = player:GetAttribute("Scans")
		player:SetAttribute("Scans", (if type(scans) == "number" then scans else 0) + 1)
		if context and context.notify then
			context.notify(player, string.format("Scanned the %s · +5 field notes", species.name))
		end
		if state.sound then
			state.sound:Play()
		end
	end)
	return state
end

-- Nearest player to a creature, plus the flat direction that points away from them.
-- Players are walked once per creature; the roster is small (19 bodies) and this keeps
-- the startle and the label on one shared read.
local function nearest_player(position: Vector3): (number, Vector3)
	local best = math.huge
	local away = Vector3.zero
	for _, other in Players:GetPlayers() do
		local character = other.Character
		local root = character and character:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			local offset = position - root.Position
			local distance = offset.Magnitude
			if distance < best then
				best = distance
				local flat = Vector3.new(offset.X, 0, offset.Z)
				away = if flat.Magnitude > 0.01 then flat.Unit else Vector3.zero
			end
		end
	end
	return best, away
end

local function update(delta: number): ()
	local now = os.clock()
	local step = math.clamp(delta, 0, 0.25)
	for _, state in states do
		local species = state.species
		-- A pause slows the travelling clock, so the creature stops where it stands and
		-- resumes the same ring afterwards. The orbit helper itself is untouched.
		state.progress += step * WildlifeData.pause_factor(species, state.index, now)
		local point = placed(species, WildlifeData.orbit(species, state.index, state.progress))
		local baseY = point.y + (if species.kind == "walker" then species.size * 0.88 else 0)
		local position = Vector3.new(point.x, baseY, point.z)

		local distance, away = nearest_player(position)
		local inZone = distance <= state.range
		local sinceStartle = now - state.startleAt
		local hop = WildlifeData.startle_hop(species, sinceStartle)
		local scurry = WildlifeData.scurry(species, sinceStartle, state.startleX, state.startleZ)
		position += Vector3.new(scurry.x, WildlifeData.hop(species, state.index, now) + hop, scurry.z)

		local angle = species.phase + state.progress * species.speed / species.radius
		local tangent = Vector3.new(-math.sin(angle), 0, math.cos(angle))
		-- The primitive models put their head on local +Z. CFrame.lookAt aims its local
		-- -Z at the target, so aim at the point behind the creature to face it forward.
		local cf = CFrame.lookAt(position, position - tangent)
		cf = cf * CFrame.Angles(0, 0, math.rad(WildlifeData.lean(species, state.index, now)))
		if species.kind == "flyer" then
			cf = cf * CFrame.Angles(0, 0, math.sin(now * 1.7 + species.phase) * math.rad(12))
		end
		state.model:PivotTo(cf)
		if state.sound and state.sound.Sync then
			state.sound:Sync(position, state.range)
		end

		-- Pass 58: a creature calls only while a player is in its zone. With nobody in range
		-- the cue stays silent and cueAt moves forward, so an arrival never gets a queued burst.
		if state.sound then
			if not inZone then
				state.cueAt = now + species.cueInterval
				if state.sound.IsPlaying then
					state.sound:Stop()
				end
			else
				-- A startle is a reaction, not a second call loop: one chirp, then a 2.6 s rest.
				if distance <= WildlifeData.startle_radius(species) and sinceStartle > 2.6 then
					state.startleAt = now
					state.startleX = away.X
					state.startleZ = away.Z
					state.sound:Play()
					state.cueAt = now + species.cueInterval
				end
				if now >= state.cueAt then
					if not state.sound.IsPlaying then
						state.sound:Play()
					end
					state.cueAt = now + species.cueInterval
				end
			end
		end
		if state.label then
			state.label.Enabled = distance <= 26
		end
	end
end

local Wildlife = {}

function Wildlife.build(parent: Instance): Folder
	-- A second build must not leave a duplicate roster moving in place. Tear the previous
	-- folder down first; its prompts and labels go with it.
	if folder and folder.Parent then
		folder:Destroy()
	end
	states = {}
	local built = Instance.new("Folder")
	built.Name = "Wildlife"
	built.Parent = parent
	built:SetAttribute("SpeciesCount", #WildlifeData.list())
	folder = built
	states = {}
	for _, species in WildlifeData.list() do
		for index = 1, species.count do
			local state = build_one(species, index)
			if state then
				table.insert(states, state)
			end
		end
	end
	built:SetAttribute("CreatureCount", #states)
	return built
end

function Wildlife.start(ctx: Context?): ()
	context = ctx
	if connection then
		return
	end
	connection = RunService.Heartbeat:Connect(update)
end

function Wildlife.stop(): ()
	if connection then
		connection:Disconnect()
		connection = nil
	end
end

WildlifeServerModule = Wildlife

end

local function soundsIn(player)
  local out = {}
  for _, obj in ipairs(player.PlayerGui:GetChildren()) do
    if obj:IsA("Folder") and obj.Name == "HiddenGemsWildlifeAudio" then
      for _, s in ipairs(obj:GetChildren()) do
        if s:IsA("Sound") then table.insert(out, s) end
      end
    end
  end
  return out
end
local function totalPlays(player)
  local n = 0
  for _, s in ipairs(soundsIn(player)) do n += s.plays end
  return n
end
local function soundNames(player)
  local names = {}
  for _, s in ipairs(soundsIn(player)) do table.insert(names, s.Name) end
  table.sort(names)
  return table.concat(names, ",")
end
local function resetGui(player)
  local old = player.PlayerGui
  if old then old:Destroy() end
  local pg = Instance.new("PlayerGui"); pg.Name = "PlayerGui"; pg.Parent = player
  player.PlayerGui = pg
end

local parent = Instance.new("Folder"); parent.Name = "World"
local built = WildlifeServerModule.build(parent)
print("REAL Wildlife.luau LOADED: creatures=" .. tostring(built:GetAttribute("CreatureCount")))
local sky = nil
local pine = nil
for _, m in ipairs(built:GetChildren()) do
  if m.Name == "Sky Ray_01" then sky = m end
  if m.Name == "Pine Stag_01" then pine = m end
end
assert(sky and sky.PrimaryPart, "Sky Ray_01 built")
assert(pine and pine.PrimaryPart, "Pine Stag_01 built")
local skyPos = sky.PrimaryPart.Position
local pinePos = pine.PrimaryPart.Position

WildlifeServerModule.start({})
local function beat(dt) heartbeatSignal:fire(dt or 0.1) end

-- Out of range never plays.
local A = makePlayer("A", vec(5000, 0, 5000))
playersList = { A }
clock = 1000
for i = 1, 3 do beat() end
print("OUT OF RANGE NEVER PLAYS: " .. tostring(totalPlays(A)))
assert(totalPlays(A) == 0, "out of range must never play")

-- In range plays once.
A.Character:FindFirstChild("HumanoidRootPart").Position = skyPos
clock = 2000
beat()
print("IN RANGE PLAYS: " .. tostring(totalPlays(A)))
assert(totalPlays(A) == 1, "in range plays once, got " .. tostring(totalPlays(A)))

-- Leave range: cue stops and no queue builds; arrival gets one clean play.
A.Character:FindFirstChild("HumanoidRootPart").Position = vec(5000, 0, 5000)
clock = 3000
for i = 1, 5 do beat() end
local before = totalPlays(A)
A.Character:FindFirstChild("HumanoidRootPart").Position = skyPos
clock = 4000
beat()
local arrival = totalPlays(A) - before
print("NO ARRIVAL BURST: " .. tostring(arrival))
print("ARRIVAL CLEAN SET: " .. tostring(arrival))
assert(arrival == 1, "arrival must be one clean play, got " .. tostring(arrival))

-- Two players in different zones hear only their own zone.
local C = makePlayer("C", skyPos)
local D = makePlayer("D", pinePos)
playersList = { C, D }
clock = 5000
beat()
local cNames = soundNames(C)
local dNames = soundNames(D)
local outside = 0
for _, s in ipairs(soundsIn(C)) do if s.Name == "WildlifeCue_pine_stag" then outside += 1 end end
for _, s in ipairs(soundsIn(D)) do if s.Name == "WildlifeCue_sky_ray" then outside += 1 end end
assert(cNames == "WildlifeCue_sky_ray", "C hears only own zone, got " .. cNames)
assert(dNames == "WildlifeCue_pine_stag", "D hears only own zone, got " .. dNames)
assert(totalPlays(C) == 1 and totalPlays(D) == 1, "each hears one clean cue")
print("TWO PLAYERS OWN ZONE OK: 1")
print("TWO PLAYERS OWN ZONE: " .. cNames .. " | " .. dNames)
print("OUTSIDE PLAYER NEVER PLAYED: " .. tostring(outside))
assert(outside == 0, "no listener hears the other zone")
print("PASS59 WILDLIFE HEADLESS PROOF OK: in range plays, out of range never plays, no arrival burst, two players own zone")
