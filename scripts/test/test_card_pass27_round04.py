"""Pass 27 round 04: Heritage plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Heritage plate rail right', '\t\tlocal heritagePlateRailRight = frame(heritagePlate, "Heritage plate rail right", UDim2.fromScale(0.96, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)\n\t\theritagePlateRailRight.BackgroundTransparency = 0.6\n\t\theritagePlateRailRight.ZIndex = 5', '\t\theritagePlateRailLeft.ZIndex = 5', '\t\tlocal heritageLine = text(page, "Heritage"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
