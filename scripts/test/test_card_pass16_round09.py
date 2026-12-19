"""Pass 16 round 9: bold 3 px rarity strap across the top of the tier strip."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round09(unittest.TestCase):
    def test_rarity_strap(self) -> None:
        check_pin(
            self, "Rarity strap",
            '\tlocal rarityStrap = frame(root, "Rarity strap", UDim2.fromOffset(6, 91), UDim2.fromOffset(84, 3), rank.colour)\n'
            '\trarityStrap.BackgroundTransparency = 0.55\n'
            '\trarityStrap.ZIndex = 3',
            'rarityBaseRail.ZIndex = 5', '-- 2c. the framed text box',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
