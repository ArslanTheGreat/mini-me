"""Pass 7 round 6: Guidance.award keeps a Shards reward step unpaid when no DeepWell exists."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round18 as luau_base
from scripts.test import test_map_pass6_round14 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"

SHIM = base.SHIM.replace(
    '  if name == "DeepWell" then return deepMock end\n',
    '  if name == "DeepWell" then if not NO_WELL then return deepMock end error("no DeepWell") end\n',
).replace(
    "script = { Parent = { WaitForChild",
    "local NO_WELL = false\nscript = { Parent = { WaitForChild",
)

SPEC_NOWELL = r"""
local p = newPlayer("NoWell", 611)
PROFILES[611] = { guide = guideProfile(1, true) }
walletFail = false
PlayersMock.list = { p }
Guidance.start()
NO_WELL = true
Guidance.seamBroke(p, "tutorial")
want(PROFILES[611].guide.step == 1, "step stays 1 while Shards are unpaid, got " .. tostring(PROFILES[611].guide.step))
want(PROFILES[611].guide.awarded[1] == nil, "step is not marked awarded with no DeepWell")
want((p:GetAttribute("DW_Shards") or 0) == 0, "no Shards paid with no DeepWell")
want(p:GetAttribute("W_Glimmer") == 20, "Glimmer part pays once, got " .. tostring(p:GetAttribute("W_Glimmer")))
want(#walletCalls == 1, "one Glimmer payment, got " .. tostring(#walletCalls))
NO_WELL = false
Guidance.seamBroke(p, "tutorial")
want(PROFILES[611].guide.step == 2, "step advances after the DeepWell retry, got " .. tostring(PROFILES[611].guide.step))
want(PROFILES[611].guide.awarded[1] == true, "step awarded after the retry")
want(p:GetAttribute("DW_Shards") == 250, "Shards paid once on retry, got " .. tostring(p:GetAttribute("DW_Shards")))
want(p:GetAttribute("W_Glimmer") == 20, "Glimmer not paid twice, got " .. tostring(p:GetAttribute("W_Glimmer")))
want(#walletCalls == 1, "Glimmer still paid once, got " .. tostring(#walletCalls))
print("PASS7 R6 NOWELL OK")
"""

SPEC_FAIL = r"""
local p = newPlayer("WellFail", 612)
PROFILES[612] = { guide = guideProfile(1, true) }
walletFail = false
PlayersMock.list = { p }
Guidance.start()
local oldDust = deepMock.addDust
deepMock.addDust = function() return nil end
Guidance.seamBroke(p, "tutorial")
want(PROFILES[612].guide.step == 1, "step stays 1 when a present DeepWell fails its payout")
want(PROFILES[612].guide.awarded[1] == nil, "step not awarded on a failed payout")
deepMock.addDust = oldDust
Guidance.seamBroke(p, "tutorial")
want(PROFILES[612].guide.step == 2, "step advances after the payout recovers")
want(p:GetAttribute("DW_Shards") == 250, "present DeepWell still pays 250 once")
print("PASS7 R6 FAIL OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")

    def test_missing_deepwell_marks_the_step_unpaid(self) -> None:
        award = self.raw[self.raw.index("local function award"):self.raw.index("local function advance")]
        self.assertIn("if (step.reward or 0) > 0 and not partial.dust then", award)
        self.assertIn("if not well then", award)
        self.assertLess(award.index("if not well then"), award.index("allPaid = false"))
        self.assertLess(award.index("if not well then"), award.index("s.awarded[index] = true"))
        self.assertIn("has no DeepWell for its Shards reward", self.raw)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = luau_base.SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide76.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_no_deepwell_keeps_step_unpaid_and_retries_without_double_glimmer(self) -> None:
        self.run_headless(SPEC_NOWELL, "PASS7 R6 NOWELL OK")

    def test_present_deepwell_failure_still_pauses_and_retries(self) -> None:
        self.run_headless(SPEC_FAIL, "PASS7 R6 FAIL OK")


if __name__ == "__main__":
    unittest.main()
