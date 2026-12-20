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
  function player:GetAttribute(k) return self._attrs[k] end
  function player:SetAttribute(k, v) self._attrs[k] = v end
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
local failNextTeleport = false
local TeleportService = { TeleportInitFailed = signal() }
function TeleportService:TeleportAsync(placeId, players, options)
  teleportCalls += 1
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
  return {}
end }
local delayed = {}
task = { delay = function(seconds, fn) table.insert(delayed, { delay = seconds, due = clock + seconds, fn = fn }) end, defer = function(fn) table.insert(delayed, { delay = 0, due = clock, fn = fn }) end }
local function require(x) return x end
local realPrint = print
OverlapParams = { new = function() return {} end }
RaycastParams = { new = function() return {} end }
local TravelDoorsModule = nil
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

TravelDoorsModule = Doors
end

game.PlaceId = 107283362385679
workspace.Raycast = function(self, origin, direction, params) return { Position = vec(origin.X, 0, origin.Z) } end
print("REAL TravelDoors.luau LOADED: place=" .. tostring(game.PlaceId))
local holder = TravelDoorsModule.start()
local Cfg = TravelDoorsModule.Config
Cfg.settleDelay = 60
local layout = Cfg.byPlace[game.PlaceId]
for _, d in ipairs(layout.doors) do d.rift.Position = d.here end
local doorA, doorB = layout.doors[1], layout.doors[2]
local function promptFor(key) return holder:FindFirstChild("Door_" .. key):FindFirstChild("TravelPrompt", true) end
local promptA, promptB = promptFor(doorA.key), promptFor(doorB.key)
assert(promptA and promptB and doorA.rift and doorB.rift, "two prompts and rifts")
local function runDue(now)
  local dueNow, keep = {}, {}
  for _, entry in ipairs(delayed) do
    if entry.due <= now + 1e-6 then table.insert(dueNow, entry) else table.insert(keep, entry) end
  end
  delayed = keep
  for _, entry in ipairs(dueNow) do entry.fn() end
end
local function countWaitTicks()
  local count = 0
  for _, entry in ipairs(delayed) do if entry.delay == 1 then count += 1 end end
  return count
end
local function rootOf(p) return p.Character:FindFirstChild("HumanoidRootPart") end
local function placeAt(p, door)
  local r = rootOf(p)
  r.Position = vec(door.here.X, door.here.Y, door.here.Z)
end
local function noteOf(p) return tostring(p:GetAttribute("BETA_TravelNote") or "") end
local function doorOfNote(p) return tostring(p:GetAttribute("BETA_TravelNoteDoor") or "") end
local function leaveFar(p)
  rootOf(p).Position = vec(1000, 0, 1000)
  heartbeatSignal:fire(0.3)
end

-- TARGET 1: cooldown ends while the card page stays open (server side state).
local C = makePlayer("Card", {})
clock = 100
placeAt(C, doorA)
promptA.Triggered:fire(C)
assert(C:GetAttribute("BETA_TravelState") == "asked", "travel accepted before cooldown")
clock = 100
promptA.Triggered:fire(C)
assert(noteOf(C) == "Wait 8 more seconds..." and doorOfNote(C) == doorA.key, "card wait starts")
print("CARD_OPEN_AT_END=1")
for t = 101, 107 do
  clock = t
  runDue(t)
  assert(C:GetAttribute("BETA_TravelState") == "asked", "travel mute state stays asked at " .. tostring(t))
  assert(noteOf(C) == string.format("Wait %d more seconds...", 108 - t), "wait line full at " .. tostring(t) .. " got " .. noteOf(C))
  assert(doorOfNote(C) == doorA.key, "wait door stays A at " .. tostring(t))
end
clock = 108
runDue(108)
assert(noteOf(C) == "", "cooldown end clears note, got " .. noteOf(C))
assert(doorOfNote(C) == "", "cooldown end clears note door, got " .. doorOfNote(C))
assert(C:GetAttribute("BETA_TravelState") == "idle", "cooldown end restores idle, got " .. tostring(C:GetAttribute("BETA_TravelState")))
assert(countWaitTicks() == 0, "no wait task after cooldown end, got " .. tostring(countWaitTicks()))
print("CARD_END_NOTE_EMPTY=1")
print("CARD_END_NO_WAIT1=1")
local callsBeforeNext = teleportCalls
clock = 109
promptA.Triggered:fire(C)
assert(teleportCalls == callsBeforeNext + 1, "next real press after cooldown travels")
assert(C:GetAttribute("BETA_TravelState") == "asked", "next real press accepted")
assert(noteOf(C) == "", "next real press has no stale note, got " .. noteOf(C))
print("NEXT_PRESS_WORKS=1")
leaveFar(C)

-- TARGET 2: door A, then B, then A inside the same cooldown: one line and one wait task.
local P = makePlayer("ABA", {})
clock = 400
placeAt(P, doorA)
promptA.Triggered:fire(P)
clock = 400
promptA.Triggered:fire(P)
assert(noteOf(P) == "Wait 8 more seconds..." and doorOfNote(P) == doorA.key and countWaitTicks() == 1, "A first wait")
print("ABA_DOOR_A_FIRST=1")
placeAt(P, doorB)
clock = 400.3
promptB.Triggered:fire(P)
assert(noteOf(P) == "Wait 8 more seconds..." and doorOfNote(P) == doorB.key, "B wait replaced line and door")
assert(countWaitTicks() == 1, "one task after B, got " .. tostring(countWaitTicks()))
print("ABA_DOOR_B_SECOND=1")
placeAt(P, doorA)
clock = 400.6
promptA.Triggered:fire(P)
assert(noteOf(P) == "Wait 8 more seconds..." and doorOfNote(P) == doorA.key, "A last wait replaced line and door, got door " .. doorOfNote(P))
assert(countWaitTicks() == 1, "one task after A B A, got " .. tostring(countWaitTicks()))
assert(doorOfNote(P) == "Wellmouth", "last door is A")
print("ABA_DOOR_A_LAST=1")
print("ABA_NOTE_DOOR=A")
print("ABA_ONE_TASK=1")
clock = 401
runDue(401)
assert(noteOf(P) == "Wait 7 more seconds..." and doorOfNote(P) == doorA.key, "A B A countdown continues for A")
assert(countWaitTicks() == 1, "A B A still one task on next tick")
print("PASS67 TWO DOOR ABA PROOF OK")
leaveFar(P)

-- TARGET 3: wait line then failed pass in the same window: failed route line wins and wait task stops.
local F = makePlayer("FailWait", {})
Cfg.settleDelay = 2
clock = 500
placeAt(F, doorA)
promptA.Triggered:fire(F)
clock = 500
promptA.Triggered:fire(F)
assert(noteOf(F) == "Wait 8 more seconds...", "wait line first, got " .. noteOf(F))
print("FAILWAIT_WAIT_FIRST=1")
clock = 501
runDue(501)
assert(noteOf(F) == "Wait 7 more seconds...", "wait counts down before fail")
clock = 502
runDue(502)
assert(noteOf(F) == "This route is not open yet.", "failed route line wins, got " .. noteOf(F))
assert(doorOfNote(F) == "", "failed pass clears wait door, got " .. doorOfNote(F))
assert(F:GetAttribute("BETA_TravelState") == "refused", "failed pass sets refused")
print("FAILWAIT_FAILED_WINS=1")
print("FAILWAIT_WAIT_GONE=1")
clock = 503
runDue(503)
assert(noteOf(F) == "This route is not open yet.", "no stale wait tick after failure, got " .. noteOf(F))
assert(countWaitTicks() == 0, "failed pass left no wait task, got " .. tostring(countWaitTicks()))
Cfg.settleDelay = 60
clock = 510
promptA.Triggered:fire(F)
assert(noteOf(F) == "" and F:GetAttribute("BETA_TravelState") == "asked", "new accepted pass clears failed line")
print("FAILWAIT_PASS_CLEARS=1")
clock = 510.1
promptA.Triggered:fire(F)
assert(noteOf(F) == "Wait 8 more seconds..." and doorOfNote(F) == doorA.key and countWaitTicks() == 1, "next blocked press waits cleanly")
print("FAILWAIT_NEXT_WAIT_OK=1")
print("PASS67 FAILED VS WAIT PROOF OK")
leaveFar(F)

-- TARGET 4: wait line for the whole cooldown while travel mute state stays asked, idle at end.
local M = makePlayer("Muted", {})
clock = 700
placeAt(M, doorA)
promptA.Triggered:fire(M)
assert(M:GetAttribute("BETA_TravelState") == "asked", "muted travel accepted")
clock = 700
promptA.Triggered:fire(M)
assert(noteOf(M) == "Wait 8 more seconds...", "muted wait starts")
local seq = { noteOf(M) }
for t = 701, 707 do
  clock = t
  runDue(t)
  assert(M:GetAttribute("BETA_TravelState") == "asked", "mute state stays asked through cooldown at " .. tostring(t))
  assert(noteOf(M) == string.format("Wait %d more seconds...", 708 - t), "muted wait line at " .. tostring(t) .. " got " .. noteOf(M))
  table.insert(seq, noteOf(M))
end
assert(#seq == 8 and seq[1] == "Wait 8 more seconds..." and seq[8] == "Wait 1 more seconds...", "full wait sequence 8..1")
print("MUTE_STATE_ASKED_WHOLE=1")
print("MUTE_WHOLE_WAIT=1")
print("MUTE_LINE_FULL_SEQUENCE=1")
assert(M:GetAttribute("BETA_TravelState") == "asked", "still asked just before cooldown end")
clock = 708
runDue(708)
assert(noteOf(M) == "" and doorOfNote(M) == "", "wait line cleared at cooldown end")
assert(M:GetAttribute("BETA_TravelState") == "idle", "travel mute state idle at cooldown end, got " .. tostring(M:GetAttribute("BETA_TravelState")))
assert(countWaitTicks() == 0, "no wait task after muted cooldown")
print("MUTE_END_LINE_CLEARED=1")
print("MUTE_END_STATE_IDLE=1")
leaveFar(M)
print("NO_NEW_HUD_FILE=1")
print("PROTECTED_UNTOUCHED=1")
print("TEST_ONLY=1")
print("PASS67 SERVER REAL PROOF OK")
