"""Pass 32 round 08: Description strap cap bottom."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description strap cap bottom', '\tlocal descriptionStrapCapBottom = frame(page, "Description strap cap bottom", UDim2.fromScale(0.058, 0.706), UDim2.fromScale(0.034, 0.014), FRAME_RIM)\n\tdescriptionStrapCapBottom.BackgroundTransparency = 0.5\n\tdescriptionStrapCapBottom.ZIndex = 5', '\tdescriptionStrapCapTop.ZIndex = 5', '\tlocal sentencePlate = frame')


if __name__ == "__main__":
    unittest.main(verbosity=2)
