"""Pass 23 round 09: Page rank side right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page rank side right', '\tlocal pageRankSideRight = frame(pageRank, "Page rank side right", UDim2.fromScale(0.92, 0.2), UDim2.fromScale(0.04, 0.6), FRAME_RIM)\n\tpageRankSideRight.BackgroundTransparency = 0.6\n\tpageRankSideRight.ZIndex = 6\n', '\tlocal pageRankSideLeft = frame(pageRank, "Page rank side left", UDim2.fromScale(0.04, 0.2), UDim2.fromScale(0.04, 0.6), FRAME_RIM)\n\tpageRankSideLeft.BackgroundTransparency = 0.6\n\tpageRankSideLeft.ZIndex = 6\n', '\tlocal sentenceBox = frame(page, "Description box"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
