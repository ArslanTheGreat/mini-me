"""Pass 6 round 18: Claim.payTrickle keeps a failed trickle payment in pending."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round17 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAIM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"

SPEC_FAIL = r"""
local p = newPlayer("TrickleFail", 711)
PlayersMock.list = { p }
local plot = { index = 1, rate = 12, pending = 0 }
Claim._testAttachPlot(p, plot)
DUST_FAIL = true
Claim.payNow(1)
want(plot.pending == 6, "unpaid trickle 6 is added to pending, got " .. tostring(plot.pending))
want(#TWEENS == 0, "hoist does not play on failed payout, got " .. tostring(#TWEENS))
want((p:GetAttribute("DW_Shards") or 0) == 0, "no Shards paid on failure")
print("PASS6 R18 FAIL OK")
"""

SPEC_OK = r"""
local p = newPlayer("TrickleOk", 712)
PlayersMock.list = { p }
local plot = {
  index = 2, rate = 12, pending = 0,
  arm = { Parent = true }, hook = { Parent = true }, rope = { Parent = true },
  armBase = { Position = vec(0, 5, 0) }, armPivot = vec(0, 5, 0),
}
Claim._testAttachPlot(p, plot)
DUST_FAIL = false
Claim.payNow(2)
want(plot.pending == 0, "paid trickle leaves pending at 0, got " .. tostring(plot.pending))
want(p:GetAttribute("DW_Shards") == 6, "6 Shards paid, got " .. tostring(p:GetAttribute("DW_Shards")))
want(#TWEENS == 3, "hoist arm, hook and rope tween on success, got " .. tostring(#TWEENS))
print("PASS6 R18 OK OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLAIM.read_text(encoding="utf-8")

    def test_pay_trickle_returns_before_the_hoist_and_restores_pending_on_failure(self) -> None:
        pay = self.raw[self.raw.index("local function payTrickle"):self.raw.index("function Claim.payNow")]
        self.assertIn("local beforeDust", pay)
        self.assertIn('if not (ok and type(total) == "number" and total > beforeDust) then', pay)
        self.assertLess(pay.index("DeepWell.addDust"), pay.index("plot.pending = math.min", pay.index("DeepWell.addDust")))
        self.assertLess(pay.index("return false"), pay.index("TweenService:Create(plot.arm"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__CLAIM_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "claim18.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_trickle_is_added_back_to_pending_without_hoist(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS6 R18 FAIL OK")

    def test_successful_trickle_pays_and_moves_the_hoist(self) -> None:
        self.run_headless(SPEC_OK, "PASS6 R18 OK OK")


if __name__ == "__main__":
    unittest.main()
