"""Pass 15 round 15: GradeLabel.number returns NaN for a NaN grade instead of the fallback 1."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared/GradeLabel.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.fn = self.raw[self.raw.index("function GradeLabel.number("):self.raw.index("-- The letter for a number")]

    def test_number_guard_is_finite(self) -> None:
        fn = self.fn
        self.assertIn("if shown ~= shown or shown == math.huge or shown == -math.huge then", fn)
        self.assertIn("return 1", fn)
        self.assertLess(fn.index("if shown ~= shown"), fn.index("math.clamp(math.floor(shown), 1, #LETTERS)"))

    def test_number_simulation_falls_back(self) -> None:
        self.assertIn("shown ~= shown or shown == math.huge or shown == -math.huge", self.fn)

        def number(shown):
            if isinstance(shown, (int, float)):
                if isinstance(shown, float) and (math.isnan(shown) or math.isinf(shown)):
                    return 1
                return max(1, min(5, math.floor(shown)))
            text = str(shown or "").upper()
            for index, letter in enumerate(("I", "II", "III", "IV", "V"), 1):
                if text == letter:
                    return index
            return 1

        self.assertEqual(1, number(float("nan")))
        self.assertEqual(1, number(float("inf")))
        self.assertEqual(1, number(float("-inf")))
        self.assertEqual(3, number(3))
        self.assertEqual(3, number("III"))

    def test_number_guard_sits_before_floor_clamp(self) -> None:
        fn = self.fn
        branch = fn[fn.index("if type(shown) == \"number\" then"):fn.index("local text = string.upper")]
        self.assertIn("if shown ~= shown or shown == math.huge or shown == -math.huge then", branch)
        self.assertLess(branch.index("if shown ~= shown"), branch.index("math.clamp(math.floor(shown)"))


if __name__ == "__main__":
    unittest.main()
