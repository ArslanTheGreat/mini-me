"""Pass 24 round 08: Heritage plate top rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Heritage plate top rail', '\t\tlocal heritagePlateTop = frame(heritagePlate, "Heritage plate top rail", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.96, 0.04), TITLE_HIGHLIGHT_INK)\n\t\theritagePlateTop.BackgroundTransparency = 0.55\n\t\theritagePlateTop.ZIndex = 5', '\t\theritagePlate.ZIndex = 4', '\t\tlocal heritageLine = text(page, "Heritage"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
