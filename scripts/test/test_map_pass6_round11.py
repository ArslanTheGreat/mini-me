"""Pass 6 round 11: WorldMotion reads the live camera for distance culling."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MOTION = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotion.luau"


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
  local o = { _class = class, Name = name or "NIL", _children = {}, _signals = {}, _attrs = {} }
  function o:IsA(c)
    if self._class == c then return true end
    return c == "BasePart" and (self._class == "Part" or self._class == "Model")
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
  function o:FindFirstChildOfClass(c)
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
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetPropertyChangedSignal(k)
    if not self._signals[k] then self._signals[k] = signal() end
    return self._signals[k]
  end
  function o:Destroy() self.Parent = nil end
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
      for _, name in ipairs({ "DescendantAdded", "Heartbeat" }) do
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
local v3mt = {}
v3mt.__index = v3mt
v3mt.__sub = function(a, b) return setmetatable({ X = a.X - b.X, Y = a.Y - b.Y, Z = a.Z - b.Z, Magnitude = math.sqrt((a.X-b.X)^2 + (a.Y-b.Y)^2 + (a.Z-b.Z)^2) }, v3mt) end
v3mt.__add = function(a, b) return setmetatable({ X = a.X + b.X, Y = a.Y + b.Y, Z = a.Z + b.Z, Magnitude = math.sqrt((a.X+b.X)^2 + (a.Y+b.Y)^2 + (a.Z+b.Z)^2) }, v3mt) end
v3mt.__mul = function(a, s) return setmetatable({ X = a.X * s, Y = a.Y * s, Z = a.Z * s, Magnitude = math.sqrt((a.X*s)^2 + (a.Y*s)^2 + (a.Z*s)^2) }, v3mt) end
local function v3(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0, Magnitude = math.sqrt((x or 0)^2 + (y or 0)^2 + (z or 0)^2) }, v3mt) end
Vector3 = { new = v3, zero = v3(0, 0, 0) }
local CF = {}
CF.new = function(a, b, c)
  local pos
  if type(a) == "table" then pos = a elseif type(a) == "number" then pos = v3(a, b, c) else pos = v3(0, 0, 0) end
  return setmetatable({ Position = pos }, { __index = CF, __mul = function(p, q) return CF.new(p.Position) end })
end
function CF.Angles() return CF.new(v3(0, 0, 0)) end
CF.lookAt = function() return CF.new(v3(0, 0, 0)) end
CFrame = CF
local Color3 = { fromRGB = function(r, g, b) return { R = r, G = g, B = b } end, new = function(r, g, b) return { R = r, G = g, B = b } end }
Color3.fromRGB = Color3.fromRGB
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
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
NumberRange = { new = function(a, b) return { Min = a, Max = b } end }
NumberSequenceKeypoint = { new = function(t, v) return { Time = t, Value = v } end }
NumberSequence = { new = function(...) return {} end }
ColorSequence = { new = function(...) return {} end }
Random = { new = function() return { NextNumber = function() return 0.5 end } end }
local RUN = { Heartbeat = signal() }
local DELAYED = {}
task = {
  delay = function(seconds, fn) table.insert(DELAYED, { seconds = seconds, fn = fn }) end,
  spawn = function(fn) end,
  wait = function() return 0 end,
}
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil
local core = newInstance("Part", "GemCore")
core.Position = v3(500, 0, 0)
core.Color = Color3.fromRGB(255, 255, 255)
core.CFrame = CFrame.new(core.Position)
core.Parent = workspace
local RunService = RUN
game = {
  GetService = function(_, name)
    if name == "RunService" then return RUN end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
local function tick()
  local handler = RUN.Heartbeat.handlers[1]
  want(handler ~= nil, "heartbeat connected")
  handler(0.2)
end
local function cameraAt(x)
  local cam = newInstance("Part", "Camera")
  cam.CFrame = CFrame.new(v3(x, 0, 0))
  return cam
end
"""

SPEC_LATE = r"""
workspace.CurrentCamera = cameraAt(500)
tick()
want(core:FindFirstChild("Sparkle") ~= nil, "late camera near the core creates its Sparkle")
print("PASS6 R11 LATE OK")
"""

SPEC_SWAP = r"""
workspace.CurrentCamera = cameraAt(0)
tick()
want(core:FindFirstChild("Sparkle") == nil, "far camera keeps the core quiet")
workspace.CurrentCamera = cameraAt(500)
tick()
want(core:FindFirstChild("Sparkle") ~= nil, "replacement camera at the core wakes it")
print("PASS6 R11 SWAP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.src = MOTION.read_text(encoding="utf-8")

    def test_heartbeat_reads_the_live_camera(self) -> None:
        self.assertNotIn("local camera = workspace.CurrentCamera", self.src)
        self.assertIn("local function liveCamera()", self.src)
        self.assertIn("return workspace.CurrentCamera", self.src)
        heartbeat = self.src[self.src.index("RunService.Heartbeat:Connect"):]
        self.assertIn("local camera = liveCamera()", heartbeat)
        self.assertIn("if camera then camera.CFrame.Position else Vector3.new(0, 0, 0)", heartbeat)

    def run_motion(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "motion6.spec.luau"
            path.write_text(SHIM + "\n" + self.src + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_camera_assigned_after_load_moves_culling(self) -> None:
        self.run_motion(SPEC_LATE, "PASS6 R11 LATE OK")

    def test_replaced_camera_moves_culling(self) -> None:
        self.run_motion(SPEC_SWAP, "PASS6 R11 SWAP OK")


if __name__ == "__main__":
    unittest.main()
