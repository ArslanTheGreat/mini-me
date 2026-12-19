"""Map audit pass 31 round 10: CreatureShells.firstPart calls FindFirstChild on bad model or names (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round10(unittest.TestCase):
    def test_first_part_guard(self) -> None:
        raw = (SRC / "CreatureShells.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function firstPart('):raw.index('local heads = {}')]
        self.assertIn('if typeof(model) ~= "Instance" or type(names) ~= "table" then', block)
        self.assertLess(block.index('if typeof(model) ~= "Instance" or type(names) ~= "table" then'), block.index('for _, n in ipairs(names)'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('for _, n in ipairs(names)'), block)


if __name__ == "__main__":
    unittest.main()
