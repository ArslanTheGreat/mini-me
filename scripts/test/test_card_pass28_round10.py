"""Pass 28 round 10: Heritage plate corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Heritage plate corner bottom right', """	local heritagePlateCornerBottomRight = frame(heritagePlate, "Heritage plate corner bottom right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	heritagePlateCornerBottomRight.BackgroundTransparency = 0.6
	heritagePlateCornerBottomRight.ZIndex = 5""", 'heritagePlateRailRight.ZIndex = 5', 'local heritageLine = text(page, "Heritage"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
