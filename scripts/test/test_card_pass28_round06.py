"""Pass 28 round 06: Facts plate corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Facts plate corner bottom right', """	local factsPlateCornerBottomRight = frame(factsPlate, "Facts plate corner bottom right", UDim2.fromScale(0.96, 0.86), UDim2.fromScale(0.02, 0.04), FRAME_RIM)
	factsPlateCornerBottomRight.BackgroundTransparency = 0.6
	factsPlateCornerBottomRight.ZIndex = 5""", 'factsPlateRailRight.ZIndex = 5', 'if type(g.family) ~= "string"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
