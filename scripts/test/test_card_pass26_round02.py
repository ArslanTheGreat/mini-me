"""Pass 26 round 02: Rank badge back corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Rank badge back corner right', '\tlocal rankBadgeBackCornerRight = frame(rankBadgeBack, "Rank badge back corner right", UDim2.fromOffset(16, 15), UDim2.fromOffset(1, 1), FRAME_RIM)\n\trankBadgeBackCornerRight.BackgroundTransparency = 0.55\n\trankBadgeBackCornerRight.ZIndex = 4', '\trankBadgeBackCornerLeft.ZIndex = 4', '\t-- 6b. the ability line in the text box')


if __name__ == "__main__":
    unittest.main(verbosity=2)
