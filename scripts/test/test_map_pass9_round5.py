"""Pass 9 round 5: CuttingHouse.sellAll reports a refusal after a partial sale."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round15 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CUTTING = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"

SHIM = base.SHIM.replace(
    "local REFUSE_SHARDS = false",
    "local REFUSE_SHARDS = false\nlocal REFUSE_AFTER_SHARDS = -1",
).replace(
    'if kind == "shards" and REFUSE_SHARDS then return false, WALLET.shards end',
    'if kind == "shards" and (REFUSE_SHARDS or (REFUSE_AFTER_SHARDS >= 0 and WALLET.shards >= REFUSE_AFTER_SHARDS)) then return false, WALLET.shards end',
)

SPEC_PARTIAL = r"""
local p = newPlayer("Partial", 621)
MiningService.addCores(p, core(1))
MiningService.addCores(p, core(2))
REFUSE_AFTER_SHARDS = 12
local ok, line = CuttingHouse.sellAll(p)
want(ok == false, "partial sale reports false, got " .. tostring(ok))
want(line == "Sold 1 cores, stopped: wallet refused", "partial sale keeps the sold count and reason, got " .. tostring(line))
want(#MiningService.cores(p) == 1, "one core stays in the bag")
want(WALLET.shards == 12 and WALLET.glimmer == 3, "first cut paid 12 Shards and 3 Glimmer")
print("PASS9 R5 PARTIAL OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = base.MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")
        self.sell = self.cutting[self.cutting.index("function CuttingHouse.sellAll"):self.cutting.index("CuttingHouse.sell = CuttingHouse.sellAll")]

    def test_partial_sale_branch_reports_count_and_reason(self) -> None:
        self.assertIn('if reason ~= "no cores" and sold > 0 then', self.sell)
        self.assertIn('return false, string.format("Sold %d cores, stopped: %s", sold, reason)', self.sell)
        self.assertIn("return true, string.format(\"Sold %d cores\", sold)", self.sell)
        self.assertLess(self.sell.index('if reason ~= "no cores" and sold > 0 then'), self.sell.index('return true, string.format("Sold %d cores", sold)'))
        self.assertIn("if sold == 0 then\n\t\treturn false, reason\n\tend", self.sell)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = base.SETUP.replace("__MINING_SOURCE__", self.mining.rstrip())
        setup = setup.replace("__CUTTING_SOURCE__", self.cutting.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cut95.spec.luau"
            path.write_text(SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_partial_sale_reports_stopped_refusal(self) -> None:
        self.run_spec(SPEC_PARTIAL, "PASS9 R5 PARTIAL OK")


if __name__ == "__main__":
    unittest.main()
