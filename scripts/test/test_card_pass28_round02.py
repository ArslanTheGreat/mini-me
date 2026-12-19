"""Pass 28 round 02: Bond line plate base rail."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond line plate base rail', """	local bondLinePlateBase = frame(bondLinePlate, "Bond line plate base rail", UDim2.fromScale(0.02, 0.90), UDim2.fromScale(0.96, 0.04), FRAME_RIM)
	bondLinePlateBase.BackgroundTransparency = 0.6
	bondLinePlateBase.ZIndex = 5""", 'bondLinePlateTop.ZIndex = 5', 'local bondLinePlateRailLeft = frame(bondLinePlate, "Bond line plate rail left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
