"""Pass 31 round 08: Page pill corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page pill corner bottom right', '\tlocal pagePillCornerBottomRight = frame(pill, "Page pill corner bottom right", UDim2.fromScale(0.92, 0.78), UDim2.fromScale(0.03, 0.14), FRAME_RIM)\n\tpagePillCornerBottomRight.BackgroundTransparency = 0.6\n\tpagePillCornerBottomRight.ZIndex = 4', '\tpagePillCornerBottomLeft.ZIndex = 4', '\tlocal pagePillEdge = frame(page')


if __name__ == "__main__":
    unittest.main(verbosity=2)
