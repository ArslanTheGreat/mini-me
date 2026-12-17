"""World pass 2 round 12: Verdant Roots pulse light must stay below glare brightness."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VerdantRoots.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "VerdantRoots.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VerdantPulseGlareTest(unittest.TestCase):
    def test_pulse_peak_is_capped_below_glare(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function pulse()")
            end = src.index("\n\tend", start)
            block = src[start:end]
            peaks = [float(v) for v in re.findall(r"Brightness\s*=\s*([0-9.]+)", block)]
            self.assertTrue(peaks, path)
            self.assertLessEqual(max(peaks), 1.35, path)
            self.assertNotIn("Brightness = 2.2", block, path)
            self.assertIn("Brightness = 1.35", block, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
