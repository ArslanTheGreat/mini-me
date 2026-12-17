"""Pass 4 round 9: Save.flush retries a refused write and keeps pending values at shutdown."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "luau.exe", ROOT / ".tools" / "dl" / "luau" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau.exe"):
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

local function newInstance(class, name)
  local o = { _class = class, Name = name or "", Value = "", _children = {}, _attrs = {} }
  if class == "RemoteEvent" then o.OnServerEvent = signal() end
  function o:IsA(c) return self._class == c end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  setmetatable(o, {
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      return nil
    end,
    __newindex = function(t, k, v)
      if k == "Parent" then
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

local DATA = {}
local UPDATE_CALLS = 0
local FAIL_NEXT = 0
local GUID = 0

local store = {}
function store:GetAsync(key, options)
  if FAIL_NEXT > 0 then FAIL_NEXT -= 1; error("load refused") end
  return deepCopy(DATA[key])
end
function store:SetAsync(key, value)
  UPDATE_CALLS += 1
  if FAIL_NEXT > 0 then FAIL_NEXT -= 1; error("503 Service Unavailable") end
  DATA[key] = deepCopy(value)
  return true
end
function store:UpdateAsync(key, transform)
  UPDATE_CALLS += 1
  if FAIL_NEXT > 0 then FAIL_NEXT -= 1; error("503 Service Unavailable") end
  local previous = deepCopy(DATA[key])
  local updated = transform(previous, { GetMetadata = function() return {} end })
  if updated == nil then return nil end
  DATA[key] = deepCopy(updated)
  return deepCopy(updated)
end

local Shared = { Config = { save = { storeName = "TestStore", keyPrefix = "Player_" } } }
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
RS.Shared = Shared
local Config = Shared.Config
local WalletLogic = {
  normalise = function(wallet)
    local w = type(wallet) == "table" and wallet or {}
    return { shards = tonumber(w.shards) or 0, glimmer = tonumber(w.glimmer) or 0, lumen = tonumber(w.lumen) or 0 }
  end,
}
RS.Shared.WalletLogic = WalletLogic
local DataStoreService = { GetDataStore = function() return store end }
local RunService = { IsStudio = function() return false end }
local HttpService = { GenerateGUID = function() GUID += 1; return "guid-" .. GUID end }
local StarterStorage = newInstance("ServerStorage", "ServerStorage")

game = {
  ReplicatedStorage = RS,
  ServerStorage = StarterStorage,
  GetService = function(_, name)
    if name == "ReplicatedStorage" then return RS end
    if name == "DataStoreService" then return DataStoreService end
    if name == "RunService" then return RunService end
    if name == "HttpService" then return HttpService end
    if name == "ServerStorage" then return StarterStorage end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end

local WAITING = {}
task = {
  spawn = function(fn, ...)
    local co = coroutine.create(fn)
    local ok, err = coroutine.resume(co, ...)
    if not ok then error(err) end
    if coroutine.status(co) ~= "dead" then table.insert(WAITING, co) end
  end,
  defer = function(fn, ...)
    local co = coroutine.create(fn)
    local ok, err = coroutine.resume(co, ...)
    if not ok then error(err) end
    if coroutine.status(co) ~= "dead" then table.insert(WAITING, co) end
  end,
  delay = function(_, fn) task.spawn(fn) end,
  wait = function(seconds) return coroutine.yield(seconds or 0) end,
}

local function newPlayer(name, userId)
  local p = { Name = name, UserId = userId, Parent = {}, _attrs = {} }
  function p:SetAttribute(k, v) self._attrs[k] = v end
  function p:GetAttribute(k) return self._attrs[k] end
  return p
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local Save = (function()
__SAVE_SOURCE__
end)()
DATA["Player_101"] = {
  wallet = { shards = 500, glimmer = 20, lumen = 3 },
  cores = {},
  pick = 1,
  saveRevision = "rev-1",
}
local player = newPlayer("Tester", 101)
local profile = Save.load(player)
want(profile ~= nil, "profile loads")
want(profile.wallet.shards == 500, "saved balance loads")
profile.wallet.shards = 450
profile.pick = 2
profile.lastBuy = "stone pickaxe"
"""

SPEC_SHUTDOWN_SAVES = r"""
FAIL_NEXT = 1
local refused = Save.save(player)
want(refused == false, "the buy save is refused and queued")
want(UPDATE_CALLS == 1, "one refused write")
-- The two leave saves fail too, then the shutdown retry succeeds on the fourth call.
FAIL_NEXT = 2
Save.flush()
want(UPDATE_CALLS == 4, "shutdown retried once after the two leave attempts: " .. tostring(UPDATE_CALLS))
local saved = DATA["Player_101"]
want(saved ~= nil, "saved record exists")
want(saved.wallet.shards == 450, "shutdown retry kept the 450 Shards balance")
want(saved.pick == 2, "shutdown retry kept pick tier 2")
want(saved.lastBuy == "stone pickaxe", "shutdown retry kept the last buy field")
want(saved.saveRevision ~= "rev-1", "shutdown retry wrote a fresh revision")
print("PASS4 R9 SHUTDOWN SAVED OK")
"""

SPEC_SHUTDOWN_KEEPS = r"""
FAIL_NEXT = 1
local refused = Save.save(player)
want(refused == false, "the buy save is refused and queued")
-- Leave saves and the shutdown retry all fail: the pending snapshot must stay in memory.
FAIL_NEXT = 3
Save.flush()
want(UPDATE_CALLS == 4, "shutdown tried the pending write after two leave saves: " .. tostring(UPDATE_CALLS))
want(DATA["Player_101"].wallet.shards == 500, "a still-refused shutdown did not overwrite the older saved balance")
-- The store comes back: a second flush writes the kept snapshot and the last buy is not lost.
FAIL_NEXT = 0
Save.flush()
want(UPDATE_CALLS == 5, "the kept pending write was retried on the next flush")
want(DATA["Player_101"].wallet.shards == 450, "the kept snapshot wrote the 450 Shards balance")
want(DATA["Player_101"].pick == 2, "the kept snapshot wrote pick tier 2")
want(DATA["Player_101"].lastBuy == "stone pickaxe", "the kept snapshot wrote the last buy field")
print("PASS4 R9 PENDING KEPT OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SAVE.read_text(encoding="utf-8")
        self.retry = self.raw[self.raw.index("local function retryPending"):self.raw.index("-- Serialize writers.")]
        self.flush = self.raw[self.raw.index("function Save.flush()"):self.raw.index("function Save.push(player)")]

    def test_shutdown_flush_retries_each_pending_snapshot_and_keeps_failures(self) -> None:
        for phrase in (
            "local function retryPending(key, entry): (boolean, string)",
            "local snapshot = copy(entry.snapshot)",
            "snapshot.saveRevision = HttpService:GenerateGUID(false)",
            "previous.saveRevision) ~= entry.expected",
            "entry.userId and { entry.userId } or nil",
            'if conflict then return false, "newer profile" end',
            "if not ok then return false, tostring(result) end",
            "if result == nil then return false, \"no result\" end",
            "return true, \"ok\"",
            "userId = player and player.UserId or nil",
            "remember(s, player)",
        ):
            self.assertIn(phrase, self.raw, phrase)
        for phrase in (
            "for key, entry in pairs(table.clone(pending)) do",
            "local ok, why = retryPending(key, entry)",
            "pending[key] = nil",
            'publish("ready")',
            'publish("conflict")',
            "entry.attempts += 1",
            "server closing with a write still pending",
            "(kept:",
        ):
            self.assertIn(phrase, self.flush, phrase)
        self.assertLess(self.flush.index("while next(sessions) do task.wait() end"), self.flush.index("for key, entry in pairs(table.clone(pending)) do"))
        self.assertNotIn("for key in pairs(pending) do", self.flush)
        # Only success and a newer stored profile clear the entry; a failed retry keeps it.
        fail_block = self.flush[self.flush.index("entry.attempts += 1"):]
        self.assertNotIn("pending[key] = nil", fail_block)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SAVE_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "save.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_headless_shutdown_flush_retries_the_refused_buy_before_return(self) -> None:
        self.run_spec(SPEC_SHUTDOWN_SAVES, "PASS4 R9 SHUTDOWN SAVED OK")

    def test_headless_failed_shutdown_retry_keeps_pending_for_the_next_flush(self) -> None:
        self.run_spec(SPEC_SHUTDOWN_KEEPS, "PASS4 R9 PENDING KEPT OK")


if __name__ == "__main__":
    unittest.main()
