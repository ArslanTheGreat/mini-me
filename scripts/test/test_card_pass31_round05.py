"""Pass 31 round 05: Page pill corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page pill corner top left', '\tlocal pagePillCornerTopLeft = frame(pill, "Page pill corner top left", UDim2.fromScale(0.05, 0.10), UDim2.fromScale(0.03, 0.14), FRAME_RIM)\n\tpagePillCornerTopLeft.BackgroundTransparency = 0.6\n\tpagePillCornerTopLeft.ZIndex = 4', '\tpagePillRailRight.ZIndex = 4', '\tlocal pagePillCornerTopRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
