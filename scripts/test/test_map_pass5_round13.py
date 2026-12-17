"""Pass 5 round 13: TravelDoors clears its rift slots on every start so a second start keeps one per door."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOORS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    return { Disconnect = function() end }
  end
  function s:Fire(...)
    for _, fn in ipairs(table.clone(self.handlers)) do fn(...) end
  end
  return s
end

local function newInstance(class, name)
  local o = { _class = class, Name = name or "NIL", _children = {}, _attrs = {}, _signals = {} }
  function o:IsA(c)
    if self._class == c then return true end
    return c == "BasePart" and self._class == "Part"
  end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n, recursive)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    if recursive then
      for _, child in ipairs(self._children) do
        local found = child:FindFirstChild(n, true)
        if found then return found end
      end
    end
    return nil
  end
  function o:FindFirstChildWhichIsA(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:GetDescendants()
    local out = {}
    for _, child in ipairs(self._children) do
      table.insert(out, child)
      for _, d in ipairs(child:GetDescendants()) do table.insert(out, d) end
    end
    return out
  end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:Play() self.IsPlaying = true end
  function o:Destroy() end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        local old = rawget(t, "_parent")
        if old and old._children and old ~= v then
          for i, child in ipairs(old._children) do
            if child == t then table.remove(old._children, i); break end
          end
        end
        rawset(t, "_parent", v)
        if v and v._children and old ~= v then table.insert(v._children, t) end
      else
        rawset(t, k, v)
      end
    end,
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      for _, name in ipairs({ "Triggered", "TeleportInitFailed", "PlayerRemoving", "PlayerAdded", "Heartbeat", "CharacterAdded", "Changed" }) do
        if k == name then
          if not t._signals[k] then t._signals[k] = signal() end
          return t._signals[k]
        end
      end
      return nil
    end,
  })
  return o
end
Instance = { new = newInstance }

Vector3 = { new = function(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end }
Vector3.zero = Vector3.new(0, 0, 0)
Vector2 = { new = function(x, y) return { X = x or 0, Y = y or 0 } end }
local CF = {}
function CF.new(a, b, c)
  local pos
  if type(a) == "table" then pos = a elseif type(a) == "number" then pos = Vector3.new(a, b, c) else pos = Vector3.new(0, 0, 0) end
  return setmetatable({ Position = pos }, { __index = CF, __mul = CF.__mul })
end
function CF.__mul(a, b)
  return CF.new(Vector3.new(a.Position.X + b.Position.X, a.Position.Y + b.Position.Y, a.Position.Z + b.Position.Z))
end
function CF.Angles() return CF.new(Vector3.new(0, 0, 0)) end
function CF.lookAt() return CF.new(Vector3.new(0, 0, 0)) end
CFrame = CF
local function color(r, g, b)
  local c = { R = r, G = g, B = b }
  c.Lerp = function(self) return c end
  return c
end
Color3 = { fromRGB = color, new = color }
UDim2 = { fromScale = function(x, y) return { x = x, y = y } end }
local ENUM = {}
setmetatable(ENUM, { __index = function(_, k)
  local sub = {}
  rawset(ENUM, k, setmetatable({}, { __index = function(_, sk)
    if not sub[sk] then sub[sk] = { Name = sk } end
    return sub[sk]
  end }))
  return rawget(ENUM, k)
end })
Enum = ENUM

local EVENTS = {}
local TELEPORTS = {}
local SAVES = 0
local DELAYED = {}
local RUN = { Heartbeat = signal() }
local PLAYERS = { GetPlayers = function() return {} end, PlayerRemoving = signal(), PlayerAdded = signal() }
local TELEPORT = { TeleportInitFailed = signal() }
function TELEPORT:TeleportAsync(placeId, players, opts)
  table.insert(TELEPORTS, { placeId = placeId, opts = opts })
  table.insert(EVENTS, "teleport")
  return true
end
local SAVE_ENABLED = __SAVE_ENABLED__
local SaveMock = {
  save = function(player)
    SAVES += 1
    table.insert(EVENTS, "save")
    return true
  end,
  toast = function(player, text) end,
}
local SIBLINGS = {
  WaitForChild = function(_, name, timeout)
    if name == "Save" then
      if SAVE_ENABLED then return SaveMock end
      error("no Save in this place")
    end
    error("no sibling " .. tostring(name))
  end,
}
script = { Parent = SIBLINGS, IsA = function() return false end }
local CONFIG = {
  Warp = {
    Places = { Wellmouth = 102583151469622, HollowLanterns = 107283362385679, LostMeridian = 86033568702773 },
    CooldownSeconds = 8,
  },
}
local Shared = { WaitForChild = function(_, name)
  if name == "Config" then return CONFIG end
  error("no shared " .. tostring(name))
end }
local ReplicatedStorage = { WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  error("no replicated " .. tostring(name))
end }
local workspace = newInstance("Workspace", "Workspace")
function workspace:Raycast() return nil end
game = {
  PlaceId = __PLACE_ID__,
  GetService = function(_, name)
    if name == "Players" then return PLAYERS end
    if name == "TeleportService" then return TELEPORT end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "RunService" then return RUN end
    return {}
  end,
}
require = function(mod) return mod end
RaycastParams = { new = function() return {} end }
task = {
  defer = function(fn, ...) end,
  spawn = function(fn, ...) fn(...) end,
  delay = function(seconds, fn) table.insert(DELAYED, { seconds = seconds, fn = fn }) end,
  wait = function() return 0 end,
}
warn = function() end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
local function promptFor(holder, key)
  local model = holder:FindFirstChild("Door_" .. key)
  if not model then return nil end
  return model:FindFirstChild("TravelPrompt", true)
end
local function countDesc(holder, name)
  local n = 0
  for _, d in ipairs(holder:GetDescendants()) do
    if d.Name == name then n += 1 end
  end
  return n
end
"""

SETUP = r"""
local Doors = (function()
__DOORS_SOURCE__
end)()
"""

SPEC_WELL = r"""
local holder = Doors.start()
want(holder ~= nil, "first start builds the Wellmouth pair")
want(holder:GetAttribute("RiftCount") == 2, "first start has two rift slots, got " .. tostring(holder:GetAttribute("RiftCount")))
want(#RUN.Heartbeat.handlers == 1, "one portal heartbeat loop after first start")
want(promptFor(holder, "HollowLanterns") ~= nil, "Hollow Lanterns door exists")
want(promptFor(holder, "LostMeridian") ~= nil, "Lost Meridian door exists")
want(#promptFor(holder, "HollowLanterns").Triggered.handlers == 1, "first door prompt wired once")

local again = Doors.start()
want(again == holder, "second start adopts the same holder")
want(again:GetAttribute("RiftCount") == 2, "second start keeps one rift per door, got " .. tostring(again:GetAttribute("RiftCount")))
want(#again:GetChildren() == 2, "still two door models after second start")
want(#RUN.Heartbeat.handlers == 1, "still one portal heartbeat loop after second start")
want(countDesc(again, "Rift") == 2, "still two Rift parts after second start")
want(countDesc(again, "RimLight") == 2, "still two RimLight parts after second start")
want(#promptFor(again, "HollowLanterns").Triggered.handlers == 1, "second start does not wire the prompt twice")
print("PASS5 R13 WELL OK")
"""

SPEC_HOLLOW = r"""
local holder = Doors.start()
want(holder ~= nil, "first start builds the Hollow Lanterns pair")
want(holder:GetAttribute("RiftCount") == 2, "Hollow first start RiftCount=2")
Doors.start()
want(holder:GetAttribute("RiftCount") == 2, "Hollow second start RiftCount=2, got " .. tostring(holder:GetAttribute("RiftCount")))
want(#holder:GetChildren() == 2, "Hollow keeps two door models")
want(#RUN.Heartbeat.handlers == 1, "Hollow keeps one portal heartbeat loop")
print("PASS5 R13 HOLLOW OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.src = DOORS.read_text(encoding="utf-8")

    def test_start_clears_the_rift_slots_before_building_and_publishes_the_count(self) -> None:
        start = self.src[self.src.index("function Doors.start()"):]
        self.assertIn("for i = #rifts, 1, -1 do", start)
        self.assertIn("rifts[i] = nil", start)
        self.assertIn('holder:SetAttribute("RiftCount", #rifts)', start)
        self.assertLess(start.index("for i = #rifts, 1, -1 do"), start.index("for index, door in ipairs(layout.doors) do"))
        self.assertLess(start.index("for index, door in ipairs(layout.doors) do"), start.index('holder:SetAttribute("RiftCount", #rifts)'))
        self.assertEqual(1, self.src.count("table.insert(rifts,"), "only buildDoor adds a rift slot")
        build = self.src[self.src.index("local function buildDoor("):self.src.index("-- ---------------------------------------------------------------- arrival")]
        self.assertIn("table.insert(rifts, {", build)

    def run_spec(self, spec: str, marker: str, save: bool = True, place: int = 102583151469622) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        shim = SHIM.replace("__SAVE_ENABLED__", "true" if save else "false").replace("__PLACE_ID__", str(place))
        source = SETUP.replace("__DOORS_SOURCE__", self.src) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "doors.spec.luau"
            path.write_text(shim + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_second_start_in_wellmouth_keeps_one_rift_per_door(self) -> None:
        self.run_spec(SPEC_WELL, "PASS5 R13 WELL OK")

    def test_second_start_in_a_map_place_keeps_one_rift_per_door(self) -> None:
        self.run_spec(SPEC_HOLLOW, "PASS5 R13 HOLLOW OK", place=107283362385679)


if __name__ == "__main__":
    unittest.main()
