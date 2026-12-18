"""Pass 32 round 07: Description strap cap top."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description strap cap top', '\tlocal descriptionStrapCapTop = frame(page, "Description strap cap top", UDim2.fromScale(0.058, 0.333), UDim2.fromScale(0.034, 0.014), FRAME_RIM)\n\tdescriptionStrapCapTop.BackgroundTransparency = 0.5\n\tdescriptionStrapCapTop.ZIndex = 5', '\tdescriptionStrap.ZIndex = 4', '\tlocal descriptionStrapCapBottom')


if __name__ == "__main__":
    unittest.main(verbosity=2)
