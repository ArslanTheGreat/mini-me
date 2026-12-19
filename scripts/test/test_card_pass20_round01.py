"""Pass 20 round 1: Name plate top inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Name plate top"', '\tlocal namePlateTop = frame(root, "Name plate top", UDim2.fromOffset(10, 10), UDim2.fromOffset(76, 1), Color3.fromRGB(186, 176, 158))\n\tnamePlateTop.BackgroundTransparency = 0.65\n\tnamePlateTop.ZIndex = 4\n', '\tlocal namePlate = frame(root, "Name plate",', '\tlocal nameInkPlate = frame(root, "Name ink plate",')


if __name__ == "__main__":
    unittest.main(verbosity=2)
