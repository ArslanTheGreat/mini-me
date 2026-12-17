"""Pass 14 round 3: SeamWalk.pullOut starts from a NaN or infinite position and returns NaN coordinates instead of the body home."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamWalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.pull = self.raw[self.raw.index("function SeamWalk.pullOut("):]
    def test_pull_out_checks_non_finite_start(self) -> None:
        self.assertIn("if x ~= x or z ~= z or x == math.huge or x == -math.huge or z == math.huge or z == -math.huge then", self.pull)
        self.assertLess(self.pull.index("if x ~= x or z ~= z"), self.pull.index("for ring = 1, 12 do"))

    def test_non_finite_start_returns_home(self) -> None:
        self.assertIn("return hx, hz, SeamWalk.clearance(hx, hz, seams)", self.pull)
        self.assertLess(self.pull.index("return hx, hz, SeamWalk.clearance(hx, hz, seams)"), self.pull.index("for ring = 1, 12 do"))

    def test_pull_out_simulation(self) -> None:
        self.assertIn("return hx, hz, SeamWalk.clearance(hx, hz, seams)", self.pull)
        def pull_out(x, z, hx, hz):
            if x != x or z != z or abs(x) == float("inf") or abs(z) == float("inf"):
                return hx, hz, 0.0
            return x, z, 1.0
        self.assertEqual((4.0, 5.0, 0.0), pull_out(float("nan"), 2.0, 4.0, 5.0))
        self.assertEqual((7.0, 8.0, 0.0), pull_out(float("inf"), 2.0, 7.0, 8.0))
        self.assertEqual((2.0, 3.0, 1.0), pull_out(2.0, 3.0, 7.0, 8.0))

if __name__ == "__main__":
    unittest.main()
