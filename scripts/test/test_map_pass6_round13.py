"""Pass 6 round 13: UltimateCinema's old watchdog cannot finish a newer cinematic."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CINEMA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"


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
    local conn = { Connected = true }
    function conn:Disconnect() self.Connected = false end
    return conn
  end
  function s:Fire(...)
    for _, fn in ipairs(table.clone(self.handlers)) do fn(...) end
  end
  return s
end
local function newInstance(class, name)
  local o = { _class = class, Name = name or "NIL", _children = {}, _signals = {}, _attrs = {} }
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
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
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
      for _, name in ipairs({ "Died", "CharacterRemoving", "RenderStepped", "InputBegan" }) do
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
local vmt = {}
vmt.__sub = function(a, b) return setmetatable({ X = a.X - b.X, Y = a.Y - b.Y, Z = a.Z - b.Z, Magnitude = math.sqrt((a.X-b.X)^2 + (a.Y-b.Y)^2 + (a.Z-b.Z)^2) }, vmt) end
vmt.__add = function(a, b) return setmetatable({ X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z, Magnitude = math.sqrt((a.X+b.X)^2 + (a.Y+b.Y)^2 + (a.Z+b.Z)^2) }, vmt) end
local function v3(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0, Magnitude = math.sqrt((x or 0)^2 + (y or 0)^2 + (z or 0)^2) }, vmt) end
local Vector3 = { new = v3, zero = v3(0, 0, 0) }
local CF = {}
CF.new = function(a, b, c)
  local pos
  if type(a) == "table" then pos = a elseif type(a) == "number" then pos = v3(a, b, c) else pos = v3(0, 0, 0) end
  return setmetatable({ Position = pos }, { __index = CF })
end
function CF.lookAt(a, b) return { Position = a, LookAt = b } end
CFrame = CF
local enumCache = {}
local Enum = setmetatable({}, { __index = function(t, k)
  if not enumCache[k] then
    local sub = {}
    enumCache[k] = setmetatable({}, { __index = function(_, sk)
      if not sub[sk] then sub[sk] = { Name = sk } end
      return sub[sk]
    end })
  end
  return enumCache[k]
end })

local player = newInstance("Player", "Tester")
local character = newInstance("Model", "Char")
local root = newInstance("Part", "HumanoidRootPart")
root.Position = v3(0, 5, 0)
root.Parent = character
local humanoid = newInstance("Humanoid", "Humanoid")
humanoid.Health = 100
humanoid.Parent = character
player.Character = character
local camera = newInstance("Part", "Camera")
camera.CameraType = Enum.CameraType.Custom
camera.CFrame = CF.new(v3(10, 0, 10))
local workspace = { CurrentCamera = camera }
local RUN = { RenderStepped = signal() }
local INPUT = { InputBegan = signal() }
game = {
  GetService = function(_, name)
    if name == "Players" then return { LocalPlayer = player } end
    if name == "RunService" then return RUN end
    if name == "UserInputService" then return INPUT end
    return {}
  end,
}
local DELAYED = {}
task = {
  delay = function(seconds, fn) table.insert(DELAYED, { seconds = seconds, fn = fn }) end,
  spawn = function(fn) end,
  wait = function() return 0 end,
}
warn = function() end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local Cinema = (function()
__CINEMA_SOURCE__
end)()
"""

SPEC_STALE = r"""
local aDone, bDone = false, false
want(Cinema.play({ seconds = 1, name = "A", family = "Ember", done = function() aDone = true end }), "A starts")
local watchdogA = DELAYED[1].fn
INPUT.InputBegan:Fire({ UserInputType = Enum.UserInputType.Touch })
want(not Cinema.playing(), "A ends on tap")
want(aDone, "A done ran")
want(camera.CameraType == Enum.CameraType.Custom, "camera restored after A")
want(Cinema.play({ seconds = 1, name = "B", family = "Tide", done = function() bDone = true end }), "B starts after A ended")
want(Cinema.playing(), "B is playing")
want(camera.CameraType == Enum.CameraType.Scriptable, "B sets the camera Scriptable")
watchdogA()
want(Cinema.playing(), "A's old watchdog must not finish B")
want(not bDone, "B done must not run from A's watchdog")
want(camera.CameraType == Enum.CameraType.Scriptable, "camera stays Scriptable for B")
local watchdogB = DELAYED[2].fn
watchdogB()
want(not Cinema.playing(), "B's own watchdog ends B")
want(bDone, "B done ran at the end")
want(camera.CameraType == Enum.CameraType.Custom, "camera restored after B")
print("PASS6 R13 STALE OK")
"""

SPEC_OWN = r"""
local bDone = false
want(Cinema.play({ seconds = 1, name = "B", family = "Tide", done = function() bDone = true end }), "B starts")
want(Cinema.playing(), "B is playing")
DELAYED[1].fn()
want(not Cinema.playing(), "B's watchdog ends it")
want(bDone, "B done ran")
want(camera.CameraType == Enum.CameraType.Custom, "camera restored")
print("PASS6 R13 OWN OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.src = CINEMA.read_text(encoding="utf-8")

    def test_play_token_guards_the_watchdog_and_finish(self) -> None:
        for phrase in (
            "local playToken = 0",
            "playToken += 1",
            "local token = playToken",
            "if finished or token ~= playToken then",
            "if token == playToken then",
            'task.delay(seconds + 0.3, function()',
            'finish("watchdog")',
        ):
            self.assertIn(phrase, self.src, phrase)

    def run_cinema(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__CINEMA_SOURCE__", self.src) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cinema6.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_old_watchdog_leaves_the_new_cinematic_running(self) -> None:
        self.run_cinema(SPEC_STALE, "PASS6 R13 STALE OK")

    def test_own_watchdog_still_finishes_its_cinematic(self) -> None:
        self.run_cinema(SPEC_OWN, "PASS6 R13 OWN OK")


if __name__ == "__main__":
    unittest.main()
