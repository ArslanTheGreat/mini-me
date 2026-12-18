"""Pass 33 round 06: Description accent cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description accent cap right', '\tlocal sentenceAccentCapRight = frame(page, "Description accent cap right", UDim2.fromScale(0.937, 0.336), UDim2.fromScale(0.006, 0.016), FRAME_RIM)\n\tsentenceAccentCapRight.BackgroundTransparency = 0.5\n\tsentenceAccentCapRight.ZIndex = 4', '\tsentenceAccentCapLeft.ZIndex = 4', '\tlocal descriptionStrap = frame')


if __name__ == "__main__":
    unittest.main(verbosity=2)
