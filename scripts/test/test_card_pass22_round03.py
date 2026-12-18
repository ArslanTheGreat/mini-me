"""Pass 22 round 03: Token plate right inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Token plate right"', '\tlocal plateRight = frame(tokenPlate, "Token plate right", UDim2.fromOffset(11, 4), UDim2.fromOffset(1, 6), FRAME_RIM)\n\tplateRight.BackgroundTransparency = 0.6\n\tplateRight.ZIndex = 5\n', '\tplateLeft.ZIndex = 5\n', '\tlocal plateBase = frame(tokenPlate, "Plate base"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
