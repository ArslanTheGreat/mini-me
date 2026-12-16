"""Pass 1 round 7: stage 2 left diagonal rolls to character left (+roll); stage 3 right to -roll."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"


class PickaxePass1Round07Test(unittest.TestCase):
    def test_left_rolls_positive_and_right_rolls_negative(self) -> None:
        raw = CLIP.read_text(encoding="utf-8")
        left = raw[raw.index('id = "left"'):raw.index('id = "right"')]
        right = raw[raw.index('id = "right"'):raw.index("-- PASS 290")]
        self.assertIn("strikeKey(4, 60, -25, -45, 0)", left)
        self.assertIn("strikeKey(7, -30, 55, -45, 30)", left)
        self.assertIn("strikeKey(12, -30, 30, -65, 30)", left)
        self.assertIn("strikeKey(4, 60, 25, -45, 0)", right)
        self.assertIn("strikeKey(7, -30, -55, -45, 30)", right)
        self.assertIn("strikeKey(12, -30, -30, -65, 30)", right)


if __name__ == "__main__":
    unittest.main()
