"""Pass 25 round 02: Name plate base corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Name plate base corner right', '\tlocal namePlateBaseCornerRight = frame(root, "Name plate base corner right", UDim2.fromOffset(85, 33), UDim2.fromOffset(1, 1), FRAME_RIM)\n\tnamePlateBaseCornerRight.BackgroundTransparency = 0.65\n\tnamePlateBaseCornerRight.ZIndex = 4', '\tnamePlateBaseCornerLeft.ZIndex = 4', '\tlocal titleEdge = frame(root, "Title edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
