"""Pass 6 round 20: SeamRush.paid marks RushPaid only after the payout succeeds."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round10 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"

SPEC_FAIL = r"""
local p = newPlayer("RushFail", 811)
PROFILES[811] = { cores = {} }
local ch, root, hum = newCharacter("Body")
p.Character = ch
local seam = newSeam("timber")
local oldAdd = DeepWellMock.addDust
DeepWellMock.addDust = function() return nil end
local ok = SeamRush.paid(p, seam)
want(ok == false, "failed payout returns false")
want(seam:GetAttribute("RushPaid") == false, "RushPaid stays false after failure")
want(p:GetAttribute("Rush_Carry") == nil, "no heavy core carried after failure")
want(hum.WalkSpeed == 18, "walk speed unchanged after failure")
print("PASS6 R20 FAIL OK")
"""

SPEC_RETRY = r"""
local p = newPlayer("RushRetry", 812)
PROFILES[812] = { cores = {} }
local ch, root, hum = newCharacter("Body")
p.Character = ch
local seam = newSeam("dark")
local oldAdd = DeepWellMock.addDust
local calls = 0
DeepWellMock.addDust = function(player, amount)
  calls += 1
  if calls == 1 then return nil end
  return oldAdd(player, amount)
end
want(SeamRush.paid(p, seam) == false, "first try fails")
want(seam:GetAttribute("RushPaid") == false, "still open after first failure")
want(SeamRush.paid(p, seam) == true, "second try succeeds")
want(seam:GetAttribute("RushPaid") == true, "marked paid after success")
want(calls == 2, "two payout attempts, got " .. tostring(calls))
want(DUST == 45, "dark rush paid 45 once, got " .. tostring(DUST))
want(p:GetAttribute("Rush_Carry") == true, "heavy core carried after success")
want(hum.WalkSpeed == 14.4, "carrier slowed after success, got " .. tostring(hum.WalkSpeed))
want(SeamRush.paid(p, seam) == false, "paid seam refuses repeat")
want(calls == 2, "repeat sends no third call, got " .. tostring(calls))
print("PASS6 R20 RETRY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = RUSH.read_text(encoding="utf-8")

    def test_paid_marks_rushpaid_only_after_the_deepwell_payout(self) -> None:
        paid = self.raw[self.raw.index("function SeamRush.paid"):self.raw.index("function SeamRush.openNow")]
        self.assertIn("local beforeDust", paid)
        self.assertIn('if not (ok and type(total) == "number" and total > beforeDust) then', paid)
        self.assertLess(paid.index("DeepWell.addDust"), paid.index('seam:SetAttribute("RushPaid", true)'))
        self.assertLess(paid.index("return false"), paid.index('seam:SetAttribute("RushPaid", true)'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__RUSH_SOURCE__", self.raw) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rush20.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_payout_leaves_the_seam_open_and_does_not_carry(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS6 R20 FAIL OK")

    def test_failed_payout_can_retry_and_pays_once(self) -> None:
        self.run_headless(SPEC_RETRY, "PASS6 R20 RETRY OK")


if __name__ == "__main__":
    unittest.main()
