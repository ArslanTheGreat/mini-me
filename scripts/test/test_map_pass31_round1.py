"""Map audit pass 31 round 1: FallSave.hasGround overlaps on bad CFrame or character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round1(unittest.TestCase):
    def test_has_ground_guard(self) -> None:
        raw = (SRC / "FallSave.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function hasGround('):raw.index('local function nearestSafeGround(')]
        self.assertIn('if typeof(cf) ~= "CFrame" or typeof(character) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(cf) ~= "CFrame" or typeof(character) ~= "Instance" then'), block.index('overlapParams.FilterDescendantsInstances'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('overlapParams.FilterDescendantsInstances'), block)


if __name__ == "__main__":
    unittest.main()
