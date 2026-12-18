"""Pass 37 round 13: Title accent cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Title accent cap left', '\tlocal titleAccentCapLeft = frame(root, "Title accent cap left", UDim2.fromOffset(9, 34), UDim2.fromOffset(1, 2), FRAME_RIM)\n\ttitleAccentCapLeft.BackgroundTransparency = 0.55\n\ttitleAccentCapLeft.ZIndex = 3', 'local titleAccent = frame(root, "Title accent"', 'local namePlate = frame(root, "Name plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
