"""Pass 6 round 19: SeamRush.CoreReward goes through MiningService and the 24-core cap."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round10 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"

SHIM = base.SHIM.replace(
    """local MiningMock = {
  makeCore = function(kind, a, b) return { label = "Tier 1 core", kind = kind } end,
}""",
    """local MiningMock = {
  makeCore = function(kind, a, b) return { label = "Tier 1 core", kind = kind } end,
}
local MINING_PRESENT = true
local MINING_FULL = false
local MINING_ADDS = 0
local MiningServiceMock = {
  addCores = function(player, core)
    MINING_ADDS += 1
    if MINING_FULL then return nil, "full" end
    local p = PROFILES[player.UserId]
    if type(p.cores) ~= "table" then p.cores = {} end
    table.insert(p.cores, core)
    return #p.cores
  end,
}""",
).replace(
    '      if name == "Save" then return SaveMock end',
    '      if name == "Save" then return SaveMock end\n      if name == "MiningService" then if MINING_PRESENT then return MiningServiceMock end error("no MiningService") end',
)

SPEC_SERVICE = r"""
MINING_PRESENT = true
MINING_FULL = false
MINING_ADDS = 0
local p = newPlayer("RushCap", 801)
PROFILES[801] = { cores = {} }
local ch, root, hum = newCharacter("Old")
p.Character = ch
SeamRush.paid(p, newSeam("vault"))
hum.Died:Fire()
want(MINING_ADDS == 1, "CoreReward calls MiningService.addCores once, got " .. tostring(MINING_ADDS))
want(#PROFILES[801].cores == 1, "one core banked through MiningService, got " .. tostring(#PROFILES[801].cores))
-- 66d4d262 (map pass 12 repo-side round 7) added a "Found a heavy core" toast when the rush
-- pays; TOASTS counts that toast plus the bank toast.
want(TOASTS == 2, "found and bank toast shown once each, got " .. tostring(TOASTS))
local p2 = newPlayer("FullBag", 802)
PROFILES[802] = { cores = {} }
local ch2, root2, hum2 = newCharacter("Old2")
p2.Character = ch2
MINING_FULL = true
SeamRush.paid(p2, newSeam("dark"))
hum2.Died:Fire()
want(MINING_ADDS == 2, "full bag still asks MiningService.addCores, got " .. tostring(MINING_ADDS))
want(#PROFILES[802].cores == 0, "full bag refuses the heavy core, got " .. tostring(#PROFILES[802].cores))
want(TOASTS == 4, "found toast plus bag-full toast for each rush, got " .. tostring(TOASTS))
print("PASS6 R19 SERVICE OK")
"""

SPEC_FALLBACK = r"""
MINING_PRESENT = false
MINING_ADDS = 0
MINING_FULL = false
local p = newPlayer("Fallback", 803)
PROFILES[803] = { cores = {} }
for i = 1, 23 do
  PROFILES[803].cores["k" .. i] = { label = "old" .. i }
end
local ch, root, hum = newCharacter("Old3")
p.Character = ch
SeamRush.paid(p, newSeam("timber"))
hum.Died:Fire()
local arr = PROFILES[803].cores
want(MINING_ADDS == 0, "fallback does not call a missing MiningService")
want(#arr == 24, "23 string-keyed cores normalise to a 24 array, got " .. tostring(#arr))
local count = 0
for _ in pairs(arr) do count += 1 end
want(count == 24, "array holds 24 cores, got " .. tostring(count))
print("PASS6 R19 FALLBACK OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")

    def test_core_reward_uses_mining_service_and_normalises_with_cap(self) -> None:
        block = self.raw[self.raw.index("local function CoreReward"):self.raw.index("local bankCore")]
        self.assertIn('WaitForChild("MiningService")', block)
        self.assertIn("MiningService.addCores(player, core)", block)
        self.assertIn("Bag is full", block)
        self.assertIn("if #arr >= 24 then", block)
        self.assertNotIn("table.insert(Save.profile(player).cores, core)", block)
        self.assertLess(block.index("MiningService.addCores(player, core)"), block.index("if #arr >= 24 then"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__RUSH_SOURCE__", self.raw) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush19.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_heavy_core_goes_through_addcores_and_refuses_a_full_bag(self) -> None:
        self.run_headless(SPEC_SERVICE, "PASS6 R19 SERVICE OK")

    def test_fallback_normalises_string_keyed_cores_to_the_cap(self) -> None:
        self.run_headless(SPEC_FALLBACK, "PASS6 R19 FALLBACK OK")


if __name__ == "__main__":
    unittest.main()
