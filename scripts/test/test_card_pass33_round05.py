"""Pass 33 round 05: Description accent cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description accent cap left', '\tlocal sentenceAccentCapLeft = frame(page, "Description accent cap left", UDim2.fromScale(0.057, 0.336), UDim2.fromScale(0.006, 0.016), FRAME_RIM)\n\tsentenceAccentCapLeft.BackgroundTransparency = 0.5\n\tsentenceAccentCapLeft.ZIndex = 4', '\tsentenceAccent.ZIndex = 3', '\tlocal sentenceAccentCapRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
