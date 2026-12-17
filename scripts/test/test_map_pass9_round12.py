"""Pass 9 round 12: DeepWellClient.applyState updates the dust chip and shownDust."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass7_round13 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DEEP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"

SETUP = base.SETUP + r"""
local deepGui = guiParent:FindFirstChild("DeepWellGui")
local dustChip = deepGui:FindFirstChild("DustChip")
local dustLabel = nil
for _, child in ipairs(dustChip:GetChildren()) do
  if child:IsA("TextLabel") then dustLabel = child end
end
want(dustChip ~= nil and dustLabel ~= nil, "Deep Well dust chip exists")
"""

SPEC_APPLY = r"""
openRemote.OnClientEvent:Fire({ dust = 500, cost = 50, pityA = 1, pityS = 0, collection = { miner = 1 } })
want(dustLabel.Text == "500 SHARDS", "applyState draws the dust chip text, got " .. tostring(dustLabel.Text))
want(dustChip.Visible == true, "applyState shows the dust chip for 500 dust")
openRemote.OnClientEvent:Fire({ dust = 0, cost = 50, pityA = 1, pityS = 0, collection = { miner = 1 } })
want(dustLabel.Text == "0 SHARDS", "applyState draws zero dust, got " .. tostring(dustLabel.Text))
want(dustChip.Visible == false, "applyState hides the dust chip at zero dust")
print("PASS9 R12 APPLY OK")
"""


class MapPass9Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = DEEP.read_text(encoding="utf-8")
        self.apply = self.raw[self.raw.index("local function applyState(s)"):self.raw.index('dustLabel.Text = "0 SHARDS"')]

    def test_apply_state_sets_dust_label_chip_and_memory(self) -> None:
        self.assertIn("local dust = finiteNumber(s.dust, 0)", self.apply)
        self.assertIn("shownDust = dust", self.apply)
        self.assertIn('dustLabel.Text = string.format("%d SHARDS", dust)', self.apply)
        self.assertIn("dustChip.Visible = (math.floor(dust) > 0)", self.apply)
        self.assertLess(self.apply.index("shownDust = dust"), self.apply.index('dustLabel.Text = string.format("%d SHARDS", dust)'))

    def test_both_pull_paths_update_shown_dust_after_the_tick(self) -> None:
        self.assertEqual(2, self.raw.count("tickDust(before, result.dust)"))
        first = self.raw.index("tickDust(before, result.dust)")
        second = self.raw.index("tickDust(before, result.dust)", first + 1)
        self.assertIn("shownDust = result.dust", self.raw[first:first + 120])
        self.assertIn("shownDust = result.dust", self.raw[second:second + 120])

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__DEEP_SOURCE__", self.raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep912.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_apply_state_draws_and_hides_the_dust_chip(self) -> None:
        self.run_headless(SPEC_APPLY, "PASS9 R12 APPLY OK")


if __name__ == "__main__":
    unittest.main()
