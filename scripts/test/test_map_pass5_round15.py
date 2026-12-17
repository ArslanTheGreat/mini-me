"""Pass 5 round 15: CuttingHouse prices the core before taking it and restores a refused Wallet cut directly."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MINING = SRC / "server" / "MiningService.luau"
CUTTING = SRC / "server" / "CuttingHouse.luau"
PHYSICAL = SRC / "server" / "PhysicalMining.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local _G = {}
local PROFILES = {}
local SAVES = 0
local PUSHES = 0
local TOASTS = {}
local WALLET = { shards = 0, glimmer = 0, lumen = 0 }
local GUIDANCE_CUTS = 0
local REFUSE_SHARDS = false

local SaveMock = {}
function SaveMock.profile(player)
  if not PROFILES[player.UserId] then
    PROFILES[player.UserId] = { cores = {}, wallet = { shards = 0, glimmer = 0, lumen = 0 } }
  end
  return PROFILES[player.UserId]
end
function SaveMock.push(player) PUSHES += 1 end
function SaveMock.save(player) SAVES += 1; return true end
function SaveMock.toast(player, text) table.insert(TOASTS, text) end

local WalletMock = {}
function WalletMock.add(player, kind, amount, source)
  if kind == "shards" and REFUSE_SHARDS then return false, WALLET.shards end
  if WALLET[kind] == nil then return false, 0 end
  WALLET[kind] += amount
  return true, WALLET[kind]
end
function WalletMock.summary(player)
  return string.format("shards=%d glimmer=%d lumen=%d", WALLET.shards, WALLET.glimmer, WALLET.lumen)
end

local NodesMock = { build = function() return {}, 0 end }
local MiningShared = {
  makeCore = function(kind, a, b) return { kind = kind, tier = 1, gradeName = "I", label = "Tier 1 core (I)" } end,
}
local ConfigMock = {
  gradeNames = { "I", "II", "III", "IV", "V" },
  economy = {
    glimmerPerSeamCut = 3,
    shardPerCut = { { I = 12, II = 20, III = 30, IV = 45, V = 60 } },
  },
}
local Shared = {
  Config = ConfigMock,
  Mining = MiningShared,
  WaitForChild = function(_, name)
    if name == "Config" then return ConfigMock end
    if name == "Mining" then return MiningShared end
    error("no shared child " .. tostring(name))
  end,
}
local ReplicatedStorage = {
  Shared = Shared,
  WaitForChild = function(_, name)
    if name == "Shared" then return Shared end
    error("no replicated child " .. tostring(name))
  end,
}
game = {
  GetService = function(_, name)
    if name == "ReplicatedStorage" then return ReplicatedStorage end
    return {}
  end,
}
require = function(mod) return mod end
warn = function() end

local MiningService = nil
local GuidanceMock = { coreCut = function() GUIDANCE_CUTS += 1 end }
local SIBLINGS = {
  Save = SaveMock,
  Nodes = NodesMock,
  Wallet = WalletMock,
  Guidance = GuidanceMock,
  WaitForChild = function(_, name)
    if name == "Save" then return SaveMock end
    if name == "Nodes" then return NodesMock end
    if name == "Wallet" then return WalletMock end
    if name == "Guidance" then return GuidanceMock end
    if name == "MiningService" then return MiningService end
    error("no sibling " .. tostring(name))
  end,
}
script = { Parent = SIBLINGS }

local function newPlayer(name, userId)
  local p = { Name = name, UserId = userId, _attrs = {} }
  function p:GetAttribute(k) return self._attrs[k] end
  function p:SetAttribute(k, v) self._attrs[k] = v end
  return p
end

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
"""

SETUP = r"""
MiningService = (function()
__MINING_SOURCE__
end)()
CuttingHouse = (function()
__CUTTING_SOURCE__
end)()
local function core(n)
  return { tier = 1, gradeName = "I", fromKind = "seam", label = "Tier 1 core (I) " .. tostring(n) }
end
"""

SPEC_NORATE = r"""
local p = newPlayer("NoRate", 601)
MiningService.addCores(p, core(1))
MiningService.addCores(p, core(2))
local takes = 0
local realTake = MiningService.takeCores
MiningService.takeCores = function(...)
  takes += 1
  return realTake(...)
end
local realRate = CuttingHouse.rateFor
CuttingHouse.rateFor = function() return nil end
local ok, line = CuttingHouse.cut(p)
want(ok == false and line == "no rate", "cut refuses a core with no rate, got " .. tostring(ok) .. " " .. tostring(line))
want(#MiningService.cores(p) == 2, "bag still holds both cores after a missing rate")
want(takes == 0, "takeCores is never called before the rate check, got " .. tostring(takes))
want(WALLET.shards == 0 and WALLET.glimmer == 0, "wallet is unchanged after a missing rate")
MiningService.takeCores = realTake
CuttingHouse.rateFor = realRate
local ok2, line2 = CuttingHouse.cut(p)
want(ok2 == true, "normal cut works after a missing-rate refusal, got " .. tostring(line2))
want(#MiningService.cores(p) == 1, "normal cut removes one core")
want(WALLET.shards == 12 and WALLET.glimmer == 3, "normal cut pays the Tier 1 I core rate")
print("PASS5 R15 NORATE OK")
"""

SPEC_REFUSED = r"""
local p = newPlayer("FullBag", 602)
for i = 1, 24 do
  MiningService.addCores(p, core(i))
end
want(MiningService.isFull(p), "bag starts full at 24")
local top = MiningService.cores(p)[24]
REFUSE_SHARDS = true
local ok, line = CuttingHouse.cut(p)
want(ok == false and line == "wallet refused", "refused Wallet cut returns wallet refused, got " .. tostring(ok) .. " " .. tostring(line))
want(#MiningService.cores(p) == 24, "full bag still holds 24 cores after refused Wallet cut")
want(MiningService.cores(p)[24] == top, "the same top core is still in the bag")
want(WALLET.shards == 0 and WALLET.glimmer == 0, "wallet is unchanged after a refused cut")
want(TOASTS[#TOASTS] == "The cut failed, your core is safe", "player sees the core-safe toast")
want(SAVES >= 1, "the take and restore path saves")
REFUSE_SHARDS = false
local ok2, line2 = CuttingHouse.cut(p)
want(ok2 == true, "cut works again after the refusal, got " .. tostring(line2))
want(#MiningService.cores(p) == 23, "bag now holds 23 cores")
want(WALLET.shards == 12 and WALLET.glimmer == 3, "cut pays 12 Shards and 3 Glimmer for a Tier 1 I seam core")
print("PASS5 R15 REFUSED OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")
        self.cut = self.cutting[self.cutting.index("function CuttingHouse.cut"):self.cutting.index("-- Pass 5 round 2")]

    def test_cut_prices_before_take_and_restores_directly_without_add_cores(self) -> None:
        self.assertIn("local core = list[#list]", self.cut)
        self.assertIn("local shards, glimmer = CuttingHouse.rateFor(core, cutBonus)", self.cut)
        self.assertIn("Mining.takeCores(player, 1)", self.cut)
        self.assertLess(self.cut.index("local core = list[#list]"), self.cut.index("Mining.takeCores(player, 1)"))
        self.assertLess(self.cut.index("CuttingHouse.rateFor(core, cutBonus)"), self.cut.index("Mining.takeCores(player, 1)"))
        self.assertLess(self.cut.index("Mining.takeCores(player, 1)"), self.cut.index("Wallet_.add(player, \"shards\""))
        self.assertNotIn("Mining.addCores(player, core)", self.cut)
        self.assertIn("local restoreList = Mining.cores(player)", self.cut)
        self.assertIn("table.insert(restoreList, core)", self.cut)
        self.assertIn("SaveMod.profile(player).cores = restoreList", self.cut)
        self.assertIn("SaveMod.push(player)", self.cut)
        self.assertIn('"The cut failed, your core is safe"', self.cut)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = SETUP.replace("__MINING_SOURCE__", self.mining.rstrip())
        setup = setup.replace("__CUTTING_SOURCE__", self.cutting.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cut.spec.luau"
            path.write_text(SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_missing_rate_refuses_before_taking_the_core(self) -> None:
        self.run_spec(SPEC_NORATE, "PASS5 R15 NORATE OK")

    def test_full_bag_wallet_refusal_keeps_every_core(self) -> None:
        self.run_spec(SPEC_REFUSED, "PASS5 R15 REFUSED OK")


if __name__ == "__main__":
    unittest.main()
