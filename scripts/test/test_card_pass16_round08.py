"""Pass 16 round 8: dark tier plate behind the rarity word makes the tier read fast."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round08(unittest.TestCase):
    def test_tier_plate(self) -> None:
        check_pin(
            self, "Tier plate",
            '\tlocal tierPlate = frame(root, "Tier plate", UDim2.fromOffset(10, 92), UDim2.fromOffset(58, 12), INK)\n'
            '\ttierPlate.BackgroundTransparency = 0.35\n'
            '\ttierPlate.ZIndex = 4',
            'rarityBaseRail.ZIndex = 5', '-- 2c. the framed text box',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
