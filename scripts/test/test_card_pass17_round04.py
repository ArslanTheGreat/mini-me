"""Pass 17 round 4: dark ink plate behind the stat row boosts stats contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_stat_plate(self) -> None:
        check_pin(self, '"Stat plate"',
            '\tlocal statPlate = frame(root, "Stat plate", UDim2.fromOffset(11, 122), UDim2.fromOffset(74, 11), INK)\n'
            '\tstatPlate.BackgroundTransparency = 0.4\n'
            '\tstatPlate.ZIndex = 4',
            'statUnderline.ZIndex = 4', 'local frameFoot = frame(root, "Frame foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
