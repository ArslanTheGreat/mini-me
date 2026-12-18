"""Pass 30 round 09: Sentence plate rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Sentence plate rail left', '\tlocal sentencePlateRailLeft = frame(sentencePlate, "Sentence plate rail left", UDim2.fromScale(0.015, 0.12), UDim2.fromScale(0.012, 0.76), FRAME_RIM)\n\tsentencePlateRailLeft.BackgroundTransparency = 0.65\n\tsentencePlateRailLeft.ZIndex = 3', '\tsentencePlate.ZIndex = 2', '\tlocal sentencePlateRailRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
