"""Pass 25 round 08: Page title corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title corner right', '\tlocal pageTitleCornerRight = frame(page, "Page title corner right", UDim2.fromScale(0.934, 0.16), UDim2.fromScale(0.004, 0.004), FRAME_RIM)\n\tpageTitleCornerRight.BackgroundTransparency = 0.6\n\tpageTitleCornerRight.ZIndex = 2', '\tpageTitleCornerLeft.ZIndex = 2', '\tlocal pageDivider = frame(page, "Page divider"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
