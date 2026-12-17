"""Pass 15 round 17: UndergroundLight.freshAreas accepts published Vector3 boxes with NaN or infinite components."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/UndergroundLight.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.fresh = self.raw[self.raw.index("local function freshAreas()"):self.raw.index("local function positionOf()")]

    def test_fresh_areas_uses_finite_point_helper(self) -> None:
        raw = self.raw
        self.assertIn("local function finiteBoxPoint(v): boolean", raw)
        self.assertIn("typeof(v) == \"Vector3\" and v.X == v.X and v.Y == v.Y and v.Z == v.Z", raw)
        self.assertIn("and math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge", raw)
        self.assertIn("if finiteBoxPoint(lo) and finiteBoxPoint(hi) then", self.fresh)

    def test_fresh_areas_simulation_rejects_nan_box(self) -> None:
        self.assertIn("if finiteBoxPoint(lo) and finiteBoxPoint(hi) then", self.fresh)
        published = []
        all_there = True
        for lo, hi in [((0, -10, 0), (10, 0, 10)), ((float("nan"), -10, 0), (10, 0, 10))]:
            def finite(p):
                return all(isinstance(n, (int, float)) and not math.isnan(n) and not math.isinf(n) for n in p)
            if finite(lo) and finite(hi):
                published.append((lo, hi))
            else:
                all_there = False
        self.assertFalse(all_there)
        self.assertEqual([((0, -10, 0), (10, 0, 10))], published)

    def test_fresh_areas_simulation_rejects_infinity_box(self) -> None:
        self.assertIn("finiteBoxPoint(lo) and finiteBoxPoint(hi)", self.fresh)

        def finite(p):
            return all(isinstance(n, (int, float)) and not math.isnan(n) and not math.isinf(n) for n in p)

        self.assertFalse(finite((float("inf"), 0, 0)))
        self.assertTrue(finite((1, 2, 3)))


if __name__ == "__main__":
    unittest.main()
