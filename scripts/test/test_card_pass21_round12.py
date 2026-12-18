"""Pass 21 round 12: Bond track left cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Bond track left"', '\tlocal bondTrackLeft = frame(bondTrack, "Bond track left", UDim2.fromScale(0.02, 0.18), UDim2.fromScale(0.02, 0.64), FRAME_RIM)\n\tbondTrackLeft.BackgroundTransparency = 0.6\n\tbondTrackLeft.ZIndex = 4\n', '\tlocal bondTrackLip = frame(bondTrack, "Bond track lip"', '\tlocal bondTrackBase = frame(bondTrack, "Bond track base"')
