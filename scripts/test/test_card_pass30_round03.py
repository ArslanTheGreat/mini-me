"""Pass 30 round 03: Page title band cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass30_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Page title band cap left', """	local pageTitleBandCapLeft = frame(page, "Page title band cap left", UDim2.fromScale(0.056, 0.148), UDim2.fromScale(0.006, 0.022), FRAME_RIM)
	pageTitleBandCapLeft.BackgroundTransparency = 0.55
	pageTitleBandCapLeft.ZIndex = 3""", 'pageTitleBand.ZIndex = 3', 'local pageTitleBandCapRight = frame(page, "Page title band cap right"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
