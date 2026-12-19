"""Map audit pass 31 round 4: FallSave.rescue reads rec.cf and root on bad inputs (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round4(unittest.TestCase):
    def test_rescue_guard(self) -> None:
        raw = (SRC / "FallSave.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function rescue('):raw.index('local function finitePosition(')]
        self.assertIn('if typeof(player) ~= "Instance" or typeof(root) ~= "Instance" or type(rec) ~= "table" or typeof(rec.cf) ~= "CFrame" or typeof(character) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" or typeof(root) ~= "Instance" or type(rec) ~= "table" or typeof(rec.cf) ~= "CFrame" or typeof(character) ~= "Instance" then'), block.index('local drop = rec.cf.Position.Y'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('local drop = rec.cf.Position.Y'), block)


if __name__ == "__main__":
    unittest.main()
