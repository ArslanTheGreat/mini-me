"""Pass 20 round 2: Name plate base inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Name plate base"', '\tlocal namePlateBase = frame(root, "Name plate base", UDim2.fromOffset(10, 34), UDim2.fromOffset(76, 1), FRAME_INK)\n\tnamePlateBase.BackgroundTransparency = 0.5\n\tnamePlateBase.ZIndex = 4\n', '\tlocal nameInkPlate = frame(root, "Name ink plate",', '\tlocal titleEdge = frame(root, "Title edge",')


if __name__ == "__main__":
    unittest.main(verbosity=2)
