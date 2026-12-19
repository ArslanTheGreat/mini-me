"""Pass 16 round 6: bold dark art foot band grounds the bottom of the picture."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round06(unittest.TestCase):
    def test_art_foot_band(self) -> None:
        check_pin(
            self, "Art foot band",
            '\tlocal artFootBand = frame(root, "Art foot band", UDim2.fromOffset(6, 85), UDim2.fromOffset(84, 4), INK)\n'
            '\tartFootBand.BackgroundTransparency = 0.45\n'
            '\tartFootBand.ZIndex = 4',
            'artRankLine.ZIndex = 4', '-- pass 11: four static picture-frame corner brackets',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
