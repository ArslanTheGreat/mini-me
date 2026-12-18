"""Pass 36 round 04: Art inner corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass36_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Art inner corner bottom right', 'Art inner corner bottom right', 'artInsetBottom.ZIndex = 4', 'local tokenBacking = frame')


if __name__ == "__main__":
    unittest.main(verbosity=2)
