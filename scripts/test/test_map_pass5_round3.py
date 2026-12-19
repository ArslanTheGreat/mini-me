"""Pass 5 round 3: GearPanel and GirlCards ignore fast double-taps and stale replies."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
GEAR = CLIENT / "GearPanel.luau"
CARDS = CLIENT / "GirlCardsClient.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


CARD_SHIM = r"""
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
  local o = { _class = class, Name = name or "NIL", _children = {}, _signals = {}, _attrs = {}, Parent = nil, destroyed = false }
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
    local p = rawget(self, "_parent")
    if p and p._children then
      for i, c in ipairs(p._children) do
        if c == self then table.remove(p._children, i); break end
      end
    end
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
local enumCache = {}
local Enum = setmetatable({}, { __index = function(t, k)
  if not enumCache[k] then
    local sub = {}
    enumCache[k] = setmetatable({}, { __index = function(_, sk)
      if not sub[sk] then sub[sk] = { Name = sk } end
      return sub[sk]
    end })
  end
  return enumCache[k]
end })

local CURRENT_STATE = {
  girls = {
    { id = "mica", name = "Mica Vale", role = "Miner", rarity = "common", family = "vale", met = true, bond = 0 },
    { id = "pippa", name = "Pippa Posy", role = "Fighter", rarity = "common", family = "vale", met = true, bond = 0 },
  },
  party = { "mica", "pippa" },
}
local SERVER_STATE = CURRENT_STATE
local PartyFn = nil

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
local Roster = { families = {}, tiers = { "common" } }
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
StateFn.InvokeServer = function() return SERVER_STATE end
StateFn.Parent = remotes
local PartyCalls = {}
local YIELD_PARTY = false
local PARTY_REPLY = nil
PartyFn = newInstance("RemoteFunction", "SetParty")
PartyFn.InvokeServer = function(_, list)
  table.insert(PartyCalls, table.clone(list))
  if YIELD_PARTY then coroutine.yield("party") end
  return PARTY_REPLY or SERVER_STATE
end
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
  for _, entry in ipairs(sig.handlers) do
    local fn = type(entry) == "table" and entry.fn or entry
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

CARD_SETUP = r"""
__CARDS_SOURCE__
local gui = guiParent:FindFirstChild("GirlCards")
local page = gui:FindFirstChild("Collection")
want(gui ~= nil and page ~= nil, "GirlCards UI exists")
local function edgeButton(id)
  local edge = gui:FindFirstChild("Party edge")
  local slot = edge:FindFirstChild("Slot " .. id)
  if not slot then return nil end
  for _, c in ipairs(slot:GetChildren()) do
    if c:IsA("TextButton") then return c end
  end
  return nil
end
local function pageButton(id)
  local scroll = page:FindFirstChild("Scroll")
  if not scroll then return nil end
  for _, block in ipairs(scroll:GetChildren()) do
    if block:IsA("Frame") then
      local grid = block:FindFirstChild("Grid")
      if grid then
        local slot = grid:FindFirstChild("Card slot " .. id)
        if slot then
          for _, c in ipairs(slot:GetChildren()) do
            if c:IsA("TextButton") then return c end
          end
        end
      end
    end
  end
  return nil
end
"""

SPEC_CARDS = r"""
ChangedEv.OnClientEvent:Fire(CURRENT_STATE)
want(edgeButton("pippa") ~= nil, "two-girl party shows pippa on the edge")
want(edgeButton("mica") == nil, "the lead girl is not also on the edge")

-- rapid double tap on the edge swap: one request only
YIELD_PARTY = true
local callsBefore = #PartyCalls
fireAsync(edgeButton("pippa").Activated)
want(#PartyCalls == callsBefore + 1, "first edge tap sends one SetParty call")
want(#SUSPENDED == 1, "first edge tap waits on its reply")
fireAsync(edgeButton("pippa").Activated)
want(#PartyCalls == callsBefore + 1, "second edge tap during the first sends no call")
local SWAPPED = {
  girls = CURRENT_STATE.girls,
  party = { "pippa", "mica" },
}
PARTY_REPLY = SWAPPED
SERVER_STATE = SWAPPED
resumeAll()
YIELD_PARTY = false
want(#PartyCalls == callsBefore + 1, "still one SetParty call after the reply")
want(edgeButton("mica") ~= nil and edgeButton("pippa") == nil, "newest party leads and the edge redrew")

-- rapid double tap on the collection page card: one request only
_G.HG_openCards(true)
want(page.Visible == true, "collection page opens")
callsBefore = #PartyCalls
YIELD_PARTY = true
fireAsync(pageButton("mica").Activated)
want(#PartyCalls == callsBefore + 1, "first page tap sends one SetParty call")
want(#SUSPENDED == 1, "first page tap waits on its reply")
fireAsync(pageButton("mica").Activated)
want(#PartyCalls == callsBefore + 1, "second page tap during the first sends no call")

-- a newer Changed state lands while the old page reply is in flight
local PUSHED = {
  girls = CURRENT_STATE.girls,
  party = { "mica", "pippa" },
}
SERVER_STATE = PUSHED
ChangedEv.OnClientEvent:Fire(PUSHED)
want(edgeButton("pippa") ~= nil and edgeButton("mica") == nil, "Changed pushed party renders")
PARTY_REPLY = SWAPPED
resumeAll()
YIELD_PARTY = false
want(#PartyCalls == callsBefore + 1, "stale page reply sends no extra call")
want(edgeButton("pippa") ~= nil and edgeButton("mica") == nil, "stale page reply does not overwrite the newer party")

-- the lock releases after the stale reply: R rotates once and works
callsBefore = #PartyCalls
PARTY_REPLY = SWAPPED
SERVER_STATE = SWAPPED
fireAsync(UserInputService.InputBegan, { KeyCode = Enum.KeyCode.R }, false)
want(#PartyCalls == callsBefore + 1, "R sends one SetParty call after the stale reply")
want(edgeButton("mica") ~= nil and edgeButton("pippa") == nil, "R rotates the party once")
print("PASS5 R3 CARDS OK")
"""

GEAR_SHIM = r"""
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
  local o = { _class = class, Name = name or "NIL", _children = {}, _signals = {}, _attrs = {}, Parent = nil, destroyed = false }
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
      id = "miner", name = "Mica Vale", health = 100, charge = 100, dustPerHit = 0,
      sockets = {
        { id = "head", part = "helmet", stat = "health", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "hands", part = "tool", stat = "Shards per hit", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
        { id = "charm", part = "charm", stat = "ability charge", grade = "", label = "empty", value = 0, carried = 0, colour = Color3.fromRGB(70, 68, 80) },
      },
    },
  },
}
local GEAR_CALLS = {}
local STATE_CALLS = 0
local YIELD_ACTION = false
local BEST_REPLY = GEAR_STATE
local EQUIP_REPLY = GEAR_STATE
local CLEAR_REPLY = GEAR_STATE
local gearRemotes = newInstance("Folder", "GearRemotes")
local stateFn = newInstance("RemoteFunction", "State")
stateFn.InvokeServer = function() STATE_CALLS += 1; return GEAR_STATE end
stateFn.Parent = gearRemotes
for _, name in ipairs({ "Best", "Clear" }) do
  local fn = newInstance("RemoteFunction", name)
  fn.InvokeServer = function()
    table.insert(GEAR_CALLS, name)
    if YIELD_ACTION then coroutine.yield(name) end
    if name == "Best" then return BEST_REPLY end
    return CLEAR_REPLY
  end
  fn.Parent = gearRemotes
end
local equipFn = newInstance("RemoteFunction", "Equip")
equipFn.InvokeServer = function(_, girlId, socket)
  table.insert(GEAR_CALLS, "Equip")
  if YIELD_ACTION then coroutine.yield("Equip") end
  return EQUIP_REPLY
end
equipFn.Parent = gearRemotes

local ReplicatedStorage = newInstance("ReplicatedStorage", "ReplicatedStorage")
-- Round 13 close (4badffcd): GearPanel waits for GearRemotes with FindFirstChild.
gearRemotes.Parent = ReplicatedStorage
ReplicatedStorage.WaitForChild = function(self, name, timeout)
  if name == "Shared" then return Shared end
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
local SUSPENDED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(seconds, fn, ...) table.insert(SPAWNED, { seconds = seconds, fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function fireAsync(sig, ...)
  for _, entry in ipairs(sig.handlers) do
    local fn = type(entry) == "table" and entry.fn or entry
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

GEAR_SETUP = r"""
__GEAR_SOURCE__
local gui = guiParent:FindFirstChild("GearGui")
local panel = gui:FindFirstChild("GearPanel")
want(gui ~= nil and panel ~= nil, "GearPanel exists")
local function findButton(root, text)
  for _, child in ipairs(root:GetChildren()) do
    if child:IsA("TextButton") and child.Text == text then return child end
    local found = findButton(child, text)
    if found then return found end
  end
  return nil
end
local function callsFor(name)
  local n = 0
  for _, got in ipairs(GEAR_CALLS) do if got == name then n += 1 end end
  return n
end
"""

SPEC_GEAR = r"""
local gearOpen = ReplicatedStorage:FindFirstChild("GearOpen")
gearOpen:Fire("miner")
want(panel.Visible == true, "GearPanel opens")
local function doubleTap(text, remoteName)
  local b = findButton(panel, text)
  want(b ~= nil, text .. " button exists")
  local before = callsFor(remoteName)
  YIELD_ACTION = true
  fireAsync(b.Activated)
  want(callsFor(remoteName) == before + 1, text .. " first tap sends one call")
  want(#SUSPENDED == 1, text .. " first tap waits on its reply")
  fireAsync(b.Activated)
  want(callsFor(remoteName) == before + 1, text .. " second fast tap sends no call")
  resumeAll()
  YIELD_ACTION = false
  want(callsFor(remoteName) == before + 1, text .. " one call after the reply")
end

-- FIT double tap with an open refresh while busy
local b = findButton(panel, "FIT")
want(b ~= nil, "FIT button exists")
local fitBefore = callsFor("Equip")
local stateBefore = STATE_CALLS
YIELD_ACTION = true
fireAsync(b.Activated)
want(callsFor("Equip") == fitBefore + 1, "FIT first tap sends one Equip call")
gearOpen:Fire("miner")
want(STATE_CALLS == stateBefore, "refresh is skipped while an action is in flight")
fireAsync(b.Activated)
want(callsFor("Equip") == fitBefore + 1, "second FIT tap during the first sends no call")
resumeAll()
YIELD_ACTION = false
gearOpen:Fire("miner")
want(STATE_CALLS == stateBefore + 1, "refresh works again after the action finishes")

doubleTap("EQUIP BEST", "Best")
doubleTap("TAKE ALL OFF", "Clear")
print("PASS5 R3 GEAR OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.gear = GEAR.read_text(encoding="utf-8")
        self.cards = CARDS.read_text(encoding="utf-8")

    def test_both_panels_have_locks_and_route_every_action_through_them(self) -> None:
        for phrase in (
            "local actionBusy = false",
            "local actionRevision = 0",
            "local function beginAction()",
            "if actionBusy then",
            "local function finishAction(token)",
            "token == actionRevision",
            "if actionBusy then\n\t\treturn",
            "remotes.Equip:InvokeServer(girlId, socket)",
            "remotes.Best:InvokeServer(girlId)",
            "remotes.Clear:InvokeServer(girlId)",
        ):
            self.assertIn(phrase, self.gear, phrase)
        self.assertEqual(3, self.gear.count("local token = beginAction()"))
        self.assertEqual(4, self.gear.count("finishAction(token)"))
        self.assertEqual(1, self.cards.count("PartyFn:InvokeServer"))
        for phrase in (
            "local applyParty",
            "local partyBusy = false",
            "local partyRevision = 0",
            "applyParty = function(list)",
            "if partyBusy then",
            "partyRevision += 1",
            "token == partyRevision",
            "PartyFn:InvokeServer(list)",
            "applyParty(list)",
        ):
            self.assertIn(phrase, self.cards, phrase)
        self.assertEqual(3, self.cards.count("applyParty(list)"))
        changed = self.cards[self.cards.index("ChangedEv.OnClientEvent:Connect"):self.cards.index("RevealEv.OnClientEvent:Connect")]
        self.assertIn("partyRevision += 1", changed)

    def run_gear(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        gear = self.gear.rstrip().removesuffix('return "GearPanel ready"')
        source = GEAR_SETUP.replace("__GEAR_SOURCE__", gear) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gear.spec.luau"
            path.write_text(GEAR_SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def run_cards(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = CARD_SETUP.replace("__CARDS_SOURCE__", self.cards) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cards.spec.luau"
            path.write_text(CARD_SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_cards_fast_taps_send_one_request_and_stale_reply_is_ignored(self) -> None:
        self.run_cards(SPEC_CARDS, "PASS5 R3 CARDS OK")

    def test_gear_fast_taps_send_one_request_and_lock_releases(self) -> None:
        self.run_gear(SPEC_GEAR, "PASS5 R3 GEAR OK")


if __name__ == "__main__":
    unittest.main()
