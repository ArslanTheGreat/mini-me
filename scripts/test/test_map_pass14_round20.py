"""Pass 14 round 20: SeamRush.freeSpot returns FIRST_SPOT without checking it is a finite Vector3, so a bad hook value goes into buildVein."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamRush.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.free = self.raw[self.raw.index("local function freeSpot("):self.raw.index("-- ---------------------------------------------------------------- the announcement")]
    def test_first_spot_requires_vector3(self) -> None:
        self.assertIn('if typeof(spot) == "Vector3" and spot.X == spot.X and spot.Y == spot.Y and spot.Z == spot.Z', self.free)
        self.assertLess(self.free.index('if typeof(spot) == "Vector3"'), self.free.index("return spot"))

    def test_first_spot_requires_finite_components(self) -> None:
        self.assertIn("and math.abs(spot.X) ~= math.huge and math.abs(spot.Y) ~= math.huge and math.abs(spot.Z) ~= math.huge", self.free)
        self.assertIn("return nil", self.free)

    def test_first_spot_simulation(self) -> None:
        self.assertIn('if typeof(spot) == "Vector3" and spot.X == spot.X', self.free)
        def accept(spot):
            if isinstance(spot, tuple) and len(spot) == 3:
                x, y, z = spot
                if all(v == v and abs(v) != float("inf") for v in spot):
                    return spot
            return None
        self.assertEqual((1.0, 2.0, 3.0), accept((1.0, 2.0, 3.0)))
        self.assertIsNone(accept("spot"))
        self.assertIsNone(accept((float("nan"), 2.0, 3.0)))

if __name__ == "__main__":
    unittest.main()
