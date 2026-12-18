"""Pass 21 round 11: Description foot inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Description foot inner"', '\tlocal sentenceFootInner = frame(sentenceBox, "Description foot inner", UDim2.fromScale(0.04, 0.92), UDim2.fromScale(0.92, 0.02), FRAME_INK)\n\tsentenceFootInner.BackgroundTransparency = 0.55\n\tsentenceFootInner.ZIndex = 3\n', '\tlocal sentenceFoot = frame(sentenceBox, "Description foot"', '\tlocal sentenceSide = frame(sentenceBox, "Description side"')
