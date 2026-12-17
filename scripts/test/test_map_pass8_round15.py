"""Pass 8 round 15: Claim clears the Claim_Pending HUD chip when the last pending Shards are collected."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass6_round17 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLAIM = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"

SPEC_CHIP = r"""
local p = newPlayer("Chip", 721)
PlayersMock.list = { p }
p:SetAttribute("Claim_Pending", 25)
local plot = { index = 1, owner = 721, ownerName = "Chip", rate = 12, pending = 25.7 }
DUST_FAIL = false
local ok = Claim.collect(p, plot)
want(ok == true, "collect succeeds")
want(plot.pending == 0, "pending cleared")
want(p:GetAttribute("Claim_Pending") == 0, "HUD chip cleared to 0, got " .. tostring(p:GetAttribute("Claim_Pending")))
print("PASS8 R15 CHIP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLAIM.read_text(encoding="utf-8")
        self.pending = self.raw[self.raw.index("setPendingText = function(plot)"):self.raw.index("function Claim.collect")]

    def test_else_branch_resets_claim_pending_to_zero(self) -> None:
        else_branch = self.pending[self.pending.index("\telse"):]
        self.assertIn('p:SetAttribute("Claim_Pending", 0)', else_branch)
        self.assertLess(else_branch.index('p:SetAttribute("Claim_Pending", 0)'), else_branch.index("plot.collectPrompt.Enabled = false"))

    def test_pending_branch_still_shows_the_current_amount(self) -> None:
        self.assertIn("local pid = plot.owner", self.pending)
        self.assertIn('player:SetAttribute("Claim_Pending", shown)', self.pending)
        self.assertIn('plot.collectPrompt.ActionText = "Collect " .. shown', self.pending)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__CLAIM_SOURCE__", self.raw.rstrip()) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "claim815.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_collect_clears_the_hud_chip_headless(self) -> None:
        self.run_headless(SPEC_CHIP, "PASS8 R15 CHIP OK")


if __name__ == "__main__":
    unittest.main()
