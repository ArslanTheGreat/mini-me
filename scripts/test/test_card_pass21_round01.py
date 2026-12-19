"""Pass 21 round 1: Name plate left inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Name plate left"', '\tlocal namePlateLeft = frame(root, "Name plate left", UDim2.fromOffset(10, 12), UDim2.fromOffset(1, 21), FRAME_RIM)\n\tnamePlateLeft.BackgroundTransparency = 0.65\n\tnamePlateLeft.ZIndex = 4\n', '\tlocal namePlateBase = frame(root, "Name plate base"', '\tlocal titleEdge = frame(root, "Title edge"')
