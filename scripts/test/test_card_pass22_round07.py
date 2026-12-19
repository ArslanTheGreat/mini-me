"""Pass 22 round 07: Page facts rule left cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page facts left"', '\tlocal pageFactsLeft = frame(page, "Page facts left", UDim2.fromScale(0.06, 0.744), UDim2.fromScale(0.006, 0.020), FRAME_RIM)\n\tpageFactsLeft.BackgroundTransparency = 0.5\n\tpageFactsLeft.ZIndex = 3\n', '\tpageFactsRule.ZIndex = 3\n', '\tlocal factsPlate = frame(page, "Facts plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
