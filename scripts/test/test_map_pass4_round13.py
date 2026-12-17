"""Pass 4 round 13: the collection page and the reveal close on respawn."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CARDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = {}
local function signal()
  local s = { handlers = {}, disconnected = 0 }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    local conn = { Connected = true }
    function conn:Disconnect()
      if self.Connected then
        self.Connected = false
        s.disconnected += 1
      end
    end
    return conn
  end
  function s:Fire(...)
    for _, fn in ipairs(self.handlers) do fn(...) end
  end
  return s
end

local SIGNAL_NAMES = {
  Activated = true, MouseButton1Click = true, OnClientEvent = true, InputBegan = true,
  Heartbeat = true, CharacterAdded = true, Changed = true, Triggered = true,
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
  function o:ClearAllChildren()
    for _, child in ipairs(self._children) do child.Parent = nil end
    self._children = {}
  end
  function o:Destroy()
    self.destroyed = true
    self.Parent = nil
  end
  function o:GetPropertyChangedSignal(name)
    if not self._signals[name] then self._signals[name] = signal() end
    return self._signals[name]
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
      if k == "AbsoluteSize" then return { X = 320, Y = 480 } end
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

local UDim2 = {}
function UDim2.new(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end
function UDim2.fromScale(x, y) return { XS = x, YS = y } end
function UDim2.fromOffset(x, y) return { XO = x, YO = y } end
local UDim = {}
function UDim.new(s, o) return { S = s, O = o } end
local Vector2 = {}
function Vector2.new(x, y) return { X = x, Y = y } end
local Vector3 = {}
function Vector3.new(x, y, z) return { X = x, Y = y, Z = z } end
local Color3 = {}
function Color3.fromRGB(r, g, b) return { R = r, G = g, B = b } end
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })

local CURRENT_STATE = {
  girls = {
    { id = "mica", name = "Mica Vale", role = "Miner", rarity = "common", family = "vale", met = true, bond = 0 },
  },
  party = { "mica" },
}

local HudLayout = {
  MARGIN = 12, CARD_W = 100, CARD_H = 150, CARD_GAP = 8,
  displayName = function(s) return s end,
  cardColumns = function() return 4 end,
}
local CloseButton = {
  W = 100, INSET = 6,
  make = function(parent)
    local b = newInstance("TextButton", "Close")
    b.Parent = parent
    return b
  end,
}
local CardArt = { byId = {}, rarityInk = {}, draw = function() end }
local Roster = { families = {}, tiers = {} }
local Shared = {
  WaitForChild = function(_, name)
    if name == "HudLayout" then return HudLayout end
    if name == "CloseButton" then return CloseButton end
    if name == "CardArt" then return CardArt end
    if name == "Roster" then return Roster end
    error("no shared child " .. tostring(name))
  end,
}

local remotes = newInstance("Folder", "GirlCardRemotes")
local StateFn = newInstance("RemoteFunction", "State")
StateFn.InvokeServer = function() return CURRENT_STATE end
StateFn.Parent = remotes
local PartyFn = newInstance("RemoteFunction", "SetParty")
PartyFn.InvokeServer = function(_, list) return CURRENT_STATE end
PartyFn.Parent = remotes
local ChangedEv = newInstance("RemoteEvent", "Changed")
ChangedEv.OnClientEvent = signal()
ChangedEv.Parent = remotes
local RevealEv = newInstance("RemoteEvent", "Reveal")
RevealEv.OnClientEvent = signal()
RevealEv.Parent = remotes

local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
ReplicatedStorage.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  return ReplicatedStorage:FindFirstChild(name)
end
ReplicatedStorage.FindFirstChild = function(_, name)
  if name == "GirlCardRemotes" then return remotes end
  return nil
end

local guiParent = newInstance("Folder", "PlayerGui")
local player = newInstance("Player", "Tester")
player.WaitForChild = function(_, name)
  if name == "PlayerGui" then return guiParent end
  return nil
end
player.CharacterAdded = signal()

local UserInputService = {
  InputBegan = signal(),
  GetFocusedTextBox = function() return nil end,
}
local RunService = { Heartbeat = signal() }
local workspace = { CurrentCamera = nil, FindFirstChild = function() return nil end }
local Players = { LocalPlayer = player }

game = {
  GetService = function(_, name)
    if name == "Players" then return Players end
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    if name == "UserInputService" then return UserInputService end
    if name == "RunService" then return RunService end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end

local SPAWNED = {}
local SUSPENDED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(_, fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function fireAsync(sig, ...)
  for _, fn in ipairs(sig.handlers) do
    local co = coroutine.create(fn)
    local ok, wait = coroutine.resume(co, ...)
    if not ok then error("handler error: " .. tostring(wait)) end
    if coroutine.status(co) == "suspended" then table.insert(SUSPENDED, co) end
  end
end

local function resumeAll()
  local list = SUSPENDED
  SUSPENDED = {}
  for _, co in ipairs(list) do
    local ok, wait = coroutine.resume(co)
    if not ok then error("resume error: " .. tostring(wait)) end
    if coroutine.status(co) == "suspended" then table.insert(SUSPENDED, co) end
  end
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
__CARDS_SOURCE__
local gui = guiParent:FindFirstChild("GirlCards")
want(gui ~= nil, "GirlCards ScreenGui exists")
local page = gui:FindFirstChild("Collection")
local cinema = gui:FindFirstChild("Reveal")
local cinemaCard = cinema:FindFirstChild("Card")
local revealChip = gui:FindFirstChild("CardChip")
want(page ~= nil and cinema ~= nil and cinemaCard ~= nil and revealChip ~= nil, "card UI nodes exist")
"""

SPEC_PAGE = r"""
want(gui.ResetOnSpawn == false, "ResetOnSpawn stays false")
_G.HG_openCards(true)
want(page.Visible == true, "collection page opens")
fireAsync(player.CharacterAdded)
want(page.Visible == false, "respawn closes the collection page immediately")
resumeAll()
want(page.Visible == false, "collection page stays closed after the respawn refresh")
print("PASS4 R13 PAGE OK")
"""

SPEC_REVEAL = r"""
_G.HG_openCards(true)
want(page.Visible == true, "collection page opens")
RevealEv.OnClientEvent:Fire(CURRENT_STATE, "mica")
want(revealChip.Visible == true, "reveal chip is shown")
revealChip.Activated:Fire()
want(cinema.Visible == true, "reveal opens")
want(page.Visible == true, "collection page is still open before respawn")
local marker = newInstance("Frame", "Marker")
marker.Parent = cinemaCard
want(#cinemaCard:GetChildren() == 1, "reveal card has a child before respawn")
local heartbeatBefore = RunService.Heartbeat.disconnected
local inputBefore = UserInputService.InputBegan.disconnected
fireAsync(player.CharacterAdded)
want(page.Visible == false, "respawn closes the collection page")
want(cinema.Visible == false, "respawn closes the reveal")
want(#cinemaCard:GetChildren() == 0, "respawn clears the reveal card")
want(RunService.Heartbeat.disconnected > heartbeatBefore, "respawn disconnects the reveal heartbeat")
want(UserInputService.InputBegan.disconnected > inputBefore, "respawn disconnects the reveal skip input")
resumeAll()
want(page.Visible == false and cinema.Visible == false, "both stay closed after the respawn refresh")
print("PASS4 R13 REVEAL OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CARDS.read_text(encoding="utf-8")
        self.handler = self.raw[self.raw.index("player.CharacterAdded:Connect"):self.raw.index("task.spawn(function()\n\tstate = StateFn:InvokeServer()")]
        self.end = self.raw[self.raw.index("local function endReveal()"):self.raw.index("playReveal = function(girlId)")]

    def test_respawn_handler_closes_page_and_reveal(self) -> None:
        for phrase in (
            "page.Visible = false",
            "endReveal()",
            "task.wait(0.6)",
            "shoulder = nil",
            "refreshAllNow()",
        ):
            self.assertIn(phrase, self.handler, phrase)
        self.assertLess(self.handler.index("page.Visible = false"), self.handler.index("endReveal()"))
        self.assertLess(self.handler.index("endReveal()"), self.handler.index("task.wait(0.6)"))
        self.assertIn("gui.ResetOnSpawn = false", self.raw)
        for phrase in (
            "cinema.Visible = false",
            "cinemaCard:ClearAllChildren()",
            "cinemaConn:Disconnect()",
            "skipConn:Disconnect()",
        ):
            self.assertIn(phrase, self.end, phrase)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__CARDS_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cards.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_respawn_closes_open_collection_page(self) -> None:
        self.run_spec(SPEC_PAGE, "PASS4 R13 PAGE OK")

    def test_respawn_closes_open_page_and_reveal(self) -> None:
        self.run_spec(SPEC_REVEAL, "PASS4 R13 REVEAL OK")


if __name__ == "__main__":
    unittest.main()
