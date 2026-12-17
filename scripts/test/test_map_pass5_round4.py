"""Pass 5 round 4: Save binds Players.PlayerRemoving once so a normal leave starts Save.leave."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
SAVE = SRC / "Save.luau"
CAVERN = SRC / "VillageCavern.luau"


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
  function s:Fire(...) for _, fn in ipairs(table.clone(self.handlers)) do fn(...) end end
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
local GUID = 0
local BINDS = {}
local PLAYER_HANDLERS = {}

local store = {}
function store:GetAsync(key) return deepCopy(DATA[key]) end
function store:SetAsync(key, value) DATA[key] = deepCopy(value); return true end
function store:UpdateAsync(key, transform)
  UPDATE_CALLS += 1
  local previous = deepCopy(DATA[key])
  local updated = transform(previous, { GetMetadata = function() return {} end })
  if updated == nil then return nil end
  DATA[key] = deepCopy(updated)
  return deepCopy(updated)
end

local Shared = { Config = { save = { storeName = "TestStore", keyPrefix = "Player_" } } }
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
RS.Shared = Shared
RS.Shared.WalletLogic = {
  normalise = function(wallet)
    local w = type(wallet) == "table" and wallet or {}
    return { shards = tonumber(w.shards) or 0, glimmer = tonumber(w.glimmer) or 0, lumen = tonumber(w.lumen) or 0 }
  end,
}
local DataStoreService = { GetDataStore = function() return store end }
local RunService = { IsStudio = function() return false end }
local HttpService = { GenerateGUID = function() GUID += 1; return "guid-" .. GUID end }
local StarterStorage = newInstance("ServerStorage", "ServerStorage")
local PlayersMock = {
  PlayerRemoving = {
    Connect = function(self, fn)
      table.insert(PLAYER_HANDLERS, fn)
      return { Disconnect = function() end }
    end,
  },
}

game = {
  ReplicatedStorage = RS,
  ServerStorage = StarterStorage,
  BindToClose = function(_, fn) table.insert(BINDS, fn) end,
  GetService = function(_, name)
    if name == "ReplicatedStorage" then return RS end
    if name == "DataStoreService" then return DataStoreService end
    if name == "RunService" then return RunService end
    if name == "HttpService" then return HttpService end
    if name == "ServerStorage" then return StarterStorage end
    if name == "Players" then return PlayersMock end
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

SPEC_LEAVE_SAVES = r"""
-- Round 12 close (b8d5b427): Save binds PlayerRemoving and BindToClose on module load.
want(#PLAYER_HANDLERS == 1, "one PlayerRemoving hook on module load, got " .. tostring(#PLAYER_HANDLERS))
want(#BINDS == 1, "one BindToClose hook on module load, got " .. tostring(#BINDS))
want(Save.bindShutdown() == false, "explicit bindShutdown after module-load bind is refused")
want(#PLAYER_HANDLERS == 1, "still one PlayerRemoving hook, got " .. tostring(#PLAYER_HANDLERS))
want(#BINDS == 1, "still one BindToClose hook, got " .. tostring(#BINDS))
PLAYER_HANDLERS[1](player)
want(UPDATE_CALLS == 1, "leaving runs one immediate save write, got " .. tostring(UPDATE_CALLS))
local saved = DATA["Player_101"]
want(saved ~= nil, "saved record exists after leave")
want(saved.wallet.shards == 450, "leave saved the 450 Shards balance")
want(saved.pick == 2, "leave saved pick tier 2")
want(saved.lastBuy == "stone pickaxe", "leave saved the last buy field")
want(saved.saveRevision ~= "rev-1", "leave saved a fresh revision")
want(Save.summary(player) == "no profile", "leave removed the session")
print("PASS5 R4 LEAVE SAVES OK")
"""

SPEC_NO_DOUBLE = r"""
-- Round 12 close (b8d5b427): already bound on module load; repeated calls stay refused.
want(#PLAYER_HANDLERS == 1, "PlayerRemoving is connected once on module load, got " .. tostring(#PLAYER_HANDLERS))
want(#BINDS == 1, "BindToClose is connected once on module load, got " .. tostring(#BINDS))
want(Save.bindShutdown() == false, "first explicit bindShutdown is refused")
want(Save.bindShutdown() == false, "second explicit bindShutdown is refused")
want(#PLAYER_HANDLERS == 1, "PlayerRemoving is connected once, got " .. tostring(#PLAYER_HANDLERS))
want(#BINDS == 1, "BindToClose is connected once, got " .. tostring(#BINDS))
local stranger = newPlayer("Stranger", 999)
PLAYER_HANDLERS[1](stranger)
want(UPDATE_CALLS == 0, "a player without a session writes nothing")
PLAYER_HANDLERS[1](player)
want(UPDATE_CALLS == 1, "the loaded player saves once on leave, got " .. tostring(UPDATE_CALLS))
want(DATA["Player_101"].wallet.shards == 450, "the leave save wrote the latest balance")
print("PASS5 R4 NO DOUBLE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.save = SAVE.read_text(encoding="utf-8")
        self.cavern = CAVERN.read_text(encoding="utf-8")
        self.bind = self.save[self.save.index("local shutdownBound = false"):]
        self.start = self.cavern[self.cavern.index("function Cavern.start()"):]

    def test_save_binds_player_removing_once_and_boot_calls_it(self) -> None:
        for phrase in (
            "local shutdownBound = false",
            "local leaveBound = false",
            "function Save.bindLeave()",
            "if leaveBound then",
            "Players.PlayerRemoving:Connect(function(player)",
            "Save.leave(player)",
            "leaveBound = true",
            "function Save.bindShutdown()",
            "Save.bindLeave()",
            "shutdownBound = true",
            "game:BindToClose(function()",
            "Save.flush()",
        ):
            self.assertIn(phrase, self.bind, phrase)
        self.assertLess(self.bind.index("Players.PlayerRemoving:Connect"), self.bind.index("leaveBound = true"))
        self.assertLess(self.bind.index("Save.bindLeave()"), self.bind.index("if shutdownBound then"))
        self.assertIn('local Save = require(script.Parent:WaitForChild("Save"))', self.start)
        self.assertIn("Save.bindShutdown()", self.start)
        self.assertLess(self.start.index("Save.bindShutdown()"), self.start.index("applyPalette()"))

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SAVE_SOURCE__", self.save) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "leave.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_player_removing_runs_save_leave_and_writes_the_profile(self) -> None:
        self.run_spec(SPEC_LEAVE_SAVES, "PASS5 R4 LEAVE SAVES OK")

    def test_repeated_bind_does_not_double_hook_and_unknown_player_is_safe(self) -> None:
        self.run_spec(SPEC_NO_DOUBLE, "PASS5 R4 NO DOUBLE OK")


if __name__ == "__main__":
    unittest.main()
