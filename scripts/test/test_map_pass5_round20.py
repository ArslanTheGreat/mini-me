"""Pass 5 round 20: TalkBox fits a 320 px phone with no camera and re-places on camera changes."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
TALK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
LAYOUT = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "HudLayout.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = { HG_bagOpen = false }
local NOW = 0
os = { clock = function() return NOW end }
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
local SIGNAL_NAMES = { Activated = true, OnClientEvent = true, InputBegan = true }
local function newInstance(class, name)
  local o = { _class = class, Name = name or "", Visible = true, Enabled = true, Text = "", TextSize = 0, _children = {}, _signals = {}, _attrs = {}, destroyed = false }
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

local HudLayout = nil
local CloseButton = {
  W = 100, H = 26, INSET = 6,
  make = function(parent, name)
    local b = newInstance("TextButton", name or "Close")
    b.AnchorPoint = Vector2.new(0, 0)
    b.Position = UDim2.new(1, -(6 + 100), 0, 6)
    b.Size = UDim2.fromOffset(100, 26)
    b.Parent = parent
    return b
  end,
}
local Shared = {
  WaitForChild = function(_, name)
    if name == "HudLayout" then return HudLayout end
    if name == "CloseButton" then return CloseButton end
    error("no shared " .. tostring(name))
  end,
}
local talkRemote = newInstance("RemoteEvent", "HG_Talk")
function talkRemote:IsA(c) return c == "RemoteEvent" end
local RS = {
  WaitForChild = function(_, name)
    if name == "Shared" then return Shared end
    if name == "HG_Talk" then return talkRemote end
    error("no replicated " .. tostring(name))
  end,
}
local guiParent = newInstance("Folder", "PlayerGui")
local hum = { WalkSpeed = 18, Parent = true }
local char = { FindFirstChildOfClass = function(_, c) if c == "Humanoid" then return hum end return nil end }
local player = newInstance("Player", "Tester")
player.Character = char
player.CharacterRemoving = signal()
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
local Players = { LocalPlayer = player }
local UserInputService = { InputBegan = signal(), GetFocusedTextBox = function() return nil end }
local Heartbeat = signal()
local RunService = { Heartbeat = Heartbeat }
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil

game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return RS end
    if name == "UserInputService" then return UserInputService end
    if name == "RunService" then return RunService end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end
task = { wait = function() return 0 end, spawn = function(fn) fn() end, delay = function(_, fn) fn() end }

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
local gui = guiParent:FindFirstChild("HG_TalkScreen")
local box = nil
if gui then
  box = gui:FindFirstChild("HG_TalkBox")
end
want(gui ~= nil and box ~= nil, "talk screen and box exist")
local close = box:FindFirstChild("Close")
want(close ~= nil, "shared close button exists")
local function inside(screenW)
  if box.Position.XO < 0 then return false end
  if box.Position.XO + box.Size.XO > screenW then return false end
  if box.Position.YO < 0 or box.Position.YO + box.Size.YO > 1000 then return false end
  if box.Size.XO + close.Position.XO + close.Size.XO > box.Size.XO then return false end
  if close.Position.YO < 0 or close.Position.YO + close.Size.YO > box.Size.YO then return false end
  return true
end
"""

SPEC_NO_CAMERA = r"""
want(workspace.CurrentCamera == nil, "no camera at load")
want(box.Size.XO == 296, "no camera uses the 320 px fallback, got " .. tostring(box.Size.XO))
want(box.Position.XO == 12, "box keeps a 12 px phone margin, got " .. tostring(box.Position.XO))
want(inside(320), "talk box and CLOSE fit inside 320 px")
talkRemote.OnClientEvent:Fire("Shopkeeper", { "Welcome to town." })
want(box.Visible == true, "talk box opens")
want(box:GetAttribute("TalkOpen") == true, "TalkOpen is true while talking")
want(hum.WalkSpeed == 0, "talking stops the walk")
want(box:GetAttribute("TalkRect") ~= nil, "TalkRect is published")
print("PASS5 R20 NO CAMERA OK")
"""

SPEC_CAMERA_SWAP = r"""
local wide = makeCamera(1280, 720)
workspace.CurrentCamera = wide
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(box.Size.XO == 340, "wide camera caps the box at 340, got " .. tostring(box.Size.XO))
want(inside(1280), "talk box fits a wide screen")
talkRemote.OnClientEvent:Fire("Shopkeeper", { "Welcome to town." })
want(box.Visible == true and hum.WalkSpeed == 0, "talk box opens and stops the walk")
local phone = makeCamera(320, 568)
workspace.CurrentCamera = phone
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(box.Size.XO == 296, "camera swap to 320 re-places the box to 296, got " .. tostring(box.Size.XO))
want(box.Position.XO == 12, "box re-places with a 12 px margin, got " .. tostring(box.Position.XO))
want(inside(320), "box and CLOSE fit after the camera swap")
local rect = box:GetAttribute("TalkRect")
want(rect and string.find(rect, ",296,110", 1, true), "TalkRect updates after the camera swap: " .. tostring(rect))
wide.ViewportSize = { X = 1280, Y = 720 }
wide:GetPropertyChangedSignal("ViewportSize"):Fire()
want(box.Size.XO == 296, "old camera resize is ignored, got " .. tostring(box.Size.XO))
phone.ViewportSize = { X = 390, Y = 844 }
phone:GetPropertyChangedSignal("ViewportSize"):Fire()
want(box.Size.XO == 340, "new camera resize to 390 gives the 340 cap, got " .. tostring(box.Size.XO))
want(box.Position.XO == 25, "box re-centres on 390, got " .. tostring(box.Position.XO))
want(inside(390), "box and CLOSE fit on 390 px")
print("PASS5 R20 CAMERA SWAP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = TALK.read_text(encoding="utf-8")
        self.layout = LAYOUT.read_text(encoding="utf-8")

    def test_320_fallback_and_camera_rebind_are_present(self) -> None:
        for phrase in (
            "Vector2.new(320, 568)",
            "local boundCamera = nil",
            "local hasBound = false",
            "if hasBound and camera == boundCamera then",
            "local function bindCamera()",
            "viewportConnection:Disconnect()",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(place)',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            "bindCamera()",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertNotIn("Vector2.new(1280, 720)", self.raw)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        layout = self.layout.rstrip()
        if layout.endswith("return HudLayout"):
            layout = layout.rsplit("return HudLayout", 1)[0]
        talk = self.raw.rstrip()
        if talk.endswith("return TalkBox"):
            talk = talk.rsplit("return TalkBox", 1)[0]
        source = (
            "HudLayout = (function()\n" + layout + "\nreturn HudLayout\nend)()\n"
            + talk + "\n" + SETUP + "\n" + spec
        )
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "talk.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_camera_falls_back_to_320_and_box_and_close_fit(self) -> None:
        self.run_spec(SPEC_NO_CAMERA, "PASS5 R20 NO CAMERA OK")

    def test_camera_swap_and_viewport_resize_re_place_the_box(self) -> None:
        self.run_spec(SPEC_CAMERA_SWAP, "PASS5 R20 CAMERA SWAP OK")


if __name__ == "__main__":
    unittest.main()
