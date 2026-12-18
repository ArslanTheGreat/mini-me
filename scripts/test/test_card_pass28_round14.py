"""Pass 28 round 14: Bond line plate corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond line plate corner bottom right', """	local bondLinePlateCornerBottomRight = frame(bondLinePlate, "Bond line plate corner bottom right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	bondLinePlateCornerBottomRight.BackgroundTransparency = 0.6
	bondLinePlateCornerBottomRight.ZIndex = 5""", 'bondLinePlateRailRight.ZIndex = 5', 'bondLine.TextStrokeColor3 = TITLE_BAR_INK')


if __name__ == "__main__":
    unittest.main(verbosity=2)
