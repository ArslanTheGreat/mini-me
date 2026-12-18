"""Pass 22 round 11: Bond track top rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Bond track top rail"', '\tlocal bondTrackTop = frame(bondTrack, "Bond track top rail", UDim2.fromScale(0.02, 0.04), UDim2.fromScale(0.96, 0.12), FRAME_RIM)\n\tbondTrackTop.BackgroundTransparency = 0.65\n\tbondTrackTop.ZIndex = 4\n', '\tbondTrackLip.ZIndex = 4\n', '\tlocal bondTrackLeft = frame(bondTrack, "Bond track left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
