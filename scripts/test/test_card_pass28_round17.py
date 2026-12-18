"""Pass 28 round 17: Page title top corner left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title top corner left', """	local pageTitleTopCornerLeft = frame(page, "Page title top corner left", UDim2.fromScale(0.06, 0.04), UDim2.fromScale(0.006, 0.01), FRAME_RIM)
	pageTitleTopCornerLeft.BackgroundTransparency = 0.6
	pageTitleTopCornerLeft.ZIndex = 2""", 'pageTitleCornerRight.ZIndex = 2', 'local pageDivider = frame(page, "Page divider"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
