"""Pass 19 round 5: the bond track gets a quiet base line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_bond_track_base_line(self) -> None:
        check_pin(self, ART, MAP_ART, '"Bond track base"', '\tlocal bondTrackBase = frame(bondTrack, "Bond track base", UDim2.fromScale(0.02, 0.78), UDim2.fromScale(0.96, 0.1), FRAME_INK)\n\tbondTrackBase.BackgroundTransparency = 0.55\n\tbondTrackBase.ZIndex = 4', '\tbondTrackLip.ZIndex = 4\n', '\tlocal bondBand = frame(bondTrack, "Bond band"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
