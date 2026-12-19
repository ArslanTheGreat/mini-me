"""Pass 27 round 14: Bond line plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond line plate rail right', '\tlocal bondLinePlateRailRight = frame(bondLinePlate, "Bond line plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)\n\tbondLinePlateRailRight.BackgroundTransparency = 0.6\n\tbondLinePlateRailRight.ZIndex = 5', '\tbondLinePlateRailLeft.ZIndex = 5', '\tbondLine.TextStrokeColor3 = TITLE_BAR_INK')


if __name__ == "__main__":
    unittest.main(verbosity=2)
