"""Pass 4 round 7: a duplicate Deep Well pull refunds the Wallet exactly once."""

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

SPEC_SINGLE = r"""
DATA["dw_101"] = { dust = 0, pityA = 0, pityS = 0, pulls = 0, collection = { miner = 1, fighter = 1 } }
local player = newPlayer("Tester", 101)
PlayersMock.PlayerAdded:Fire(player)
local result = DeepWell.pull(player)
want(result.ok == true, "pull succeeds")
want(result.duplicate == true, "forced roll is a duplicate")
want(result.refund == 25, "refund is 25, got " .. tostring(result.refund))
want(SPEND_CALLS == 1, "one spend, got " .. tostring(SPEND_CALLS))
want(WalletMock.balance(player, "shards") == 475, "wallet 500 - 50 + 25 = 475, got " .. tostring(WalletMock.balance(player, "shards")))
want(player:GetAttribute("DW_Shards") == 475, "DW_Shards 475, got " .. tostring(player:GetAttribute("DW_Shards")))
want(result.dust == 475, "returned dust 475, got " .. tostring(result.dust))
local refunds = 0
for _, call in ipairs(ADD_CALLS) do
  if call.kind == "shards" then
    refunds += 1
    want(call.amount == 25, "refund amount 25, got " .. tostring(call.amount))
    want(call.source == "deepwell duplicate", "refund source, got " .. tostring(call.source))
  end
end
want(refunds == 1, "one Wallet shard refund, got " .. tostring(refunds))
print("PASS4 R7 DUPLICATE REFUND OK")
"""

SPEC_BULK = r"""
DATA["dw_102"] = { dust = 0, pityA = 0, pityS = 0, pulls = 0, collection = { miner = 1, fighter = 1 } }
local player = newPlayer("Bulk", 102)
PlayersMock.PlayerAdded:Fire(player)
local result = DeepWell.pullMany(player, 10)
want(result.ok == true and result.bulk == true, "bulk succeeds")
want(#result.results == 10, "ten results")
local refunds = 0
for _, r in ipairs(result.results) do
  want(r.duplicate == true, "every forced roll is a duplicate")
  want(r.refund == 25, "each refund is 25")
  refunds += 1
end
want(refunds == 10, "ten duplicate rolls")
local walletRefunds = 0
for _, call in ipairs(ADD_CALLS) do
  if call.kind == "shards" then
    walletRefunds += 1
    want(call.amount == 25, "bulk refund amount 25")
    want(call.source == "deepwell duplicate", "bulk refund source")
  end
end
want(walletRefunds == 10, "ten Wallet shard refunds, got " .. tostring(walletRefunds))
want(SPEND_CALLS == 1, "one bulk spend, got " .. tostring(SPEND_CALLS))
want(WalletMock.balance(player, "shards") == 300, "wallet 500 - 450 + 250 = 300, got " .. tostring(WalletMock.balance(player, "shards")))
want(player:GetAttribute("DW_Shards") == 300, "DW_Shards 300, got " .. tostring(player:GetAttribute("DW_Shards")))
want(result.dust == 300, "returned dust 300, got " .. tostring(result.dust))
print("PASS4 R7 BULK REFUND OK")
"""


class MapPass4Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")
        self.roll = self.raw[self.raw.index("local function rollOnce(player: Player)"):self.raw.index("-- Pass 4 round 6: one paid pull")]

    def test_duplicate_refund_goes_through_wallet_once(self) -> None:
        self.assertIn('WalletModule().add(player, "shards", DeepWell.DUPLICATE_REFUND, "deepwell duplicate")', self.roll)
        self.assertNotIn("p.dust += DeepWell.DUPLICATE_REFUND", self.roll)
        self.assertEqual(1, self.roll.count("WalletModule().add(player, \"shards\", DeepWell.DUPLICATE_REFUND"), "one refund call")
        self.assertIn("local called, added = pcall(function()", self.roll)
        self.assertIn("if not called or added == false then", self.roll)
        self.assertIn("p.dust = walletShards(player)", self.raw)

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

    def test_duplicate_pull_refund_shows_in_wallet_balance(self) -> None:
        self.run_spec(SPEC_SINGLE, "PASS4 R7 DUPLICATE REFUND OK")

    def test_bulk_duplicate_refunds_reach_wallet_once_each(self) -> None:
        self.run_spec(SPEC_BULK, "PASS4 R7 BULK REFUND OK")


if __name__ == "__main__":
    unittest.main()
