"""Pass 24 round 07: Page stat corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page stat corner right', '\tlocal statCornerRight = frame(statStrip, "Page stat corner right", UDim2.fromScale(0.965, 0.18), UDim2.fromScale(0.015, 0.06), FRAME_RIM)\n\tstatCornerRight.BackgroundTransparency = 0.7\n\tstatCornerRight.ZIndex = 2', '\tstatCornerLeft.ZIndex = 2', '\tlocal pageFactsRule = frame(page, "Page facts rule"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
