"""Map audit pass 34 round 7: RusticShapes.spotTrunk compares a non-string spot name (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round7(unittest.TestCase):
    def test_shapes_spot_trunk_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index('local function spotTrunk(spotName, spotPosition)'):raw.index('-- The cliff gardens keep old moss crowns')]
            self.assertIn('if type(spotName) ~= "string" then', block)
            self.assertLess(block.index('if type(spotName) ~= "string" then'), block.index('local best, lowBase = nil, nil'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local best, lowBase = nil, nil'), block)


if __name__ == "__main__":
    unittest.main()
