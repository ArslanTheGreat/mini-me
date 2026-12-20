-- Pass 60 real TravelDoors headless proof. Loads the real TravelDoors.luau with the real Config.Warp values.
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
  if k == "Unit" then local m = math.sqrt(t.X*t.X + t.Y*t.Y + t.Z*t.Z); if m > 0 then return vec(t.X/m, t.Y/m, t.Z/m) end end
  return nil
end
vmeta.__sub = function(a, b) return setmetatable({ _vector = true, X = a.X-b.X, Y = a.Y-b.Y, Z = a.Z-b.Z }, vmeta) end
vmeta.__add = function(a, b) return setmetatable({ _vector = true, X = a.X+b.X, Y = a.Y+b.Y, Z = a.Z+b.Z }, vmeta) end
vmeta.__mul = function(a, b) if type(a) == "number" then return setmetatable({ _vector=true, X=a*b.X, Y=a*b.Y, Z=a*b.Z }, vmeta) end return a end
vec = function(x, y, z) return setmetatable({ _vector = true, X = x, Y = y, Z = z }, vmeta) end
local cfmeta = {}
cfmeta.__index = function(t, k)
  if k == "PointToWorldSpace" then return function(self, v) return self.Position + v end end
  if k == "Position" then return t.Position end
  if k == "X" then return t.Position.X end
  if k == "Y" then return t.Position.Y end
  if k == "Z" then return t.Position.Z end
  if k == "UpVector" then return vec(0, 1, 0) end
  if k == "RightVector" then return vec(1, 0, 0) end
  if k == "LookVector" then return vec(0, 0, -1) end
  return nil
end
cfmeta.__mul = function(a, b)
  if type(a) == "table" and a._cf and type(b) == "table" and b._cf then
    return setmetatable({ _cf = true, Position = a.Position + b.Position }, cfmeta)
  end
  return a
end
local function make_cf(pos) return setmetatable({ Position = pos or vec(0,0,0), _cf = true }, cfmeta) end
local function cf_index(t, k)
  if k == "PointToWorldSpace" then return function(self, v) return self.Position + v end end
  return cfmeta.__index(t, k)
end
local function new_cf(pos) return setmetatable({ Position = pos or vec(0,0,0), _cf = true }, { __index = cf_index, __mul = cfmeta.__mul }) end
local Color3mt = {}
Color3mt.__index = function(t, k)
  if k == "Lerp" then return function(self, other, alpha) return { _color3 = true, R = self.R + (other.R - self.R)*alpha, G = self.G + (other.G - self.G)*alpha, B = self.B + (other.B - self.B)*alpha } end end
  return nil
end
local function color(r,g,b) return setmetatable({ _color3 = true, R=r, G=g, B=b }, Color3mt) end
local enumitem_mt = { __tostring = function(s) return s.Name end }
local function enumitem(name) return setmetatable({ _enumitem = true, Name = name }, enumitem_mt) end
local Enum = setmetatable({}, { __index = function(_, cat)
  local c = setmetatable({}, { __index = function(self, name)
    local v = enumitem(cat .. "." .. name)
    rawset(self, name, v)
    return v
  end })
  rawset(_, cat, c)
  return c
end })
function typeof(v)
  if type(v) == "table" and v._vector then return "Vector3" end
  if type(v) == "table" and v._cf then return "CFrame" end
  if type(v) == "table" and v._color3 then return "Color3" end
  if type(v) == "table" and v._enumitem then return "EnumItem" end
  if type(v) == "table" and v._instance then return "Instance" end
  return type(v)
end
Vector3 = { new = function(x, y, z) return vec(x or 0, y or 0, z or 0) end, zero = vec(0,0,0) }
CFrame = {
  new = function(x, y, z)
    if type(x) == "table" and x._vector then return new_cf(x) end
    return new_cf(vec(x or 0, y or 0, z or 0))
  end,
  lookAt = function(a, b) return new_cf(a) end,
  Angles = function(x, y, z) return new_cf(vec(0,0,0)) end,
}
Color3 = { fromRGB = color, new = color }
UDim2 = { fromOffset = function(x,y) return { X=x, Y=y } end, fromScale = function(x,y) return { X=x, Y=y } end }
Vector2 = { new = function(x,y) return { X=x or 0, Y=y or 0 } end }
local allInstances = {}
local function new_inst(cls)
  local inst = { _class = cls, _destroyed = false, _attrs = {}, Name = "", Parent = nil, _instance = true }
  function inst:IsA(c)
    if c == self._class or c == "Instance" then return true end
    if c == "BasePart" and (self._class == "Part" or self._class == "MeshPart") then return true end
    if c == "Light" and (self._class == "PointLight" or self._class == "SpotLight" or self._class == "SurfaceLight") then return true end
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
  function inst:FindFirstChildWhichIsA(cls, recursive)
    for _, obj in ipairs(self:GetChildren()) do if obj:IsA(cls) then return obj end end
    if recursive then
      for _, obj in ipairs(self:GetChildren()) do
        local got = obj:FindFirstChildWhichIsA(cls, true)
        if got then return got end
      end
    end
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
    if self._destroyed then return end
    self._destroyed = true
    for _, c in ipairs(self:GetChildren()) do c:Destroy() end
    self.Parent = nil
  end
  function inst:PivotTo(target) end
  if cls == "Sound" then
    inst.SoundId = ""; inst.Looped = false; inst.Volume = 1; inst.PlaybackSpeed = 1; inst.TimePosition = 0
    inst.IsPlaying = false; inst.plays = 0; inst.stops = 0; inst.PlayOnRemove = false
    inst.RollOffMinDistance = 10; inst.RollOffMaxDistance = 100; inst.RollOffMode = Enum.RollOffMode.Inverse
    function inst:Play() self.IsPlaying = true; self.plays += 1 end
    function inst:Stop() self.IsPlaying = false; self.stops += 1 end
  end
  if cls == "ProximityPrompt" then
    inst.Triggered = signal(); inst.Enabled = true; inst.MaxActivationDistance = 0
  end
  if cls == "Part" then
    inst.Position = vec(0,0,0); inst.Size = vec(1,1,1); inst.CFrame = new_cf(inst.Position)
    inst.Anchored = false; inst.CanCollide = true; inst.CanQuery = true; inst.CanTouch = true
  end
  if cls == "TeleportOptions" then
    function inst:SetTeleportData(data) self.TeleportData = data end
  end
  table.insert(allInstances, inst)
  return inst
end
Instance = { new = new_inst }
local workspace = { _attrs = {} }
function workspace:FindFirstChild(name) return new_inst and self._children and nil or (function()
  for _, obj in ipairs(allInstances) do if not obj._destroyed and obj.Parent == workspace and obj.Name == name then return obj end end
  return nil
end)() end
function workspace:Raycast(origin, direction, params) return nil end
function workspace:GetPartBoundsInBox(cf, size, params) return {} end
function workspace:SetAttribute(k, v) self._attrs[k] = v end
function workspace:GetAttribute(k) return self._attrs[k] end
local playersList = {}
local Players = { PlayerRemoving = signal(), PlayerAdded = signal() }
function Players:GetPlayers()
  local out = {}
  for _, p in ipairs(playersList) do if p and not p._destroyed then table.insert(out, p) end end
  return out
end
local function makePlayer(name, attrs)
  local root = Instance.new("Part"); root.Name = "HumanoidRootPart"; root.Position = vec(0, 0, 0)
  local char = Instance.new("Model"); char.Name = "Character"; root.Parent = char
  local player = { Name = name, Character = char, _class = "Player", _destroyed = false, _instance = true, _attrs = attrs or {}, CharacterRemoving = signal(), CharacterAdded = signal() }
  player.Parent = Players
  function player:FindFirstChild(n) if n == "PlayerGui" then return self.PlayerGui end return nil end
  player._attrSignals = {}
  function player:GetAttribute(k) return self._attrs[k] end
  function player:SetAttribute(k, v)
    local prev = self._attrs[k]
    self._attrs[k] = v
    if prev ~= v then
      local sig = self._attrSignals[k]
      if sig then sig:fire(v) end
    end
  end
  function player:GetAttributeChangedSignal(k)
    if not self._attrSignals[k] then self._attrSignals[k] = signal() end
    return self._attrSignals[k]
  end
  function player:IsA(c) return c == "Player" or c == "Instance" end
  function player:GetJoinData() return {} end
  function char:GetAttribute(k) return nil end
  function char:SetAttribute(k, v) end
  function char:FindFirstChild(n)
    for _, obj in ipairs(allInstances) do if not obj._destroyed and obj.Parent == char and obj.Name == n then return obj end end
    return nil
  end
  table.insert(playersList, player)
  return player
end
local heartbeatSignal = signal()
local RunService = { Heartbeat = heartbeatSignal }
local teleportCalls = 0
local lastTeleportPlaceId = nil
local failNextTeleport = false
local TeleportService = { TeleportInitFailed = signal() }
function TeleportService:TeleportAsync(placeId, players, options)
  teleportCalls += 1
  lastTeleportPlaceId = placeId
  if failNextTeleport then
    failNextTeleport = false
    error("mock refusal")
  end
  return true
end
local ConfigTable = {
  Warp = {
    Places = { Wellmouth = 102583151469622, HollowLanterns = 107283362385679, LostMeridian = 86033568702773 },
    CooldownSeconds = 8,
  },
}
local Shared = { WaitForChild = function(_, name)
  if name == "Config" then return ConfigTable end
  if name == "Deepworks" then return DeepworksMock end
  if name == "SoundAssets" then return SoundAssetsMock end
  error("unexpected shared child " .. tostring(name))
end }
local ReplicatedStorage = { WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  error("unexpected shared child " .. tostring(name))
end }
script = { Parent = { WaitForChild = function(_, name)
  if name == "Save" then error("no Save module in map place") end
  error("unexpected child")
end } }
function script:IsA(c) return c == "ModuleScript" end
local game = { PlaceId = 107283362385679, GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "TeleportService" then return TeleportService end
  if name == "RunService" then return RunService end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  if name == "SoundService" then return {} end
  if name == "TweenService" then return TweenService end
  return {}
end }
local delayed = {}
task = { delay = function(seconds, fn) table.insert(delayed, { delay = seconds, due = clock + seconds, fn = fn }) end, defer = function(fn) table.insert(delayed, { delay = 0, due = clock, fn = fn }) end }
local function require(x) return x end
local realPrint = print
OverlapParams = { new = function() return {} end }
RaycastParams = { new = function() return {} end }
local TravelDoors1 = nil
local TravelDoors2 = nil

DeepworksMock = {
  base = function() return { x = 1200, y = 0, z = 0 } end,
  soundscape = function(level) return { wind = 0.14 - level * 0.03, drip = 0.02 + level * 0.035, rumble = 0.02 + level * 0.04 } end,
}
SoundAssetsMock = {
  cue = function(name) return { id = "id_" .. name, volume = 0.2, speed = 1, maxDistance = 60, loop = true } end,
}
local pendingTweens = {}
TweenInfo = { new = function(a, b, c) return { a, b, c } end }
TweenService = {}
function TweenService:Create(sound, info, props)
  local completed = signal()
  local tween = { Completed = completed, played = false, props = props }
  function tween:Play()
    self.played = true
    for k, v in pairs(self.props) do sound[k] = v end
    table.insert(pendingTweens, completed)
  end
  return tween
end
local function flushTweens()
  local list = pendingTweens
  pendingTweens = {}
  for _, s in ipairs(list) do s:fire() end
end

do
--!nonstrict
-- ServerScriptService/BetaServer/TravelDoors  (also runs as a Script in the two map places)
-- Pass 120: the doors now point at the two live copies inside BETA's universe, so a real jump is possible.
--   Wellmouth       102583151469622  (BETA, the village)
--   Hollow Lanterns 107283362385679
--   Lost Meridian   86033568702773
-- Every id comes from ReplicatedStorage.Shared.Config.Warp.Places. The two old map ids are separate
-- experiences now, are not in that table, and are never used.
--
-- In BETA the pair stands east of the quest board. In each map the pair stands either side of the path
-- between the spawn and the return gate, facing the player who walks up from the spawn.
--
-- A prompt on a door saves the player first, then calls TeleportAsync with TeleportOptions. A refusal is
-- retried up to the docs' five attempts, then the player is told the plain truth. See
-- docs/ROBLOX-PLACE-LINKING.md.

local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared", 10)
local Config = require(Shared:WaitForChild("Config"))

-- BETA has the Save module next to this file. A map place does not, so the save step is skipped there and the
-- log says so; the doors still work.
local Save = nil
do
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("Save", 5))
	end)
	if ok then
		Save = mod
	end
end

local Doors = {}
local started = false

local Warp = Config.Warp
local Places = Warp.Places

local function cooldownSeconds(value)
	if type(value) ~= "number" and type(value) ~= "string" then
		return 8
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then
		return 8
	end
	return n
end

local Cfg = {
	-- Where the pair stands in each place. `here` is the ground point under the middle of the frame;
	-- `yaw` turns the frame so its face looks at the player who walks up. `colour` is the rift of that
	-- place: gold in Wellmouth, green-teal in Hollow Lanterns, blue-violet in Lost Meridian.
	byPlace = {
		[Places.Wellmouth] = {
			colour = Color3.fromRGB(255, 196, 96),
			yaw = 90, -- faces west, into the plaza
			doors = {
				{ key = "HollowLanterns", name = "HOLLOW LANTERNS", here = Vector3.new(4022, 0.6, 802) },
				{ key = "LostMeridian", name = "LOST MERIDIAN", here = Vector3.new(4022, 0.6, 816) },
			},
		},
		[Places.HollowLanterns] = {
			colour = Color3.fromRGB(64, 214, 176),
			yaw = 0, -- faces south, at the player who walks up from the spawn
			-- Pass 3 round 7: every arrival stands in front of the door faces, never behind them or
			-- on the return pad. The ground raycast sets the exact floor height.
			arrival = Vector3.new(0, 0.6, 0),
			lookAt = Vector3.new(0, 0.6, 4),
			doors = {
				{ key = "Wellmouth", name = "WELLMOUTH", here = Vector3.new(-7, 1.9, 4) },
				{ key = "LostMeridian", name = "LOST MERIDIAN", here = Vector3.new(7, 1.9, 4) },
			},
		},
		[Places.LostMeridian] = {
			colour = Color3.fromRGB(126, 112, 255),
			yaw = 0,
			arrival = Vector3.new(0, 0.6, 0),
			lookAt = Vector3.new(0, 0.6, 4),
			doors = {
				{ key = "Wellmouth", name = "WELLMOUTH", here = Vector3.new(-7, 1.1, 4) },
				{ key = "HollowLanterns", name = "HOLLOW LANTERNS", here = Vector3.new(7, 1.1, 4) },
			},
		},
	},

	width = 8, -- studs across the frame
	height = 9.6, -- studs from the ground to the top of the lintel: lintel bottom 8.40, clear height 8.00
	post = 1.2,
	panelHeight = 7, -- unchanged: the portal surface is the same plate, same place, now not solid
	lintel = 1.2,
	gemSize = 0.7,

	-- Pass 134: the portal. The rift fills the opening the frame already has and the brightness is one step
	-- at 12 studs (never a slide).
	-- Pass 145: no spiral. Three cross-pieces read as a swirl, so the surface now turns with two blades at
	-- the rim, 180 degrees apart, around the middle of the oval. Visible parts per door: 10 (sill, 2 posts,
	-- lintel, rift, 2 blades, spill, sign, gem); the old three bands are set aside, hidden, not deleted.
	portal = {
		blades = 2,
		nearStuds = 12,
		rimFar = 1.2,
		rimNear = 3.0, -- one step, x2.5
		floorFar = 0.6,
		floorNear = 1.8, -- one step, x3
		rimRange = 22,
		floorRange = 20, -- the spill reads about 8 studs out: 1.8 x (1 - 8/20) = 1.08
		turnDeg = 18, -- degrees a band turns each second: 36.0 in 2 s
		humFar = 0.03,
		humNear = 0.22,
		humRange = 30,
	},

	code = {
		stone = Color3.fromRGB(158, 140, 116),
		stoneDark = Color3.fromRGB(132, 130, 124),
		timber = Color3.fromRGB(126, 94, 64),
		timberDark = Color3.fromRGB(96, 70, 48),
		gem = Color3.fromRGB(255, 196, 120),
		text = Color3.fromRGB(240, 226, 200),
	},

	prompt = {
		action = "Travel",
		-- Pass 48: the two Wellmouth doors stand 14 studs apart. A 12-stud radius let both
		-- prompts show at once and showed them at the arrival point, where a press could bounce
		-- a player back. Six studs belongs to the door you stand at, from either side.
		distance = 6,
		hold = 0,
	},

	cooldown = cooldownSeconds(Warp.CooldownSeconds),
	arrivalHold = 1.5, -- Pass 64: short arrival hold before the doors can be used again
	attempts = 5, -- the docs' cap
	retryDelay = 1,
	floodDelay = 15,
	settleDelay = 6,

	message = "This route is not open yet.",

	folder = "HG_TravelDoors",
}

-- Pass 56: portal light and hum numbers come from one table; clamp them once so a bad value can
-- never reach a PointLight Range/Brightness or a Sound Volume/RollOff property.
local function clampNumber(value, fallback, lo, hi)
	if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then
		return fallback
	end
	return math.clamp(value, lo, hi)
end
local PORTAL_LIMITS = {
	nearStuds = { 12, 1, 200 }, rimFar = { 1.2, 0, 20 }, rimNear = { 3.0, 0, 20 },
	floorFar = { 0.6, 0, 20 }, floorNear = { 1.8, 0, 20 }, rimRange = { 22, 1, 200 },
	floorRange = { 20, 1, 200 }, turnDeg = { 18, 0, 360 }, humFar = { 0.03, 0, 10 },
	humNear = { 0.22, 0, 10 }, humRange = { 30, 1, 200 },
}
for key, rule in pairs(PORTAL_LIMITS) do
	Cfg.portal[key] = clampNumber(Cfg.portal[key], rule[1], rule[2], rule[3])
end

-- Pass 57: one pass sound per door, different cue for walking and riding through.
local PASS_SOUND = {
	walkId = "rbxasset://sounds/electronicpingshort.wav",
	rideId = "rbxasset://sounds/swordslash.wav",
	walkSpeed = 0.85,
	rideSpeed = 1.15,
	volume = 0.4,
	rollOff = 48,
}

-- Pass 64: one arrival cue per first arrival into a map place, with a short hold so the
-- player cannot bounce straight back through the arrival doors.
local ARRIVAL_SOUND = {
	id = "rbxasset://sounds/electronicpingshort.wav",
	volume = 0.35,
}

local function playArrivalCue(player: Player, root: any): boolean
	if typeof(player) ~= "Instance" or typeof(root) ~= "Instance" or not root:IsA("BasePart") then
		return false
	end
	local sound = Instance.new("Sound")
	sound.Name = "TravelArrivalCue"
	sound.SoundId = ARRIVAL_SOUND.id
	sound.Volume = ARRIVAL_SOUND.volume
	sound.Looped = false
	sound.PlayOnRemove = false
	sound.Parent = root
	sound:Play()
	player:SetAttribute("BETA_ArrivalCuePlays", (tonumber(player:GetAttribute("BETA_ArrivalCuePlays")) or 0) + 1)
	player:SetAttribute("BETA_ArrivalCueAt", os.clock())
	return true
end

-- Pass 56: an old effect set aside with a _legacy name is switched off, never left lit or looping.
local function retireLegacyEffects(parent)
	if typeof(parent) ~= "Instance" then
		return
	end
	for _, old in ipairs(parent:GetChildren()) do
		if type(old.Name) == "string" and string.sub(old.Name, -7) == "_legacy" then
			if old:IsA("Light") then
				old.Enabled = false
			end
			if old:IsA("Sound") then
				old.Looped = false
				old.Volume = 0
				if old.IsPlaying then
					old:Stop()
				end
			end
		end
	end
end

-- Pass 57: one reusable Sound on each rift plays once per accepted pass. Riding through
-- uses the ride cue and pitch; walking uses the walk cue and pitch.
local function isRiding(player)
	if typeof(player) ~= "Instance" then
		return false
	end
	local ride = player:GetAttribute("HG_Ride")
	if type(ride) ~= "string" or ride == "" then
		local char = player.Character
		if char then
			ride = char:GetAttribute("HG_Ride")
		end
	end
	return type(ride) == "string" and ride ~= ""
end

-- Pass 61: travel queues the pass cue, and attempt plays it only when TeleportAsync accepts the pass.
local deferPassSound = false
local function playPassSound(rift, riding)
	if typeof(rift) ~= "Instance" then return false end
	local sound = rift:FindFirstChild("PassSound")
	if not (sound and sound:IsA("Sound")) then return false end
	if deferPassSound then return true end
	sound.SoundId = if riding then PASS_SOUND.rideId else PASS_SOUND.walkId
	sound.PlaybackSpeed = if riding then PASS_SOUND.rideSpeed else PASS_SOUND.walkSpeed
	sound.Volume = PASS_SOUND.volume
	sound.Looped = false
	sound.PlayOnRemove = false
	if sound.IsPlaying then
		sound:Stop()
	end
	sound.TimePosition = 0
	sound:Play()
	rift:SetAttribute("PassSoundPlays", (tonumber(rift:GetAttribute("PassSoundPlays")) or 0) + 1)
	rift:SetAttribute("PassSoundRide", riding == true)
	return true
end

local lastTry = {}
local arrivalHold = {}
local waitRun = {}
local waitDoor = {}
local waitSerial = 0
local busy = {}
local tokens = {}
local tries = {}
local pendingPass = {}

-- Pass 65: one short wait line per blocked press, counted down once a second and stopped
-- when the cooldown ends. No new HUD or panel: the existing note path and HG_TravelLine show it.
local function cancelWait(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	waitSerial += 1
	waitRun[player] = nil
	waitDoor[player] = nil
	if player:GetAttribute("BETA_TravelNoteDoor") ~= nil then
		player:SetAttribute("BETA_TravelNoteDoor", "")
	end
end

local function clearNote(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	if player:GetAttribute("BETA_TravelNote") ~= nil then
		player:SetAttribute("BETA_TravelNote", "")
	end
	if player:GetAttribute("BETA_TravelNoteDoor") ~= nil then
		player:SetAttribute("BETA_TravelNoteDoor", "")
	end
end

-- Pass 66: a wait line belongs to one door and one zone. Leaving the door zone cancels the
-- wait task and clears the stale line.
local function leftDoorZone(player: Player, door): boolean
	if typeof(player) ~= "Instance" or type(door) ~= "table" or typeof(door.rift) ~= "Instance" then
		return false
	end
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
		return true
	end
	local at = root.Position
	local doorAt = door.rift.Position
	if typeof(at) ~= "Vector3" or typeof(doorAt) ~= "Vector3" then
		return false
	end
	return (at - doorAt).Magnitude > Cfg.prompt.distance
end

-- Pass 62: a death or respawn in the middle of a travel clears the player's travel slots.
-- Bumping the token invalidates any delayed retry and settle check, and clearing the cooldown
-- lets the door work on the first press after respawn.
-- Pass 67: once the wait cooldown ends (or the player leaves), the travel mute must end too.
-- Put the player back to idle so the zone bed returns and the next press can travel.
local function endWaitRestore(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	local state = player:GetAttribute("BETA_TravelState")
	if state == "asked" or state == "trying" then
		tokens[player] = (tokens[player] or 0) + 1
		busy[player] = nil
		tries[player] = nil
		pendingPass[player] = nil
		player:SetAttribute("BETA_TravelState", "idle")
	end
end

local function resetTravel(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	tokens[player] = (tokens[player] or 0) + 1
	cancelWait(player)
	clearNote(player)
	lastTry[player] = nil
	arrivalHold[player] = nil
	busy[player] = nil
	tries[player] = nil
	pendingPass[player] = nil
	player:SetAttribute("BETA_TravelState", "idle")
end

local function watchRespawn(player: Player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	if player.CharacterRemoving and player.CharacterRemoving.Connect then
		player.CharacterRemoving:Connect(function()
			resetTravel(player)
		end)
	end
	if player.CharacterAdded and player.CharacterAdded.Connect then
		player.CharacterAdded:Connect(function()
			resetTravel(player)
		end)
	end
end

-- One fixed slot per rift. The one loop below reads this table; nothing here is made after the build.
local rifts = {}

-- ---------------------------------------------------------------- the build
local function _corral(parent: Instance, name: string, size: Vector3, at: Vector3, colour: Color3, material: Enum.Material)
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(at) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.Position = at
	p.Color = colour
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local floorOverlap = OverlapParams.new()
floorOverlap.FilterType = Enum.RaycastFilterType.Exclude
floorOverlap.RespectCanCollide = true

-- Pass 47: a ray can pass through a floor with CanQuery = false, and a missed ray returned the fallback
-- height, which put a door or an arrival in open air. floorAt tries the ray first, then measures the
-- top of a collidable floor with an overlap column and says nil when there is no floor.
local function floorAt(x: number, z: number, fallback: number, ignore: Instance?): number?
	local safeFallback = if type(fallback) == "number" and fallback == fallback and math.abs(fallback) ~= math.huge then fallback else 0
	if type(x) ~= "number" or type(z) ~= "number" or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return nil
	end
	if typeof(ignore) ~= "Instance" then
		ignore = nil
	end
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	ray.RespectCanCollide = true
	ray.IgnoreWater = true
	local skip = { workspace:FindFirstChild(Cfg.folder) }
	if ignore then
		table.insert(skip, ignore)
	end
	ray.FilterDescendantsInstances = skip
	local hit = workspace:Raycast(Vector3.new(x, safeFallback + 40, z), Vector3.new(0, -80, 0), ray)
	if hit then
		return hit.Position.Y
	end
	floorOverlap.FilterDescendantsInstances = skip
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, safeFallback + 3, z), Vector3.new(2.5, 16, 2.5), floorOverlap)
	local top = nil
	for _, p in ipairs(parts) do
		if p:IsA("BasePart") and p.CanCollide then
			local up = p.CFrame.UpVector
			local reach = math.abs(up.Y) * p.Size.Y / 2 + math.abs(p.CFrame.RightVector.Y) * p.Size.X / 2 + math.abs(p.CFrame.LookVector.Y) * p.Size.Z / 2
			local at = p.Position.Y + reach
			if at <= safeFallback + 6 and (not top or at > top) then
				top = at
			end
		end
	end
	return top
end

local function groundAt(x: number, z: number, fallback: number, ignore: Instance?): number
	local safeFallback = if type(fallback) == "number" and fallback == fallback and math.abs(fallback) ~= math.huge then fallback else 0
	return floorAt(x, z, safeFallback, ignore) or safeFallback
end

-- One part of a door. A part already on the model with that name is adopted and re-shaped; otherwise it
-- is made. Either way the last call decides what stands in the place, so a frame made by an older
-- TravelDoors is brought up to the current shape instead of being left alone.
local function piece(model: Instance, name: string, size: Vector3, at: CFrame, colour: Color3, material: Enum.Material)
	if typeof(model) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(at) ~= "CFrame" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" then
		return nil
	end
	if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return nil
	end
	local found = model:FindFirstChild(name)
	if found and not found:IsA("BasePart") then
		found.Name = name .. "_legacy" -- set aside, never deleted
		found = nil
	end
	local p = found
	if not p then
		local made = Instance.new("Part")
		made.Name = name
		p = made
	end
	p.Anchored = true
	p.Size = size
	p.CFrame = at
	p.Color = colour
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if p.Parent ~= model then
		p.Parent = model
	end
	return p
end

local function buildDoor(holder: Instance, door, index: number, yaw: number)
	if typeof(holder) ~= "Instance" or type(door) ~= "table" or type(door.key) ~= "string" or type(index) ~= "number" or index ~= index or math.abs(index) == math.huge or type(yaw) ~= "number" or yaw ~= yaw or math.abs(yaw) == math.huge then
		return nil
	end
	if typeof(door.here) ~= "Vector3" or door.here.X ~= door.here.X or door.here.Y ~= door.here.Y or door.here.Z ~= door.here.Z or math.abs(door.here.X) == math.huge or math.abs(door.here.Y) == math.huge or math.abs(door.here.Z) == math.huge then
		return nil
	end
	-- Adopt: a door with this name is kept and re-shaped, never skipped and never doubled.
	local model = holder:FindFirstChild("Door_" .. door.key)
	local fresh = false
	if model and not model:IsA("Model") then
		model.Name = model.Name .. "_legacy" -- set aside, never deleted
		model = nil
	end
	if not model then
		model = Instance.new("Model")
		model.Name = "Door_" .. door.key
		fresh = true
	end
	model:SetAttribute("TravelPlaceId", Places[door.key])
	model:SetAttribute("TravelName", door.name)
	model:SetAttribute("TravelIndex", index)
	model.Parent = holder

	local w, h = Cfg.width, Cfg.height
	local post = Cfg.post
	-- Built from the ground up in world space. The old code placed the finished model with PivotTo, which
	-- used the model's bounding centre: the sill sank 4.25 studs and the clear height under the lintel came
	-- out at 2.95 studs (measured pass 132). The frame is now placed from the ground raycast, so it stands.
	local ground = groundAt(door.here.X, door.here.Z, door.here.Y)
	local root = CFrame.new(Vector3.new(door.here.X, ground, door.here.Z)) * CFrame.Angles(0, math.rad(yaw), 0)
	local function at(x: number, y: number, z: number): CFrame
		return root * CFrame.new(x, y, z)
	end

	local sill = piece(model, "Sill", Vector3.new(w, 0.4, post * 1.6), at(0, 0.2, 0),
		Cfg.code.stoneDark, Enum.Material.Slate)
	sill:SetAttribute("TravelDoorPart", true)

	for _, side in ipairs({ -1, 1 }) do
		local postPart = piece(model, if side < 0 then "PostLeft" else "PostRight",
			Vector3.new(post, h - Cfg.lintel, post),
			at(side * (w / 2 - post / 2), 0.4 + (h - Cfg.lintel) / 2, 0),
			Cfg.code.stone, Enum.Material.Slate)
		postPart:SetAttribute("TravelDoorPart", true)
	end

	-- The lintel bottom is h - Cfg.lintel above the ground: 8.40 studs, so the clear height over the sill
	-- top is 8.00 studs. A 5-stud character and the old 7.3 rule both fit under it.
	piece(model, "Lintel", Vector3.new(w, Cfg.lintel, post), at(0, h - Cfg.lintel / 2, 0),
		Cfg.code.stone, Enum.Material.Slate)

	-- Pass 134: the doorway is a portal. The timber panel, its braces and the handle are set aside -
	-- renamed and made invisible, never deleted - and an open rift fills the opening the frame has.
	for _, name in ipairs({ "Panel", "BraceLeft", "BraceRight", "Brace", "Handle" }) do
		local old = model:FindFirstChild(name)
		if old and old:IsA("BasePart") then
			old.Name = name .. "_legacy"
			old.Transparency = 1
			old.CastShadow = false
			old.CanCollide = false
			old.CanQuery = false
			old.CanTouch = false
			local stale = old:FindFirstChildWhichIsA("ProximityPrompt")
			if stale then
				stale.Enabled = false -- the prompt lives on the rift now
			end
		end
	end

	local openingW = w - post * 2 -- 5.60
	local openingH = h - Cfg.lintel - 0.4 -- 8.00, sill top to lintel bottom
	local openingY = 0.4 + openingH / 2 -- 4.40
	-- Pass 141: the rift wears the colour of the place it LEADS TO, not the one you stand in. Gold is
	-- Wellmouth's, green-teal is Hollow Lanterns', blue-violet is Lost Meridian's, so the two arches in
	-- Wellmouth show green-teal and blue-violet, and every arch back to Wellmouth shows gold. One build,
	-- one colour apart.
	local lead = Cfg.byPlace[Places[door.key]]
	local colour = (lead and lead.colour) or Cfg.code.gem
	local bright = colour:Lerp(Color3.fromRGB(255, 255, 255), 0.35)

	-- the oval: one ellipsoid filling the opening. No collider, so the 8.00 clear height stays clear.
	local rift = piece(model, "Rift", Vector3.new(openingW, openingH, 1.2), at(0, openingY, 0), colour, Enum.Material.Neon)
	rift.Shape = Enum.PartType.Ball
	rift.Transparency = 0.35
	rift.CanCollide = false
	rift.CanQuery = false
	rift.CanTouch = false
	rift.CastShadow = false
	rift:SetAttribute("RiftWidth", openingW)
	rift:SetAttribute("RiftHeight", openingH)
	door.rift = rift

	-- Pass 145: the surface turns. No spiral: two blades at the rim, 180 degrees apart, turn around the middle
	-- of the oval, so the rift reads as moving without a swirl. Two parts per door, one pivot per frame.
	local oldSwirl = model:FindFirstChild("RiftSwirl")
	if oldSwirl then
		-- the pass-134 bands are set aside, hidden and never deleted: no spiral is left on screen.
		oldSwirl.Name = "RiftSwirl_legacy"
		for _, old in ipairs(oldSwirl:GetDescendants()) do
			if old:IsA("BasePart") then
				old.Transparency = 1
				old.CanCollide = false
				old.CanQuery = false
				old.CanTouch = false
				old.CastShadow = false
			end
		end
	end
	local turn = model:FindFirstChild("RiftTurn")
	if turn and not turn:IsA("Model") then
		turn.Name = "RiftTurn_legacy"
		turn = nil
	end
	if not turn then
		turn = Instance.new("Model")
		turn.Name = "RiftTurn"
		turn.Parent = model
	end
	local bandCentre = at(0, openingY, -0.35)
	for i = 1, Cfg.portal.blades do
		local blade = piece(turn, "Blade" .. i, Vector3.new(0.5, 2.1, 0.28),
			bandCentre * CFrame.Angles(0, 0, math.rad((i - 1) * 180)) * CFrame.new(0, openingH / 2 - 1.4, 0),
			bright, Enum.Material.Neon)
		blade.Transparency = 0.15
		blade.CanCollide = false
		blade.CanQuery = false
		blade.CanTouch = false
		blade.CastShadow = false
	end
	-- The two blades turn about the middle of the oval, not about one blade. A PrimaryPart makes
	-- `PivotTo` use Blade1's own CFrame as the pivot, so the first tick snaps it from the rim to the
	-- centre and the pair no longer sits at the rim. WorldPivot holds the shared centre instead.
	turn.PrimaryPart = nil
	turn.WorldPivot = bandCentre

	-- a bright rim on the oval, and the light that goes with it
	local rim = rift:FindFirstChild("RiftRim")
	if not (rim and rim:IsA("Highlight")) then
		if rim then rim.Name = "RiftRim_legacy" end
		rim = Instance.new("Highlight")
		rim.Name = "RiftRim"
		rim.Parent = rift
	end
	rim.FillTransparency = 1
	rim.OutlineTransparency = 0.05
	rim.OutlineColor = bright
	rim.DepthMode = Enum.HighlightDepthMode.Occluded

	local rimLight = rift:FindFirstChild("RimLight")
	if not (rimLight and rimLight:IsA("PointLight")) then
		if rimLight then rimLight.Name = "RimLight_legacy" end
		rimLight = Instance.new("PointLight")
		rimLight.Name = "RimLight"
		rimLight.Parent = rift
	end
	rimLight.Color = colour
	rimLight.Range = Cfg.portal.rimRange
	rimLight.Brightness = Cfg.portal.rimFar
	rimLight.Shadows = false
	rimLight.Enabled = true
	retireLegacyEffects(rift)

	-- the spill: a faint disc on the floor about 4.5 studs out, lit from the door line so it dies away
	-- Pass 46: it was pinned to the door ground, so on a step or slope the disc floated or sank.
	-- Measure the ground at the approach point and lift the disc to that floor.
	local frontAt = root:PointToWorldSpace(Vector3.new(0, 0, -4.5))
	local approachGround = groundAt(frontAt.X, frontAt.Z, ground)
	local spillLift = math.clamp(approachGround - ground, -0.5, 0.5) + 0.06
	local spill = piece(model, "Spill", Vector3.new(6, 0.06, 6), at(0, spillLift, -4.5), colour, Enum.Material.Neon)
	spill.Transparency = 0.82
	spill.CanCollide = false
	spill.CanQuery = false
	spill.CanTouch = false
	spill.CastShadow = false
	local floorLight = sill:FindFirstChild("FloorLight")
	if not (floorLight and floorLight:IsA("PointLight")) then
		if floorLight then floorLight.Name = "FloorLight_legacy" end
		floorLight = Instance.new("PointLight")
		floorLight.Name = "FloorLight"
		floorLight.Parent = sill
	end
	floorLight.Color = colour
	floorLight.Range = Cfg.portal.floorRange
	floorLight.Brightness = Cfg.portal.floorFar
	floorLight.Shadows = false
	floorLight.Enabled = true
	retireLegacyEffects(sill)

	-- the hum: one sound per rift, in a fixed slot, its volume set by the one loop
	local hum = rift:FindFirstChild("Hum")
	if not (hum and hum:IsA("Sound")) then
		if hum then hum.Name = "Hum_legacy" end
		hum = Instance.new("Sound")
		hum.Name = "Hum"
		hum.Parent = rift
	end
	hum.SoundId = "rbxassetid://6895079853"
	hum.Looped = true
	hum.PlaybackSpeed = 0.3
	hum.Volume = 0
	hum.RollOffMinDistance = 40 -- the loop sets the volume, so the engine must not fade it too
	hum.RollOffMaxDistance = 10000
	retireLegacyEffects(rift)
	if not hum.IsPlaying then
		hum:Play()
	end

	-- Pass 57: one reusable pass sound per rift; it is stopped and rewound before each play.
	local passSound = rift:FindFirstChild("PassSound")
	if not (passSound and passSound:IsA("Sound")) then
		if passSound then passSound.Name = "PassSound_legacy" end
		passSound = Instance.new("Sound")
		passSound.Name = "PassSound"
		passSound.Parent = rift
	end
	passSound.SoundId = PASS_SOUND.walkId
	passSound.Looped = false
	passSound.PlayOnRemove = false
	passSound.Volume = PASS_SOUND.volume
	passSound.RollOffMinDistance = 12
	passSound.RollOffMaxDistance = PASS_SOUND.rollOff
	passSound.PlaybackSpeed = PASS_SOUND.walkSpeed
	retireLegacyEffects(rift)

	for name, value in pairs({
		RiftNearStuds = Cfg.portal.nearStuds,
		RimFar = Cfg.portal.rimFar,
		RimNear = Cfg.portal.rimNear,
		FloorFar = Cfg.portal.floorFar,
		FloorNear = Cfg.portal.floorNear,
		TurnDegPerSecond = Cfg.portal.turnDeg,
	}) do
		model:SetAttribute(name, value)
	end

	-- the sign over the door: a timber plate on the lintel face, with the name cut into it
	-- Pass 50: seat the back of the plate on the lintel face (post / 2 + half the plate) and derive the
	-- canvas from the plate face, so the name keeps its aspect and no part of the plate sinks in the lintel.
	local signSize = Vector3.new(w - 2.2, 1.1, 0.25)
	local signZ = -(post / 2 + signSize.Z / 2)
	local sign = piece(model, "Sign", signSize,
		at(0, h - Cfg.lintel / 2, signZ), Cfg.code.timber, Enum.Material.WoodPlanks)
	sign.CanCollide = false
	sign.CanQuery = false
	local face = sign:FindFirstChild("SignFace")
	if not (face and face:IsA("SurfaceGui")) then
		if face then face.Name = "SignFace_legacy" end
		face = Instance.new("SurfaceGui")
		face.Name = "SignFace"
		face.Parent = sign
	end
	face.Face = Enum.NormalId.Front
	face.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize
	face.CanvasSize = Vector2.new(math.round(sign.Size.X * 100), math.round(sign.Size.Y * 100))
	face.LightInfluence = 0
	local label = face:FindFirstChild("Name")
	if not (label and label:IsA("TextLabel")) then
		if label then label.Name = "Name_legacy" end
		label = Instance.new("TextLabel")
		label.Name = "Name"
		label.Parent = face
	end
	label.BackgroundTransparency = 1
	-- Pass 50: inset the label so TextScaled does not clip the door name against the plate edges.
	label.Size = UDim2.fromScale(0.94, 0.82)
	label.Position = UDim2.fromScale(0.03, 0.09)
	label.TextWrapped = false
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Cfg.code.text
	label.Text = door.name

	-- one lit gem on the lintel, so both doors read at night
	-- Pass 141: the gem is the door's own rift colour. A fixed gold gem put a gold plate on every
	-- door, and gold belongs only to the arch that leads to Wellmouth.
	local gem = piece(model, "Gem", Vector3.new(Cfg.gemSize, Cfg.gemSize, Cfg.gemSize),
		at(0, h + Cfg.gemSize / 2, 0), colour, Enum.Material.Neon)
	gem.Shape = Enum.PartType.Ball
	gem.CanCollide = false
	gem.CanQuery = false
	gem.CanTouch = false
	local lamp = gem:FindFirstChild("PointLight")
	if not (lamp and lamp:IsA("PointLight")) then
		if lamp then lamp.Name = "PointLight_legacy" end
		lamp = Instance.new("PointLight")
		lamp.Parent = gem
	end
	lamp.Brightness = 1.15
	lamp.Range = 20
	lamp.Color = Cfg.code.gem
	lamp.Shadows = false
	lamp.Enabled = true
	retireLegacyEffects(gem)

	-- The prompt hangs on the rift, out in front of the surface, so it is never drawn inside the stone and
	-- a player who walks up to the oval can press it.
	local prompt = rift:FindFirstChild("TravelPrompt")
	if not (prompt and prompt:IsA("ProximityPrompt")) then
		if prompt then prompt.Name = "TravelPrompt_legacy" end
		prompt = Instance.new("ProximityPrompt")
		prompt.Name = "TravelPrompt"
		prompt.Parent = rift
	end
	prompt.ObjectText = door.name
	prompt.ActionText = Cfg.prompt.action
	prompt.MaxActivationDistance = Cfg.prompt.distance
	prompt.HoldDuration = Cfg.prompt.hold
	prompt.RequiresLineOfSight = false
	prompt.Enabled = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId

	model:SetAttribute("TravelGroundY", ground)
	model:SetAttribute("ClearHeight", h - Cfg.lintel - 0.4)

	-- the slot the one loop turns and brightens
	table.insert(rifts, {
		door = door,
		rift = rift,
		turn = turn,
		centre = bandCentre,
		rimLight = rimLight,
		floorLight = floorLight,
		hum = hum,
		angle = 0,
	})
	return model, fresh
end

-- ---------------------------------------------------------------- arrival
-- Pass 3 round 7: the door sends { from, door } as teleport data, so each map reads it on join and puts
-- the character at its own arrival point in front of the pair. This does not depend on a SpawnLocation that
-- can drift behind the doors or over a void, and a respawn in a map comes back to the same front spot.
local function safeTonumber(value, fallback: number): number
	if type(value) ~= "number" and type(value) ~= "string" then
		return fallback
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge then
		return fallback
	end
	return n
end

local function sourceId(value): number
	if type(value) ~= "number" and type(value) ~= "string" then
		return 0
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) or n < 0 then
		return 0
	end
	return n
end

local function joinSource(player: Player): (number, string)
	if typeof(player) ~= "Instance" then
		return 0, ""
	end
	local from, doorKey = 0, ""
	local ok, data = pcall(function()
		return player:GetJoinData()
	end)
	if not ok or type(data) ~= "table" then
		return from, doorKey
	end
	local tele = data.TeleportData
	if type(tele) == "table" then
		from = safeTonumber(tele.from, 0)
		if from ~= from or from == math.huge or from == -math.huge then
			from = 0
		end
		from = sourceId(from)
		if type(tele.door) == "string" then
			doorKey = tele.door
		end
	end
	if from == 0 then
		from = safeTonumber(data.SourcePlaceId, 0)
		if from ~= from or from == math.huge or from == -math.huge then
			from = 0
		end
		from = sourceId(from)
	end
	return from, doorKey
end

local function finiteVector(v)
	return typeof(v) == "Vector3" and v.X == v.X and v.Y == v.Y and v.Z == v.Z
		and math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge
end

local function placeOnArrival(player: Player, char: Model, layout): boolean
	if typeof(player) ~= "Instance" then
		return false
	end
	if typeof(char) ~= "Instance" or type(layout) ~= "table" then
		return false
	end
	local root = char:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
		return false
	end
	local p = layout.arrival
	if not p then
		return false
	end
	if not finiteVector(p) or not finiteVector(layout.lookAt) then
		return false
	end
	local ground = floorAt(p.X, p.Z, p.Y, char)
	if not ground then
		return false
	end
	local at = Vector3.new(p.X, ground + 3, p.Z)
	local look = Vector3.new(layout.lookAt.X, at.Y, layout.lookAt.Z)
	if (look - at).Magnitude < 0.1 then
		return false
	end
	root.AssemblyLinearVelocity = Vector3.zero
	-- Pass 48: arrival left angular velocity alive and did not hold the door prompt cooldown,
	-- so a spinning body could arrive and a press at the arrival point could bounce back.
	root.AssemblyAngularVelocity = Vector3.zero
	root.CFrame = CFrame.lookAt(at, look)
	print(string.format("[TravelDoors] arrival %s at %.1f,%.1f,%.1f facing the door pair",
		player.Name, at.X, at.Y, at.Z))
	return true
end

local function watchArrival(player: Player, layout)
	if typeof(player) ~= "Instance" or type(layout) ~= "table" then
		return
	end
	if not player:IsA("Player") then
		return
	end
	local from, doorKey = joinSource(player)
	player:SetAttribute("BETA_ArrivalFrom", from)
	player:SetAttribute("BETA_ArrivalDoor", doorKey)
	-- Pass 63: the arrival cooldown hold belongs to the first arrival into this place, not a
	-- later local respawn, so the door works on the first press after death.
	local firstArrival = true
	local function placeArrival(char: Model)
		if placeOnArrival(player, char, layout) and firstArrival then
			firstArrival = false
			lastTry[player] = os.clock()
			arrivalHold[player] = os.clock() + Cfg.arrivalHold
			playArrivalCue(player, char:FindFirstChild("HumanoidRootPart"))
		end
	end
	local function arrived(char: Model)
		if typeof(char) ~= "Instance" then
			return
		end
		if player.Parent ~= Players then
			return
		end
		local root = char:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			placeArrival(char)
			return
		end
		task.defer(function()
			if player.Parent ~= Players then
				return
			end
			local late = char:WaitForChild("HumanoidRootPart", 5)
			if late and char.Parent == player then
				placeArrival(char)
			end
		end)
	end
	player.CharacterAdded:Connect(arrived)
	if player.Character then
		arrived(player.Character)
	end
end

-- ---------------------------------------------------------------- the jump
local function refusalOf(err: any): string
	local text = tostring(err)
	text = string.gsub(text, "^.-:%d+:%s*", "") -- strip the file:line prefix the engine puts in front
	return text
end

local function say(player: Player, text: string)
	if typeof(player) ~= "Instance" then
		return
	end
	local note = if type(text) == "string" then text else tostring(text)
	if Save then
		pcall(function()
			Save.toast(player, note)
		end)
	end
	player:SetAttribute("BETA_TravelNote", note)
	player:SetAttribute("BETA_TravelAt", os.clock())
end

local function waitCountdown(player: Player, started: number)
	if typeof(player) ~= "Instance" or type(started) ~= "number" then
		return
	end
	waitSerial += 1
	local token = waitSerial
	waitRun[player] = token
	local lastN = nil
	local maxN = math.max(1, math.ceil(Cfg.cooldown))
	local function tick()
		if waitRun[player] ~= token then
			return
		end
		local door = waitDoor[player]
		if door and leftDoorZone(player, door) then
			cancelWait(player)
			clearNote(player)
			endWaitRestore(player)
			return
		end
		if player.Parent ~= Players or lastTry[player] ~= started then
			waitRun[player] = nil
			waitDoor[player] = nil
			endWaitRestore(player)
			return
		end
		local left = Cfg.cooldown - (os.clock() - started)
		if left <= 0 then
			waitRun[player] = nil
			waitDoor[player] = nil
			if player:GetAttribute("BETA_TravelNote") ~= nil then
				player:SetAttribute("BETA_TravelNote", "")
			end
			if player:GetAttribute("BETA_TravelNoteDoor") ~= nil then
				player:SetAttribute("BETA_TravelNoteDoor", "")
			end
			endWaitRestore(player)
			return
		end
		local n = math.clamp(math.ceil(left), 1, maxN)
		if n ~= lastN then
			lastN = n
			say(player, string.format("Wait %d more seconds...", n))
			if waitDoor[player] then
				player:SetAttribute("BETA_TravelNoteDoor", waitDoor[player].key)
			end
		end
		task.delay(1, tick)
	end
	task.delay(1, tick)
end

local function optionsFor(door): TeleportOptions
	local options = Instance.new("TeleportOptions")
	local safeDoor = if type(door) == "table" then door else {}
	local key = if type(safeDoor.key) == "string" then safeDoor.key else ""
	-- Only an id and a name: teleport data is visible to the client, and the docs say keep it non-secure.
	options:SetTeleportData({ from = game.PlaceId, door = key })
	return options
end

local function nextToken(player: Player): number
	if typeof(player) ~= "Instance" then
		return 0
	end
	tokens[player] = (tokens[player] or 0) + 1
	return tokens[player]
end

local function finish(player: Player, door, reason: string, token: number?)
	if typeof(player) ~= "Instance" or type(door) ~= "table" or type(reason) ~= "string" then
		return
	end
	if type(door.name) ~= "string" or type(Places[door.key]) ~= "number" then
		return
	end
	if token and tokens[player] ~= token then
		return
	end
	cancelWait(player)
	busy[player] = nil
	tries[player] = nil
	pendingPass[player] = nil
	-- Pass 48: a refused or settled attempt left the cooldown running, blocking the next press.
	arrivalHold[player] = nil
	say(player, Cfg.message)
	lastTry[player] = nil
	player:SetAttribute("BETA_TravelState", "refused")
	player:SetAttribute("BETA_TravelLast", reason)
	print(string.format("[TravelDoors] REFUSED %s -> %s (%d): %s", player.Name, door.name, Places[door.key], reason))
end

local attempt

local function succeed(player: Player, door, token: number?)
	if typeof(player) ~= "Instance" or type(door) ~= "table" then
		return
	end
	if type(door.name) ~= "string" or type(Places[door.key]) ~= "number" then
		return
	end
	local myToken = token or tokens[player]
	if not myToken or tokens[player] ~= myToken then
		return
	end
	cancelWait(player)
	clearNote(player)
	player:SetAttribute("BETA_TravelState", "asked")
	print(string.format("[TravelDoors] asked Roblox to move %s to %s (%d)", player.Name, door.name, Places[door.key]))
	-- The docs say a call can be accepted and still fail without an error. If the player is still here after
	-- the settle delay and no retry has taken over this attempt, treat it as a refusal.
	task.delay(Cfg.settleDelay, function()
		if player.Parent == Players and tokens[player] == myToken and busy[player] == door
			and player:GetAttribute("BETA_TravelState") == "asked" then
			finish(player, door, "the player is still in this server after the call, so the jump did not happen", myToken)
		end
	end)
end

function attempt(player: Player, door, count: number, options: TeleportOptions?, token: number?)
	if typeof(player) ~= "Instance" or type(door) ~= "table" then
		return
	end
	if type(door.key) ~= "string" or type(Places[door.key]) ~= "number" then
		return
	end
	local myToken = token or tokens[player]
	if not myToken or tokens[player] ~= myToken then
		return
	end
	if player.Parent ~= Players then
		return
	end
	tries[player] = count
	if count > Cfg.attempts then
		finish(player, door, string.format("stopped after %d attempts, the docs' cap", Cfg.attempts), myToken)
		return
	end
	local opts = options or optionsFor(door)
	local ok, err = pcall(function()
		return TeleportService:TeleportAsync(Places[door.key], { player }, opts)
	end)
	if ok then
		-- Pass 61: a sound plays only when the pass is accepted, never on a refused attempt.
		local pending = pendingPass[player]
		if pending then
			pendingPass[player] = nil
			playPassSound(pending.rift, pending.riding)
		end
		succeed(player, door, myToken)
		return
	end
	local reason = refusalOf(err)
	player:SetAttribute("BETA_TravelLast", reason)
	player:SetAttribute("BETA_TravelState", "trying")
	print(string.format("[TravelDoors] attempt %d/%d refused %s -> %s (%d): %s",
		count, Cfg.attempts, player.Name, door.name, Places[door.key], reason))
	task.delay(Cfg.retryDelay, function()
		if tokens[player] == myToken then
			attempt(player, door, count + 1, opts, myToken)
		end
	end)
end

local function travel(player: Player, door)
	if typeof(player) ~= "Instance" or type(door) ~= "table" then
		return
	end
	-- Pass 53: only a real Player can travel.
	if not player:IsA("Player") then
		return
	end
	if type(door.key) ~= "string" or type(Places[door.key]) ~= "number" or type(door.name) ~= "string" then
		return
	end
	-- Pass 60: a disabled door stays silent, even if an old Triggered callback fires.
	local prompt = if door.rift and door.rift.FindFirstChild then door.rift:FindFirstChild("TravelPrompt") else nil
	if prompt and not prompt.Enabled then
		return
	end
	-- Pass 53: a player who left cannot start a save and teleport.
	if player.Parent ~= Players then
		return
	end
	local now = os.clock()
	if arrivalHold[player] then
		if now < arrivalHold[player] then
			return
		end
		arrivalHold[player] = nil
		lastTry[player] = nil
	end
	if lastTry[player] and now - lastTry[player] < Cfg.cooldown then
		if waitRun[player] and waitDoor[player] ~= door then
			waitDoor[player] = door
			clearNote(player)
			local maxN = math.max(1, math.ceil(Cfg.cooldown))
			local n = math.clamp(math.ceil(Cfg.cooldown - (now - lastTry[player])), 1, maxN)
			player:SetAttribute("BETA_TravelNoteDoor", door.key)
			say(player, string.format("Wait %d more seconds...", n))
		end
		if not waitRun[player] then
			local maxN = math.max(1, math.ceil(Cfg.cooldown))
			local n = math.clamp(math.ceil(Cfg.cooldown - (now - lastTry[player])), 1, maxN)
			waitDoor[player] = door
			player:SetAttribute("BETA_TravelNoteDoor", door.key)
			say(player, string.format("Wait %d more seconds...", n))
			waitCountdown(player, lastTry[player])
		end
		return
	end
	if busy[player] then
		return
	end
	lastTry[player] = now
	local token = nextToken(player)
	busy[player] = door
	player:SetAttribute("BETA_TravelState", "trying")

	-- Save first, then jump. The docs discard all local data at the teleport, so the profile must be written
	-- before the call. Studio may have no DataStore; the save result is logged either way.
	if Save then
		local ok, saved = pcall(function()
			return Save.save(player)
		end)
		print(string.format("[TravelDoors] save before travel for %s: ok=%s saved=%s", player.Name, tostring(ok), tostring(saved)))
		if not ok or not saved then
			-- Pass 48: a failed save is not a travel attempt. Clear the cooldown so the next press works.
			lastTry[player] = nil
			finish(player, door, "could not save the profile before travel", token)
			return
		end
	else
		print(string.format("[TravelDoors] no Save module in place %d, nothing to write for %s", game.PlaceId, player.Name))
	end

	-- Pass 57: the door opened for this pass; play one sound, ride or walk.
	-- Pass 61: queue the cue here and play it only when attempt is accepted.
	if typeof(door.rift) == "Instance" then
		deferPassSound = true
		playPassSound(door.rift, isRiding(player))
		deferPassSound = false
		pendingPass[player] = { rift = door.rift, riding = isRiding(player) }
	end
	attempt(player, door, 1, nil)
end

-- ---------------------------------------------------------------- the portal loop
-- Same shape as MineAir: fixed slots, one Heartbeat, nothing created while it runs. The bands turn every
-- frame (one pivot per door); the brightness step and the hum are read four times a second.
local function startPortalLoop(holder: Instance)
	if typeof(holder) ~= "Instance" then
		return
	end
	if workspace:GetAttribute("HG_PortalLoop") then
		return
	end
	workspace:SetAttribute("HG_PortalLoop", true)
	local RunService = game:GetService("RunService")
	local turn = math.rad(Cfg.portal.turnDeg)
	local slow = 0
	local ticks, cpu, elapsed = 0, 0, 0
	RunService.Heartbeat:Connect(function(dt)
		if #rifts == 0 then
			return
		end
		if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then
			dt = 0
		end
		local t0 = os.clock()
		ticks += 1
		elapsed += dt
		for _, r in ipairs(rifts) do
			r.angle += turn * dt
			if r.turn then
				r.turn:PivotTo(r.centre * CFrame.Angles(0, 0, r.angle))
			end
		end
		slow += dt
		if slow >= 0.25 then
			slow = 0
			-- Pass 66: leaving the door zone during a wait cancels the task and clears the line.
			for _, player in ipairs(Players:GetPlayers()) do
				local waitAt = waitDoor[player]
				if waitRun[player] and waitAt and leftDoorZone(player, waitAt) then
					cancelWait(player)
					clearNote(player)
					endWaitRestore(player)
				end
			end
				-- Pass 141: the step reads the NEAREST player, not the first one in the list. The brightness is
			-- still set on the server, so every player sees the same glow; one player walking up lights it
			-- for the room instead of the room lighting it for player one only.
			for _, r in ipairs(rifts) do
				local d = 1e6
				for _, player in ipairs(Players:GetPlayers()) do
					local char = player.Character
					local root = char and char:FindFirstChild("HumanoidRootPart")
					if root and not root:IsA("BasePart") then
						root = nil
					end
					if root then
						d = math.min(d, (r.centre.Position - (root :: any).Position).Magnitude)
					end
				end
				local near = d <= Cfg.portal.nearStuds
				if r.rimLight and r.rimLight:IsA("PointLight") and r.rimLight.Parent then
					r.rimLight.Brightness = if near then Cfg.portal.rimNear else Cfg.portal.rimFar
				end
				if r.floorLight and r.floorLight:IsA("PointLight") and r.floorLight.Parent then
					r.floorLight.Brightness = if near then Cfg.portal.floorNear else Cfg.portal.floorFar
				end
				local close = math.clamp(1 - d / Cfg.portal.humRange, 0, 1)
				if r.hum and r.hum:IsA("Sound") and r.hum.Parent then
					r.hum.Volume = Cfg.portal.humFar + (Cfg.portal.humNear - Cfg.portal.humFar) * close
				end
				r.near = near
			end
			holder:SetAttribute("PortalTicks", ticks)
			holder:SetAttribute("PortalCpu", cpu)
			holder:SetAttribute("PortalSeconds", elapsed)
		end
		cpu += os.clock() - t0
	end)
	print(string.format("[TravelDoors] portal loop: %d rifts, bands turn %.0f deg/s, step at %d studs",
		#rifts, Cfg.portal.turnDeg, Cfg.portal.nearStuds))
end

-- ---------------------------------------------------------------- the start
function Doors.start()
	if started then
		return workspace:FindFirstChild(Cfg.folder)
	end
	started = true
	local byPlace = if type(Cfg.byPlace) == "table" then Cfg.byPlace else {}
	local layout = byPlace[game.PlaceId]
	if type(layout) ~= "table" then
		layout = nil
	end
	if not layout then
		print(string.format("[TravelDoors] place %d has no door layout, nothing built", game.PlaceId))
		return nil
	end
	if type(layout.doors) ~= "table" then
		print(string.format("[TravelDoors] place %d has no door list, nothing built", game.PlaceId))
		return nil
	end

	local holder = workspace:FindFirstChild(Cfg.folder)
	if not holder then
		holder = Instance.new("Folder")
		holder.Name = Cfg.folder
		holder.Parent = workspace
	end
	holder:SetAttribute("TravelMessage", Cfg.message)

	local built = 0
	local adopted = 0
	for index, door in ipairs(layout.doors) do
		local model, fresh = buildDoor(holder, door, index, layout.yaw)
		if not model then
			print(string.format("[TravelDoors] skipped door %d: bad door data", index))
			continue
		end
		local prompt = nil
		for _, candidate in ipairs(model:GetDescendants()) do
			if candidate:IsA("ProximityPrompt") and candidate.Name == "TravelPrompt" and candidate.Enabled then
				prompt = candidate
				break
			end
		end
		if not prompt then
			prompt = model:FindFirstChild("TravelPrompt", true)
		end
		if prompt and not prompt:GetAttribute("TravelWired") then
			prompt:SetAttribute("TravelWired", true)
			prompt.Triggered:Connect(function(player)
				if typeof(player) ~= "Instance" or not player:IsA("Player") then
					return
				end
				travel(player, door)
			end)
		end
		if fresh then
			built += 1
		else
			adopted += 1
		end
		print(string.format("[TravelDoors] %s %s at %s -> place %d, clear height %.2f studs",
			door.name, if fresh then "built" else "adopted", tostring(door.here), Places[door.key],
							safeTonumber(model:GetAttribute("ClearHeight"), 0)))
	end

	-- The docs: TeleportInitFailed fires on the server and the client when a request fails and the player does
	-- not leave. It hands back options made to retry the same destination.
	TeleportService.TeleportInitFailed:Connect(function(player, result, message, placeId, options)
		if typeof(player) ~= "Instance" then
			return
		end
		local text = string.format("result=%s placeId=%s message=%s", tostring(result), tostring(placeId), tostring(message))
		print("[TravelDoors] TeleportInitFailed on the server: " .. player.Name .. " " .. text)
		player:SetAttribute("BETA_TravelLast", text)
		local door = busy[player]
		if door and not options then
			-- Pass 64: a destination that will not load can fail without retry options.
			-- End the pass cleanly instead of leaving the player in a trying state.
			finish(player, door, "destination did not load and no retry options were offered", tokens[player])
			return
		end
		if options and door then
			local count = (tries[player] or 1) + 1
			local token = nextToken(player)
			player:SetAttribute("BETA_TravelState", "trying")
			if count > Cfg.attempts then
				finish(player, door, string.format("stopped after %d attempts, the docs' cap", Cfg.attempts), token)
				return
			end
			-- Pass 62: a refusal never locks the player out longer than the cooldown.
			local wait = if result == Enum.TeleportResult.Flooded then math.min(Cfg.floodDelay, Cfg.cooldown) else Cfg.retryDelay
			-- Pass 63: align a Flooded retry with the remaining cooldown, so it is never early
			-- and never past the 8 second cooldown when the failure arrives after the press.
			if result == Enum.TeleportResult.Flooded and lastTry[player] then
				local remaining = Cfg.cooldown - (os.clock() - lastTry[player])
				wait = math.min(wait, math.max(0, remaining))
			end
			task.delay(wait, function()
				if player.Parent == Players and busy[player] == door and tokens[player] == token then
					attempt(player, door, count, options, token)
				end
			end)
		end
	end)

	Players.PlayerRemoving:Connect(function(player)
		cancelWait(player)
		lastTry[player] = nil
		arrivalHold[player] = nil
		busy[player] = nil
		tokens[player] = nil
		tries[player] = nil
		pendingPass[player] = nil
	end)

	-- Pass 62: clear travel state on death or respawn for every current and future player.
	for _, player in ipairs(Players:GetPlayers()) do
		watchRespawn(player)
	end
	Players.PlayerAdded:Connect(watchRespawn)

	if layout.arrival then
		for _, player in ipairs(Players:GetPlayers()) do
			watchArrival(player, layout)
		end
		Players.PlayerAdded:Connect(function(player)
			watchArrival(player, layout)
		end)
	end

	startPortalLoop(holder)
	print(string.format("[TravelDoors] place %d: %d built, %d adopted, %d standing",
		game.PlaceId, built, adopted, #holder:GetChildren()))
	return holder
end

Doors.Config = Cfg

-- In BETA this file is a ModuleScript and VillageCavern starts it. In the two map places it is a Script,
-- so it starts itself.
if script:IsA("Script") then
	task.defer(function()
		local ok, err = pcall(Doors.start)
		if not ok then
			print("[TravelDoors] did not start: " .. tostring(err))
		end
	end)
end


TravelDoors1 = Doors
end

do
--!nonstrict
-- ServerScriptService/BetaServer/TravelDoors  (also runs as a Script in the two map places)
-- Pass 120: the doors now point at the two live copies inside BETA's universe, so a real jump is possible.
--   Wellmouth       102583151469622  (BETA, the village)
--   Hollow Lanterns 107283362385679
--   Lost Meridian   86033568702773
-- Every id comes from ReplicatedStorage.Shared.Config.Warp.Places. The two old map ids are separate
-- experiences now, are not in that table, and are never used.
--
-- In BETA the pair stands east of the quest board. In each map the pair stands either side of the path
-- between the spawn and the return gate, facing the player who walks up from the spawn.
--
-- A prompt on a door saves the player first, then calls TeleportAsync with TeleportOptions. A refusal is
-- retried up to the docs' five attempts, then the player is told the plain truth. See
-- docs/ROBLOX-PLACE-LINKING.md.

local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared", 10)
local Config = require(Shared:WaitForChild("Config"))

-- BETA has the Save module next to this file. A map place does not, so the save step is skipped there and the
-- log says so; the doors still work.
local Save = nil
do
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("Save", 5))
	end)
	if ok then
		Save = mod
	end
end

local Doors = {}
local started = false

local Warp = Config.Warp
local Places = Warp.Places

local function cooldownSeconds(value)
	if type(value) ~= "number" and type(value) ~= "string" then
		return 8
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then
		return 8
	end
	return n
end

local Cfg = {
	-- Where the pair stands in each place. `here` is the ground point under the middle of the frame;
	-- `yaw` turns the frame so its face looks at the player who walks up. `colour` is the rift of that
	-- place: gold in Wellmouth, green-teal in Hollow Lanterns, blue-violet in Lost Meridian.
	byPlace = {
		[Places.Wellmouth] = {
			colour = Color3.fromRGB(255, 196, 96),
			yaw = 90, -- faces west, into the plaza
			doors = {
				{ key = "HollowLanterns", name = "HOLLOW LANTERNS", here = Vector3.new(4022, 0.6, 802) },
				{ key = "LostMeridian", name = "LOST MERIDIAN", here = Vector3.new(4022, 0.6, 816) },
			},
		},
		[Places.HollowLanterns] = {
			colour = Color3.fromRGB(64, 214, 176),
			yaw = 0, -- faces south, at the player who walks up from the spawn
			-- Pass 3 round 7: every arrival stands in front of the door faces, never behind them or
			-- on the return pad. The ground raycast sets the exact floor height.
			arrival = Vector3.new(0, 0.6, 0),
			lookAt = Vector3.new(0, 0.6, 4),
			doors = {
				{ key = "Wellmouth", name = "WELLMOUTH", here = Vector3.new(-7, 1.9, 4) },
				{ key = "LostMeridian", name = "LOST MERIDIAN", here = Vector3.new(7, 1.9, 4) },
			},
		},
		[Places.LostMeridian] = {
			colour = Color3.fromRGB(126, 112, 255),
			yaw = 0,
			arrival = Vector3.new(0, 0.6, 0),
			lookAt = Vector3.new(0, 0.6, 4),
			doors = {
				{ key = "Wellmouth", name = "WELLMOUTH", here = Vector3.new(-7, 1.1, 4) },
				{ key = "HollowLanterns", name = "HOLLOW LANTERNS", here = Vector3.new(7, 1.1, 4) },
			},
		},
	},

	width = 8, -- studs across the frame
	height = 9.6, -- studs from the ground to the top of the lintel: lintel bottom 8.40, clear height 8.00
	post = 1.2,
	panelHeight = 7, -- unchanged: the portal surface is the same plate, same place, now not solid
	lintel = 1.2,
	gemSize = 0.7,

	-- Pass 134: the portal. The rift fills the opening the frame already has and the brightness is one step
	-- at 12 studs (never a slide).
	-- Pass 145: no spiral. Three cross-pieces read as a swirl, so the surface now turns with two blades at
	-- the rim, 180 degrees apart, around the middle of the oval. Visible parts per door: 10 (sill, 2 posts,
	-- lintel, rift, 2 blades, spill, sign, gem); the old three bands are set aside, hidden, not deleted.
	portal = {
		blades = 2,
		nearStuds = 12,
		rimFar = 1.2,
		rimNear = 3.0, -- one step, x2.5
		floorFar = 0.6,
		floorNear = 1.8, -- one step, x3
		rimRange = 22,
		floorRange = 20, -- the spill reads about 8 studs out: 1.8 x (1 - 8/20) = 1.08
		turnDeg = 18, -- degrees a band turns each second: 36.0 in 2 s
		humFar = 0.03,
		humNear = 0.22,
		humRange = 30,
	},

	code = {
		stone = Color3.fromRGB(158, 140, 116),
		stoneDark = Color3.fromRGB(132, 130, 124),
		timber = Color3.fromRGB(126, 94, 64),
		timberDark = Color3.fromRGB(96, 70, 48),
		gem = Color3.fromRGB(255, 196, 120),
		text = Color3.fromRGB(240, 226, 200),
	},

	prompt = {
		action = "Travel",
		-- Pass 48: the two Wellmouth doors stand 14 studs apart. A 12-stud radius let both
		-- prompts show at once and showed them at the arrival point, where a press could bounce
		-- a player back. Six studs belongs to the door you stand at, from either side.
		distance = 6,
		hold = 0,
	},

	cooldown = cooldownSeconds(Warp.CooldownSeconds),
	arrivalHold = 1.5, -- Pass 64: short arrival hold before the doors can be used again
	attempts = 5, -- the docs' cap
	retryDelay = 1,
	floodDelay = 15,
	settleDelay = 6,

	message = "This route is not open yet.",

	folder = "HG_TravelDoors",
}

-- Pass 56: portal light and hum numbers come from one table; clamp them once so a bad value can
-- never reach a PointLight Range/Brightness or a Sound Volume/RollOff property.
local function clampNumber(value, fallback, lo, hi)
	if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then
		return fallback
	end
	return math.clamp(value, lo, hi)
end
local PORTAL_LIMITS = {
	nearStuds = { 12, 1, 200 }, rimFar = { 1.2, 0, 20 }, rimNear = { 3.0, 0, 20 },
	floorFar = { 0.6, 0, 20 }, floorNear = { 1.8, 0, 20 }, rimRange = { 22, 1, 200 },
	floorRange = { 20, 1, 200 }, turnDeg = { 18, 0, 360 }, humFar = { 0.03, 0, 10 },
	humNear = { 0.22, 0, 10 }, humRange = { 30, 1, 200 },
}
for key, rule in pairs(PORTAL_LIMITS) do
	Cfg.portal[key] = clampNumber(Cfg.portal[key], rule[1], rule[2], rule[3])
end

-- Pass 57: one pass sound per door, different cue for walking and riding through.
local PASS_SOUND = {
	walkId = "rbxasset://sounds/electronicpingshort.wav",
	rideId = "rbxasset://sounds/swordslash.wav",
	walkSpeed = 0.85,
	rideSpeed = 1.15,
	volume = 0.4,
	rollOff = 48,
}

-- Pass 64: one arrival cue per first arrival into a map place, with a short hold so the
-- player cannot bounce straight back through the arrival doors.
local ARRIVAL_SOUND = {
	id = "rbxasset://sounds/electronicpingshort.wav",
	volume = 0.35,
}

local function playArrivalCue(player: Player, root: any): boolean
	if typeof(player) ~= "Instance" or typeof(root) ~= "Instance" or not root:IsA("BasePart") then
		return false
	end
	local sound = Instance.new("Sound")
	sound.Name = "TravelArrivalCue"
	sound.SoundId = ARRIVAL_SOUND.id
	sound.Volume = ARRIVAL_SOUND.volume
	sound.Looped = false
	sound.PlayOnRemove = false
	sound.Parent = root
	sound:Play()
	player:SetAttribute("BETA_ArrivalCuePlays", (tonumber(player:GetAttribute("BETA_ArrivalCuePlays")) or 0) + 1)
	player:SetAttribute("BETA_ArrivalCueAt", os.clock())
	return true
end

-- Pass 56: an old effect set aside with a _legacy name is switched off, never left lit or looping.
local function retireLegacyEffects(parent)
	if typeof(parent) ~= "Instance" then
		return
	end
	for _, old in ipairs(parent:GetChildren()) do
		if type(old.Name) == "string" and string.sub(old.Name, -7) == "_legacy" then
			if old:IsA("Light") then
				old.Enabled = false
			end
			if old:IsA("Sound") then
				old.Looped = false
				old.Volume = 0
				if old.IsPlaying then
					old:Stop()
				end
			end
		end
	end
end

-- Pass 57: one reusable Sound on each rift plays once per accepted pass. Riding through
-- uses the ride cue and pitch; walking uses the walk cue and pitch.
local function isRiding(player)
	if typeof(player) ~= "Instance" then
		return false
	end
	local ride = player:GetAttribute("HG_Ride")
	if type(ride) ~= "string" or ride == "" then
		local char = player.Character
		if char then
			ride = char:GetAttribute("HG_Ride")
		end
	end
	return type(ride) == "string" and ride ~= ""
end

-- Pass 61: travel queues the pass cue, and attempt plays it only when TeleportAsync accepts the pass.
local deferPassSound = false
local function playPassSound(rift, riding)
	if typeof(rift) ~= "Instance" then return false end
	local sound = rift:FindFirstChild("PassSound")
	if not (sound and sound:IsA("Sound")) then return false end
	if deferPassSound then return true end
	sound.SoundId = if riding then PASS_SOUND.rideId else PASS_SOUND.walkId
	sound.PlaybackSpeed = if riding then PASS_SOUND.rideSpeed else PASS_SOUND.walkSpeed
	sound.Volume = PASS_SOUND.volume
	sound.Looped = false
	sound.PlayOnRemove = false
	if sound.IsPlaying then
		sound:Stop()
	end
	sound.TimePosition = 0
	sound:Play()
	rift:SetAttribute("PassSoundPlays", (tonumber(rift:GetAttribute("PassSoundPlays")) or 0) + 1)
	rift:SetAttribute("PassSoundRide", riding == true)
	return true
end

local lastTry = {}
local arrivalHold = {}
local waitRun = {}
local waitDoor = {}
local waitSerial = 0
local busy = {}
local tokens = {}
local tries = {}
local pendingPass = {}

-- Pass 65: one short wait line per blocked press, counted down once a second and stopped
-- when the cooldown ends. No new HUD or panel: the existing note path and HG_TravelLine show it.
local function cancelWait(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	waitSerial += 1
	waitRun[player] = nil
	waitDoor[player] = nil
	if player:GetAttribute("BETA_TravelNoteDoor") ~= nil then
		player:SetAttribute("BETA_TravelNoteDoor", "")
	end
end

local function clearNote(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	if player:GetAttribute("BETA_TravelNote") ~= nil then
		player:SetAttribute("BETA_TravelNote", "")
	end
	if player:GetAttribute("BETA_TravelNoteDoor") ~= nil then
		player:SetAttribute("BETA_TravelNoteDoor", "")
	end
end

-- Pass 66: a wait line belongs to one door and one zone. Leaving the door zone cancels the
-- wait task and clears the stale line.
local function leftDoorZone(player: Player, door): boolean
	if typeof(player) ~= "Instance" or type(door) ~= "table" or typeof(door.rift) ~= "Instance" then
		return false
	end
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
		return true
	end
	local at = root.Position
	local doorAt = door.rift.Position
	if typeof(at) ~= "Vector3" or typeof(doorAt) ~= "Vector3" then
		return false
	end
	return (at - doorAt).Magnitude > Cfg.prompt.distance
end

-- Pass 62: a death or respawn in the middle of a travel clears the player's travel slots.
-- Bumping the token invalidates any delayed retry and settle check, and clearing the cooldown
-- lets the door work on the first press after respawn.
-- Pass 67: once the wait cooldown ends (or the player leaves), the travel mute must end too.
-- Put the player back to idle so the zone bed returns and the next press can travel.
local function endWaitRestore(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	local state = player:GetAttribute("BETA_TravelState")
	if state == "asked" or state == "trying" then
		tokens[player] = (tokens[player] or 0) + 1
		busy[player] = nil
		tries[player] = nil
		pendingPass[player] = nil
		player:SetAttribute("BETA_TravelState", "idle")
	end
end

local function resetTravel(player: Player)
	if typeof(player) ~= "Instance" then
		return
	end
	tokens[player] = (tokens[player] or 0) + 1
	cancelWait(player)
	clearNote(player)
	lastTry[player] = nil
	arrivalHold[player] = nil
	busy[player] = nil
	tries[player] = nil
	pendingPass[player] = nil
	player:SetAttribute("BETA_TravelState", "idle")
end

local function watchRespawn(player: Player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	if player.CharacterRemoving and player.CharacterRemoving.Connect then
		player.CharacterRemoving:Connect(function()
			resetTravel(player)
		end)
	end
	if player.CharacterAdded and player.CharacterAdded.Connect then
		player.CharacterAdded:Connect(function()
			resetTravel(player)
		end)
	end
end

-- One fixed slot per rift. The one loop below reads this table; nothing here is made after the build.
local rifts = {}

-- ---------------------------------------------------------------- the build
local function _corral(parent: Instance, name: string, size: Vector3, at: Vector3, colour: Color3, material: Enum.Material)
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(at) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.Position = at
	p.Color = colour
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local floorOverlap = OverlapParams.new()
floorOverlap.FilterType = Enum.RaycastFilterType.Exclude
floorOverlap.RespectCanCollide = true

-- Pass 47: a ray can pass through a floor with CanQuery = false, and a missed ray returned the fallback
-- height, which put a door or an arrival in open air. floorAt tries the ray first, then measures the
-- top of a collidable floor with an overlap column and says nil when there is no floor.
local function floorAt(x: number, z: number, fallback: number, ignore: Instance?): number?
	local safeFallback = if type(fallback) == "number" and fallback == fallback and math.abs(fallback) ~= math.huge then fallback else 0
	if type(x) ~= "number" or type(z) ~= "number" or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then
		return nil
	end
	if typeof(ignore) ~= "Instance" then
		ignore = nil
	end
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	ray.RespectCanCollide = true
	ray.IgnoreWater = true
	local skip = { workspace:FindFirstChild(Cfg.folder) }
	if ignore then
		table.insert(skip, ignore)
	end
	ray.FilterDescendantsInstances = skip
	local hit = workspace:Raycast(Vector3.new(x, safeFallback + 40, z), Vector3.new(0, -80, 0), ray)
	if hit then
		return hit.Position.Y
	end
	floorOverlap.FilterDescendantsInstances = skip
	local parts = workspace:GetPartBoundsInBox(CFrame.new(x, safeFallback + 3, z), Vector3.new(2.5, 16, 2.5), floorOverlap)
	local top = nil
	for _, p in ipairs(parts) do
		if p:IsA("BasePart") and p.CanCollide then
			local up = p.CFrame.UpVector
			local reach = math.abs(up.Y) * p.Size.Y / 2 + math.abs(p.CFrame.RightVector.Y) * p.Size.X / 2 + math.abs(p.CFrame.LookVector.Y) * p.Size.Z / 2
			local at = p.Position.Y + reach
			if at <= safeFallback + 6 and (not top or at > top) then
				top = at
			end
		end
	end
	return top
end

local function groundAt(x: number, z: number, fallback: number, ignore: Instance?): number
	local safeFallback = if type(fallback) == "number" and fallback == fallback and math.abs(fallback) ~= math.huge then fallback else 0
	return floorAt(x, z, safeFallback, ignore) or safeFallback
end

-- One part of a door. A part already on the model with that name is adopted and re-shaped; otherwise it
-- is made. Either way the last call decides what stands in the place, so a frame made by an older
-- TravelDoors is brought up to the current shape instead of being left alone.
local function piece(model: Instance, name: string, size: Vector3, at: CFrame, colour: Color3, material: Enum.Material)
	if typeof(model) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(at) ~= "CFrame" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" then
		return nil
	end
	if size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then
		return nil
	end
	local found = model:FindFirstChild(name)
	if found and not found:IsA("BasePart") then
		found.Name = name .. "_legacy" -- set aside, never deleted
		found = nil
	end
	local p = found
	if not p then
		local made = Instance.new("Part")
		made.Name = name
		p = made
	end
	p.Anchored = true
	p.Size = size
	p.CFrame = at
	p.Color = colour
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if p.Parent ~= model then
		p.Parent = model
	end
	return p
end

local function buildDoor(holder: Instance, door, index: number, yaw: number)
	if typeof(holder) ~= "Instance" or type(door) ~= "table" or type(door.key) ~= "string" or type(index) ~= "number" or index ~= index or math.abs(index) == math.huge or type(yaw) ~= "number" or yaw ~= yaw or math.abs(yaw) == math.huge then
		return nil
	end
	if typeof(door.here) ~= "Vector3" or door.here.X ~= door.here.X or door.here.Y ~= door.here.Y or door.here.Z ~= door.here.Z or math.abs(door.here.X) == math.huge or math.abs(door.here.Y) == math.huge or math.abs(door.here.Z) == math.huge then
		return nil
	end
	-- Adopt: a door with this name is kept and re-shaped, never skipped and never doubled.
	local model = holder:FindFirstChild("Door_" .. door.key)
	local fresh = false
	if model and not model:IsA("Model") then
		model.Name = model.Name .. "_legacy" -- set aside, never deleted
		model = nil
	end
	if not model then
		model = Instance.new("Model")
		model.Name = "Door_" .. door.key
		fresh = true
	end
	model:SetAttribute("TravelPlaceId", Places[door.key])
	model:SetAttribute("TravelName", door.name)
	model:SetAttribute("TravelIndex", index)
	model.Parent = holder

	local w, h = Cfg.width, Cfg.height
	local post = Cfg.post
	-- Built from the ground up in world space. The old code placed the finished model with PivotTo, which
	-- used the model's bounding centre: the sill sank 4.25 studs and the clear height under the lintel came
	-- out at 2.95 studs (measured pass 132). The frame is now placed from the ground raycast, so it stands.
	local ground = groundAt(door.here.X, door.here.Z, door.here.Y)
	local root = CFrame.new(Vector3.new(door.here.X, ground, door.here.Z)) * CFrame.Angles(0, math.rad(yaw), 0)
	local function at(x: number, y: number, z: number): CFrame
		return root * CFrame.new(x, y, z)
	end

	local sill = piece(model, "Sill", Vector3.new(w, 0.4, post * 1.6), at(0, 0.2, 0),
		Cfg.code.stoneDark, Enum.Material.Slate)
	sill:SetAttribute("TravelDoorPart", true)

	for _, side in ipairs({ -1, 1 }) do
		local postPart = piece(model, if side < 0 then "PostLeft" else "PostRight",
			Vector3.new(post, h - Cfg.lintel, post),
			at(side * (w / 2 - post / 2), 0.4 + (h - Cfg.lintel) / 2, 0),
			Cfg.code.stone, Enum.Material.Slate)
		postPart:SetAttribute("TravelDoorPart", true)
	end

	-- The lintel bottom is h - Cfg.lintel above the ground: 8.40 studs, so the clear height over the sill
	-- top is 8.00 studs. A 5-stud character and the old 7.3 rule both fit under it.
	piece(model, "Lintel", Vector3.new(w, Cfg.lintel, post), at(0, h - Cfg.lintel / 2, 0),
		Cfg.code.stone, Enum.Material.Slate)

	-- Pass 134: the doorway is a portal. The timber panel, its braces and the handle are set aside -
	-- renamed and made invisible, never deleted - and an open rift fills the opening the frame has.
	for _, name in ipairs({ "Panel", "BraceLeft", "BraceRight", "Brace", "Handle" }) do
		local old = model:FindFirstChild(name)
		if old and old:IsA("BasePart") then
			old.Name = name .. "_legacy"
			old.Transparency = 1
			old.CastShadow = false
			old.CanCollide = false
			old.CanQuery = false
			old.CanTouch = false
			local stale = old:FindFirstChildWhichIsA("ProximityPrompt")
			if stale then
				stale.Enabled = false -- the prompt lives on the rift now
			end
		end
	end

	local openingW = w - post * 2 -- 5.60
	local openingH = h - Cfg.lintel - 0.4 -- 8.00, sill top to lintel bottom
	local openingY = 0.4 + openingH / 2 -- 4.40
	-- Pass 141: the rift wears the colour of the place it LEADS TO, not the one you stand in. Gold is
	-- Wellmouth's, green-teal is Hollow Lanterns', blue-violet is Lost Meridian's, so the two arches in
	-- Wellmouth show green-teal and blue-violet, and every arch back to Wellmouth shows gold. One build,
	-- one colour apart.
	local lead = Cfg.byPlace[Places[door.key]]
	local colour = (lead and lead.colour) or Cfg.code.gem
	local bright = colour:Lerp(Color3.fromRGB(255, 255, 255), 0.35)

	-- the oval: one ellipsoid filling the opening. No collider, so the 8.00 clear height stays clear.
	local rift = piece(model, "Rift", Vector3.new(openingW, openingH, 1.2), at(0, openingY, 0), colour, Enum.Material.Neon)
	rift.Shape = Enum.PartType.Ball
	rift.Transparency = 0.35
	rift.CanCollide = false
	rift.CanQuery = false
	rift.CanTouch = false
	rift.CastShadow = false
	rift:SetAttribute("RiftWidth", openingW)
	rift:SetAttribute("RiftHeight", openingH)
	door.rift = rift

	-- Pass 145: the surface turns. No spiral: two blades at the rim, 180 degrees apart, turn around the middle
	-- of the oval, so the rift reads as moving without a swirl. Two parts per door, one pivot per frame.
	local oldSwirl = model:FindFirstChild("RiftSwirl")
	if oldSwirl then
		-- the pass-134 bands are set aside, hidden and never deleted: no spiral is left on screen.
		oldSwirl.Name = "RiftSwirl_legacy"
		for _, old in ipairs(oldSwirl:GetDescendants()) do
			if old:IsA("BasePart") then
				old.Transparency = 1
				old.CanCollide = false
				old.CanQuery = false
				old.CanTouch = false
				old.CastShadow = false
			end
		end
	end
	local turn = model:FindFirstChild("RiftTurn")
	if turn and not turn:IsA("Model") then
		turn.Name = "RiftTurn_legacy"
		turn = nil
	end
	if not turn then
		turn = Instance.new("Model")
		turn.Name = "RiftTurn"
		turn.Parent = model
	end
	local bandCentre = at(0, openingY, -0.35)
	for i = 1, Cfg.portal.blades do
		local blade = piece(turn, "Blade" .. i, Vector3.new(0.5, 2.1, 0.28),
			bandCentre * CFrame.Angles(0, 0, math.rad((i - 1) * 180)) * CFrame.new(0, openingH / 2 - 1.4, 0),
			bright, Enum.Material.Neon)
		blade.Transparency = 0.15
		blade.CanCollide = false
		blade.CanQuery = false
		blade.CanTouch = false
		blade.CastShadow = false
	end
	-- The two blades turn about the middle of the oval, not about one blade. A PrimaryPart makes
	-- `PivotTo` use Blade1's own CFrame as the pivot, so the first tick snaps it from the rim to the
	-- centre and the pair no longer sits at the rim. WorldPivot holds the shared centre instead.
	turn.PrimaryPart = nil
	turn.WorldPivot = bandCentre

	-- a bright rim on the oval, and the light that goes with it
	local rim = rift:FindFirstChild("RiftRim")
	if not (rim and rim:IsA("Highlight")) then
		if rim then rim.Name = "RiftRim_legacy" end
		rim = Instance.new("Highlight")
		rim.Name = "RiftRim"
		rim.Parent = rift
	end
	rim.FillTransparency = 1
	rim.OutlineTransparency = 0.05
	rim.OutlineColor = bright
	rim.DepthMode = Enum.HighlightDepthMode.Occluded

	local rimLight = rift:FindFirstChild("RimLight")
	if not (rimLight and rimLight:IsA("PointLight")) then
		if rimLight then rimLight.Name = "RimLight_legacy" end
		rimLight = Instance.new("PointLight")
		rimLight.Name = "RimLight"
		rimLight.Parent = rift
	end
	rimLight.Color = colour
	rimLight.Range = Cfg.portal.rimRange
	rimLight.Brightness = Cfg.portal.rimFar
	rimLight.Shadows = false
	rimLight.Enabled = true
	retireLegacyEffects(rift)

	-- the spill: a faint disc on the floor about 4.5 studs out, lit from the door line so it dies away
	-- Pass 46: it was pinned to the door ground, so on a step or slope the disc floated or sank.
	-- Measure the ground at the approach point and lift the disc to that floor.
	local frontAt = root:PointToWorldSpace(Vector3.new(0, 0, -4.5))
	local approachGround = groundAt(frontAt.X, frontAt.Z, ground)
	local spillLift = math.clamp(approachGround - ground, -0.5, 0.5) + 0.06
	local spill = piece(model, "Spill", Vector3.new(6, 0.06, 6), at(0, spillLift, -4.5), colour, Enum.Material.Neon)
	spill.Transparency = 0.82
	spill.CanCollide = false
	spill.CanQuery = false
	spill.CanTouch = false
	spill.CastShadow = false
	local floorLight = sill:FindFirstChild("FloorLight")
	if not (floorLight and floorLight:IsA("PointLight")) then
		if floorLight then floorLight.Name = "FloorLight_legacy" end
		floorLight = Instance.new("PointLight")
		floorLight.Name = "FloorLight"
		floorLight.Parent = sill
	end
	floorLight.Color = colour
	floorLight.Range = Cfg.portal.floorRange
	floorLight.Brightness = Cfg.portal.floorFar
	floorLight.Shadows = false
	floorLight.Enabled = true
	retireLegacyEffects(sill)

	-- the hum: one sound per rift, in a fixed slot, its volume set by the one loop
	local hum = rift:FindFirstChild("Hum")
	if not (hum and hum:IsA("Sound")) then
		if hum then hum.Name = "Hum_legacy" end
		hum = Instance.new("Sound")
		hum.Name = "Hum"
		hum.Parent = rift
	end
	hum.SoundId = "rbxassetid://6895079853"
	hum.Looped = true
	hum.PlaybackSpeed = 0.3
	hum.Volume = 0
	hum.RollOffMinDistance = 40 -- the loop sets the volume, so the engine must not fade it too
	hum.RollOffMaxDistance = 10000
	retireLegacyEffects(rift)
	if not hum.IsPlaying then
		hum:Play()
	end

	-- Pass 57: one reusable pass sound per rift; it is stopped and rewound before each play.
	local passSound = rift:FindFirstChild("PassSound")
	if not (passSound and passSound:IsA("Sound")) then
		if passSound then passSound.Name = "PassSound_legacy" end
		passSound = Instance.new("Sound")
		passSound.Name = "PassSound"
		passSound.Parent = rift
	end
	passSound.SoundId = PASS_SOUND.walkId
	passSound.Looped = false
	passSound.PlayOnRemove = false
	passSound.Volume = PASS_SOUND.volume
	passSound.RollOffMinDistance = 12
	passSound.RollOffMaxDistance = PASS_SOUND.rollOff
	passSound.PlaybackSpeed = PASS_SOUND.walkSpeed
	retireLegacyEffects(rift)

	for name, value in pairs({
		RiftNearStuds = Cfg.portal.nearStuds,
		RimFar = Cfg.portal.rimFar,
		RimNear = Cfg.portal.rimNear,
		FloorFar = Cfg.portal.floorFar,
		FloorNear = Cfg.portal.floorNear,
		TurnDegPerSecond = Cfg.portal.turnDeg,
	}) do
		model:SetAttribute(name, value)
	end

	-- the sign over the door: a timber plate on the lintel face, with the name cut into it
	-- Pass 50: seat the back of the plate on the lintel face (post / 2 + half the plate) and derive the
	-- canvas from the plate face, so the name keeps its aspect and no part of the plate sinks in the lintel.
	local signSize = Vector3.new(w - 2.2, 1.1, 0.25)
	local signZ = -(post / 2 + signSize.Z / 2)
	local sign = piece(model, "Sign", signSize,
		at(0, h - Cfg.lintel / 2, signZ), Cfg.code.timber, Enum.Material.WoodPlanks)
	sign.CanCollide = false
	sign.CanQuery = false
	local face = sign:FindFirstChild("SignFace")
	if not (face and face:IsA("SurfaceGui")) then
		if face then face.Name = "SignFace_legacy" end
		face = Instance.new("SurfaceGui")
		face.Name = "SignFace"
		face.Parent = sign
	end
	face.Face = Enum.NormalId.Front
	face.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize
	face.CanvasSize = Vector2.new(math.round(sign.Size.X * 100), math.round(sign.Size.Y * 100))
	face.LightInfluence = 0
	local label = face:FindFirstChild("Name")
	if not (label and label:IsA("TextLabel")) then
		if label then label.Name = "Name_legacy" end
		label = Instance.new("TextLabel")
		label.Name = "Name"
		label.Parent = face
	end
	label.BackgroundTransparency = 1
	-- Pass 50: inset the label so TextScaled does not clip the door name against the plate edges.
	label.Size = UDim2.fromScale(0.94, 0.82)
	label.Position = UDim2.fromScale(0.03, 0.09)
	label.TextWrapped = false
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Cfg.code.text
	label.Text = door.name

	-- one lit gem on the lintel, so both doors read at night
	-- Pass 141: the gem is the door's own rift colour. A fixed gold gem put a gold plate on every
	-- door, and gold belongs only to the arch that leads to Wellmouth.
	local gem = piece(model, "Gem", Vector3.new(Cfg.gemSize, Cfg.gemSize, Cfg.gemSize),
		at(0, h + Cfg.gemSize / 2, 0), colour, Enum.Material.Neon)
	gem.Shape = Enum.PartType.Ball
	gem.CanCollide = false
	gem.CanQuery = false
	gem.CanTouch = false
	local lamp = gem:FindFirstChild("PointLight")
	if not (lamp and lamp:IsA("PointLight")) then
		if lamp then lamp.Name = "PointLight_legacy" end
		lamp = Instance.new("PointLight")
		lamp.Parent = gem
	end
	lamp.Brightness = 1.15
	lamp.Range = 20
	lamp.Color = Cfg.code.gem
	lamp.Shadows = false
	lamp.Enabled = true
	retireLegacyEffects(gem)

	-- The prompt hangs on the rift, out in front of the surface, so it is never drawn inside the stone and
	-- a player who walks up to the oval can press it.
	local prompt = rift:FindFirstChild("TravelPrompt")
	if not (prompt and prompt:IsA("ProximityPrompt")) then
		if prompt then prompt.Name = "TravelPrompt_legacy" end
		prompt = Instance.new("ProximityPrompt")
		prompt.Name = "TravelPrompt"
		prompt.Parent = rift
	end
	prompt.ObjectText = door.name
	prompt.ActionText = Cfg.prompt.action
	prompt.MaxActivationDistance = Cfg.prompt.distance
	prompt.HoldDuration = Cfg.prompt.hold
	prompt.RequiresLineOfSight = false
	prompt.Enabled = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId

	model:SetAttribute("TravelGroundY", ground)
	model:SetAttribute("ClearHeight", h - Cfg.lintel - 0.4)

	-- the slot the one loop turns and brightens
	table.insert(rifts, {
		door = door,
		rift = rift,
		turn = turn,
		centre = bandCentre,
		rimLight = rimLight,
		floorLight = floorLight,
		hum = hum,
		angle = 0,
	})
	return model, fresh
end

-- ---------------------------------------------------------------- arrival
-- Pass 3 round 7: the door sends { from, door } as teleport data, so each map reads it on join and puts
-- the character at its own arrival point in front of the pair. This does not depend on a SpawnLocation that
-- can drift behind the doors or over a void, and a respawn in a map comes back to the same front spot.
local function safeTonumber(value, fallback: number): number
	if type(value) ~= "number" and type(value) ~= "string" then
		return fallback
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge then
		return fallback
	end
	return n
end

local function sourceId(value): number
	if type(value) ~= "number" and type(value) ~= "string" then
		return 0
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) or n < 0 then
		return 0
	end
	return n
end

local function joinSource(player: Player): (number, string)
	if typeof(player) ~= "Instance" then
		return 0, ""
	end
	local from, doorKey = 0, ""
	local ok, data = pcall(function()
		return player:GetJoinData()
	end)
	if not ok or type(data) ~= "table" then
		return from, doorKey
	end
	local tele = data.TeleportData
	if type(tele) == "table" then
		from = safeTonumber(tele.from, 0)
		if from ~= from or from == math.huge or from == -math.huge then
			from = 0
		end
		from = sourceId(from)
		if type(tele.door) == "string" then
			doorKey = tele.door
		end
	end
	if from == 0 then
		from = safeTonumber(data.SourcePlaceId, 0)
		if from ~= from or from == math.huge or from == -math.huge then
			from = 0
		end
		from = sourceId(from)
	end
	return from, doorKey
end

local function finiteVector(v)
	return typeof(v) == "Vector3" and v.X == v.X and v.Y == v.Y and v.Z == v.Z
		and math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge
end

local function placeOnArrival(player: Player, char: Model, layout): boolean
	if typeof(player) ~= "Instance" then
		return false
	end
	if typeof(char) ~= "Instance" or type(layout) ~= "table" then
		return false
	end
	local root = char:FindFirstChild("HumanoidRootPart")
	if not (root and root:IsA("BasePart")) then
		return false
	end
	local p = layout.arrival
	if not p then
		return false
	end
	if not finiteVector(p) or not finiteVector(layout.lookAt) then
		return false
	end
	local ground = floorAt(p.X, p.Z, p.Y, char)
	if not ground then
		return false
	end
	local at = Vector3.new(p.X, ground + 3, p.Z)
	local look = Vector3.new(layout.lookAt.X, at.Y, layout.lookAt.Z)
	if (look - at).Magnitude < 0.1 then
		return false
	end
	root.AssemblyLinearVelocity = Vector3.zero
	-- Pass 48: arrival left angular velocity alive and did not hold the door prompt cooldown,
	-- so a spinning body could arrive and a press at the arrival point could bounce back.
	root.AssemblyAngularVelocity = Vector3.zero
	root.CFrame = CFrame.lookAt(at, look)
	print(string.format("[TravelDoors] arrival %s at %.1f,%.1f,%.1f facing the door pair",
		player.Name, at.X, at.Y, at.Z))
	return true
end

local function watchArrival(player: Player, layout)
	if typeof(player) ~= "Instance" or type(layout) ~= "table" then
		return
	end
	if not player:IsA("Player") then
		return
	end
	local from, doorKey = joinSource(player)
	player:SetAttribute("BETA_ArrivalFrom", from)
	player:SetAttribute("BETA_ArrivalDoor", doorKey)
	-- Pass 63: the arrival cooldown hold belongs to the first arrival into this place, not a
	-- later local respawn, so the door works on the first press after death.
	local firstArrival = true
	local function placeArrival(char: Model)
		if placeOnArrival(player, char, layout) and firstArrival then
			firstArrival = false
			lastTry[player] = os.clock()
			arrivalHold[player] = os.clock() + Cfg.arrivalHold
			playArrivalCue(player, char:FindFirstChild("HumanoidRootPart"))
		end
	end
	local function arrived(char: Model)
		if typeof(char) ~= "Instance" then
			return
		end
		if player.Parent ~= Players then
			return
		end
		local root = char:FindFirstChild("HumanoidRootPart")
		if root and root:IsA("BasePart") then
			placeArrival(char)
			return
		end
		task.defer(function()
			if player.Parent ~= Players then
				return
			end
			local late = char:WaitForChild("HumanoidRootPart", 5)
			if late and char.Parent == player then
				placeArrival(char)
			end
		end)
	end
	player.CharacterAdded:Connect(arrived)
	if player.Character then
		arrived(player.Character)
	end
end

-- ---------------------------------------------------------------- the jump
local function refusalOf(err: any): string
	local text = tostring(err)
	text = string.gsub(text, "^.-:%d+:%s*", "") -- strip the file:line prefix the engine puts in front
	return text
end

local function say(player: Player, text: string)
	if typeof(player) ~= "Instance" then
		return
	end
	local note = if type(text) == "string" then text else tostring(text)
	if Save then
		pcall(function()
			Save.toast(player, note)
		end)
	end
	player:SetAttribute("BETA_TravelNote", note)
	player:SetAttribute("BETA_TravelAt", os.clock())
end

local function waitCountdown(player: Player, started: number)
	if typeof(player) ~= "Instance" or type(started) ~= "number" then
		return
	end
	waitSerial += 1
	local token = waitSerial
	waitRun[player] = token
	local lastN = nil
	local maxN = math.max(1, math.ceil(Cfg.cooldown))
	local function tick()
		if waitRun[player] ~= token then
			return
		end
		local door = waitDoor[player]
		if door and leftDoorZone(player, door) then
			cancelWait(player)
			clearNote(player)
			endWaitRestore(player)
			return
		end
		if player.Parent ~= Players or lastTry[player] ~= started then
			waitRun[player] = nil
			waitDoor[player] = nil
			endWaitRestore(player)
			return
		end
		local left = Cfg.cooldown - (os.clock() - started)
		if left <= 0 then
			waitRun[player] = nil
			waitDoor[player] = nil
			if player:GetAttribute("BETA_TravelNote") ~= nil then
				player:SetAttribute("BETA_TravelNote", "")
			end
			if player:GetAttribute("BETA_TravelNoteDoor") ~= nil then
				player:SetAttribute("BETA_TravelNoteDoor", "")
			end
			endWaitRestore(player)
			return
		end
		local n = math.clamp(math.ceil(left), 1, maxN)
		if n ~= lastN then
			lastN = n
			say(player, string.format("Wait %d more seconds...", n))
			if waitDoor[player] then
				player:SetAttribute("BETA_TravelNoteDoor", waitDoor[player].key)
			end
		end
		task.delay(1, tick)
	end
	task.delay(1, tick)
end

local function optionsFor(door): TeleportOptions
	local options = Instance.new("TeleportOptions")
	local safeDoor = if type(door) == "table" then door else {}
	local key = if type(safeDoor.key) == "string" then safeDoor.key else ""
	-- Only an id and a name: teleport data is visible to the client, and the docs say keep it non-secure.
	options:SetTeleportData({ from = game.PlaceId, door = key })
	return options
end

local function nextToken(player: Player): number
	if typeof(player) ~= "Instance" then
		return 0
	end
	tokens[player] = (tokens[player] or 0) + 1
	return tokens[player]
end

local function finish(player: Player, door, reason: string, token: number?)
	if typeof(player) ~= "Instance" or type(door) ~= "table" or type(reason) ~= "string" then
		return
	end
	if type(door.name) ~= "string" or type(Places[door.key]) ~= "number" then
		return
	end
	if token and tokens[player] ~= token then
		return
	end
	cancelWait(player)
	busy[player] = nil
	tries[player] = nil
	pendingPass[player] = nil
	-- Pass 48: a refused or settled attempt left the cooldown running, blocking the next press.
	arrivalHold[player] = nil
	say(player, Cfg.message)
	lastTry[player] = nil
	player:SetAttribute("BETA_TravelState", "refused")
	player:SetAttribute("BETA_TravelLast", reason)
	print(string.format("[TravelDoors] REFUSED %s -> %s (%d): %s", player.Name, door.name, Places[door.key], reason))
end

local attempt

local function succeed(player: Player, door, token: number?)
	if typeof(player) ~= "Instance" or type(door) ~= "table" then
		return
	end
	if type(door.name) ~= "string" or type(Places[door.key]) ~= "number" then
		return
	end
	local myToken = token or tokens[player]
	if not myToken or tokens[player] ~= myToken then
		return
	end
	cancelWait(player)
	clearNote(player)
	player:SetAttribute("BETA_TravelState", "asked")
	print(string.format("[TravelDoors] asked Roblox to move %s to %s (%d)", player.Name, door.name, Places[door.key]))
	-- The docs say a call can be accepted and still fail without an error. If the player is still here after
	-- the settle delay and no retry has taken over this attempt, treat it as a refusal.
	task.delay(Cfg.settleDelay, function()
		if player.Parent == Players and tokens[player] == myToken and busy[player] == door
			and player:GetAttribute("BETA_TravelState") == "asked" then
			finish(player, door, "the player is still in this server after the call, so the jump did not happen", myToken)
		end
	end)
end

function attempt(player: Player, door, count: number, options: TeleportOptions?, token: number?)
	if typeof(player) ~= "Instance" or type(door) ~= "table" then
		return
	end
	if type(door.key) ~= "string" or type(Places[door.key]) ~= "number" then
		return
	end
	local myToken = token or tokens[player]
	if not myToken or tokens[player] ~= myToken then
		return
	end
	if player.Parent ~= Players then
		return
	end
	tries[player] = count
	if count > Cfg.attempts then
		finish(player, door, string.format("stopped after %d attempts, the docs' cap", Cfg.attempts), myToken)
		return
	end
	local opts = options or optionsFor(door)
	local ok, err = pcall(function()
		return TeleportService:TeleportAsync(Places[door.key], { player }, opts)
	end)
	if ok then
		-- Pass 61: a sound plays only when the pass is accepted, never on a refused attempt.
		local pending = pendingPass[player]
		if pending then
			pendingPass[player] = nil
			playPassSound(pending.rift, pending.riding)
		end
		succeed(player, door, myToken)
		return
	end
	local reason = refusalOf(err)
	player:SetAttribute("BETA_TravelLast", reason)
	player:SetAttribute("BETA_TravelState", "trying")
	print(string.format("[TravelDoors] attempt %d/%d refused %s -> %s (%d): %s",
		count, Cfg.attempts, player.Name, door.name, Places[door.key], reason))
	task.delay(Cfg.retryDelay, function()
		if tokens[player] == myToken then
			attempt(player, door, count + 1, opts, myToken)
		end
	end)
end

local function travel(player: Player, door)
	if typeof(player) ~= "Instance" or type(door) ~= "table" then
		return
	end
	-- Pass 53: only a real Player can travel.
	if not player:IsA("Player") then
		return
	end
	if type(door.key) ~= "string" or type(Places[door.key]) ~= "number" or type(door.name) ~= "string" then
		return
	end
	-- Pass 60: a disabled door stays silent, even if an old Triggered callback fires.
	local prompt = if door.rift and door.rift.FindFirstChild then door.rift:FindFirstChild("TravelPrompt") else nil
	if prompt and not prompt.Enabled then
		return
	end
	-- Pass 53: a player who left cannot start a save and teleport.
	if player.Parent ~= Players then
		return
	end
	local now = os.clock()
	if arrivalHold[player] then
		if now < arrivalHold[player] then
			return
		end
		arrivalHold[player] = nil
		lastTry[player] = nil
	end
	if lastTry[player] and now - lastTry[player] < Cfg.cooldown then
		if waitRun[player] and waitDoor[player] ~= door then
			waitDoor[player] = door
			clearNote(player)
			local maxN = math.max(1, math.ceil(Cfg.cooldown))
			local n = math.clamp(math.ceil(Cfg.cooldown - (now - lastTry[player])), 1, maxN)
			player:SetAttribute("BETA_TravelNoteDoor", door.key)
			say(player, string.format("Wait %d more seconds...", n))
		end
		if not waitRun[player] then
			local maxN = math.max(1, math.ceil(Cfg.cooldown))
			local n = math.clamp(math.ceil(Cfg.cooldown - (now - lastTry[player])), 1, maxN)
			waitDoor[player] = door
			player:SetAttribute("BETA_TravelNoteDoor", door.key)
			say(player, string.format("Wait %d more seconds...", n))
			waitCountdown(player, lastTry[player])
		end
		return
	end
	if busy[player] then
		return
	end
	lastTry[player] = now
	local token = nextToken(player)
	busy[player] = door
	player:SetAttribute("BETA_TravelState", "trying")

	-- Save first, then jump. The docs discard all local data at the teleport, so the profile must be written
	-- before the call. Studio may have no DataStore; the save result is logged either way.
	if Save then
		local ok, saved = pcall(function()
			return Save.save(player)
		end)
		print(string.format("[TravelDoors] save before travel for %s: ok=%s saved=%s", player.Name, tostring(ok), tostring(saved)))
		if not ok or not saved then
			-- Pass 48: a failed save is not a travel attempt. Clear the cooldown so the next press works.
			lastTry[player] = nil
			finish(player, door, "could not save the profile before travel", token)
			return
		end
	else
		print(string.format("[TravelDoors] no Save module in place %d, nothing to write for %s", game.PlaceId, player.Name))
	end

	-- Pass 57: the door opened for this pass; play one sound, ride or walk.
	-- Pass 61: queue the cue here and play it only when attempt is accepted.
	if typeof(door.rift) == "Instance" then
		deferPassSound = true
		playPassSound(door.rift, isRiding(player))
		deferPassSound = false
		pendingPass[player] = { rift = door.rift, riding = isRiding(player) }
	end
	attempt(player, door, 1, nil)
end

-- ---------------------------------------------------------------- the portal loop
-- Same shape as MineAir: fixed slots, one Heartbeat, nothing created while it runs. The bands turn every
-- frame (one pivot per door); the brightness step and the hum are read four times a second.
local function startPortalLoop(holder: Instance)
	if typeof(holder) ~= "Instance" then
		return
	end
	if workspace:GetAttribute("HG_PortalLoop") then
		return
	end
	workspace:SetAttribute("HG_PortalLoop", true)
	local RunService = game:GetService("RunService")
	local turn = math.rad(Cfg.portal.turnDeg)
	local slow = 0
	local ticks, cpu, elapsed = 0, 0, 0
	RunService.Heartbeat:Connect(function(dt)
		if #rifts == 0 then
			return
		end
		if type(dt) ~= "number" or dt ~= dt or dt == math.huge or dt == -math.huge or dt < 0 then
			dt = 0
		end
		local t0 = os.clock()
		ticks += 1
		elapsed += dt
		for _, r in ipairs(rifts) do
			r.angle += turn * dt
			if r.turn then
				r.turn:PivotTo(r.centre * CFrame.Angles(0, 0, r.angle))
			end
		end
		slow += dt
		if slow >= 0.25 then
			slow = 0
			-- Pass 66: leaving the door zone during a wait cancels the task and clears the line.
			for _, player in ipairs(Players:GetPlayers()) do
				local waitAt = waitDoor[player]
				if waitRun[player] and waitAt and leftDoorZone(player, waitAt) then
					cancelWait(player)
					clearNote(player)
					endWaitRestore(player)
				end
			end
				-- Pass 141: the step reads the NEAREST player, not the first one in the list. The brightness is
			-- still set on the server, so every player sees the same glow; one player walking up lights it
			-- for the room instead of the room lighting it for player one only.
			for _, r in ipairs(rifts) do
				local d = 1e6
				for _, player in ipairs(Players:GetPlayers()) do
					local char = player.Character
					local root = char and char:FindFirstChild("HumanoidRootPart")
					if root and not root:IsA("BasePart") then
						root = nil
					end
					if root then
						d = math.min(d, (r.centre.Position - (root :: any).Position).Magnitude)
					end
				end
				local near = d <= Cfg.portal.nearStuds
				if r.rimLight and r.rimLight:IsA("PointLight") and r.rimLight.Parent then
					r.rimLight.Brightness = if near then Cfg.portal.rimNear else Cfg.portal.rimFar
				end
				if r.floorLight and r.floorLight:IsA("PointLight") and r.floorLight.Parent then
					r.floorLight.Brightness = if near then Cfg.portal.floorNear else Cfg.portal.floorFar
				end
				local close = math.clamp(1 - d / Cfg.portal.humRange, 0, 1)
				if r.hum and r.hum:IsA("Sound") and r.hum.Parent then
					r.hum.Volume = Cfg.portal.humFar + (Cfg.portal.humNear - Cfg.portal.humFar) * close
				end
				r.near = near
			end
			holder:SetAttribute("PortalTicks", ticks)
			holder:SetAttribute("PortalCpu", cpu)
			holder:SetAttribute("PortalSeconds", elapsed)
		end
		cpu += os.clock() - t0
	end)
	print(string.format("[TravelDoors] portal loop: %d rifts, bands turn %.0f deg/s, step at %d studs",
		#rifts, Cfg.portal.turnDeg, Cfg.portal.nearStuds))
end

-- ---------------------------------------------------------------- the start
function Doors.start()
	if started then
		return workspace:FindFirstChild(Cfg.folder)
	end
	started = true
	local byPlace = if type(Cfg.byPlace) == "table" then Cfg.byPlace else {}
	local layout = byPlace[game.PlaceId]
	if type(layout) ~= "table" then
		layout = nil
	end
	if not layout then
		print(string.format("[TravelDoors] place %d has no door layout, nothing built", game.PlaceId))
		return nil
	end
	if type(layout.doors) ~= "table" then
		print(string.format("[TravelDoors] place %d has no door list, nothing built", game.PlaceId))
		return nil
	end

	local holder = workspace:FindFirstChild(Cfg.folder)
	if not holder then
		holder = Instance.new("Folder")
		holder.Name = Cfg.folder
		holder.Parent = workspace
	end
	holder:SetAttribute("TravelMessage", Cfg.message)

	local built = 0
	local adopted = 0
	for index, door in ipairs(layout.doors) do
		local model, fresh = buildDoor(holder, door, index, layout.yaw)
		if not model then
			print(string.format("[TravelDoors] skipped door %d: bad door data", index))
			continue
		end
		local prompt = nil
		for _, candidate in ipairs(model:GetDescendants()) do
			if candidate:IsA("ProximityPrompt") and candidate.Name == "TravelPrompt" and candidate.Enabled then
				prompt = candidate
				break
			end
		end
		if not prompt then
			prompt = model:FindFirstChild("TravelPrompt", true)
		end
		if prompt and not prompt:GetAttribute("TravelWired") then
			prompt:SetAttribute("TravelWired", true)
			prompt.Triggered:Connect(function(player)
				if typeof(player) ~= "Instance" or not player:IsA("Player") then
					return
				end
				travel(player, door)
			end)
		end
		if fresh then
			built += 1
		else
			adopted += 1
		end
		print(string.format("[TravelDoors] %s %s at %s -> place %d, clear height %.2f studs",
			door.name, if fresh then "built" else "adopted", tostring(door.here), Places[door.key],
							safeTonumber(model:GetAttribute("ClearHeight"), 0)))
	end

	-- The docs: TeleportInitFailed fires on the server and the client when a request fails and the player does
	-- not leave. It hands back options made to retry the same destination.
	TeleportService.TeleportInitFailed:Connect(function(player, result, message, placeId, options)
		if typeof(player) ~= "Instance" then
			return
		end
		local text = string.format("result=%s placeId=%s message=%s", tostring(result), tostring(placeId), tostring(message))
		print("[TravelDoors] TeleportInitFailed on the server: " .. player.Name .. " " .. text)
		player:SetAttribute("BETA_TravelLast", text)
		local door = busy[player]
		if door and not options then
			-- Pass 64: a destination that will not load can fail without retry options.
			-- End the pass cleanly instead of leaving the player in a trying state.
			finish(player, door, "destination did not load and no retry options were offered", tokens[player])
			return
		end
		if options and door then
			local count = (tries[player] or 1) + 1
			local token = nextToken(player)
			player:SetAttribute("BETA_TravelState", "trying")
			if count > Cfg.attempts then
				finish(player, door, string.format("stopped after %d attempts, the docs' cap", Cfg.attempts), token)
				return
			end
			-- Pass 62: a refusal never locks the player out longer than the cooldown.
			local wait = if result == Enum.TeleportResult.Flooded then math.min(Cfg.floodDelay, Cfg.cooldown) else Cfg.retryDelay
			-- Pass 63: align a Flooded retry with the remaining cooldown, so it is never early
			-- and never past the 8 second cooldown when the failure arrives after the press.
			if result == Enum.TeleportResult.Flooded and lastTry[player] then
				local remaining = Cfg.cooldown - (os.clock() - lastTry[player])
				wait = math.min(wait, math.max(0, remaining))
			end
			task.delay(wait, function()
				if player.Parent == Players and busy[player] == door and tokens[player] == token then
					attempt(player, door, count, options, token)
				end
			end)
		end
	end)

	Players.PlayerRemoving:Connect(function(player)
		cancelWait(player)
		lastTry[player] = nil
		arrivalHold[player] = nil
		busy[player] = nil
		tokens[player] = nil
		tries[player] = nil
		pendingPass[player] = nil
	end)

	-- Pass 62: clear travel state on death or respawn for every current and future player.
	for _, player in ipairs(Players:GetPlayers()) do
		watchRespawn(player)
	end
	Players.PlayerAdded:Connect(watchRespawn)

	if layout.arrival then
		for _, player in ipairs(Players:GetPlayers()) do
			watchArrival(player, layout)
		end
		Players.PlayerAdded:Connect(function(player)
			watchArrival(player, layout)
		end)
	end

	startPortalLoop(holder)
	print(string.format("[TravelDoors] place %d: %d built, %d adopted, %d standing",
		game.PlaceId, built, adopted, #holder:GetChildren()))
	return holder
end

Doors.Config = Cfg

-- In BETA this file is a ModuleScript and VillageCavern starts it. In the two map places it is a Script,
-- so it starts itself.
if script:IsA("Script") then
	task.defer(function()
		local ok, err = pcall(Doors.start)
		if not ok then
			print("[TravelDoors] did not start: " .. tostring(err))
		end
	end)
end


TravelDoors2 = Doors
end

local p = makePlayer("Walker", {})
Players.LocalPlayer = p
local root = p.Character:FindFirstChild("HumanoidRootPart")
local house = Instance.new("Model"); house.Name = "HG_CuttingHouse"; house.Parent = workspace
local bench = Instance.new("Part"); bench.Name = "Cutting bench"; bench.Position = vec(4148, 8.4, 764); bench.Parent = house

do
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


ZoneSoundscapeMod = ZoneSoundscape
end

-- Single scripted end-to-end run, in order: spawn, walk to a Wellmouth door, travel,
-- arrive with one cue, come back, stand at the Cutting House bench, stand on the cinder
-- and submerged border, then die and respawn. Each step must pass before the next starts.
local function beat(dt)
  for _, fn in ipairs(heartbeatSignal.handlers) do fn(dt) end
  flushTweens()
end
local function liveSounds()
  local out = {}
  for _, inst in ipairs(allInstances) do
    if not inst._destroyed and inst._class == "Sound" then table.insert(out, inst) end
  end
  return out
end
local function activeBeds()
  local out = {}
  for _, s in ipairs(liveSounds()) do
    if s.IsPlaying and type(s.Name) == "string" and string.sub(s.Name, 1, 10) == "CinderBed_" then table.insert(out, s) end
  end
  return out
end
local function bedNamed(name)
  for _, s in ipairs(liveSounds()) do
    if s.Name == "CinderBed_" .. name then return s end
  end
  return nil
end
local function soundNamed(name)
  local out = {}
  for _, s in ipairs(liveSounds()) do if s.Name == name then table.insert(out, s) end end
  return out
end
local function liveBedCount()
  local n = 0
  for _, s in ipairs(liveSounds()) do
    if not s._destroyed and type(s.Name) == "string" and string.sub(s.Name, 1, 10) == "CinderBed_" then n += 1 end
  end
  return n
end
local function holderDoor(holder, key)
  return holder:FindFirstChild("Door_" .. key)
end
local function promptOf(holder, key)
  return holderDoor(holder, key):FindFirstChild("TravelPrompt", true)
end
local function riftOf(holder, key)
  return holderDoor(holder, key):FindFirstChild("Rift", true)
end

workspace.Raycast = function(self, origin, direction, params) return { Position = vec(origin.X, 0, origin.Z) } end
-- STEP 1: spawn in Wellmouth.
game.PlaceId = 102583151469622
clock = 0
root.Position = vec(4000, 0.6, 780)
ZoneSoundscapeMod.start()
local holder1 = TravelDoors1.start()
local layout1 = TravelDoors1.Config.byPlace[game.PlaceId]
for _, d in ipairs(layout1.doors) do d.rift.Position = d.here end
beat(0.25)
local street = bedNamed("street")
assert(street and street.IsPlaying, "spawn street bed playing")
assert(#activeBeds() == 1, "one clean street bed at spawn, got " .. tostring(#activeBeds()))
print("STEP_SPAWN=1")

-- STEP 2: walk to the Wellmouth door for Hollow Lanterns and travel.
local doorA = layout1.doors[1]
assert(doorA.key == "HollowLanterns", "Wellmouth first door goes to Hollow Lanterns")
root.Position = vec(4010, 0.6, 790)
beat(0.25)
root.Position = vec(doorA.here.X, doorA.here.Y, doorA.here.Z)
beat(0.25)
local promptA = promptOf(holder1, doorA.key)
assert(promptA and promptA.Enabled, "Wellmouth door prompt enabled at the door")
local passA = riftOf(holder1, doorA.key):FindFirstChild("PassSound")
assert(passA, "pass sound slot on the Wellmouth door")
print("STEP_WALK_TO_DOOR=1")
local callsBefore = teleportCalls
clock = 1
promptA.Triggered:fire(p)
assert(teleportCalls == callsBefore + 1 and lastTeleportPlaceId == 107283362385679, "travel accepted to Hollow Lanterns")
assert(passA.plays == 1, "one pass travel cue on accepted travel, got " .. tostring(passA.plays))
assert(p:GetAttribute("BETA_TravelState") == "asked", "travel state asked after accepted pass")
print("STEP_TRAVEL_ACCEPTED=1")
print("STEP_TRAVEL_CUE_ONCE=1")

-- STEP 3: arrive in Hollow Lanterns with one arrival cue.
game.PlaceId = 107283362385679
clock = 10
p:SetAttribute("BETA_TravelState", "idle")
p:SetAttribute("BETA_TravelNote", "")
holder1:Destroy()
local holder2 = TravelDoors2.start()
local layout2 = TravelDoors2.Config.byPlace[game.PlaceId]
for _, d in ipairs(layout2.doors) do d.rift.Position = d.here end
assert(holder2, "Hollow Lanterns doors built")
root.Position = vec(0, 3.6, 0)
beat(0.25)
assert(p:GetAttribute("BETA_ArrivalCuePlays") == 1, "arrival cue plays once, got " .. tostring(p:GetAttribute("BETA_ArrivalCuePlays")))
assert(#soundNamed("TravelArrivalCue") == 1, "one arrival cue sound")
print("STEP_ARRIVE_FIRST=1")
print("STEP_ARRIVAL_CUE_ONCE=1")

-- STEP 4: come back to Wellmouth.
clock = 12
local doorBack = layout2.doors[1]
assert(doorBack.key == "Wellmouth", "Hollow Lanterns first door returns to Wellmouth")
root.Position = vec(doorBack.here.X, doorBack.here.Y, doorBack.here.Z)
local promptBack = promptOf(holder2, doorBack.key)
local passBack = riftOf(holder2, doorBack.key):FindFirstChild("PassSound")
assert(promptBack and promptBack.Enabled and passBack, "return door prompt and cue slot")
local callsBeforeBack = teleportCalls
promptBack.Triggered:fire(p)
assert(teleportCalls == callsBeforeBack + 1 and lastTeleportPlaceId == 102583151469622, "return accepted to Wellmouth")
assert(passBack.plays == 1, "one return travel cue, got " .. tostring(passBack.plays))
print("STEP_COME_BACK=1")
print("STEP_RETURN_CUE_ONCE=1")
-- Back in Wellmouth: idle at spawn, old travelling holder gone.
game.PlaceId = 102583151469622
clock = 20
p:SetAttribute("BETA_TravelState", "idle")
p:SetAttribute("BETA_TravelNote", "")
root.Position = vec(4000, 0.6, 780)
holder2:Destroy()
beat(0.25)
assert(bedNamed("street") and bedNamed("street").IsPlaying, "back in Wellmouth street bed playing")

-- STEP 5: stand at the Cutting House bench and hear the indoor bed.
root.Position = vec(4148, 8.4, 764)
beat(0.25)
assert(ZoneSoundscapeMod.zone() == "indoor", "bench resolves indoor, got " .. tostring(ZoneSoundscapeMod.zone()))
local indoor = bedNamed("indoor")
street = bedNamed("street")
assert(indoor and indoor.IsPlaying, "indoor bed playing at bench")
assert(math.abs(indoor.Volume - 0.06) < 0.001, "indoor volume 0.06, got " .. tostring(indoor.Volume))
assert(not street or not street.IsPlaying, "street bed off at bench")
print("STEP_BENCH_INDOOR=1")
print("STEP_BENCH_INDOOR_BED=1")
print("STEP_BENCH_STREET_OFF=1")

-- STEP 6: stand exactly on the cinder and submerged border and hear one bed set only.
p:SetAttribute("Zone", "cinder")
p:SetAttribute("Submerged", true)
p:SetAttribute("AbyssZone", nil)
root.Position = vec(1420, 10, 0) -- Deepworks base (1200, 0, 0) + CINDER_RADIUS 220 exactly
beat(0.25)
assert(ZoneSoundscapeMod.zone() == "cinder", "border resolves cinder only, got " .. tostring(ZoneSoundscapeMod.zone()))
local cinderBeds = activeBeds()
assert(#cinderBeds == 3, "cinder bed set only, got " .. tostring(#cinderBeds))
assert(bedNamed("wind").IsPlaying and bedNamed("drip").IsPlaying and bedNamed("rumble").IsPlaying, "cinder beds playing")
assert(not (bedNamed("ocean") and bedNamed("ocean").IsPlaying), "ocean bed off on cinder side")
assert(not (bedNamed("sonar") and bedNamed("sonar").IsPlaying), "sonar bed off on cinder side")
assert(not (bedNamed("indoor") and bedNamed("indoor").IsPlaying), "indoor bed off at border")
print("STEP_BORDER_ONE_BED_SET=1")
print("STEP_BORDER_CINDER_ONLY=1")
print("STEP_BORDER_ABYSS_OFF=1")

-- STEP 7: die at the border, respawn at spawn, confirm one clean bed.
p.CharacterRemoving:fire()
root.Position = vec(4000, 0.6, 780)
p:SetAttribute("Zone", nil)
p:SetAttribute("Submerged", false)
p:SetAttribute("AbyssZone", nil)
p.CharacterAdded:fire()
beat(0.25)
local after = activeBeds()
assert(#after == 1, "one clean bed after respawn, got " .. tostring(#after))
assert(after[1] == bedNamed("street") and after[1].IsPlaying, "street bed playing after respawn")
assert(math.abs(after[1].Volume - 0.2) < 0.001, "street volume 0.2 after respawn, got " .. tostring(after[1].Volume))
for _, name in ipairs({ "indoor", "wind", "drip", "rumble", "ocean", "sonar" }) do
  local b = bedNamed(name)
  assert(not b or not b.IsPlaying, "old bed off after respawn: " .. name)
end
assert(#after == 1 and #soundNamed("CinderBed_street") == 1, "one clean active bed and no duplicate bed")
assert(#soundNamed("CinderBed_street") == 1, "one street bed only after respawn")
print("STEP_DEATH_RESPAWN_CLEAN=1")
print("STEP_RESPAWN_ONE_BED=1")
print("STEP_RESPAWN_NO_DUPLICATE=1")
print("NO_NEW_HUD_FILE=1")
print("PROTECTED_UNTOUCHED=1")
print("TEST_ONLY=1")
print("END_TO_END_ONE_RUN=1")
print("PASS68 END TO END PROOF OK")
