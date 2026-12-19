"""Pass 16 round 7: larger dark round token backing makes the tier token easy to find."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round07(unittest.TestCase):
    def test_token_backing(self) -> None:
        check_pin(
            self, "Token backing",
            '\tlocal tokenBacking = frame(root, "Token backing", UDim2.fromOffset(74, 35), UDim2.fromOffset(18, 18), INK)\n'
            '\ttokenBacking.BackgroundTransparency = 0.2\n'
            '\ttokenBacking.ZIndex = 2\n'
            '\tlocal tokenBackingCorner = Instance.new("UICorner")\n'
            '\ttokenBackingCorner.CornerRadius = UDim.new(1, 0)\n'
            '\ttokenBackingCorner.Parent = tokenBacking',
            'artRankLine.ZIndex = 4', '-- pass 11: four static picture-frame corner brackets',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
