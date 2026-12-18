"""Pass 28 round 15: Bond track corner bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond track corner bottom left', """	local bondTrackCornerBottomLeft = frame(bondTrack, "Bond track corner bottom left", UDim2.fromScale(0.02, 0.80), UDim2.fromScale(0.02, 0.02), FRAME_RIM)
	bondTrackCornerBottomLeft.BackgroundTransparency = 0.6
	bondTrackCornerBottomLeft.ZIndex = 4""", 'bondTrackCornerRight.ZIndex = 4', 'local bondTrackBase = frame(bondTrack')


if __name__ == "__main__":
    unittest.main(verbosity=2)
