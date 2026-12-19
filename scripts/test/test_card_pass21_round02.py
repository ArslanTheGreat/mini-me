"""Pass 21 round 2: Name plate right inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Name plate right"', '\tlocal namePlateRight = frame(root, "Name plate right", UDim2.fromOffset(85, 12), UDim2.fromOffset(1, 21), FRAME_RIM)\n\tnamePlateRight.BackgroundTransparency = 0.65\n\tnamePlateRight.ZIndex = 4\n', '\tlocal namePlateLeft = frame(root, "Name plate left"', '\tlocal titleEdge = frame(root, "Title edge"')
