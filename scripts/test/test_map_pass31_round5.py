"""Map audit pass 31 round 5: FallSave.finitePosition reads X on a non-Vector3 (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round5(unittest.TestCase):
    def test_finite_position_guard(self) -> None:
        raw = (SRC / "FallSave.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function finitePosition('):raw.index('local function step()')]
        self.assertIn('if typeof(v) ~= "Vector3" then', block)
        self.assertLess(block.index('if typeof(v) ~= "Vector3" then'), block.index('return v.X == v.X'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('return v.X == v.X'), block)


if __name__ == "__main__":
    unittest.main()
