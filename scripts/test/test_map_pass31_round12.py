"""Map audit pass 31 round 12: CreatureSkin.closest reads colour channels on bad base or options (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round12(unittest.TestCase):
    def test_closest_guard(self) -> None:
        raw = (SRC / "CreatureSkin.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function closest('):raw.index('local function dress(')]
        self.assertIn('if typeof(base) ~= "Color3" or type(options) ~= "table" then', block)
        self.assertLess(block.index('if typeof(base) ~= "Color3" or type(options) ~= "table" then'), block.index('local best, bestD = options[1]'), block)
        self.assertIn('if #options == 0 then', block)
        self.assertLess(block.index('if #options == 0 then'), block.index('local best, bestD = options[1]'), block)
        self.assertIn('return Color3.new(1, 1, 1)', block)
        self.assertLess(block.index('return Color3.new(1, 1, 1)'), block.index('local best, bestD = options[1]'), block)


if __name__ == "__main__":
    unittest.main()
