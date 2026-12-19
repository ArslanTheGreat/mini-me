"""Map audit pass 31 round 17: HG_ReturnToTown.waitFor calls WaitForChild on a non-string name or bad seconds (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round17(unittest.TestCase):
    def test_wait_for_guard(self) -> None:
        raw = (SRC / "Top/HG_ReturnToTown.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function waitFor('):raw.index('local model = waitFor')]
        self.assertIn('if type(name) ~= "string" then', block)
        self.assertLess(block.index('if type(name) ~= "string" then'), block.index('local ok, found = pcall'), block)
        self.assertIn('if type(seconds) ~= "number" or seconds ~= seconds or seconds < 0 or seconds == math.huge then', block)
        self.assertLess(block.index('if type(seconds) ~= "number" or seconds ~= seconds or seconds < 0 or seconds == math.huge then'), block.index('local ok, found = pcall'), block)
        self.assertIn('seconds = 5', block)
        self.assertLess(block.index('seconds = 5'), block.index('local ok, found = pcall'), block)


if __name__ == "__main__":
    unittest.main()
