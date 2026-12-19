"""Pass 4 round 17: a second Deep Well Ready event keeps its toast for the full window."""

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
  MouseButton1Up = true, OnClientEvent = true, Event = true, InputBegan = true, InputEnded = true, InputEnded = true,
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
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })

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

local STATE = { dust = 1000, cost = 50, pityA = 0, pityS = 0, collection = {} }
local getState = newInstance("RemoteFunction", "GetState")
getState.InvokeServer = function() return STATE end
local pullRemote = newInstance("RemoteFunction", "Pull")
pullRemote.InvokeServer = function() return { ok = false } end
local openRemote = newInstance("RemoteEvent", "Open")
local readyEvent = newInstance("RemoteEvent", "Ready")

local remotes = newInstance("Folder", "DeepWellRemotes")
getState.Parent = remotes
pullRemote.Parent = remotes
openRemote.Parent = remotes
readyEvent.Parent = remotes

local gearOpen = newInstance("BindableEvent", "GearOpen")
gearOpen.Event = signal()
function gearOpen:Fire(...) self.Event:Fire(...) end
local deepWellOpen = newInstance("BindableEvent", "DeepWellOpen")
deepWellOpen.Event = signal()
function deepWellOpen:Fire(...) self.Event:Fire(...) end

local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
-- Round 13 close (4badffcd): DeepWellClient waits for remotes with FindFirstChild.
remotes.Parent = ReplicatedStorage
ReplicatedStorage.WaitForChild = function(self, name, timeout)
  if name == "Shared" then return Shared end
  if name == "DeepWellRemotes" then return remotes end
  if name == "GearOpen" then return gearOpen end
  if name == "DeepWellOpen" then return deepWellOpen end
  return self:FindFirstChild(name)
end

local guiParent = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
local Players = { LocalPlayer = player }
local workspace = newInstance("Workspace", "Workspace")
workspace.CurrentCamera = nil
local TweenService = { Create = function() return { Play = function() end } end }

game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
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

local function startDelay(index)
  local entry = DELAYED[index]
  if not entry then error("no delayed callback " .. tostring(index)) end
  local co = coroutine.create(entry.fn)
  local ok, wait = coroutine.resume(co, table.unpack(entry.args or {}))
  if not ok then error("delayed error: " .. tostring(wait)) end
  return co
end

local function resumeDelay(co)
  while coroutine.status(co) ~= "dead" do
    local ok, wait = coroutine.resume(co)
    if not ok then error("delayed error: " .. tostring(wait)) end
  end
end

local function runDelay(index)
  local co = startDelay(index)
  resumeDelay(co)
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
__DEEP_SOURCE__
local gui = guiParent:FindFirstChild("DeepWellGui")
want(gui ~= nil, "DeepWellGui exists")
local toast = gui:FindFirstChild("Ready")
want(toast ~= nil, "Ready toast exists")
"""

SPEC_TWO_READY = r"""
readyEvent.OnClientEvent:Fire(100)
readyEvent.OnClientEvent:Fire(220)
want(toast.Visible == true, "second ready shows the toast")
want(toast.Text == "THE DEEP WELL IS READY - 220 SHARDS", "second ready updates the text, got " .. tostring(toast.Text))
want(toast.TextTransparency == 0, "second ready starts clear")
runDelay(1)
want(toast.Visible == true, "first ready timer does not hide the second toast")
want(toast.TextTransparency == 0, "first ready timer does not fade the second toast")
want(toast.Text == "THE DEEP WELL IS READY - 220 SHARDS", "second text stays")
runDelay(2)
want(toast.Visible == false, "second ready timer hides its own toast")
want(toast.TextTransparency == 0, "toast resets transparency after hiding")
print("PASS4 R17 TWO READY OK")
"""

SPEC_MID_FADE = r"""
readyEvent.OnClientEvent:Fire(100)
local firstFade = startDelay(1)
want(toast.Visible == true, "first ready shows the toast")
want(toast.TextTransparency > 0, "first fade has started, got " .. tostring(toast.TextTransparency))
readyEvent.OnClientEvent:Fire(220)
want(toast.Text == "THE DEEP WELL IS READY - 220 SHARDS", "second ready replaces the text")
want(toast.TextTransparency == 0, "second ready restarts clear")
resumeDelay(firstFade)
want(toast.Visible == true, "first fade stops and leaves the second toast visible")
want(toast.TextTransparency == 0, "first fade does not dim the second toast")
runDelay(2)
want(toast.Visible == false, "second ready timer still hides the toast after its own fade")
print("PASS4 R17 MID FADE OK")
"""


class MapPass4Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.ready = self.raw[self.raw.index("-- The well calls out when the balance first covers a pull."):
                              self.raw.index("local function layoutAll()")]

    def test_ready_toast_uses_a_token_for_each_event(self) -> None:
        for phrase in (
            "local readyToken = 0",
            "readyToken += 1",
            "local token = readyToken",
            "if token ~= readyToken then",
            "toast.Text = \"THE DEEP WELL IS READY - \" .. tostring(dust) .. \" SHARDS\"",
            "toast.Visible = true",
            "toast.TextTransparency = 0",
            "task.delay(4, function()",
            "toast.Visible = false",
        ):
            self.assertIn(phrase, self.ready, phrase)
        self.assertGreaterEqual(self.ready.count("if token ~= readyToken then"), 3)
        first_check = self.ready.index("if token ~= readyToken then")
        delay = self.ready.index("task.delay(4, function()")
        fade = self.ready.index("toast.TextTransparency = i / 10")
        hide = self.ready.rindex("toast.Visible = false")
        self.assertLess(delay, first_check)
        self.assertLess(first_check, fade)
        self.assertLess(fade, hide)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "ready.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_two_ready_events_in_a_row_keep_the_second_toast(self) -> None:
        self.run_spec(SPEC_TWO_READY, "PASS4 R17 TWO READY OK")

    def test_second_ready_during_first_fade_cancels_the_old_fade(self) -> None:
        self.run_spec(SPEC_MID_FADE, "PASS4 R17 MID FADE OK")


if __name__ == "__main__":
    unittest.main()
