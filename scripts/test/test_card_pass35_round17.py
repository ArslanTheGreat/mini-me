"""Pass 35 round 17: Reveal name edge cap bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass35_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Reveal name edge cap bottom left', 'Reveal name edge cap bottom left', 'cinemaNameEdgeBottom.Parent = cinema', 'local cinemaLine = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
