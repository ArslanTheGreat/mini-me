"""Pass 17 round 2: dark ink core behind the tier word boosts tier contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_tier_ink_plate(self) -> None:
        check_pin(self, '"Tier ink plate"',
            '\tlocal tierInkPlate = frame(root, "Tier ink plate", UDim2.fromOffset(11, 93), UDim2.fromOffset(56, 10), INK)\n'
            '\ttierInkPlate.BackgroundTransparency = 0.3\n'
            '\ttierInkPlate.ZIndex = 5',
            'tierPlate.ZIndex = 4', 'local rarityStrap = frame(root, "Rarity strap"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
