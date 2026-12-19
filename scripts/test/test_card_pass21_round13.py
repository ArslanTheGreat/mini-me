"""Pass 21 round 13: Bond track right cap."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Bond track right"', '\tlocal bondTrackRight = frame(bondTrack, "Bond track right", UDim2.fromScale(0.96, 0.18), UDim2.fromScale(0.02, 0.64), FRAME_RIM)\n\tbondTrackRight.BackgroundTransparency = 0.6\n\tbondTrackRight.ZIndex = 4\n', '\tlocal bondTrackLeft = frame(bondTrack, "Bond track left"', '\tlocal bondTrackBase = frame(bondTrack, "Bond track base"')
