"""Pass 27 round 01: Facts plate rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Facts plate rail left', '\tlocal factsPlateRailLeft = frame(factsPlate, "Facts plate rail left", UDim2.fromScale(0.02, 0.14), UDim2.fromScale(0.02, 0.72), FRAME_RIM)\n\tfactsPlateRailLeft.BackgroundTransparency = 0.6\n\tfactsPlateRailLeft.ZIndex = 5', '\tfactsPlateBase.ZIndex = 5', '\tif type(g.family) ~= "string"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
