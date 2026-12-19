"""Pass 4 round 20: GearPanel status stays above its bottom buttons at 320 px."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GEAR = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"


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

local GEAR_STATE = {
  girls = {
    {
      id = "miner", name = "Mica Vale", health = 100, charge = 100, dustPerHit = 1,
      sockets = {
        { id = "head", part = "helmet", stat = "health", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "hands", part = "tool", stat = "Shards per hit", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "charm", part = "charm", stat = "charge", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
      },
    },
  },
}
local gearRemotes = newInstance("Folder", "GearRemotes")
for _, name in ipairs({ "State", "Best", "Clear", "Equip" }) do
  local fn = newInstance("RemoteFunction", name)
  fn.InvokeServer = function() return GEAR_STATE end
  fn.Parent = gearRemotes
end
local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
-- Round 13 close (4badffcd): GearPanel waits for GearRemotes with FindFirstChild.
gearRemotes.Parent = ReplicatedStorage
ReplicatedStorage.WaitForChild = function(self, name)
  if name == "Shared" then return Shared end
  if name == "GearRemotes" then return gearRemotes end
  return self:FindFirstChild(name)
end
local guiParent = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
local Players = { LocalPlayer = player }
local UserInputService = {
  InputBegan = signal(),
  GetFocusedTextBox = function() return nil end,
}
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

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
__GEAR_SOURCE__
local gearGui = guiParent:FindFirstChild("GearGui")
want(gearGui ~= nil, "GearGui exists")
local panel = gearGui:FindFirstChild("GearPanel")
want(panel ~= nil, "GearPanel exists")
local status = nil
for _, child in ipairs(panel:GetChildren()) do
  if child:IsA("TextLabel") and child.TextWrapped == true then status = child end
end
want(status ~= nil, "status label exists")
local fitBest, takeOff = nil, nil
for _, child in ipairs(panel:GetChildren()) do
  if child:IsA("TextButton") and child.Text == "EQUIP BEST" then fitBest = child end
  if child:IsA("TextButton") and child.Text == "TAKE ALL OFF" then takeOff = child end
end
want(fitBest ~= nil and takeOff ~= nil, "bottom buttons exist")
local function bottom(label) return label.Position.YO + label.Size.YO end
"""

SPEC_320 = r"""
want(panel.Size.XO == 296, "panel is 296 px at 320, got " .. tostring(panel.Size.XO))
want(status.Position.YO == 330, "status starts at 330, got " .. tostring(status.Position.YO))
want(status.Size.YO == 54, "status box is 54 px tall for wrapped lines, got " .. tostring(status.Size.YO))
want(status.Size.XO == 268, "status width is panel width minus 28, got " .. tostring(status.Size.XO))
want(status.TextTruncate == Enum.TextTruncate.AtEnd, "status truncates to its box")
want(status.TextYAlignment == Enum.TextYAlignment.Top, "status draws from its top edge")
want(bottom(status) <= fitBest.Position.YO, "status never reaches EQUIP BEST: " .. tostring(bottom(status)) .. " vs " .. tostring(fitBest.Position.YO))
want(bottom(status) <= takeOff.Position.YO, "status never reaches TAKE ALL OFF")
want(bottom(fitBest) <= panel.Size.YO, "EQUIP BEST fits inside panel")
want(bottom(takeOff) <= panel.Size.YO, "TAKE ALL OFF fits inside panel")
want(fitBest.Position.XO + fitBest.Size.XO <= 296, "EQUIP BEST fits width")
want(takeOff.Position.XO + takeOff.Size.XO <= 296, "TAKE ALL OFF fits width")
print("PASS4 R20 GEAR 320 OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GEAR.read_text(encoding="utf-8")

    def test_status_box_and_button_row_are_ordered(self) -> None:
        for phrase in (
            "status.Position = UDim2.fromOffset(14, 330)",
            "status.Size = UDim2.fromOffset(panelWidth() - 28, 54)",
            "status.TextWrapped = true",
            "status.TextTruncate = Enum.TextTruncate.AtEnd",
            "status.TextYAlignment = Enum.TextYAlignment.Top",
            "b.Position = UDim2.fromOffset(12 + slot * (width + 6), 392)",
            "panel.Size = UDim2.fromOffset(w, 456)",
            "fitBest.Position = UDim2.fromOffset(12, 392)",
            "takeOff.Position = UDim2.fromOffset(12 + bw + 6, 392)",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertNotIn("fromOffset(12, 354)", self.raw)
        self.assertNotIn("fromOffset(w - 28, 18)", self.raw)
        self.assertNotIn("fromOffset(panelWidth() - 28, 18)", self.raw)

    def test_layout_arithmetic_keeps_status_clear_at_320_and_wider(self) -> None:
        for screen in (320, 360, 390, 1280):
            w = min(352, max(240, screen - 24))
            status_top, status_height = 330, 54
            status_bottom = status_top + status_height
            button_y, button_height = 392, 44
            panel_h = 456
            self.assertLessEqual(14 + (w - 28), w, f"status fits width at {screen}")
            self.assertLessEqual(status_bottom + 8, button_y, f"status clears buttons at {screen}")
            self.assertLessEqual(button_y + button_height, panel_h, f"buttons fit panel at {screen}")
            self.assertGreaterEqual(status_height, 3 * 16, "status box holds three lines of 13 px text")
        self.assertEqual(268, 296 - 28)
        self.assertEqual(384, 330 + 54)
        self.assertLessEqual(384 + 8, 392)
        # The old 18 px status box wrapped into the button row at y 354.
        self.assertGreater(330 + 18, 354 - 16)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__GEAR_SOURCE__", self.raw.rstrip().removesuffix('return "GearPanel ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gear.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_gear_panel_at_320_with_no_camera_keeps_status_above_buttons(self) -> None:
        self.run_spec(SPEC_320, "PASS4 R20 GEAR 320 OK")


if __name__ == "__main__":
    unittest.main()
