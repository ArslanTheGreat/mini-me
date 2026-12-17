"""Pass 7 round 20: Claim.payNow reports a failed trickle instead of always paid."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round17 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAIM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"

SPEC_FAIL = r"""
local p = newPlayer("PayFail", 741)
PlayersMock.list = { p }
local plot = {
  index = 1, rate = 12, pending = 0,
  arm = { Parent = true }, hook = { Parent = true }, rope = { Parent = true },
  armBase = { Position = vec(0, 5, 0) },
  armPivot = vec(0, 5, 0),
}
Claim._testAttachPlot(p, plot)
DUST_FAIL = true
local result = Claim.payNow(1)
want(result == "failed", "refused trickle reports failed, got " .. tostring(result))
want(plot.pending == 6, "unpaid trickle stays in pending, got " .. tostring(plot.pending))
want(#TWEENS == 0, "no hoist tween on failed payment")
want((p:GetAttribute("DW_Shards") or 0) == 0, "no Shards paid")
print("PASS7 R20 FAIL OK")
"""

SPEC_PAID = r"""
local p = newPlayer("PayOk", 742)
PlayersMock.list = { p }
local plot = {
  index = 1, rate = 12, pending = 0,
  arm = { Parent = true }, hook = { Parent = true }, rope = { Parent = true },
  armBase = { Position = vec(0, 5, 0) },
  armPivot = vec(0, 5, 0),
}
Claim._testAttachPlot(p, plot)
DUST_FAIL = false
local result = Claim.payNow(1)
want(result == "paid", "successful trickle reports paid, got " .. tostring(result))
want(p:GetAttribute("DW_Shards") == 6, "6 Shards paid, got " .. tostring(p:GetAttribute("DW_Shards")))
want(#TWEENS == 3, "hoist still moves on a paid trickle, got " .. tostring(#TWEENS))
print("PASS7 R20 PAID OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLAIM.read_text(encoding="utf-8")

    def test_paynow_counts_failed_trickles_and_reports_failed(self) -> None:
        pay = self.raw[self.raw.index("function Claim.payNow"):self.raw.index("-- ---------------------------------------------------------------- offline crew")]
        self.assertIn("local failed = 0", pay)
        self.assertIn("if payTrickle(plot) == false then", pay)
        self.assertIn("failed += 1", pay)
        self.assertIn("if failed > 0 then", pay)
        self.assertIn('return "failed"', pay)
        self.assertIn('return "paid"', pay)
        self.assertLess(pay.index('return "failed"'), pay.index('return "paid"'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__CLAIM_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "claim720.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_refused_trickle_reports_failed(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS7 R20 FAIL OK")

    def test_paid_trickle_still_reports_paid(self) -> None:
        self.run_headless(SPEC_PAID, "PASS7 R20 PAID OK")


if __name__ == "__main__":
    unittest.main()
