"""Map audit pass 34 round 11: RusticShapes.shrub reads XYZ on bad pos, size or seed (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round11(unittest.TestCase):
    def test_shapes_shrub_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index('local function shrub(pos, size, s)'):raw.index('-- a small petal fan on a thin stem')]
            self.assertIn('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"', block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"'), block.index('local n = 3 + (s % 4)'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('local n = 3 + (s % 4)'), block)


if __name__ == "__main__":
    unittest.main()
