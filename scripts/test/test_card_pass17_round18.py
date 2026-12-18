"""Pass 17 round 18: dark stroke on the bond line makes the stat label crisp."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_bond_line_stroke(self) -> None:
        check_pin(self, 'bondLine.TextStrokeColor3 = TITLE_BAR_INK',
            '\tbondLine.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\tbondLine.TextStrokeTransparency = 0.35',
            'bondLinePlate.ZIndex = 4', '-- Pass 108: heritage is a plain label')


if __name__ == "__main__":
    unittest.main(verbosity=2)
