"""Pass 14 round 2: SeamWalk.clearance returns math.huge for a NaN or infinite position, so the caller believes it is clear of every seam."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamWalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.clear = self.raw[self.raw.index("function SeamWalk.clearance("):self.raw.index("-- The next point")]
    def test_clearance_checks_non_finite_position(self) -> None:
        self.assertIn("if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then", self.clear)
        self.assertIn("return 0", self.clear)

    def test_guard_comes_before_math_huge(self) -> None:
        self.assertIn("if x ~= x or z ~= z", self.clear)
        self.assertLess(self.clear.index("if x ~= x or z ~= z"), self.clear.index("local best = math.huge"))

    def test_non_finite_clearance_simulated(self) -> None:
        self.assertIn("if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then", self.clear)
        def clearance(x, z, seams):
            if x != x or z != z or abs(x) == float("inf") or abs(z) == float("inf"):
                return 0.0
            return min(((sx - x) ** 2 + (sz - z) ** 2) ** 0.5 for sx, sz in seams)
        self.assertEqual(0.0, clearance(float("nan"), 0.0, [(1.0, 0.0)]))
        self.assertEqual(2.5, clearance(0.0, 0.0, [(1.5, 2.0)]))

if __name__ == "__main__":
    unittest.main()
