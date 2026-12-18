"""Pass 24 round 09: Heritage plate base rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Heritage plate base rail', '\t\tlocal heritagePlateBase = frame(heritagePlate, "Heritage plate base rail", UDim2.fromScale(0.02, 0.90), UDim2.fromScale(0.96, 0.04), FRAME_RIM)\n\t\theritagePlateBase.BackgroundTransparency = 0.6\n\t\theritagePlateBase.ZIndex = 5', '\t\theritagePlateTop.ZIndex = 5', '\t\tlocal heritageLine = text(page, "Heritage"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
