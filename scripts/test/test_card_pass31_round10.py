"""Pass 31 round 10: Sentence plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Sentence plate rail right', '\tlocal sentencePlateRailRight = frame(sentencePlate, "Sentence plate rail right", UDim2.fromScale(0.973, 0.12), UDim2.fromScale(0.012, 0.76), FRAME_RIM)\n\tsentencePlateRailRight.BackgroundTransparency = 0.65\n\tsentencePlateRailRight.ZIndex = 3', '\tsentencePlateRailLeft.ZIndex = 3', '\tlocal sentenceRaw = type(g.ability)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
