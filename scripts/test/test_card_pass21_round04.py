"""Pass 21 round 4: Art inset bottom rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Art inset bottom"', '\tlocal artInsetBottom = frame(art, "Art inset bottom", UDim2.fromOffset(3, 46), UDim2.fromOffset(78, 1), FRAME_RIM)\n\tartInsetBottom.BackgroundTransparency = 0.65\n\tartInsetBottom.ZIndex = 4\n', '\tlocal artInsetTop = frame(art, "Art inset top"', '\tlocal artInsetLine = Instance.new("UIStroke")')
