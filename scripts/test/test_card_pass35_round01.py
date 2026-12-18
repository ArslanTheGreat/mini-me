"""Pass 35 round 01: Text box right cap top."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass35_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Text box right cap top', 'Text box right cap top', 'textBoxRightRailFoot.ZIndex = 4', 'local abilityPlate = frame')


if __name__ == "__main__":
    unittest.main(verbosity=2)
