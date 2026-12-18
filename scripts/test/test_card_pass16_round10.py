"""Pass 16 round 10: bold 2 px rank colour tier underline below the rarity word."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round10(unittest.TestCase):
    def test_tier_underline(self) -> None:
        check_pin(
            self, "Tier underline",
            '\tlocal tierUnderline = frame(root, "Tier underline", UDim2.fromOffset(10, 102), UDim2.fromOffset(76, 2), rank.colour)\n'
            '\ttierUnderline.BackgroundTransparency = 0.35\n'
            '\ttierUnderline.ZIndex = 4',
            'rarityBaseRail.ZIndex = 5', '-- 2c. the framed text box',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
