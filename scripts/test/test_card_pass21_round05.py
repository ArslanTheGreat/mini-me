"""Pass 21 round 5: Text box right inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Text box right"', '\tlocal textBoxRight = frame(root, "Text box right", UDim2.fromOffset(87, 108), UDim2.fromOffset(1, 24), FRAME_RIM)\n\ttextBoxRight.BackgroundTransparency = 0.55\n\ttextBoxRight.ZIndex = 4\n', '\tlocal textBoxSide = frame(root, "Text box side"', '\tlocal textBoxRail = frame(root, "Text box rail"')
