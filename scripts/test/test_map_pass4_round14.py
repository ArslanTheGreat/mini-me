"""Pass 4 round 14: a delayed CharacterAdded ignores a stale rig after a fast respawn."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = {}
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    local conn = { Connected = true }
    local entry = { fn = fn, conn = conn }
    table.insert(self.handlers, entry)
    function conn:Disconnect()
      if not self.Connected then return end
      self.Connected = false
      for i, e in ipairs(s.handlers) do
        if e == entry then table.remove(s.handlers, i); break end
      end
    end
    return conn
  end
  function s:Fire(...)
    for _, entry in ipairs(table.clone(self.handlers)) do entry.fn(...) end
  end
  return s
end

local SIGNAL_NAMES = {
  Died = true, ChildAdded = true, ChildRemoved = true, OnClientEvent = true,
  CharacterAdded = true, PlayerRemoving = true, MouseEnter = true, MouseLeave = true,
  MouseButton1Down = true, MouseButton1Up = true, Activated = true, InputBegan = true, InputEnded = true,
  RenderStepped = true, Heartbeat = true, AncestryChanged = true, StateChanged = true,
  DescendantAdded = true, Destroying = true,
}

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _signals = {}, _attrs = {}, Parent = nil, destroyed = false }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:WaitForChild(n) return self:FindFirstChild(n) end
  function o:GetDescendants() return self._children end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetPropertyChangedSignal(prop)
    local key = "__prop_" .. prop
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
  end
  function o:GetAttributeChangedSignal(prop)
    local key = "__attr_" .. prop
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
  end
  function o:IsDescendantOf() return true end
  function o:Destroy() self.destroyed = true; self.Parent = nil end
  setmetatable(o, {
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else
        rawset(t, k, v)
      end
    end,
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      if SIGNAL_NAMES[k] then
        if not t._signals[k] then t._signals[k] = signal() end
        return t._signals[k]
      end
      return nil
    end,
  })
  return o
end
Instance = { new = newInstance }
typeof = function(v)
  if type(v) == "table" then
    if v._class then return "Instance" end
    local t = rawget(v, "__type")
    if t then return t end
    if v.R ~= nil and v.G ~= nil and v.B ~= nil then return "Color3" end
  end
  return type(v)
end

local CFrame = { new = function(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end }
local Vector3MT = {
  __mul = function(a, s) return setmetatable({ X = a.X * s, Y = a.Y * s, Z = a.Z * s }, Vector3MT) end,
  __add = function(a, b) return setmetatable({ X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z }, Vector3MT) end,
}
local function v3(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, Vector3MT) end
local Vector3 = { new = v3, zero = v3(0, 0, 0) }
local Color3 = {
  new = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
  fromRGB = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
}
local UDim2 = {
  new = function(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end,
  fromScale = function(x, y) return { XS = x, YS = y } end,
  fromOffset = function(x, y) return { XO = x, YO = y } end,
}
local UDim = { new = function(s, o) return { S = s, O = o } end }
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })

local Juice = {
  CONFIG = { enabled = true, flashSize = 1, chipCount = 2, numberSize = 24, shakeLight = { seconds = 0.1, amplitude = 0.2 }, shakeHeavy = { seconds = 0.2, amplitude = 0.4 } },
  ORDER = { "timber", "village", "dark", "vault" },
  profile = function() return { hit = {} } end,
  on = function() return true end,
  hitPoints = function() return 1 end,
  fxSummary = function() return "fx ready" end,
  feelSummary = function() return "feel ready" end,
}
local Seams = { all = function() return {} end }
local Shared = {
  WaitForChild = function(_, name)
    if name == "PickaxeJuice" then return Juice end
    if name == "Seams" then return Seams end
    error("no shared " .. tostring(name))
  end,
}
TweenInfo = { new = function(...) return {} end }
local remotes = newInstance("Folder", "MineLifeRemotes")
local impact = newInstance("RemoteEvent", "Impact")
impact.Parent = remotes
local pop = newInstance("RemoteEvent", "CorePop")
pop.Parent = remotes
local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
ReplicatedStorage.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  if name == "MineLifeRemotes" then return remotes end
  return ReplicatedStorage:FindFirstChild(name)
end
local playerGui = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.UserId = 1
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return playerGui end
  return nil
end
player.CharacterAdded = signal()
local PlayersMock = {
  LocalPlayer = player,
  PlayerRemoving = signal(),
  GetPlayers = function() return { player } end,
}
local RunService = { RenderStepped = signal(), Heartbeat = signal() }
local TweenService = { Create = function() return { Play = function() end } end }
local UserInputService = {
  TouchStarted = signal(), TouchMoved = signal(), TouchEnded = signal(),
  WindowFocused = signal(), WindowFocusReleased = signal(), InputBegan = signal(), InputChanged = signal(), InputEnded = signal(),
}
local CollectionService = {
  GetTagged = function() return {} end,
  GetInstanceAddedSignal = function() return signal() end,
  GetInstanceRemovedSignal = function() return signal() end,
}
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil

game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "RunService" then return RunService end
    if name == "TweenService" then return TweenService end
    if name == "CollectionService" then return CollectionService end
    if name == "UserInputService" then return UserInputService end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end

local SPAWNED = {}
local SUSPENDED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(_, fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function newCharacter(name)
  local ch = newInstance("Model", name)
  local humanoid = newInstance("Humanoid", "Humanoid")
  humanoid.Parent = ch
  return ch, humanoid
end

local function fireCharacter(character)
  player.Character = character
  for _, entry in ipairs(table.clone(player.CharacterAdded.handlers)) do
    local co = coroutine.create(entry.fn)
    local ok, wait = coroutine.resume(co, character)
    if not ok then error("CharacterAdded error: " .. tostring(wait)) end
    if coroutine.status(co) == "suspended" then table.insert(SUSPENDED, co) end
  end
end

local function resumeOne(co)
  local ok, wait = coroutine.resume(co)
  if not ok then error("resume error: " .. tostring(wait)) end
  return coroutine.status(co)
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SPEC_DOUBLE = r"""
local char1, hum1 = newCharacter("Rig1")
local char2, hum2 = newCharacter("Rig2")
fireCharacter(char1)
fireCharacter(char2)
want(#SUSPENDED == 2, "two delayed handlers waiting, got " .. tostring(#SUSPENDED))
resumeOne(SUSPENDED[1])
resumeOne(SUSPENDED[2])
want(#char1.ChildAdded.handlers == 0, "old rig has no ChildAdded bind")
want(#char1.ChildRemoved.handlers == 0, "old rig has no ChildRemoved bind")
want(#hum1.Died.handlers == 0, "old rig has no Died bind")
want(#char2.ChildAdded.handlers == 1, "current rig has ChildAdded bind")
want(#char2.ChildRemoved.handlers == 1, "current rig has ChildRemoved bind")
want(#hum2.Died.handlers == 1, "current rig has Died bind")
print("PASS4 R14 DOUBLE OK")
"""

SPEC_REVERSE = r"""
local char1, hum1 = newCharacter("Rig1")
local char2, hum2 = newCharacter("Rig2")
fireCharacter(char1)
fireCharacter(char2)
want(#SUSPENDED == 2, "two delayed handlers waiting, got " .. tostring(#SUSPENDED))
resumeOne(SUSPENDED[2])
want(#char2.ChildAdded.handlers == 1, "newer delayed handler binds the current rig")
resumeOne(SUSPENDED[1])
want(#char1.ChildAdded.handlers == 0, "older delayed handler leaves the old rig alone")
want(#hum1.Died.handlers == 0, "older delayed handler does not bind the old humanoid")
want(#char2.ChildAdded.handlers == 1, "older delayed handler does not disconnect the current rig")
want(#hum2.Died.handlers == 1, "current humanoid stays bound")
print("PASS4 R14 REVERSE OK")
"""


class MapPass4Round14(unittest.TestCase):
    def setUp(self) -> None:
        # Refresh harness only: upstream pass 92 print has a stray `end` in the Luau if-expression.
        self.raw = JUICE.read_text(encoding="utf-8").replace('else "unbound" end', 'else "unbound"')
        self.watch = self.raw[self.raw.index("local function watchCharacter(character)"):
                              self.raw.index("local remotes = ReplicatedStorage:WaitForChild(\"MineLifeRemotes\"")]
        self.handler = self.raw[self.raw.index("player.CharacterAdded:Connect(function(character)"):
                               self.raw.index("-- the two remote connections are the player's")]

    def test_stale_character_is_guarded_after_wait_and_in_watch(self) -> None:
        for phrase in (
            "if player.Character ~= character then",
            "return",
            "task.wait(0.6)",
            "watchCharacter(character)",
        ):
            self.assertIn(phrase, self.handler, phrase)
        self.assertLess(self.handler.index("task.wait(0.6)"), self.handler.index("if player.Character ~= character then"))
        self.assertLess(self.handler.index("if player.Character ~= character then"), self.handler.index("watchCharacter(character)"))
        self.assertIn("if player.Character ~= character then", self.watch)
        self.assertLess(self.watch.index("if player.Character ~= character then"), self.watch.index("state.character = character"))

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = self.raw.rstrip().removesuffix('return "PickaxeJuiceClient ready"') + "\nprint = rawPrint\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "juice.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_fast_double_respawn_binds_only_current_rig(self) -> None:
        self.run_spec(SPEC_DOUBLE, "PASS4 R14 DOUBLE OK")

    def test_older_delayed_handler_does_not_replace_newer_bind(self) -> None:
        self.run_spec(SPEC_REVERSE, "PASS4 R14 REVERSE OK")


if __name__ == "__main__":
    unittest.main()
