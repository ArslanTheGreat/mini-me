"""Pass 21 round 7: Page side left inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page side left"', '\tlocal pageSideLeft = frame(page, "Page side left", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.004, 0.88), FRAME_RIM)\n\tpageSideLeft.BackgroundTransparency = 0.65\n\tpageSideLeft.ZIndex = 2\n', '\tlocal pageTopLip = frame(page, "Page top lip"', '\tlocal band = frame(page, "Page band"')
