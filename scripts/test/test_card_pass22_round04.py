"""Pass 22 round 04: Rank badge side left cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Rank badge side left"', '\tlocal badgeSideLeft = frame(rankBadge, "Rank badge side left", UDim2.fromOffset(1, 3), UDim2.fromOffset(1, 8), FRAME_RIM)\n\tbadgeSideLeft.BackgroundTransparency = 0.6\n\tbadgeSideLeft.ZIndex = 6\n', '\tbadgeTop.ZIndex = 6\n', '\tlocal badgeFoot = frame(rankBadge, "Badge foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
