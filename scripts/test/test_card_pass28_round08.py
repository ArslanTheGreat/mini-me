"""Pass 28 round 08: Heritage plate corner top right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Heritage plate corner top right', """	local heritagePlateCornerTopRight = frame(heritagePlate, "Heritage plate corner top right", UDim2.fromScale(0.96, 0.10), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	heritagePlateCornerTopRight.BackgroundTransparency = 0.6
	heritagePlateCornerTopRight.ZIndex = 5""", 'heritagePlateRailRight.ZIndex = 5', 'local heritageLine = text(page, "Heritage"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
