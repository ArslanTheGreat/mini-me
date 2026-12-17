"""Pass 6 round 15: Guidance.payDaily keeps a slot unpaid until DeepWell pays it."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round18 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"

DAILY_INIT = r"""
local function dailyProfile()
  local g = guideProfile(8, true)
  g.daily = {
    { win = math.floor(os.time() / 900), have = 20, paid = false },
    { win = math.floor(os.time() / 1200), have = 0, paid = false },
    { win = math.floor(os.time() / 1800), have = 0, paid = false },
  }
  return g
end
"""

SPEC_NO_WELL = DAILY_INIT + r"""
local p = newPlayer("NoWell", 611)
PROFILES[611] = { guide = dailyProfile() }
PlayersMock.list = { p }
Guidance.start()
script.Parent.WaitForChild = function(_, name, timeout)
  if name == "Save" then return saveMock end
  error("no well here: " .. tostring(name))
end
runTick()
want(PROFILES[611].guide.daily[1].paid == false, "slot stays unpaid with no DeepWell")
want((p:GetAttribute("DW_Shards") or 0) == 0, "nothing paid with no DeepWell")
want(SAVES == 0, "no paid save with no DeepWell, got " .. tostring(SAVES))
print("PASS6 R15 NOWELL OK")
"""

SPEC_FAIL_THEN_PAY = DAILY_INIT + r"""
local p = newPlayer("RetryPaid", 612)
PROFILES[612] = { guide = dailyProfile() }
PlayersMock.list = { p }
Guidance.start()
local oldDust = deepMock.addDust
deepMock.addDust = function() return nil end
runTick()
want(PROFILES[612].guide.daily[1].paid == false, "slot stays unpaid when DeepWell refuses")
want((p:GetAttribute("DW_Shards") or 0) == 0, "no Shards on refused payout")
deepMock.addDust = oldDust
runTick()
want(PROFILES[612].guide.daily[1].paid == true, "slot paid after DeepWell succeeds")
want(p:GetAttribute("DW_Shards") == 40, "paid 40 Shards once, got " .. tostring(p:GetAttribute("DW_Shards")))
want(SAVES == 1, "paid flag saved once, got " .. tostring(SAVES))
runTick()
want(p:GetAttribute("DW_Shards") == 40, "second tick does not pay again, got " .. tostring(p:GetAttribute("DW_Shards")))
want(SAVES == 1, "second tick does not save again, got " .. tostring(SAVES))
print("PASS6 R15 RETRY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")

    def test_pay_daily_checks_the_well_and_pays_before_marking(self) -> None:
        pay = self.raw[self.raw.index("local function payDaily"):self.raw.index("-- ---------------------------------------------------------------- quest givers")]
        self.assertIn("local well = deepWell()", pay)
        self.assertIn("if not well then", pay)
        self.assertIn('if ok and type(total) == "number" and total > beforeDust then', pay)
        self.assertLess(pay.index("well.addDust"), pay.index("slot.paid = true"))
        self.assertIn("if paid then", pay)
        self.assertIn("stash(player, s, true)", pay)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide15.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_missing_well_leaves_completed_daily_unpaid(self) -> None:
        self.run_headless(SPEC_NO_WELL, "PASS6 R15 NOWELL OK")

    def test_refused_daily_payout_retries_once_then_pays_once(self) -> None:
        self.run_headless(SPEC_FAIL_THEN_PAY, "PASS6 R15 RETRY OK")


if __name__ == "__main__":
    unittest.main()
