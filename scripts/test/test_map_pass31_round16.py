"""Map audit pass 31 round 16: BlockyBody.dress calls swap with a non-Instance character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round16(unittest.TestCase):
    def test_dress_guard(self) -> None:
        raw = (SRC / "BlockyBody.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function BlockyBody.dress('):raw.index('function BlockyBody.start()')]
        self.assertIn('if typeof(character) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(character) ~= "Instance" then'), block.index('return BlockyBody.swap(character) ~= nil'), block)
        self.assertIn('return false', block)
        self.assertLess(block.index('return false'), block.index('return BlockyBody.swap(character) ~= nil'), block)


if __name__ == "__main__":
    unittest.main()
