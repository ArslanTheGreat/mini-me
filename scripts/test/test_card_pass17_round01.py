"""Pass 17 round 1: dark ink core behind the card name boosts title contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_name_ink_plate(self) -> None:
        check_pin(self, '"Name ink plate"',
            '\tlocal nameInkPlate = frame(root, "Name ink plate", UDim2.fromOffset(10, 11), UDim2.fromOffset(76, 23), INK)\n'
            '\tnameInkPlate.BackgroundTransparency = 0.35\n'
            '\tnameInkPlate.ZIndex = 2',
            'namePlate.ZIndex = 2', 'local titleEdge = frame(root, "Title edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
