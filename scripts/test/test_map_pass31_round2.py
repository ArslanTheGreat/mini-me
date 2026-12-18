"""Map audit pass 31 round 2: FallSave.nearestSafeGround reads Magnitude on a bad point or character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round2(unittest.TestCase):
    def test_nearest_safe_ground_guard(self) -> None:
        raw = (SRC / "FallSave.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function nearestSafeGround('):raw.index('local function spotName(')]
        self.assertIn('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or typeof(character) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge or typeof(character) ~= "Instance" then'), block.index('local best, bestD'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('local best, bestD'), block)


if __name__ == "__main__":
    unittest.main()
