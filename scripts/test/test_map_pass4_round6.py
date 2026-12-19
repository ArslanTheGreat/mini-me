"""Pass 4 round 6: Deep Well paid pulls hold a per-player lock and cooldown."""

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

SPEC_SAME_FRAME = r"""
local player = newPlayer("Tester", 101)
PlayersMock.PlayerAdded:Fire(player)
want(player:GetAttribute("DW_Shards") == 500, "loaded balance is 500")
local first = DeepWell.pull(player)
local second = DeepWell.pull(player)
want(first.ok == true, "first pull succeeds")
want(second.ok == false, "second pull is refused")
want(second.reason == "cooldown" or second.reason == "busy", "second reason is busy or cooldown, got " .. tostring(second.reason))
want(second.cost == 50, "refusal carries the pull cost")
want(SPEND_CALLS == 1, "one spend, got " .. tostring(SPEND_CALLS))
want(WalletMock.balance(player, "shards") == 450, "balance 450, got " .. tostring(WalletMock.balance(player, "shards")))
want(player:GetAttribute("DW_Shards") == 450, "DW_Shards 450, got " .. tostring(player:GetAttribute("DW_Shards")))
want(player:GetAttribute("DW_Pulls") == 1, "one pull, got " .. tostring(player:GetAttribute("DW_Pulls")))
want(player:GetAttribute("DW_PityA") == 1, "pity A 1, got " .. tostring(player:GetAttribute("DW_PityA")))
print("PASS4 R6 SAME FRAME OK")
"""

SPEC_BUSY = r"""
local player = newPlayer("Bulk", 102)
PlayersMock.PlayerAdded:Fire(player)
YIELD_SAVE = true
local co = coroutine.create(function() return DeepWell.pullMany(player, 10) end)
local ok, first = coroutine.resume(co)
want(ok, "bulk started: " .. tostring(first))
want(coroutine.status(co) == "suspended", "bulk is suspended in save")
local second = DeepWell.pull(player)
want(second.ok == false, "pull refused while bulk is busy")
want(second.reason == "busy", "reason busy, got " .. tostring(second.reason))
want(SPEND_CALLS == 1, "one spend while bulk is busy, got " .. tostring(SPEND_CALLS))
YIELD_SAVE = false
local ok2, result = coroutine.resume(co)
want(ok2, "bulk resumed: " .. tostring(result))
want(type(result) == "table" and result.ok == true, "bulk ok")
want(result.bulk == true, "bulk flag")
want(#result.results == 10, "ten results")
want(SPEND_CALLS == 1, "still one spend, got " .. tostring(SPEND_CALLS))
want(player:GetAttribute("DW_Pulls") == 10, "ten pulls, got " .. tostring(player:GetAttribute("DW_Pulls")))
print("PASS4 R6 BUSY LOCK OK")
"""


class MapPass4Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")
        self.pull = self.raw[self.raw.index("function DeepWell.pull(player: Player)"):self.raw.index("-- ---------------------------------------------------------------- the portal")]

    def test_paid_pull_lock_and_cooldown_wrap_both_pull_paths(self) -> None:
        for phrase in (
            "DeepWell.PULL_COOLDOWN = 0.5",
            "local busy = {}",
            "local nextPullAt = {}",
            "local function beginPaidPull(player: Player)",
            "if busy[player] then",
            'return false, "busy", 0',
            "if now < readyAt then",
            'return false, "cooldown", readyAt - now',
            "busy[player] = true",
            "local function endPaidPull(player: Player, charged: boolean)",
            "busy[player] = nil",
            "local cooldown = DeepWell.PULL_COOLDOWN",
            "if type(cooldown) ~= \"number\" or cooldown ~= cooldown or math.abs(cooldown) == math.huge or cooldown < 0 then",
            "nextPullAt[player] = os.clock() + cooldown",
            "local function paidPull(player: Player, cost: number, run: () -> any)",
            "local ok, result = pcall(run)",
            "pcall(endPaidPull, player, ok and type(result) == \"table\" and result.ok == true)",
            "return paidPull(player, DeepWell.COST, function()",
            "return paidPull(player, DeepWell.BULK_COST, function()",
        ):
            self.assertIn(phrase, self.raw, phrase)
        self.assertEqual(2, self.pull.count("WalletModule().spend"), "each paid path spends once")
        self.assertIn("busy[player] = nil", self.raw)
        self.assertIn("nextPullAt[player] = nil", self.raw)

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

    def test_two_pulls_in_the_same_frame_charge_once(self) -> None:
        self.run_spec(SPEC_SAME_FRAME, "PASS4 R6 SAME FRAME OK")

    def test_overlapping_bulk_pull_holds_the_busy_lock(self) -> None:
        self.run_spec(SPEC_BUSY, "PASS4 R6 BUSY LOCK OK")


if __name__ == "__main__":
    unittest.main()
