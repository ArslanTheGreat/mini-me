"""Pass 23 round 19: Reveal viewport infinity guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'if math.abs(viewW) == math.huge then viewW = 320 end', '\t\tif math.abs(viewW) == math.huge then viewW = 320 end\n\t\tif math.abs(viewH) == math.huge then viewH = 480 end\n', '\t\tcinemaCard.Size = UDim2.new(0, growWidth, 0, growWidth * CardArt.H / CardArt.W)\n', '\t\tcinemaMount.Size = UDim2.new(0, growWidth + 16, 0, (growWidth + 16) * CardArt.H / CardArt.W)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
