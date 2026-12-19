"""Pass 16 round 5: bold dark art header band grounds the top of the picture."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round05(unittest.TestCase):
    def test_art_header(self) -> None:
        check_pin(
            self, "Art header",
            '\tlocal artHeader = frame(root, "Art header", UDim2.fromOffset(6, 40), UDim2.fromOffset(84, 4), INK)\n'
            '\tartHeader.BackgroundTransparency = 0.5\n'
            '\tartHeader.ZIndex = 4',
            'artRankLine.ZIndex = 4', '-- pass 11: four static picture-frame corner brackets',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
