"""Pass 29 round 04: Rank badge corner top right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Rank badge corner top right', '\tlocal badgeCornerTopRight = frame(rankBadge, "Rank badge corner top right", UDim2.fromOffset(12, 2), UDim2.fromOffset(1, 1), FRAME_RIM)\n\tbadgeCornerTopRight.BackgroundTransparency = 0.6\n\tbadgeCornerTopRight.ZIndex = 6', '\tbadgeCornerTopLeft.ZIndex = 6', '\tlocal badgeCornerBottomLeft = frame(rankBadge, "Rank badge corner bottom left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
