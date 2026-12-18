"""Pass 28 round 11: Bond line plate corner top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond line plate corner top left', """	local bondLinePlateCornerTopLeft = frame(bondLinePlate, "Bond line plate corner top left", UDim2.fromScale(0.02, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	bondLinePlateCornerTopLeft.BackgroundTransparency = 0.6
	bondLinePlateCornerTopLeft.ZIndex = 5""", 'bondLinePlateRailRight.ZIndex = 5', 'bondLine.TextStrokeColor3 = TITLE_BAR_INK')


if __name__ == "__main__":
    unittest.main(verbosity=2)
