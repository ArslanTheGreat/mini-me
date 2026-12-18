"""Pass 29 round 03: Rank badge corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Rank badge corner top left', '\tlocal badgeCornerTopLeft = frame(rankBadge, "Rank badge corner top left", UDim2.fromOffset(1, 2), UDim2.fromOffset(1, 1), FRAME_RIM)\n\tbadgeCornerTopLeft.BackgroundTransparency = 0.6\n\tbadgeCornerTopLeft.ZIndex = 6', '\tbadgeFoot.ZIndex = 6', '\tlocal badgeCornerTopRight = frame(rankBadge, "Rank badge corner top right"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
