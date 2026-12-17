"""Pass 6 round 17: Claim.collect keeps pending when the DeepWell payout fails."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAIM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end
local function vec(x, y, z) return { X = x or 0, Y = y or 0, Z = z or 0 } end
local Vector3 = { new = vec }
local CFrame = {}
function CFrame.new(x, y, z)
  local pos
  if type(x) == "table" then pos = vec(x.X, x.Y, x.Z) else pos = vec(x, y, z) end
  return setmetatable({ Position = pos }, { __mul = function(a, b) return a end })
end
function CFrame.Angles() return CFrame.new(0, 0, 0) end
local TweenInfo = { new = function() return {} end }
local TWEENS = {}
local TweenService = { Create = function(_, obj, info, props)
  table.insert(TWEENS, { obj = obj, props = props })
  return { Play = function() end }
end }
local Enum = setmetatable({}, { __index = function() return setmetatable({}, { __index = function() return {} end }) end })
local Color3 = {}
function Color3.fromRGB(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end
function Color3.new(r, g, b) return Color3.fromRGB(r, g, b) end
local PlayersMock = {
  list = {},
  PlayerAdded = signal(),
  PlayerRemoving = signal(),
  GetPlayers = function(self) return self.list end,
}
local workspace = { FindFirstChild = function() return nil end, GetDescendants = function() return {} end }
local ConfigMock = { economy = { claimTrickleCap = 30, claimOfflineCapHours = 8 } }
local SharedMock = { WaitForChild = function(_, name)
  if name == "Config" then return ConfigMock end
  if name == "GradeLabel" then return {} end
  error("no shared " .. tostring(name))
end }
local RS = { WaitForChild = function(_, name)
  if name == "Shared" then return SharedMock end
  error("no replicated " .. tostring(name))
end }
local DUST_FAIL = false
local DeepWellMock = {}
function DeepWellMock.addDust(player, amount)
  if DUST_FAIL then error("deepwell down") end
  local n = (player:GetAttribute("DW_Shards") or 0) + amount
  player:SetAttribute("DW_Shards", n)
  return n
end
script = { Parent = { WaitForChild = function(_, name, timeout)
  if name == "DeepWell" then return DeepWellMock end
  error("no sibling " .. tostring(name))
end } }
game = { GetService = function(_, name)
  if name == "Players" then return PlayersMock end
  if name == "ReplicatedStorage" then return RS end
  if name == "TweenService" then return TweenService end
  if name == "DataStoreService" then return {} end
  return {}
end }
require = function(mod) return mod end
warn = function() end
task = {
  spawn = function(fn) end,
  delay = function(_, fn) end,
  wait = function() end,
}
local function newPlayer(name, userId)
  local attrs = {}
  local p = { Name = name, UserId = userId, DisplayName = name, _attrs = attrs }
  function p:GetAttribute(key) return attrs[key] end
  function p:SetAttribute(key, value) attrs[key] = value end
  return p
end
local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
local Claim = (function()
__CLAIM_SOURCE__
end)()
"""

SPEC_FAIL = r"""
local p = newPlayer("Collector", 701)
PlayersMock.list = { p }
local plot = { index = 1, owner = 701, ownerName = "Collector", rate = 12, pending = 25.7 }
DUST_FAIL = true
local ok = Claim.collect(p, plot)
want(ok == false, "failed collect returns false")
want(plot.pending == 25.7, "pending kept on failure, got " .. tostring(plot.pending))
want((p:GetAttribute("DW_Shards") or 0) == 0, "no Shards paid on failure")
print("PASS6 R17 FAIL OK")
"""

SPEC_OK = r"""
local p = newPlayer("Collector", 702)
PlayersMock.list = { p }
local plot = { index = 1, owner = 702, ownerName = "Collector", rate = 12, pending = 25.7 }
DUST_FAIL = false
local ok = Claim.collect(p, plot)
want(ok == true, "successful collect returns true")
want(plot.pending == 0, "pending cleared after payout, got " .. tostring(plot.pending))
want(p:GetAttribute("DW_Shards") == 25, "25 Shards paid, got " .. tostring(p:GetAttribute("DW_Shards")))
print("PASS6 R17 OK OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLAIM.read_text(encoding="utf-8")

    def test_collect_pays_before_clearing_and_restores_on_failure(self) -> None:
        collect = self.raw[self.raw.index("function Claim.collect"):self.raw.index("-- Test hook: register")]
        self.assertIn("local pending = plot.pending", collect)
        self.assertIn("local beforeDust", collect)
        self.assertIn('if ok and type(total) == "number" and total > beforeDust then', collect)
        self.assertLess(collect.index("DeepWell.addDust"), collect.index("plot.pending = 0"))
        fail = collect[collect.index("plot.pending = pending"):]
        self.assertIn("return false", fail)
        self.assertIn("return true", collect)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__CLAIM_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "claim17.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_collect_keeps_the_full_pending_balance(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS6 R17 FAIL OK")

    def test_successful_collect_pays_and_clears_pending(self) -> None:
        self.run_headless(SPEC_OK, "PASS6 R17 OK OK")


if __name__ == "__main__":
    unittest.main()
