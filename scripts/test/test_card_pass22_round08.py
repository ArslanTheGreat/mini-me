"""Pass 22 round 08: Page facts rule right cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page facts right"', '\tlocal pageFactsRight = frame(page, "Page facts right", UDim2.fromScale(0.934, 0.744), UDim2.fromScale(0.006, 0.020), FRAME_RIM)\n\tpageFactsRight.BackgroundTransparency = 0.5\n\tpageFactsRight.ZIndex = 3\n', '\tpageFactsLeft.ZIndex = 3\n', '\tlocal factsPlate = frame(page, "Facts plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
