"""Pass 5 round 2: the bag has a 24-core cap and CuttingHouse has a sell-all action."""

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

SPEC_CAP = r"""
local p = newPlayer("Miner", 501)
for i = 1, 24 do
  local held = MiningService.addCores(p, core(i))
  want(held == i, "add " .. tostring(i) .. " returns count " .. tostring(i) .. ", got " .. tostring(held))
end
want(#MiningService.cores(p) == 24, "bag holds 24")
want(MiningService.isFull(p) == true, "bag reports full at 24")
local held, why = MiningService.addCores(p, core(25))
want(held == nil and why == "full", "25th core is refused with full")
want(#MiningService.cores(p) == 24, "refused core is not inserted")
local taken = MiningService.takeCores(p, 1)
want(taken ~= nil, "take removes one core")
want(#MiningService.cores(p) == 23, "bag has 23 after take")
want(MiningService.isFull(p) == false, "bag is not full at 23")
want(MiningService.addCores(p, core(26)) == 24, "refill returns 24")
print("PASS5 R2 CAP OK")
"""

SPEC_SELL = r"""
local p = newPlayer("Seller", 502)
for i = 1, 24 do
  MiningService.addCores(p, core(i))
end
want(MiningService.isFull(p), "bag starts full")
want(CuttingHouse.sell == CuttingHouse.sellAll, "sell alias points at sellAll")
local ok, line = CuttingHouse.sellAll(p)
want(ok == true, "sellAll succeeds on a full bag, got " .. tostring(line))
want(line == "Sold 24 cores", "sellAll reports 24 sold, got " .. tostring(line))
want(#MiningService.cores(p) == 0, "sellAll clears the bag")
want(WALLET.shards == 24 * 12, "sellAll adds 12 Shards per Tier 1 I seam core, got " .. tostring(WALLET.shards))
want(WALLET.glimmer == 24 * 3, "sellAll adds 3 Glimmer per seam core, got " .. tostring(WALLET.glimmer))
want(GUIDANCE_CUTS == 24, "sellAll reports every cut to Guidance, got " .. tostring(GUIDANCE_CUTS))
local emptyOk, emptyLine = CuttingHouse.sellAll(p)
want(emptyOk == false and emptyLine == "no cores", "sellAll on an empty bag refuses")
print("PASS5 R2 SELL OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")
        self.physical = PHYSICAL.read_text(encoding="utf-8")

    def test_bag_cap_refusal_and_sell_action_are_present(self) -> None:
        for phrase in (
            "MiningService.CAPACITY = 24",
            "function MiningService.isFull(player)",
            "if #list >= MiningService.CAPACITY then",
            "return nil, \"full\"",
            "function CuttingHouse.sellAll(player, limit)",
            "CuttingHouse.sell = CuttingHouse.sellAll",
            "local ok, why = CuttingHouse.cut(player)",
            "return true, string.format(\"Sold %d cores\", sold)",
        ):
            self.assertIn(phrase, self.mining + self.cutting, phrase)
        take_at = self.physical.index("takePrompt.Triggered:Connect(function(who)")
        take = self.physical[take_at:take_at + 1800]
        self.assertIn("local held = Mining.addCores(who, row)", take)
        self.assertIn("if not held then", take)
        self.assertIn("taken = false", take)
        self.assertIn("Bag is full", take)
        self.assertIn('string.format("Took %s, %d cores in the bag", tostring(row.label), held)', take)
        reward_at = self.mining.index("local function reward(player, model, quiet)")
        reward = self.mining[reward_at:self.mining.index("local function setSpent")]
        self.assertIn("local held = MiningService.addCores(player, core)", reward)
        self.assertIn("if not held then", reward)
        self.assertIn("Bag is full", reward)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = SETUP.replace("__MINING_SOURCE__", self.mining.rstrip())
        setup = setup.replace("__CUTTING_SOURCE__", self.cutting.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "bag.spec.luau"
            path.write_text(SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_full_bag_refuses_extra_cores_and_take_opens_a_slot(self) -> None:
        self.run_spec(SPEC_CAP, "PASS5 R2 CAP OK")

    def test_sell_all_clears_a_full_bag_through_the_wallet(self) -> None:
        self.run_spec(SPEC_SELL, "PASS5 R2 SELL OK")


if __name__ == "__main__":
    unittest.main()
