"""Pass 28 round 18: Page title top corner right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title top corner right', """	local pageTitleTopCornerRight = frame(page, "Page title top corner right", UDim2.fromScale(0.934, 0.04), UDim2.fromScale(0.006, 0.01), FRAME_RIM)
	pageTitleTopCornerRight.BackgroundTransparency = 0.6
	pageTitleTopCornerRight.ZIndex = 2""", 'pageTitleCornerRight.ZIndex = 2', 'local pageDivider = frame(page, "Page divider"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
