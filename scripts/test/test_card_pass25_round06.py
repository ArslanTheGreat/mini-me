"""Pass 25 round 06: Description foot corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description foot corner right', '\tlocal sentenceFootCornerRight = frame(sentenceBox, "Description foot corner right", UDim2.fromScale(0.945, 0.88), UDim2.fromScale(0.015, 0.06), FRAME_RIM)\n\tsentenceFootCornerRight.BackgroundTransparency = 0.7\n\tsentenceFootCornerRight.ZIndex = 2', '\tsentenceFootCornerLeft.ZIndex = 2', '\tlocal sentenceAccent = frame(page, "Description accent"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
