"""Map audit pass 34 round 10: RusticShapes.crown reads XYZ on bad pos, size or seed (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round10(unittest.TestCase):
    def test_shapes_crown_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index('local function crown(pos, size, s)'):raw.index('local function isolated(t)')]
            self.assertIn('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"', block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"'), block.index('local w = math.max(size.X, size.Z)'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('local w = math.max(size.X, size.Z)'), block)


if __name__ == "__main__":
    unittest.main()
