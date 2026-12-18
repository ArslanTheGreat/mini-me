"""Pass 34 round 16: Back medallion end cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, COMP, MAP_COMP, 'Back medallion end cap right', 'Back medallion end cap right', '\tbackMedallionBarCapLeft.ZIndex = 1', '\tlocal backMedallionTop = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
