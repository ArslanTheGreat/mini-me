"""Pass 26 round 03: Facts plate top rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Facts plate top rail', '\tlocal factsPlateTop = frame(factsPlate, "Facts plate top rail", UDim2.fromScale(0.02, 0.06), UDim2.fromScale(0.96, 0.04), TITLE_HIGHLIGHT_INK)\n\tfactsPlateTop.BackgroundTransparency = 0.55\n\tfactsPlateTop.ZIndex = 5', '\tfactsPlate.ZIndex = 4', '\tif type(g.family) ~= "string"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
