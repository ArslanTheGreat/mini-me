"""Map audit pass 33 round 16: MineMap.floorAt casts a ray from bad or non-finite coordinates (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round16(unittest.TestCase):
    def test_minemap_floor_at_guard(self) -> None:
        for raw in pair("MineMap"):
            block = raw[raw.index('local function floorAt(x, z, fromY)'):raw.index('function MineMap.start()')]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" or type(fromY) ~= "number"', block)
            self.assertLess(block.index('if type(x) ~= "number" or type(z) ~= "number" or type(fromY) ~= "number"'), block.index('local hit = workspace:Raycast'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local hit = workspace:Raycast'), block)


if __name__ == "__main__":
    unittest.main()
