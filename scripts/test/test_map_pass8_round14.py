"""Pass 8 round 14: CuttingHouse.sellAll returns the real cut refusal, not always 'no cores'."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round15 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CUTTING = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"

SPEC_REFUSED = r"""
local p = newPlayer("Seller", 611)
MiningService.addCores(p, core(1))
REFUSE_SHARDS = true
local ok, line = CuttingHouse.sellAll(p)
want(ok == false and line == "wallet refused", "sellAll reports wallet refused, got " .. tostring(ok) .. " " .. tostring(line))
want(#MiningService.cores(p) == 1, "the refused core stays in the bag")
want(WALLET.shards == 0 and WALLET.glimmer == 0, "wallet is unchanged")
print("PASS8 R14 REASON OK")
"""

SPEC_EMPTY = r"""
local p = newPlayer("Empty", 612)
local ok, line = CuttingHouse.sellAll(p)
want(ok == false and line == "no cores", "empty bag still says no cores, got " .. tostring(ok) .. " " .. tostring(line))
MiningService.addCores(p, core(1))
local ok2, line2 = CuttingHouse.sellAll(p)
want(ok2 == true and line2 == "Sold 1 cores", "normal sell still reports sold count, got " .. tostring(ok2) .. " " .. tostring(line2))
print("PASS8 R14 EMPTY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = base.MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")
        self.sell = self.cutting[self.cutting.index("function CuttingHouse.sellAll"):self.cutting.index("CuttingHouse.sell = CuttingHouse.sellAll")]

    def test_sell_all_keeps_the_cut_reason(self) -> None:
        self.assertIn('local reason = "no cores"', self.sell)
        self.assertIn("local ok, why = CuttingHouse.cut(player)", self.sell)
        self.assertIn("reason = why or reason", self.sell)
        self.assertIn("return false, reason", self.sell)
        self.assertNotIn('return false, "no cores"', self.sell)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = base.SETUP.replace("__MINING_SOURCE__", self.mining.rstrip())
        setup = setup.replace("__CUTTING_SOURCE__", self.cutting.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cut814.spec.luau"
            path.write_text(base.SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_wallet_refusal_is_reported_as_wallet_refused(self) -> None:
        self.run_spec(SPEC_REFUSED, "PASS8 R14 REASON OK")

    def test_empty_bag_still_reports_no_cores_and_normal_sell_counts(self) -> None:
        self.run_spec(SPEC_EMPTY, "PASS8 R14 EMPTY OK")


if __name__ == "__main__":
    unittest.main()
