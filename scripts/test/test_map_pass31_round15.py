"""Map audit pass 31 round 15: BlockyBody.swap reads Parent on a non-Instance character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round15(unittest.TestCase):
    def test_swap_guard(self) -> None:
        raw = (SRC / "BlockyBody.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function BlockyBody.swap('):raw.index('function BlockyBody.dress(')]
        self.assertIn('if typeof(character) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(character) ~= "Instance" then'), block.index('if not character or not character.Parent then'), block)
        self.assertIn('return nil', block)
        self.assertLess(block.index('return nil'), block.index('if not character or not character.Parent then'), block)


if __name__ == "__main__":
    unittest.main()
