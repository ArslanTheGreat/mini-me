"""Pass 16 round 12: bold 2 px rank colour underline closes the stat row."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round12(unittest.TestCase):
    def test_stat_underline(self) -> None:
        check_pin(
            self, "Stat underline",
            '\tlocal statUnderline = frame(root, "Stat underline", UDim2.fromOffset(10, 132), UDim2.fromOffset(76, 2), rank.colour)\n'
            '\tstatUnderline.BackgroundTransparency = 0.4\n'
            '\tstatUnderline.ZIndex = 4',
            'textRule.ZIndex = 4', 'local frameFoot = frame(root, "Frame foot"',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
