"""Pass 4 round 8: a failed Deep Well load never overwrites the stored profile."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function deepCopy(value)
  if type(value) ~= "table" then return value end
  local out = {}
  for k, v in pairs(value) do out[k] = deepCopy(v) end
  return out
end

local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end

local Vector3 = {}
local function vec(x, y, z)
  local o = { X = x or 0, Y = y or 0, Z = z or 0 }
  setmetatable(o, {
    __add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,
    __sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,
  })
  return o
end
Vector3.new = vec

local Color3 = {}
function Color3.fromRGB(r, g, b)
  local o = { R = r or 0, G = g or 0, B = b or 0 }
  function o:Lerp(other, k)
    return Color3.fromRGB(self.R + (other.R - self.R) * k, self.G + (other.G - self.G) * k, self.B + (other.B - self.B) * k)
  end
  return o
end

local CFrame = {}
local function newCF(x, y, z)
  local o = { X = x or 0, Y = y or 0, Z = z or 0 }
  setmetatable(o, { __mul = function(a, b) return a end })
  return o
end
CFrame.new = function(x, y, z)
  if type(x) == "table" then return newCF(x.X, x.Y, x.Z) end
  return newCF(x, y, z)
end
CFrame.Angles = function() return newCF(0, 0, 0) end
CFrame.lookAt = function(a, b) return newCF(a.X, a.Y, a.Z) end

local UDim2 = { fromScale = function(x, y) return { X = x, Y = y } end }
local Vector2 = { new = function(x, y) return { X = x, Y = y } end }
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", Value = "", _children = {}, _attrs = {}, Brightness = 1, Color = Color3.fromRGB(255, 255, 255), CFrame = newCF(0, 0, 0), Size = vec(1, 1, 1) }
  if class == "RemoteEvent" then
    o.OnServerEvent = signal()
    o.FireClient = function() end
  end
  if class == "ProximityPrompt" then o.Triggered = signal() end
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
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:Destroy()
    local p = rawget(self, "_parent")
    if p and p._children then
      for i, child in ipairs(p._children) do if child == self then table.remove(p._children, i); break end end
    end
    rawset(self, "_parent", nil)
  end
  setmetatable(o, {
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      for _, child in ipairs(rawget(t, "_children") or {}) do
        if child.Name == k then return child end
      end
      return nil
    end,
    __newindex = function(t, k, v)
      if k == "Parent" then
        local old = rawget(t, "_parent")
        if old and old._children then
          for i, child in ipairs(old._children) do if child == t then table.remove(old._children, i); break end end
        end
        rawset(t, "_parent", v)
        if v and v._children then table.insert(v._children, t) end
      else
        rawset(t, k, v)
      end
    end,
  })
  return o
end
Instance = { new = newInstance }

local Random = {}
function Random.new(seed)
  local r = {}
  function r:NextNumber(a, b) return 50 end
  function r:NextInteger(a, b) return a end
  return r
end

local DATA = {}
local SET_CALLS = 0
local GET_FAIL = false
local YIELD_SAVE = false
local store = {}
function store:GetAsync(key)
  if GET_FAIL then error("load refused") end
  return deepCopy(DATA[key])
end
function store:SetAsync(key, value)
  SET_CALLS += 1
  if YIELD_SAVE then coroutine.yield("save") end
  DATA[key] = deepCopy(value)
  return true
end

local Config = {
  economy = {
    wellPull = 50,
    wellPullBulk = 450,
    shardsPerSeam = 5,
    duplicateRefund = 25,
    lumen = { perPull = 5 },
  },
}
local Shared = {
  WaitForChild = function(_, name)
    if name == "Config" then return Config end
    error("no shared child " .. tostring(name))
  end,
}
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
RS.WaitForChild = function(_, name)
  if name == "Shared" then return Shared end
  return RS:FindFirstChild(name)
end
local ServerStorage = newInstance("ServerStorage", "ServerStorage")
local workspace = newInstance("Workspace", "Workspace")

local PlayersMock = {
  list = {},
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
local DataStoreService = { GetDataStore = function() return store end }
game = {
  GetService = function(_, name)
    if name == "Players" then return PlayersMock end
    if name == "ReplicatedStorage" then return RS end
    if name == "DataStoreService" then return DataStoreService end
    if name == "ServerStorage" then return ServerStorage end
    return {}
  end,
}

local wallet = { shards = 500, glimmer = 0, lumen = 0 }
local SPEND_CALLS = 0
local ADD_CALLS = {}
local WalletMock = {}
function WalletMock.balance(player, kind) return wallet[kind] or 0 end
function WalletMock.spend(player, kind, amount, source)
  SPEND_CALLS += 1
  if (wallet[kind] or 0) < amount then return false, wallet[kind] or 0 end
  wallet[kind] -= amount
  player:SetAttribute("DW_Shards", wallet.shards)
  return true, wallet.shards
end
function WalletMock.add(player, kind, amount, source)
  table.insert(ADD_CALLS, { kind = kind, amount = amount, source = source })
  wallet[kind] = (wallet[kind] or 0) + amount
  player:SetAttribute("DW_Shards", wallet.shards)
  return true, wallet.shards
end

local PeopleMock = { build = function() return nil end, stand = function() end }
script = {
  Parent = {
    WaitForChild = function(_, name)
      if name == "Wallet" then return WalletMock end
      if name == "People" then return PeopleMock end
      error("no sibling " .. tostring(name))
    end,
  },
}
require = function(mod) return mod end
warn = function() end

local SPAWNED = {}
task = {
  spawn = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  defer = function(fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  delay = function(_, fn, ...) table.insert(SPAWNED, { fn = fn, args = { ... } }) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function newPlayer(name, userId)
  -- Pass 10 round 6 (7beb725a): a live player is parented to Players, so the load guard runs.
  local p = { _class = "Player", Name = name, UserId = userId, Parent = PlayersMock, _attrs = {} }
  function p:IsA(c) return c == "Player" end
  function p:SetAttribute(k, v) self._attrs[k] = v end
  function p:GetAttribute(k) return self._attrs[k] end
  return p
end

local rawTypeof = typeof
typeof = function(v) if type(v) == "table" and v._class then return "Instance" end return rawTypeof(v) end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local DeepWell = (function()
__WELL_SOURCE__
end)()
DeepWell.start()
"""

SPEC_REMOVE = r"""
local saved = { dust = 77, pityA = 12, pityS = 3, pulls = 9, collection = { miner = 2, fighter = 1 } }
DATA["dw_101"] = saved
GET_FAIL = true
local player = newPlayer("Tester", 101)
PlayersMock.PlayerAdded:Fire(player)
want(player:GetAttribute("DW_Pulls") == 0, "failed load starts with a blank session profile")
PlayersMock.PlayerRemoving:Fire(player)
want(SET_CALLS == 0, "failed load never calls SetAsync, got " .. tostring(SET_CALLS))
want(DATA["dw_101"].dust == 77, "stored dust kept, got " .. tostring(DATA["dw_101"].dust))
want(DATA["dw_101"].pityA == 12, "stored pityA kept, got " .. tostring(DATA["dw_101"].pityA))
want(DATA["dw_101"].pityS == 3, "stored pityS kept, got " .. tostring(DATA["dw_101"].pityS))
want(DATA["dw_101"].pulls == 9, "stored pulls kept, got " .. tostring(DATA["dw_101"].pulls))
want(DATA["dw_101"].collection.miner == 2 and DATA["dw_101"].collection.fighter == 1, "stored collection kept")
want(DeepWell.state(player).pulls == 0, "removed failed profile is gone from memory")
print("PASS4 R8 REMOVE KEEPS OLD OK")
"""

SPEC_PERIODIC = r"""
local saved = { dust = 77, pityA = 12, pityS = 3, pulls = 9, collection = { miner = 2, fighter = 1 } }
DATA["dw_101"] = saved
GET_FAIL = true
local loop = SPAWNED[#SPAWNED].fn
local player = newPlayer("Tester", 101)
PlayersMock.PlayerAdded:Fire(player)
local co = coroutine.create(loop)
local ok1, wait1 = coroutine.resume(co)
want(ok1, "periodic loop started: " .. tostring(wait1))
want(wait1 == 60, "periodic loop waits 60, got " .. tostring(wait1))
local ok2, wait2 = coroutine.resume(co)
want(ok2, "periodic loop ran a save pass: " .. tostring(wait2))
want(wait2 == 60, "periodic loop waits again, got " .. tostring(wait2))
want(SET_CALLS == 0, "periodic save skips unsafe player, got " .. tostring(SET_CALLS))
want(DATA["dw_101"].pityA == 12 and DATA["dw_101"].collection.miner == 2, "periodic save kept old values")
PlayersMock.PlayerRemoving:Fire(player)
-- A successful load still saves normally.
GET_FAIL = false
wallet.shards = 10
DATA["dw_102"] = { dust = 10, pityA = 1, pityS = 2, pulls = 3, collection = { miner = 1 } }
local other = newPlayer("Other", 102)
PlayersMock.PlayerAdded:Fire(other)
PlayersMock.PlayerRemoving:Fire(other)
want(SET_CALLS == 1, "successful load saves once, got " .. tostring(SET_CALLS))
want(DATA["dw_102"].pityA == 1 and DATA["dw_102"].pityS == 2 and DATA["dw_102"].pulls == 3, "successful save keeps loaded values")
want(DATA["dw_102"].collection.miner == 1, "successful save keeps loaded collection")
print("PASS4 R8 PERIODIC KEEPS OLD OK")
"""


class MapPass4Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")
        self.save = self.raw[self.raw.index("local function saveProfile(player: Player)"):self.raw.index("local function WalletModule()")]
        self.load = self.raw[self.raw.index("local function load(player: Player)"):self.raw.index("for _, player in ipairs(Players:GetPlayers())")]

    def test_failed_load_marks_player_unsafe_and_save_skips_it(self) -> None:
        for phrase in (
            "local unsafe = {}",
            "if not p or unsafe[player] then return end",
            "local ok, data = true, nil",
            "ok, data = pcall(function()",
            "return store:GetAsync(keyOf(player))",
            "if not ok or (data ~= nil and type(data) ~= \"table\") then",
            "unsafe[player] = true",
            "unsafe[player] = nil",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertIn("if not p or unsafe[player] then return end", self.save)
        self.assertIn("unsafe[player] = true", self.load)
        self.assertIn("unsafe[player] = nil", self.load)
        self.assertIn("saveProfile(player)", self.raw[self.raw.index("Players.PlayerRemoving:Connect"):])
        self.assertIn("saveProfile(player)", self.raw[self.raw.index("task.wait(60)"):])

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__WELL_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "well.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_load_then_player_removing_keeps_old_values(self) -> None:
        self.run_spec(SPEC_REMOVE, "PASS4 R8 REMOVE KEEPS OLD OK")

    def test_failed_load_then_periodic_save_keeps_old_values(self) -> None:
        self.run_spec(SPEC_PERIODIC, "PASS4 R8 PERIODIC KEEPS OLD OK")


if __name__ == "__main__":
    unittest.main()
