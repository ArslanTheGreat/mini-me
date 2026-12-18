"""Pass 27 round 12: Page stat corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page stat corner bottom right', '\tlocal statCornerBottomRight = frame(statStrip, "Page stat corner bottom right", UDim2.fromScale(0.965, 0.76), UDim2.fromScale(0.015, 0.10), FRAME_RIM)\n\tstatCornerBottomRight.BackgroundTransparency = 0.7\n\tstatCornerBottomRight.ZIndex = 2', '\tstatCornerBottomLeft.ZIndex = 2', '\tlocal pageFactsRule = frame(page, "Page facts rule"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
