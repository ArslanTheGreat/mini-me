"""Pass 17 round 3: HL/LM parity pins are stale after the client and shared additions."""

from __future__ import annotations

import pathlib
import unittest

from scripts.test import test_hl_lm_parity as parity

ROOT = pathlib.Path(__file__).resolve().parents[2]
TEST = ROOT / "scripts" / "test" / "test_hl_lm_parity.py"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round3(unittest.TestCase):
    def test_counts_and_patched_pins_are_current(self) -> None:
        source = text(TEST)
        self.assertIn("glob(\"*.luau\"))), 41)", source)
        self.assertIn("glob(\"*.luau\"))), 46)", source)
        self.assertIn('"HudLayout.luau"', source)
        self.assertIn('"Shop.luau"', source)
        self.assertIn('"DeepWellClient.luau"', source)
        self.assertIn('"GuidanceHud.luau"', source)
        self.assertIn('"HudButtons.luau"', source)
        self.assertIn('"UndergroundLight.luau"', source)
        self.assertNotIn('"MovePoseRunner.luau"', source)

    def test_patched_sets_match_actual_map_differences(self) -> None:
        actual = {}
        for layer, beta_dir in parity.LAYERS.items():
            changed = set()
            for source in sorted((parity.BETA / beta_dir).glob("*.luau")):
                copy = parity.MAP / layer / source.name
                if parity.text(copy) != parity.text(source):
                    changed.add(source.name)
            actual[layer] = changed
        self.assertEqual(actual, parity.PATCHED)

    def test_parity_suite_passes(self) -> None:
        suite = unittest.defaultTestLoader.loadTestsFromModule(parity)
        result = unittest.TestResult()
        suite.run(result)
        self.assertTrue(result.wasSuccessful(), "\n".join(str(e) for e in result.failures + result.errors))


if __name__ == "__main__":
    unittest.main()
