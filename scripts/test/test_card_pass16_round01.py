"""Pass 16 round 1: bold dark name plate behind the card face title for a fast title read."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round01(unittest.TestCase):
    def test_name_plate(self) -> None:
        check_pin(
            self, "Name plate",
            '\tlocal namePlate = frame(root, "Name plate", UDim2.fromOffset(8, 9), UDim2.fromOffset(80, 27), INK)\n'
            '\tnamePlate.BackgroundTransparency = 0.3\n'
            '\tnamePlate.ZIndex = 2',
            'titleAccent.ZIndex = 2', '-- 2. the art window',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
