"""Pass 4 loose end: Save.flush is bound once to BindToClose from the server boot path."""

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
local GUID = 0
local BINDS = {}

local store = {}
function store:GetAsync(key) return deepCopy(DATA[key]) end
function store:SetAsync(key, value) DATA[key] = deepCopy(value); return true end
function store:UpdateAsync(key, transform)
  local previous = deepCopy(DATA[key])
  local updated = transform(previous, { GetMetadata = function() return {} end })
  if updated == nil then return nil end
  DATA[key] = deepCopy(updated)
  return deepCopy(updated)
end

local Shared = { Config = { save = { storeName = "TestStore", keyPrefix = "Player_" } } }
local RS = newInstance("ReplicatedStorage", "ReplicatedStorage")
RS.Shared = Shared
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
  BindToClose = function(_, fn) table.insert(BINDS, fn) end,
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

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local Save = (function()
__SAVE_SOURCE__
end)()
"""

SPEC_BIND = r"""
-- Round 12 close (b8d5b427): Save binds on module load, so the explicit call is the second bind.
want(#BINDS == 1, "module load binds one BindToClose callback, got " .. tostring(#BINDS))
want(Save.bindShutdown() == false, "explicit bind after module-load bind is refused")
want(Save.bindShutdown() == false, "second explicit bind is refused")
want(#BINDS == 1, "one BindToClose callback, got " .. tostring(#BINDS))
local flushed = 0
Save.flush = function() flushed += 1 end
BINDS[1]()
want(flushed == 1, "BindToClose calls Save.flush once, got " .. tostring(flushed))
print("PASS4 BIND SHUTDOWN OK")
"""

SPEC_NO_BIND = r"""
game.BindToClose = nil
local first = Save.bindShutdown()
want(first == false, "no bind without BindToClose")
want(#BINDS == 0, "nothing registered without BindToClose")
game.BindToClose = function(_, fn) table.insert(BINDS, fn) end
local second = Save.bindShutdown()
want(second == true, "binds once BindToClose is present")
want(#BINDS == 1, "one BindToClose callback after it appears")
print("PASS4 BIND SHUTDOWN LATE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass4BindShutdown(unittest.TestCase):
    def setUp(self) -> None:
        self.save = SAVE.read_text(encoding="utf-8")
        self.cavern = CAVERN.read_text(encoding="utf-8")
        self.start = self.cavern[self.cavern.index("function Cavern.start()"):]
        self.bind = self.save[self.save.index("local shutdownBound = false"):]

    def test_boot_path_calls_bind_shutdown_once(self) -> None:
        for phrase in (
            "local shutdownBound = false",
            "function Save.bindShutdown()",
            "if shutdownBound then",
            "shutdownBound = true",
            "game:BindToClose(function()",
            "Save.flush()",
        ):
            self.assertIn(phrase, self.bind, phrase)
        self.assertIn('local Save = require(script.Parent:WaitForChild("Save"))', self.start)
        self.assertIn("Save.bindShutdown()", self.start)
        self.assertLess(self.start.index("Save.bindShutdown()"), self.start.index("applyPalette()"))
        self.assertLess(self.start.index("Save.bindShutdown()"), self.start.index("DeepWell.start()"))

    def run_spec(self, spec: str, marker: str, before: str = "") -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SAVE_SOURCE__", self.save) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "bind.spec.luau"
            path.write_text(SHIM + "\n" + before + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_bind_shutdown_registers_one_callback_and_calls_flush(self) -> None:
        self.run_spec(SPEC_BIND, "PASS4 BIND SHUTDOWN OK")

    def test_bind_shutdown_waits_for_bind_to_close_and_binds_once(self) -> None:
        # Round 12 close (b8d5b427) binds at module load; clear BindToClose before the load
        # so this spec proves the late-bind path still waits for it and binds once.
        self.run_spec(SPEC_NO_BIND, "PASS4 BIND SHUTDOWN LATE OK", before="game.BindToClose = nil\n")


if __name__ == "__main__":
    unittest.main()
