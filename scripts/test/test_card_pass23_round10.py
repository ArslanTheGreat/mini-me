"""Pass 23 round 10: Description top corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description top corner left', '\tlocal sentenceCornerLeft = frame(sentenceBox, "Description top corner left", UDim2.fromScale(0.04, 0.06), UDim2.fromScale(0.015, 0.06), FRAME_RIM)\n\tsentenceCornerLeft.BackgroundTransparency = 0.55\n\tsentenceCornerLeft.ZIndex = 2\n', '\tlocal sentenceSide = frame(sentenceBox, "Description side", UDim2.fromScale(0.04, 0.12), UDim2.fromScale(0.015, 0.76), FRAME_RIM)\n\tsentenceSide.BackgroundTransparency = 0.55\n\tsentenceSide.ZIndex = 2\n', '\tlocal sentenceRight = frame(sentenceBox, "Description right"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
