"""Pass 32 round 05: Page title core rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title core rail left', '\tlocal pageTitleCoreRailLeft = frame(pageTitleCore, "Page title core rail left", UDim2.fromScale(0.008, 0.14), UDim2.fromScale(0.012, 0.72), FRAME_RIM)\n\tpageTitleCoreRailLeft.BackgroundTransparency = 0.65\n\tpageTitleCoreRailLeft.ZIndex = 3', '\tpageTitleCore.ZIndex = 2', '\tlocal pageTitleCoreRailRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
