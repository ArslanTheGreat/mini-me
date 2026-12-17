"""Pass 16 round 18: MineAir dust, hit and settle accept non-finite points, and hum attaches to a destroyed core."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineAir.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "MineAir.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raws = [p.read_text(encoding="utf-8") for p in FILES]
        self.dusts = [r[r.index("function MineAir.dust("):r.index("-- a landed pick")] for r in self.raws]
        self.hits = [r[r.index("function MineAir.hit("):r.index("function MineAir.settle(")] for r in self.raws]
        self.settles = [r[r.index("function MineAir.settle("):r.index("function MineAir.hum(")] for r in self.raws]
        self.hums = [r[r.index("function MineAir.hum("):r.index("-- What the one loop costs")] for r in self.raws]

    def test_finite_point_helper_exists(self) -> None:
        for raw in self.raws:
            self.assertIn("local function finitePoint(at): boolean", raw)
            helper = raw[raw.index("local function finitePoint(at): boolean"):raw.index("-- one puff of dust")]
            self.assertIn("x == x and y == y and z == z", helper)
            self.assertIn("math.abs(x) ~= math.huge", helper)

    def test_all_point_effects_reject_bad_points_before_slot(self) -> None:
        for block in self.dusts + self.hits + self.settles:
            self.assertIn("if not finitePoint(at) then", block)
            self.assertIn("return", block[block.index("if not finitePoint(at) then"):block.index("if not finitePoint(at) then") + 120])
            self.assertLess(block.index("if not finitePoint(at) then"), block.index("local slot = slotFor()"))

    def test_hum_requires_a_parented_core(self) -> None:
        for hum in self.hums:
            guard = "if core == nil or core.Parent == nil then"
            self.assertIn(guard, hum)
            self.assertLess(hum.index(guard), hum.index("for _, hum in ipairs(hums) do"))

        def finite_point(x, y, z):
            if any(v is None or not isinstance(v, (int, float)) for v in (x, y, z)):
                return False
            return all(v == v and abs(v) != float("inf") for v in (x, y, z))
        self.assertFalse(finite_point(float("nan"), 1, 2))
        self.assertFalse(finite_point(1, float("inf"), 2))
        self.assertTrue(finite_point(1, 2, 3))


if __name__ == "__main__":
    unittest.main()
