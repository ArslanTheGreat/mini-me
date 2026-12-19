"""Map audit pass 30 round 4: BibleSweep.nearestAllowed reads R/G/B on a non-Color3 (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round4(unittest.TestCase):
    def test_nearest_allowed_colour_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('local function nearestAllowed('):raw.index('local function insideSeam(')]
            self.assertIn('if typeof(c) ~= "Color3" or c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then', block)
            self.assertLess(block.index('if typeof(c) ~= "Color3" or c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then'), block.index('local best, bestName, bestDist'), block)
            self.assertIn('return CREAM, "cream"', block)
            self.assertLess(block.index('return CREAM, "cream"'), block.index('local best, bestName, bestDist'), block)


if __name__ == "__main__":
    unittest.main()
