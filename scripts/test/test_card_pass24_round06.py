"""Pass 24 round 06: Page stat corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page stat corner left', '\tlocal statCornerLeft = frame(statStrip, "Page stat corner left", UDim2.fromScale(0.04, 0.18), UDim2.fromScale(0.015, 0.06), FRAME_RIM)\n\tstatCornerLeft.BackgroundTransparency = 0.6\n\tstatCornerLeft.ZIndex = 2', '\tstatRight.ZIndex = 2', '\tlocal pageFactsRule = frame(page, "Page facts rule"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
