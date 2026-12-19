"""Pass 29 round 06: Rank badge corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Rank badge corner bottom right', '\tlocal badgeCornerBottomRight = frame(rankBadge, "Rank badge corner bottom right", UDim2.fromOffset(12, 11), UDim2.fromOffset(1, 1), FRAME_RIM)\n\tbadgeCornerBottomRight.BackgroundTransparency = 0.6\n\tbadgeCornerBottomRight.ZIndex = 6', '\tbadgeCornerBottomLeft.ZIndex = 6', 'local badgeEdge = Instance.new("UIStroke")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
