"""Pass 6 round 7: QualityClient settings panel fits 320 px and follows camera changes."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SOURCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"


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
  Activated = true, MouseEnter = true, MouseLeave = true, MouseButton1Down = true,
  MouseButton1Up = true, OnClientEvent = true, Event = true, InputBegan = true, InputEnded = true, InputEnded = true, InputBegan = true,
}

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", _children = {}, _signals = {}, _attrs = {}, destroyed = false }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:GetDescendants() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:WaitForChild(n) return self:FindFirstChild(n) end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetPropertyChangedSignal(k)
    local key = "prop:" .. tostring(k)
    if not self._signals[key] then self._signals[key] = signal() end
    return self._signals[key]
  end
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
      for _, child in ipairs(rawget(t, "_children") or {}) do
        if child.Name == k then return child end
      end
      if SIGNAL_NAMES[k] then
        local signals = rawget(t, "_signals")
        if not signals[k] then signals[k] = signal() end
        return signals[k]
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
local Color3 = { fromRGB = function(r, g, b) return { R = r, G = g, B = b } end }
TweenInfo = { new = function(...) return {} end }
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

local CloseButton = {
  make = function(parent, name)
    local b = newInstance("TextButton", name or "Close")
    b.Parent = parent
    return b
  end,
}
local Shared = {
  WaitForChild = function(_, name)
    if name == "CloseButton" then return CloseButton end
    error("no shared " .. tostring(name))
  end,
}
local RS = {
  WaitForChild = function(_, name)
    if name == "Shared" then return Shared end
    error("no replicated " .. tostring(name))
  end,
}
local guiParent = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
local Players = { LocalPlayer = player, PlayerRemoving = signal() }
local UserInputService = { InputBegan = signal(), GetFocusedTextBox = function() return nil end }
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil
workspace.DescendantAdded = signal()
workspace.DescendantRemoving = signal()
game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return RS end
    if name == "UserInputService" then return UserInputService end
    if name == "Lighting" then return {} end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end
task = { spawn = function(fn) fn() end, delay = function() end }

local function makeCamera(width, height)
  local cam = newInstance("Camera", "Camera")
  cam.ViewportSize = { X = width, Y = height or 568 }
  return cam
end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
__QUALITY_SOURCE__
local panel = guiParent:FindFirstChild("HG_Settings")
want(panel ~= nil, "settings panel exists")
"""

SPEC_NO_CAMERA = r"""
want(workspace.CurrentCamera == nil, "no camera at load")
want(panel.Size.XO == 296, "no camera uses 320 fallback, got " .. tostring(panel.Size.XO))
print("PASS6 R7 NO CAMERA OK")
"""

SPEC_SWAP = r"""
local wide = makeCamera(1280, 720)
workspace.CurrentCamera = wide
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(panel.Size.XO == 320, "wide camera gives 320 px panel, got " .. tostring(panel.Size.XO))
local phone = makeCamera(320, 568)
workspace.CurrentCamera = phone
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(panel.Size.XO == 296, "camera swap to 320 gives 296 px, got " .. tostring(panel.Size.XO))
wide.ViewportSize = { X = 1280, Y = 720 }
wide:GetPropertyChangedSignal("ViewportSize"):Fire()
want(panel.Size.XO == 296, "old camera resize is ignored, got " .. tostring(panel.Size.XO))
phone.ViewportSize = { X = 390, Y = 844 }
phone:GetPropertyChangedSignal("ViewportSize"):Fire()
want(panel.Size.XO == 320, "new camera resize to 390 caps at 320, got " .. tostring(panel.Size.XO))
print("PASS6 R7 SWAP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.src = SOURCE.read_text(encoding="utf-8")

    def test_320_fallback_and_camera_rebind_are_present(self) -> None:
        for phrase in (
            "local screen = camera and camera.ViewportSize.X or 320",
            "local boundCamera = nil",
            "local if hasBound and camera == boundCamera then".replace("local if", "if"),
            "local function bindCamera()",
            "viewportConnection:Disconnect()",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(placePanel)',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            "placePanel()",
            "panelWidth()",
            "math.min(320,",
            "ViewportSize.X",
            "screen - 24",
        ):
            self.assertIn(phrase, self.src, phrase)
        self.assertNotIn("or 1280", self.src)
        self.assertNotIn("local camera = workspace.CurrentCamera\n\tif camera then\n\t\tcamera:GetPropertyChangedSignal", self.src)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__QUALITY_SOURCE__", self.src.rstrip().removesuffix('print("[Quality] ready: G switches high and low, the row is in the settings panel. Low halves the lights and drops part shadows; HIGH restores both.")')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "quality.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_camera_uses_320_width(self) -> None:
        self.run_spec(SPEC_NO_CAMERA, "PASS6 R7 NO CAMERA OK")

    def test_camera_swap_and_resize_reflow_the_panel(self) -> None:
        self.run_spec(SPEC_SWAP, "PASS6 R7 SWAP OK")


if __name__ == "__main__":
    unittest.main()
