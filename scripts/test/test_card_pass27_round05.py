"""Pass 27 round 05: Page pill rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page pill rail left', '\tlocal pagePillRailLeft = frame(pill, "Page pill rail left", UDim2.fromScale(0.05, 0.22), UDim2.fromScale(0.02, 0.58), FRAME_RIM)\n\tpagePillRailLeft.BackgroundTransparency = 0.65\n\tpagePillRailLeft.ZIndex = 4', '\tpagePillBase.ZIndex = 4', '\tlocal pagePillEdge = frame(page, "Page pill edge"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
