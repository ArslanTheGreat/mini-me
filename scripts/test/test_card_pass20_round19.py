"""Pass 20 round 19: Page divider base line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Page divider base"', '\tlocal pageDividerBase = frame(page, "Page divider base", UDim2.fromScale(0.06, 0.184), UDim2.fromScale(0.88, 0.004), FRAME_INK)\n\tpageDividerBase.BackgroundTransparency = 0.55\n\tpageDividerBase.ZIndex = 2\n', '\tlocal pageDivider = frame(page, "Page divider",', '\tlocal heading = text(page, "Name",')


if __name__ == "__main__":
    unittest.main(verbosity=2)
