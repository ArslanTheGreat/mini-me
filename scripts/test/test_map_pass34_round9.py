"""Map audit pass 34 round 9: RusticShapes.seed reads XYZ on a bad Vector3 (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round9(unittest.TestCase):
    def test_shapes_seed_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index('local function seed(pos)'):raw.index('-- a crown of ragged, tilted, notched plates')]
            self.assertIn('if typeof(pos) ~= "Vector3"', block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3"'), block.index('return math.abs(math.floor(pos.X'), block)
            self.assertIn('return 0', block)
            self.assertLess(block.index('return 0'), block.index('return math.abs(math.floor(pos.X'), block)


if __name__ == "__main__":
    unittest.main()
