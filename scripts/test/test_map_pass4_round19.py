"""Pass 4 round 19: RushHud lines fit a 320 px phone with no camera and after a camera swap."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"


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

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _signals = {}, _attrs = {}, Parent = nil }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:WaitForChild(n) return self:FindFirstChild(n) end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttributeChangedSignal(k)
    local key = "attr:" .. tostring(k)
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
  end
  function o:GetPropertyChangedSignal(k)
    local key = "prop:" .. tostring(k)
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
  end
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
      local children = rawget(t, "_children")
      if children then
        for _, child in ipairs(children) do if child.Name == k then return child end end
      end
      return nil
    end,
  })
  return o
end
Instance = { new = newInstance }

local UDim2 = {
  new = function(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end,
  fromScale = function(x, y) return { XS = x, YS = y } end,
  fromOffset = function(x, y) return { XO = x, YO = y } end,
}
local UDim = { new = function(s, o) return { S = s, O = o } end }
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
local Color3 = {
  new = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
  fromRGB = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
}
local enumCache = {}
local Enum = setmetatable({}, {
  __index = function(t, k)
    if not enumCache[k] then
      local sub = {}
      enumCache[k] = setmetatable({}, {
        __index = function(_, sk)
          if not sub[sk] then sub[sk] = { Name = sk } end
          return sub[sk]
        end,
      })
    end
    return enumCache[k]
  end,
})

local playerGui = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return playerGui end
  return nil
end
local Players = { LocalPlayer = player }
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil

local SPAWNED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}
game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    return {}
  end,
}
warn = function() end

local function makeCamera(width)
  local cam = newInstance("Camera", "Camera")
  cam.ViewportSize = { X = width, Y = 568 }
  return cam
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
__RUSH_SOURCE__
local gui = playerGui:FindFirstChild("RushHud")
want(gui ~= nil, "RushHud exists")
local line = gui:FindFirstChild("RushLine")
local carry = gui:FindFirstChild("CarryLine")
want(line ~= nil and carry ~= nil, "Rush and Carry lines exist")
local function rightEdge(frame) return frame.Position.XO + frame.Size.XO end
"""

SPEC_NO_CAMERA = r"""
want(line.Size.XO == 296, "RushLine clamps to 296 with no camera, got " .. tostring(line.Size.XO))
want(carry.Size.XO == 296, "CarryLine clamps to 296 with no camera, got " .. tostring(carry.Size.XO))
want(rightEdge(line) <= 320, "RushLine fits inside 320 px")
want(rightEdge(carry) <= 320, "CarryLine fits inside 320 px")
print("PASS4 R19 NO CAMERA OK")
"""

SPEC_REPLACED = r"""
local wide = makeCamera(1280)
workspace.CurrentCamera = wide
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(line.Size.XO == 566, "RushLine uses full width on 1280, got " .. tostring(line.Size.XO))
want(carry.Size.XO == 430, "CarryLine uses full width on 1280, got " .. tostring(carry.Size.XO))
want(rightEdge(line) <= 1280 and rightEdge(carry) <= 1280, "lines fit on 1280")
local phone = makeCamera(320)
workspace.CurrentCamera = phone
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(line.Size.XO == 296, "RushLine clamps after camera swap to 320, got " .. tostring(line.Size.XO))
want(carry.Size.XO == 296, "CarryLine clamps after camera swap to 320, got " .. tostring(carry.Size.XO))
want(rightEdge(line) <= 320 and rightEdge(carry) <= 320, "both lines fit after camera swap")
wide.ViewportSize = { X = 1280, Y = 568 }
wide:GetPropertyChangedSignal("ViewportSize"):Fire()
want(line.Size.XO == 296, "old camera resize does not reopen clipping, got " .. tostring(line.Size.XO))
want(carry.Size.XO == 296, "old camera resize leaves CarryLine inside 320")
phone.ViewportSize = { X = 390, Y = 844 }
phone:GetPropertyChangedSignal("ViewportSize"):Fire()
want(line.Size.XO == 366, "new camera viewport resize updates RushLine, got " .. tostring(line.Size.XO))
want(carry.Size.XO == 366, "new camera viewport resize updates CarryLine, got " .. tostring(carry.Size.XO))
want(rightEdge(line) <= 390 and rightEdge(carry) <= 390, "lines fit on 390")
print("PASS4 R19 REPLACED CAMERA OK")
"""


class MapPass4Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")

    def test_width_fallback_and_camera_rebind_are_present(self) -> None:
        for phrase in (
            "local function finiteNumber(value, fallback)",
            "local screen = finiteNumber(camera and camera.ViewportSize.X, 320)",
            "math.min(cap, math.max(220, screen - 24))",
            "clampedWidth(566)",
            "clampedWidth(430)",
            "local boundCamera = nil",
            "local hasBound = false",
            "if hasBound and camera == boundCamera then",
            "local function bindCamera()",
            "viewportConnection:Disconnect()",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            "bindCamera()",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertNotIn("or 1280", self.raw)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__RUSH_SOURCE__", self.raw.rstrip().removesuffix('print("[Rush] rush hud up")')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_camera_falls_back_to_320_and_both_lines_fit(self) -> None:
        self.run_spec(SPEC_NO_CAMERA, "PASS4 R19 NO CAMERA OK")

    def test_replaced_camera_resizes_both_lines_to_fit_the_screen(self) -> None:
        self.run_spec(SPEC_REPLACED, "PASS4 R19 REPLACED CAMERA OK")


if __name__ == "__main__":
    unittest.main()
