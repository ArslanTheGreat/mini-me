"""Pass 24 round 05: Rank badge back foot."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Rank badge back foot', '\tlocal rankBadgeBackFoot = frame(rankBadgeBack, "Rank badge back foot", UDim2.fromOffset(2, 15), UDim2.fromOffset(14, 1), FRAME_RIM)\n\trankBadgeBackFoot.BackgroundTransparency = 0.55\n\trankBadgeBackFoot.ZIndex = 4', '\trankBadgeBackCorner.Parent = rankBadgeBack', '\t-- 6b. the ability line in the text box')


if __name__ == "__main__":
    unittest.main(verbosity=2)
