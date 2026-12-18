"""Pass 27 round 10: Page rank corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page rank corner bottom right', '\tlocal pageRankCornerBottomRight = frame(pageRank, "Page rank corner bottom right", UDim2.fromScale(0.92, 0.80), UDim2.fromScale(0.04, 0.12), FRAME_RIM)\n\tpageRankCornerBottomRight.BackgroundTransparency = 0.6\n\tpageRankCornerBottomRight.ZIndex = 6', '\tpageRankCornerBottomLeft.ZIndex = 6', '\tlocal sentenceBox = frame(page, "Description box"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
