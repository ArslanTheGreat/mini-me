"""Pass 14 round 5: VerdantRoots.play accepts a NaN or infinite Vector3 root and builds NaN effects from it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/VerdantRoots.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.play = self.raw[self.raw.index("function Roots.play("):self.raw.index("local function placePart(")]
    def test_roots_require_finite_components(self) -> None:
        self.assertIn("and pos.X == pos.X and pos.Y == pos.Y and pos.Z == pos.Z", self.play)
        self.assertLess(self.play.index("and pos.X == pos.X"), self.play.index("table.insert(targets, pos)"))

    def test_roots_require_finite_magnitude(self) -> None:
        self.assertIn("and math.abs(pos.X) ~= math.huge and math.abs(pos.Y) ~= math.huge and math.abs(pos.Z) ~= math.huge", self.play)

    def test_roots_filter_simulation(self) -> None:
        self.assertIn("and pos.X == pos.X and pos.Y == pos.Y and pos.Z == pos.Z", self.play)
        def finite(p):
            x, y, z = p
            return x == x and y == y and z == z and abs(x) != float("inf") and abs(y) != float("inf") and abs(z) != float("inf")
        raw = [(1.0, 2.0, 3.0), (float("nan"), 0.0, 0.0), (float("inf"), 1.0, 1.0)]
        targets = [p for p in raw[:3] if finite(p)]
        self.assertEqual([(1.0, 2.0, 3.0)], targets)

if __name__ == "__main__":
    unittest.main()
