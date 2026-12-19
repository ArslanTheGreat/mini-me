"""Map audit pass 31 round 3: FallSave.spotName reads Magnitude on a bad point (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round3(unittest.TestCase):
    def test_spot_name_guard(self) -> None:
        raw = (SRC / "FallSave.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function spotName('):raw.index('function FallSave.count(')]
        self.assertIn('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then', block)
        self.assertLess(block.index('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then'), block.index('local best, bestDistance'), block)
        self.assertIn('return "unnamed ground"', block)
        self.assertLess(block.index('return "unnamed ground"'), block.index('local best, bestDistance'), block)


if __name__ == "__main__":
    unittest.main()
