"""Pass 9 round 17: CuttingHouse.cut advertises Glimmer only when the seam bonus is paid."""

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
    "local REFUSE_SHARDS = false\nlocal REFUSE_GLIMMER = false",
).replace(
    'if kind == "shards" and REFUSE_SHARDS then return false, WALLET.shards end',
    'if kind == "shards" and REFUSE_SHARDS then return false, WALLET.shards end\n  if kind == "glimmer" and REFUSE_GLIMMER then return false, WALLET.glimmer end',
)

SPEC_REFUSED_GLIMMER = r"""
local p = newPlayer("NoGlimmer", 631)
MiningService.addCores(p, core(1))
REFUSE_GLIMMER = true
local ok, line = CuttingHouse.cut(p)
want(ok == true, "shard payout still lands, got " .. tostring(ok) .. " " .. tostring(line))
want(WALLET.shards == 12, "shards paid 12, got " .. tostring(WALLET.shards))
want(WALLET.glimmer == 0, "refused glimmer is not added, got " .. tostring(WALLET.glimmer))
want(string.find(line, "+12 Shards", 1, true) ~= nil, "line shows the shard payout: " .. tostring(line))
want(string.find(line, "Glimmer", 1, true) == nil, "refused glimmer is not advertised: " .. tostring(line))
want(TOASTS[#TOASTS] == line, "toast matches the line")
want(p:GetAttribute("Cut_Result") == line, "Cut_Result matches the line")
print("PASS9 R17 REFUSED OK")
"""

SPEC_PAID_GLIMMER = r"""
local p = newPlayer("PaidGlimmer", 632)
MiningService.addCores(p, core(1))
REFUSE_GLIMMER = false
local ok, line = CuttingHouse.cut(p)
want(ok == true, "normal cut succeeds")
want(WALLET.glimmer == 3, "seam glimmer paid, got " .. tostring(WALLET.glimmer))
want(string.find(line, "+3 Glimmer", 1, true) ~= nil, "paid glimmer is advertised: " .. tostring(line))
print("PASS9 R17 PAID OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.mining = base.MINING.read_text(encoding="utf-8")
        self.cutting = CUTTING.read_text(encoding="utf-8")
        self.cut = self.cutting[self.cutting.index("function CuttingHouse.cut"):self.cutting.index("-- Pass 5 round 2")]

    def test_glimmer_add_result_controls_the_line(self) -> None:
        self.assertIn("local paidGlimmer = 0", self.cut)
        self.assertIn("local callOk, okGlimmer = pcall(function()", self.cut)
        self.assertIn('return Wallet_.add(player, "glimmer", glimmer, "cut seam " .. tostring(core.label))', self.cut)
        self.assertIn("if callOk and okGlimmer then", self.cut)
        self.assertIn("paidGlimmer = glimmer", self.cut)
        self.assertIn('if paidGlimmer > 0 then string.format(" +%d Glimmer", paidGlimmer) else "" )', self.cut)
        self.assertLess(self.cut.index("local paidGlimmer = 0"), self.cut.index("local line = string.format("))
        self.assertIn("tostring(core.gradeName), shards, paidGlimmer, #Mining.cores(player)", self.cut)
        self.assertNotIn('if glimmer > 0 then string.format(" +%d Glimmer", glimmer) else "" )', self.cut)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = base.SETUP.replace("__MINING_SOURCE__", self.mining.rstrip())
        setup = setup.replace("__CUTTING_SOURCE__", self.cutting.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "cut917.spec.luau"
            path.write_text(SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_refused_glimmer_is_not_advertised(self) -> None:
        self.run_spec(SPEC_REFUSED_GLIMMER, "PASS9 R17 REFUSED OK")

    def test_paid_glimmer_is_still_advertised(self) -> None:
        self.run_spec(SPEC_PAID_GLIMMER, "PASS9 R17 PAID OK")


if __name__ == "__main__":
    unittest.main()
