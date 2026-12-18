"""Map audit pass 31 round 14: BlockyBody.withBlockyLook writes Shirt on a bad description (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round14(unittest.TestCase):
    def test_with_blocky_look_guard(self) -> None:
        raw = (SRC / "BlockyBody.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function withBlockyLook('):raw.index('-- The clean look')]
        self.assertIn('if typeof(desc) ~= "Instance" or not desc:IsA("HumanoidDescription") then', block)
        self.assertLess(block.index('if typeof(desc) ~= "Instance" or not desc:IsA("HumanoidDescription") then'), block.index('local shirtId = BlockyLook.shirtAssetId'), block)
        self.assertIn('return desc', block)
        self.assertLess(block.index('return desc'), block.index('local shirtId = BlockyLook.shirtAssetId'), block)


if __name__ == "__main__":
    unittest.main()
