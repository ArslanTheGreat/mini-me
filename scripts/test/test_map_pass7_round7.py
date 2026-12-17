"""Pass 7 round 7: Guidance.award keeps a Glimmer reward step unpaid when Wallet fails to load."""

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
    '  if name == "Wallet" then return walletMock end\n',
    '  if name == "Wallet" then if WALLET_PRESENT then return walletMock end error("no Wallet") end\n',
).replace(
    "local walletFail = true\n",
    "local walletFail = true\nlocal WALLET_PRESENT = true\n",
)

SPEC_NOWALLET = r"""
local p = newPlayer("NoWallet", 621)
PROFILES[621] = { guide = guideProfile(1, true) }
walletFail = false
PlayersMock.list = { p }
Guidance.start()
WALLET_PRESENT = false
Guidance.seamBroke(p, "tutorial")
want(PROFILES[621].guide.step == 1, "step stays 1 while Glimmer cannot be paid, got " .. tostring(PROFILES[621].guide.step))
want(PROFILES[621].guide.awarded[1] == nil, "step is not marked awarded with no Wallet")
want(p:GetAttribute("DW_Shards") == 250, "Shards part pays once, got " .. tostring(p:GetAttribute("DW_Shards")))
want((p:GetAttribute("W_Glimmer") or 0) == 0, "no Glimmer paid with no Wallet")
WALLET_PRESENT = true
Guidance.seamBroke(p, "tutorial")
want(PROFILES[621].guide.step == 2, "step advances after the Wallet retry, got " .. tostring(PROFILES[621].guide.step))
want(PROFILES[621].guide.awarded[1] == true, "step awarded after the Wallet retry")
want(p:GetAttribute("DW_Shards") == 250, "Shards not paid twice, got " .. tostring(p:GetAttribute("DW_Shards")))
want(p:GetAttribute("W_Glimmer") == 20, "Glimmer paid once after retry, got " .. tostring(p:GetAttribute("W_Glimmer")))
want(#walletCalls == 1, "one successful Wallet add, got " .. tostring(#walletCalls))
print("PASS7 R7 NOWALLET OK")
"""

SPEC_REFUSE = r"""
local p = newPlayer("WalletRefuse", 622)
PROFILES[622] = { guide = guideProfile(1, true) }
walletFail = true
PlayersMock.list = { p }
Guidance.start()
Guidance.seamBroke(p, "tutorial")
want(PROFILES[622].guide.step == 1, "step stays 1 while Wallet refuses Glimmer")
want(PROFILES[622].guide.awarded[1] == nil, "step not awarded on a refused Wallet result")
walletFail = false
Guidance.seamBroke(p, "tutorial")
want(PROFILES[622].guide.step == 2, "step advances after the refused Wallet recovers")
want(p:GetAttribute("W_Glimmer") == 20, "Glimmer paid once")
print("PASS7 R7 REFUSE OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")

    def test_missing_wallet_marks_the_step_unpaid(self) -> None:
        award = self.raw[self.raw.index("local function award"):self.raw.index("local function advance")]
        self.assertIn("has no Wallet for its Glimmer reward", self.raw)
        branch = award[award.index("if ok and Wallet then"):]
        self.assertIn("else", branch)
        self.assertLess(branch.index("if ok and Wallet then"), branch.index("has no Wallet for its Glimmer reward"))
        self.assertLess(branch.index("has no Wallet for its Glimmer reward"), award.index("s.awarded[index] = true"))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = luau_base.SETUP.replace("__GUIDE_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "guide77.spec.luau"
            path.write_text(SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_missing_wallet_keeps_the_step_unpaid_until_wallet_loads(self) -> None:
        self.run_headless(SPEC_NOWALLET, "PASS7 R7 NOWALLET OK")

    def test_refused_wallet_add_keeps_retrying_until_it_pays(self) -> None:
        self.run_headless(SPEC_REFUSE, "PASS7 R7 REFUSE OK")


if __name__ == "__main__":
    unittest.main()
