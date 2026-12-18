"""Pass 23 round 06: Band top cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Band top cap', '\tlocal bandCap = frame(root, "Band top cap", UDim2.fromOffset(CardArt.BAND.x, CardArt.BAND.y), UDim2.fromOffset(CardArt.BAND.w, 1), rank.colour)\n\tbandCap.BackgroundTransparency = 0.4\n\tbandCap.ZIndex = 4\n', '\tlocal band = frame(root, "Band", UDim2.fromOffset(CardArt.BAND.x, CardArt.BAND.y),\n\t\tUDim2.fromOffset(CardArt.BAND.w, CardArt.BAND.h), rank.colour)\n\tband.ZIndex = 3\n', '\tlocal bandFoot = frame(root, "Band foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
