"""Pass 17 round 13: dark back plate behind the bond line boosts the progress label contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_bond_line_plate(self) -> None:
        check_pin(self, '"Bond line plate"',
            '\tlocal bondLinePlate = frame(page, "Bond line plate", UDim2.fromScale(0.09, 0.887), UDim2.fromScale(0.82, 0.047), INK)\n'
            '\tbondLinePlate.BackgroundTransparency = 0.4\n'
            '\tbondLinePlate.ZIndex = 4',
            'bondLine.TextSize = CardArt.LINE_SIZE', '-- Pass 108: heritage is a plain label')


if __name__ == "__main__":
    unittest.main(verbosity=2)
