"""Pass 28 round 16: Bond track corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass28_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond track corner bottom right', """	local bondTrackCornerBottomRight = frame(bondTrack, "Bond track corner bottom right", UDim2.fromScale(0.96, 0.80), UDim2.fromScale(0.02, 0.02), FRAME_RIM)
	bondTrackCornerBottomRight.BackgroundTransparency = 0.6
	bondTrackCornerBottomRight.ZIndex = 4""", 'bondTrackCornerRight.ZIndex = 4', 'local bondTrackBase = frame(bondTrack')


if __name__ == "__main__":
    unittest.main(verbosity=2)
