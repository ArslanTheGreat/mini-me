"""Map audit pass 31 round 11: CreatureShells.build reads model descendants on bad inputs (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round11(unittest.TestCase):
    def test_build_guard(self) -> None:
        raw = (SRC / "CreatureShells.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function build('):raw.index('function Shells.start()')]
        self.assertIn('if typeof(model) ~= "Instance" or typeof(size) ~= "Vector3" then', block)
        self.assertLess(block.index('if typeof(model) ~= "Instance" or typeof(size) ~= "Vector3" then'), block.index('local body = firstPart'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('local body = firstPart'), block)


if __name__ == "__main__":
    unittest.main()
