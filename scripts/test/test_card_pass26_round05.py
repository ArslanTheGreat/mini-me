"""Pass 26 round 05: Bond track corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Bond track corner left', '\tlocal bondTrackCornerLeft = frame(bondTrack, "Bond track corner left", UDim2.fromScale(0.02, 0.16), UDim2.fromScale(0.02, 0.02), FRAME_RIM)\n\tbondTrackCornerLeft.BackgroundTransparency = 0.6\n\tbondTrackCornerLeft.ZIndex = 4', '\tbondTrackRight.ZIndex = 4', '\tlocal bondTrackBase = frame(bondTrack, "Bond track base"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
