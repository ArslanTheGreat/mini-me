"""Pass 37 round 14: Title accent cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Title accent cap right', '\tlocal titleAccentCapRight = frame(root, "Title accent cap right", UDim2.fromOffset(86, 34), UDim2.fromOffset(1, 2), FRAME_RIM)\n\ttitleAccentCapRight.BackgroundTransparency = 0.55\n\ttitleAccentCapRight.ZIndex = 3', 'local titleAccent = frame(root, "Title accent"', 'local namePlate = frame(root, "Name plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
