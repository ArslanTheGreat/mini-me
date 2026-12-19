"""Pass 4 round 16: GearPanel and Deep Well close each other when one opens."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
GEAR = CLIENT / "GearPanel.luau"
DEEP = CLIENT / "DeepWellClient.luau"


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
  function o:Fire(...)
    local event = rawget(self, "_signals").Event
    if event then event:Fire(...) end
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

local STATE = { dust = 1000, cost = 50, pityA = 0, pityS = 0, collection = { miner = 1 } }
local singleResult = {
  ok = true, rank = "A", duplicate = false, refund = 0,
  girl = { id = "miner", name = "Mica Vale", role = "MINER", line = "A steady hand." },
  dust = 950, cost = 50, pityAfter = { A = 1, S = 0 },
}
local getState = newInstance("RemoteFunction", "GetState")
getState.InvokeServer = function() return STATE end
local pullRemote = newInstance("RemoteFunction", "Pull")
pullRemote.InvokeServer = function(_, count) return singleResult end
local openRemote = newInstance("RemoteEvent", "Open")
local readyEvent = newInstance("RemoteEvent", "Ready")
local deepRemotes = newInstance("Folder", "DeepWellRemotes")
getState.Parent = deepRemotes
pullRemote.Parent = deepRemotes
openRemote.Parent = deepRemotes
readyEvent.Parent = deepRemotes

local GEAR_STATE = {
  girls = {
    {
      id = "miner", name = "Mica Vale", health = 100, charge = 100, dustPerHit = 0,
      sockets = {
        { id = "head", part = "helmet", stat = "health", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "hands", part = "tool", stat = "Shards per hit", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "charm", part = "charm", stat = "ability charge", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
      },
    },
    {
      id = "fighter", name = "Pippa Posy", health = 100, charge = 100, dustPerHit = 0,
      sockets = {
        { id = "head", part = "helmet", stat = "health", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "hands", part = "tool", stat = "Shards per hit", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "charm", part = "charm", stat = "ability charge", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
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
-- Round 13 close (4badffcd): the clients wait for remotes with FindFirstChild.
deepRemotes.Parent = ReplicatedStorage
gearRemotes.Parent = ReplicatedStorage
ReplicatedStorage.WaitForChild = function(self, name, timeout)
  if name == "Shared" then return Shared end
  if name == "DeepWellRemotes" then return deepRemotes end
  if name == "GearRemotes" then return gearRemotes end
  local child = self:FindFirstChild(name)
  if child then return child end
  error("no replicated child " .. tostring(name))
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
do
__GEAR_SOURCE__
end
do
__DEEP_SOURCE__
end
local gearGui = guiParent:FindFirstChild("GearGui")
local gearPanel = gearGui:FindFirstChild("GearPanel")
local deepGui = guiParent:FindFirstChild("DeepWellGui")
local deepScreen = deepGui:FindFirstChild("Banner")
local deepReveal = deepGui:FindFirstChild("Reveal")
local gearBtn = nil
for _, child in ipairs(deepReveal:GetChildren()) do
  local found = child:FindFirstChild("Gear")
  if found then gearBtn = found break end
end
local gearOpen = ReplicatedStorage:FindFirstChild("GearOpen")
local deepOpen = ReplicatedStorage:FindFirstChild("DeepWellOpen")
want(gearPanel ~= nil and deepScreen ~= nil and gearBtn ~= nil, "panel and Deep Well nodes exist")
want(gearOpen ~= nil and deepOpen ~= nil, "open events exist")
"""

SPEC_DEEP_THEN_GEAR = r"""
openRemote.OnClientEvent:Fire(STATE)
want(deepScreen.Visible == true, "Deep Well opens")
want(gearPanel.Visible == false, "GearPanel stays closed")
gearBtn.Activated:Fire()
want(gearPanel.Visible == true, "GEAR button opens GearPanel")
want(deepScreen.Visible == false, "GEAR button closes Deep Well")
gearPanel.Visible = false
openRemote.OnClientEvent:Fire(STATE)
want(deepScreen.Visible == true, "Deep Well reopens")
want(gearPanel.Visible == false, "GearPanel stays closed on reopen")
print("PASS4 R16 DEEP GEAR OK")
"""

SPEC_GEAR_THEN_DEEP = r"""
openRemote.OnClientEvent:Fire(STATE)
want(deepScreen.Visible == true, "Deep Well opens")
UserInputService.InputBegan:Fire({ KeyCode = Enum.KeyCode.K }, false)
want(gearPanel.Visible == true, "K opens GearPanel")
want(deepScreen.Visible == false, "K closes Deep Well")
UserInputService.InputBegan:Fire({ KeyCode = Enum.KeyCode.K }, false)
want(gearPanel.Visible == false, "K closes GearPanel again")
openRemote.OnClientEvent:Fire(STATE)
want(deepScreen.Visible == true, "Deep Well opens again")
want(gearPanel.Visible == false, "GearPanel stays closed")
gearOpen:Fire("miner")
want(gearPanel.Visible == true, "GearOpen opens GearPanel")
want(deepScreen.Visible == false, "GearOpen closes Deep Well")
openRemote.OnClientEvent:Fire(STATE)
want(deepScreen.Visible == true, "Deep Well opens over GearPanel")
want(gearPanel.Visible == false, "Deep Well open closes GearPanel")
print("PASS4 R16 GEAR DEEP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.gear = GEAR.read_text(encoding="utf-8")
        self.deep = DEEP.read_text(encoding="utf-8")
        self.gear_open = self.gear[self.gear.index("local openEvent"):self.gear.index("UserInputService.InputBegan")]
        self.gear_key = self.gear[self.gear.index("UserInputService.InputBegan"):self.gear.index("task.spawn(function()\n\ttask.wait(2)")]
        self.gear_btn = self.deep[self.deep.index("gearBtn.Activated:Connect"):self.deep.index("local skipLabel")]
        self.deep_open = self.deep[self.deep.index("openRemote.OnClientEvent:Connect"):self.deep.index("closeBtn.Activated:Connect")]
        self.close_helper = self.deep[self.deep.index("local function closeDeepWell()"):self.deep.index("-- The well calls out")]

    def test_each_panel_closes_the_other_before_opening(self) -> None:
        for phrase in (
            'openEvent.Name = "GearOpen"',
            'deepOpenEvent.Name = "DeepWellOpen"',
            "deepOpenEvent.Event:Connect(function()",
            "panel.Visible = false",
            "openEvent.Event:Connect(function(girlId)",
            "refresh()",
            "panel.Visible = true",
        ):
            self.assertIn(phrase, self.gear_open, phrase)
        self.assertIn("openEvent:Fire(activeGirl)", self.gear_key)
        for phrase in ("screen.Visible = false", "gearOpen:Fire(shownGirl)"):
            self.assertIn(phrase, self.gear_btn, phrase)
        self.assertLess(self.gear_btn.index("screen.Visible = false"), self.gear_btn.index("gearOpen:Fire(shownGirl)"))
        for phrase in ("deepWellOpen:Fire()", "screen.Visible = true"):
            self.assertIn(phrase, self.deep_open, phrase)
        self.assertLess(self.deep_open.index("deepWellOpen:Fire()"), self.deep_open.index("screen.Visible = true"))
        for phrase in ("screen.Visible = false", "summary.Visible = false", "hideReveal()"):
            self.assertIn(phrase, self.close_helper, phrase)
        self.assertIn("gearOpen.Event:Connect", self.close_helper)
        self.assertIn("closeDeepWell()", self.close_helper)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        gear = self.gear.rstrip().removesuffix('return "GearPanel ready"')
        deep = self.deep.rstrip().removesuffix('return "DeepWellClient ready"')
        source = SETUP.replace("__GEAR_SOURCE__", gear).replace("__DEEP_SOURCE__", deep) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "panels.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_gear_button_in_deep_well_closes_deep_well(self) -> None:
        self.run_spec(SPEC_DEEP_THEN_GEAR, "PASS4 R16 DEEP GEAR OK")

    def test_k_and_gear_open_close_deep_well_and_deep_well_closes_gear(self) -> None:
        self.run_spec(SPEC_GEAR_THEN_DEEP, "PASS4 R16 GEAR DEEP OK")


if __name__ == "__main__":
    unittest.main()
