"""Pass 30 round 05: Page title band cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title band cap right', """	local pageTitleBandCapRight = frame(page, "Page title band cap right", UDim2.fromScale(0.938, 0.148), UDim2.fromScale(0.006, 0.022), FRAME_RIM)
	pageTitleBandCapRight.BackgroundTransparency = 0.55
	pageTitleBandCapRight.ZIndex = 3""", 'pageTitleBandCapLeft.ZIndex = 3', 'local pageTitleCornerLeft = frame(page, "Page title corner left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
