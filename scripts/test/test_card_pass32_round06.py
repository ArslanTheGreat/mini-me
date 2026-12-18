"""Pass 32 round 06: Page title core rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title core rail right', '\tlocal pageTitleCoreRailRight = frame(pageTitleCore, "Page title core rail right", UDim2.fromScale(0.98, 0.14), UDim2.fromScale(0.012, 0.72), FRAME_RIM)\n\tpageTitleCoreRailRight.BackgroundTransparency = 0.65\n\tpageTitleCoreRailRight.ZIndex = 3', '\tpageTitleCoreRailLeft.ZIndex = 3', '\theading.TextStrokeColor3 = TITLE_BAR_INK')


if __name__ == "__main__":
    unittest.main(verbosity=2)
