"""Pass 7 round 11: Claim.collect clears a sub-Shard pending balance instead of failing forever."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round17 as base


ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAIM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"

SPEC_SUBSHARD = r"""
local p = newPlayer("SubShard", 731)
PlayersMock.list = { p }
local plot = { index = 1, owner = 731, ownerName = "SubShard", rate = 12, pending = 0.7 }
DUST_FAIL = false
local ok = Claim.collect(p, plot)
want(ok == true, "0.7 pending clears instead of failing forever")
want(plot.pending == 0, "pending cleared after the sub-Shard payout, got " .. tostring(plot.pending))
want(p:GetAttribute("DW_Shards") == 1, "sub-Shard pending pays 1, got " .. tostring(p:GetAttribute("DW_Shards")))
print("PASS7 R11 SUBSHARD OK")
"""

SPEC_FAIL = r"""
local p = newPlayer("SubFail", 732)
PlayersMock.list = { p }
local plot = { index = 1, owner = 732, ownerName = "SubFail", rate = 12, pending = 0.7 }
DUST_FAIL = true
local ok = Claim.collect(p, plot)
want(ok == false, "failed sub-Shard collect reports false")
want(plot.pending == 0.7, "failed collect keeps the 0.7 pending, got " .. tostring(plot.pending))
local tiny = { index = 2, owner = 732, ownerName = "SubFail", rate = 12, pending = 0.4 }
DUST_FAIL = false
want(Claim.collect(p, tiny) == false, "pending under 0.5 is still refused")
want((p:GetAttribute("DW_Shards") or 0) == 0, "no Shards paid from 0.4 pending")
print("PASS7 R11 FAIL OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLAIM.read_text(encoding="utf-8")

    def test_collect_rounds_a_sub_shard_pending_up_to_one(self) -> None:
        collect = self.raw[self.raw.index("function Claim.collect"):self.raw.index("-- Test hook: register")]
        self.assertIn("local amount = math.max(1, math.floor(pending))", collect)
        self.assertLess(collect.index("local amount = math.max(1, math.floor(pending))"), collect.index("DeepWell.addDust"))
        pending = self.raw[self.raw.index("setPendingText = function(plot)"):self.raw.index("function Claim.collect")]
        self.assertIn("plot.pending >= 0.5", pending)
        self.assertIn("local shown = math.max(1, math.floor(plot.pending))", pending)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__CLAIM_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "claim711.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_seven_tenths_pending_pays_one_and_clears(self) -> None:
        self.run_headless(SPEC_SUBSHARD, "PASS7 R11 SUBSHARD OK")

    def test_failed_sub_shard_collect_restores_pending_and_tiny_pending_stays_refused(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS7 R11 FAIL OK")


if __name__ == "__main__":
    unittest.main()
