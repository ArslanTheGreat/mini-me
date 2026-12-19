"""Pass 26 round 08: Page top corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page top corner right', '\tlocal pageTopCornerRight = frame(page, "Page top corner right", UDim2.fromScale(0.936, 0.030), UDim2.fromScale(0.004, 0.004), FRAME_RIM)\n\tpageTopCornerRight.BackgroundTransparency = 0.6\n\tpageTopCornerRight.ZIndex = 2', '\tpageTopCornerLeft.ZIndex = 2', '\tlocal pageSideLeft = frame(page, "Page side left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
