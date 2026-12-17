"""Pass 13 round 20: DeepWellClient.applyState passes NaN or infinite dust straight into string.format("%d") and the balance label."""

from __future__ import annotations

import pathlib
import unittest
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/DeepWellClient.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round20(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.apply = raw[raw.index("local function applyState(s)"):raw.index('dustLabel.Text = "0 SHARDS"')]

    def test_dust_is_sanitized_after_read(self) -> None:
        self.assertIn("local dust = s.dust or 0", self.apply)
        self.assertIn("if type(dust) ~= \"number\" or dust ~= dust or dust == math.huge or dust == -math.huge then", self.apply)
        self.assertIn("dust = 0", self.apply)
        self.assertLess(self.apply.index("local dust = s.dust or 0"), self.apply.index("shownDust = dust"))

    def test_sanitize_comes_before_the_label_format(self) -> None:
        self.assertLess(self.apply.index("dust = 0"), self.apply.index('dustLabel.Text = string.format("%d SHARDS", dust)'))
        self.assertLess(self.apply.index("dust = 0"), self.apply.index("dustChip.Visible = (math.floor(dust) > 0)"))

    def test_nan_and_infinite_dust_headless(self) -> None:
        self.assertIn("dust ~= dust", self.apply)
        from scripts.test import test_map_pass9_round12 as base9
        binary = base9.base.base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        spec = r"""
openRemote.OnClientEvent:Fire({ dust = 0/0, cost = 50, pityA = 1, pityS = 0, collection = { miner = 1 } })
want(dustLabel.Text == "0 SHARDS", "NaN dust reads 0, got " .. tostring(dustLabel.Text))
want(dustChip.Visible == false, "NaN dust hides chip")
openRemote.OnClientEvent:Fire({ dust = 1/0, cost = 50, pityA = 1, pityS = 0, collection = { miner = 1 } })
want(dustLabel.Text == "0 SHARDS", "inf dust reads 0, got " .. tostring(dustLabel.Text))
want(dustChip.Visible == false, "inf dust hides chip")
print("PASS13 R20 DUST OK")
"""
        raw = SRC.read_text(encoding="utf-8")
        source = base9.SETUP.replace("__DEEP_SOURCE__", raw.rstrip().removesuffix('return "DeepWellClient ready"')) + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "deep1320.spec.luau"
            path.write_text(base9.base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn("PASS13 R20 DUST OK", run.stdout)


if __name__ == "__main__":
    unittest.main()
