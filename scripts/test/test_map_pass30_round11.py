"""Map audit pass 30 round 11: BibleSweep.keyOf reads R/G/B on a non-Color3 (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round11(unittest.TestCase):
    def test_key_of_colour_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('local function keyOf('):raw.index('function BibleSweep.audit(')]
            self.assertIn('if typeof(c) ~= "Color3" or c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then', block)
            self.assertLess(block.index('if typeof(c) ~= "Color3" or c.R ~= c.R or c.G ~= c.G or c.B ~= c.B or math.abs(c.R) == math.huge or math.abs(c.G) == math.huge or math.abs(c.B) == math.huge then'), block.index('string.format('), block)
            self.assertIn('return "0,0,0"', block)
            self.assertLess(block.index('return "0,0,0"'), block.index('string.format('), block)


if __name__ == "__main__":
    unittest.main()
