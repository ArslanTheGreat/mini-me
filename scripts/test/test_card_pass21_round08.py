"""Pass 21 round 8: Page side right inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page side right"', '\tlocal pageSideRight = frame(page, "Page side right", UDim2.fromScale(0.976, 0.06), UDim2.fromScale(0.004, 0.88), FRAME_RIM)\n\tpageSideRight.BackgroundTransparency = 0.65\n\tpageSideRight.ZIndex = 2\n', '\tlocal pageSideLeft = frame(page, "Page side left"', '\tlocal band = frame(page, "Page band"')
