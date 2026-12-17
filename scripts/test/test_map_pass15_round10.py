"""Pass 15 round 10: RushHud drawLine floors a NaN Rush_Left and formats it with %d."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/RushHud.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.draw = self.raw[self.raw.index("local function drawLine()"):self.raw.index("local function layout()") if "local function layout()" in self.raw[self.raw.index("local function drawLine()"):] else len(self.raw)]

    def test_finite_guard_before_floor(self) -> None:
        draw = self.draw
        self.assertIn("local finite = type(left) == \"number\" and left == left and left ~= math.huge and left ~= -math.huge", draw)
        self.assertLess(draw.index("local finite ="), draw.index("math.max(0, math.floor(left))"))
        self.assertNotIn("if type(left) == \"number\" then math.max", draw)

    def test_secs_uses_finite_guard(self) -> None:
        draw = self.draw
        self.assertIn("local secs = if finite then math.max(0, math.floor(left)) else 0", draw)
        self.assertLess(draw.index("local finite ="), draw.index("local secs ="))

    def test_rush_line_simulation_survives_nan(self) -> None:
        self.assertIn("left == left and left ~= math.huge and left ~= -math.huge", self.draw)

        def secs_for(left):
            finite = type(left) is int or type(left) is float
            finite = finite and left == left and not math.isinf(left)
            return max(0, math.floor(left)) if finite else 0

        self.assertEqual(0, secs_for(float("nan")))
        self.assertEqual(0, secs_for(float("inf")))
        self.assertEqual(0, secs_for("45"))
        self.assertEqual(45, secs_for(45.9))
        self.assertEqual(0, secs_for(-3))


if __name__ == "__main__":
    unittest.main()
