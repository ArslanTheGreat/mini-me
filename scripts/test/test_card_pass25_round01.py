"""Pass 25 round 01: Name plate base corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Name plate base corner left', '\tlocal namePlateBaseCornerLeft = frame(root, "Name plate base corner left", UDim2.fromOffset(10, 33), UDim2.fromOffset(1, 1), FRAME_RIM)\n\tnamePlateBaseCornerLeft.BackgroundTransparency = 0.65\n\tnamePlateBaseCornerLeft.ZIndex = 4', '\tnamePlateCornerRight.ZIndex = 4', '\tlocal titleEdge = frame(root, "Title edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
