"""Pass 5 round 19: Deep Well fits a 320 px phone with no camera and after a camera swap."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"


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
  local o = { _class = class, Name = name or "", _children = {}, _signals = {}, _attrs = {}, Parent = nil, destroyed = false }
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:GetDescendants() return {} end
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
local Color3 = {
  new = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
  fromRGB = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end,
}
local ColorSequence = { new = function(...) return {} end }
local ColorSequenceKeypoint = { new = function(...) return {} end }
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
    if name == "CloseButton" then return CloseButton end
    error("no shared " .. tostring(name))
  end,
}

local STATE = { dust = 1000, cost = 50, pityA = 0, pityS = 0, collection = { miner = 1 } }
local remotes = newInstance("Folder", "DeepWellRemotes")
local getState = newInstance("RemoteFunction", "GetState")
getState.InvokeServer = function() return STATE end
getState.Parent = remotes
local pullRemote = newInstance("RemoteFunction", "Pull")
pullRemote.InvokeServer = function() return { ok = false, cost = 50, dust = 1000 } end
pullRemote.Parent = remotes
local openRemote = newInstance("RemoteEvent", "Open")
openRemote.Parent = remotes
local readyEvent = newInstance("RemoteEvent", "Ready")
readyEvent.Parent = remotes

local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
-- Round 13 close (4badffcd): DeepWellClient waits for remotes with FindFirstChild.
remotes.Parent = ReplicatedStorage
ReplicatedStorage.WaitForChild = function(self, name, timeout)
  if name == "Shared" then return Shared end
  if name == "DeepWellRemotes" then return remotes end
  return self:FindFirstChild(name)
end

local guiParent = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
local Players = { LocalPlayer = player }
local UserInputService = { InputBegan = signal(), GetFocusedTextBox = function() return nil end }
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil
local TweenService = { Create = function() return { Play = function() end } end }

game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "UserInputService" then return UserInputService end
    if name == "TweenService" then return TweenService end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end

local SPAWNED = {}
local DELAYED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(seconds, fn, ...) table.insert(DELAYED, { seconds = seconds, fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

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
__DEEP_SOURCE__
local gui = guiParent:FindFirstChild("DeepWellGui")
want(gui ~= nil, "DeepWellGui exists")
local screen = gui:FindFirstChild("Banner")
local reveal = gui:FindFirstChild("Reveal")
local summary = gui:FindFirstChild("Bulk")
local ready = gui:FindFirstChild("Ready")
want(screen ~= nil and reveal ~= nil and summary ~= nil and ready ~= nil, "Deep Well nodes exist")
local close = screen:FindFirstChild("Close")
local pull1 = screen:FindFirstChild("PULL x1")
local pull10 = screen:FindFirstChild("PULL x10   450")
local card = reveal:FindFirstChildOfClass("Frame")
local summaryCard = summary:FindFirstChildOfClass("Frame")
local gearBtn = card:FindFirstChild("Gear")
want(close ~= nil and pull1 ~= nil and pull10 ~= nil and card ~= nil and summaryCard ~= nil and gearBtn ~= nil, "controls exist")
local function closeRight(screenW)
  return screenW + close.Position.XO + close.Size.XO
end
local function fits(screenW)
  if screen.Size.XO > screenW then return false end
  if closeRight(screen.Size.XO) > screen.Size.XO then return false end
  if pull1.Position.XO + pull1.Size.XO > screen.Size.XO then return false end
  if pull10.Position.XO + pull10.Size.XO > screen.Size.XO then return false end
  if gearBtn.Position.XO + gearBtn.Size.XO > card.Size.XO then return false end
  if card.Size.XO > screenW then return false end
  if summaryCard.Size.XO > screenW then return false end
  if ready.Size.XO > screenW then return false end
  return true
end
"""

SPEC_NO_CAMERA = r"""
want(workspace.CurrentCamera == nil, "no camera at load")
want(screen.Size.XO == 296, "no camera uses the 320 px fallback, got " .. tostring(screen.Size.XO))
want(fits(320), "banner, CLOSE, pulls, card, gear and toast fit 320 px")
want(pull1.Position.XO + pull1.Size.XO <= screen.Size.XO, "PULL x1 fits the banner")
want(pull10.Position.XO + pull10.Size.XO <= screen.Size.XO, "PULL x10 fits the banner")
want(closeRight(screen.Size.XO) <= screen.Size.XO, "CLOSE fits the banner")
want((320 - screen.Size.XO) / 2 >= 12, "banner keeps a phone margin")
print("PASS5 R19 NO CAMERA OK")
"""

SPEC_CAMERA_SWAP = r"""
local wide = makeCamera(1280, 720)
workspace.CurrentCamera = wide
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(screen.Size.XO == 600, "wide camera gives the 600 px banner, got " .. tostring(screen.Size.XO))
want(fits(1280), "controls fit on a wide screen")
local phone = makeCamera(320, 568)
workspace.CurrentCamera = phone
workspace:GetPropertyChangedSignal("CurrentCamera"):Fire()
want(screen.Size.XO == 296, "camera swap to 320 clamps the banner, got " .. tostring(screen.Size.XO))
want(fits(320), "controls fit after the camera swap")
wide.ViewportSize = { X = 1280, Y = 720 }
wide:GetPropertyChangedSignal("ViewportSize"):Fire()
want(screen.Size.XO == 296, "old camera resize is ignored, got " .. tostring(screen.Size.XO))
phone.ViewportSize = { X = 390, Y = 844 }
phone:GetPropertyChangedSignal("ViewportSize"):Fire()
want(screen.Size.XO == 366, "new camera resize to 390 gives 366, got " .. tostring(screen.Size.XO))
want(fits(390), "controls fit on 390 px")
print("PASS5 R19 CAMERA SWAP OK")
"""


class MapPass5Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")

    def test_320_fallback_and_camera_rebind_are_present(self) -> None:
        for phrase in (
            "return finiteNumber(camera and camera.ViewportSize.X, 320)",
            "local boundCamera = nil",
            "local hasBound = false",
            "if hasBound and camera == boundCamera then",
            "local function bindCamera()",
            "viewportConnection:Disconnect()",
            'camera:GetPropertyChangedSignal("ViewportSize"):Connect(layoutAll)',
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
            "bindCamera()",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertNotIn("or 1280", self.raw)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_camera_falls_back_to_320_and_all_controls_fit(self) -> None:
        self.run_spec(SPEC_NO_CAMERA, "PASS5 R19 NO CAMERA OK")

    def test_camera_swap_and_viewport_resize_fit_the_screen(self) -> None:
        self.run_spec(SPEC_CAMERA_SWAP, "PASS5 R19 CAMERA SWAP OK")


if __name__ == "__main__":
    unittest.main()
