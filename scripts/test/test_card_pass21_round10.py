"""Pass 21 round 10: Page divider right cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page divider right"', '\tlocal pageDividerRight = frame(page, "Page divider right", UDim2.fromScale(0.936, 0.178), UDim2.fromScale(0.004, 0.010), FRAME_RIM)\n\tpageDividerRight.BackgroundTransparency = 0.5\n\tpageDividerRight.ZIndex = 3\n', '\tlocal pageDividerLeft = frame(page, "Page divider left"', '\tlocal heading = text(page, "Name"')
