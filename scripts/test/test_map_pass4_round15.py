"""Pass 4 round 15: the Deep Well reveal and bulk summary close before the other opens."""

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

local STATE = { dust = 1000, cost = 50, pityA = 0, pityS = 0, collection = { miner = 1 } }
local PULL_RESULTS = {}
local singleResult = {
  ok = true, rank = "A", duplicate = false, refund = 0,
  girl = { id = "miner", name = "Mica Vale", role = "MINER", line = "A steady hand." },
  dust = 950, cost = 50, pityAfter = { A = 1, S = 0 },
}
local bulkResult = {
  ok = true, dust = 550, cost = 450, pityAfter = { A = 2, S = 0 },
  results = {
    { rank = "C", girl = { name = "Mica Vale" }, duplicate = true },
    { rank = "B", girl = { name = "Pippa Posy" }, duplicate = false },
  },
}
PULL_RESULTS[1] = singleResult
PULL_RESULTS[10] = bulkResult

local getState = newInstance("RemoteFunction", "GetState")
getState.InvokeServer = function() return STATE end
local pullRemote = newInstance("RemoteFunction", "Pull")
pullRemote.InvokeServer = function(_, count) return PULL_RESULTS[count] end
local openRemote = newInstance("RemoteEvent", "Open")
local readyEvent = newInstance("RemoteEvent", "Ready")

local remotes = newInstance("Folder", "DeepWellRemotes")
getState.Parent = remotes
pullRemote.Parent = remotes
openRemote.Parent = remotes
readyEvent.Parent = remotes

local gearOpen = newInstance("BindableEvent", "GearOpen")
local deepWellOpen = newInstance("BindableEvent", "DeepWellOpen")
gearOpen.Fire = function(self, ...) self.Event:Fire(...) end
deepWellOpen.Fire = function(self, ...) self.Event:Fire(...) end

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

local function runDelay(index)
  local entry = DELAYED[index]
  if not entry then error("no delayed callback " .. tostring(index)) end
  local co = coroutine.create(entry.fn)
  while coroutine.status(co) ~= "dead" do
    local ok, wait = coroutine.resume(co, table.unpack(entry.args or {}))
    if not ok then error("delayed error: " .. tostring(wait)) end
  end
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
local pull1 = screen:FindFirstChild("PULL x1")
local pull10 = screen:FindFirstChild("PULL x10   450")
want(screen ~= nil and reveal ~= nil and summary ~= nil and pull1 ~= nil and pull10 ~= nil, "Deep Well nodes exist")
"""

SPEC_REVEAL_THEN_BULK = r"""
pull1.Activated:Fire()
want(reveal.Visible == true, "single pull opens the reveal")
want(summary.Visible == false, "bulk summary is still closed")
pull10.Activated:Fire()
want(reveal.Visible == false, "bulk pull closes the reveal before its summary")
want(summary.Visible == true, "bulk summary opens")
pull1.Activated:Fire()
want(summary.Visible == false, "single pull closes the bulk summary")
want(reveal.Visible == true, "single reveal opens after the summary closes")
pull10.Activated:Fire()
want(reveal.Visible == false and summary.Visible == true, "second bulk pull leaves only the summary")
local firstRevealTimer = DELAYED[1]
want(firstRevealTimer ~= nil, "first reveal timer exists")
runDelay(1)
want(summary.Visible == true, "old reveal timer does not hide the newer summary")
want(reveal.Visible == false, "old reveal stays closed")
print("PASS4 R15 REVEAL BULK OK")
"""

SPEC_BULK_THEN_REVEAL = r"""
pull10.Activated:Fire()
want(summary.Visible == true, "bulk summary opens")
want(reveal.Visible == false, "reveal stays closed")
pull1.Activated:Fire()
want(summary.Visible == false, "single pull closes the bulk summary before the reveal")
want(reveal.Visible == true, "single reveal opens")
print("PASS4 R15 BULK REVEAL OK")
"""


class MapPass4Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.helper = self.raw[self.raw.index("local function hideReveal()"):self.raw.index("local function tickDust")]
        self.begin = self.raw[self.raw.index("local function beginPull()"):self.raw.index("pull1.Activated:Connect")]
        self.pull1 = self.raw[self.raw.index("pull1.Activated:Connect"):self.raw.index("reveal.Activated:Connect")]
        self.pull10 = self.raw[self.raw.index("pull10.Activated:Connect"):self.raw.index("summary.Activated:Connect")]

    def test_reveal_and_summary_close_each_other_before_opening(self) -> None:
        for phrase in ("local function hideReveal()", "revealToken += 1", "reveal.Visible = false", "flash.Visible = false"):
            self.assertIn(phrase, self.helper, phrase)
        self.assertIn("summary.Visible = false", self.begin)
        self.assertIn("hideReveal()", self.begin)
        self.assertIn("summary.Visible = false", self.pull1)
        self.assertIn("hideReveal()", self.pull1)
        self.assertLess(self.pull1.index("summary.Visible = false"), self.pull1.index("reveal.Visible = true"))
        self.assertIn("hideReveal()", self.pull10)
        self.assertLess(self.pull10.index("hideReveal()"), self.pull10.index("summary.Visible = true"))
        self.assertIn("reveal.Activated:Connect(function()\n\thideReveal()\nend)", self.raw)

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

    def test_bulk_pull_finishes_while_single_reveal_is_open(self) -> None:
        self.run_spec(SPEC_REVEAL_THEN_BULK, "PASS4 R15 REVEAL BULK OK")

    def test_single_reveal_closes_bulk_summary_before_opening(self) -> None:
        self.run_spec(SPEC_BULK_THEN_REVEAL, "PASS4 R15 BULK REVEAL OK")


if __name__ == "__main__":
    unittest.main()
