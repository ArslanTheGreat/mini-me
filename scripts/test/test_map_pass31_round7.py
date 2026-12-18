"""Map audit pass 31 round 7: FindTruth.nearPart does vector math on a bad point or non-string name (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round7(unittest.TestCase):
    def test_near_part_guard(self) -> None:
        raw = (SRC / "FindTruth.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function nearPart('):raw.index('local function report(')]
        self.assertIn('if typeof(pos) ~= "Vector3" or type(name) ~= "string" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then', block)
        self.assertLess(block.index('if typeof(pos) ~= "Vector3" or type(name) ~= "string" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then'), block.index('local best, bestD'), block)
        self.assertIn('return nil, math.huge', block)
        self.assertLess(block.index('return nil, math.huge'), block.index('local best, bestD'), block)


if __name__ == "__main__":
    unittest.main()
