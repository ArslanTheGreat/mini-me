"""Pass 37 round 19: Description strap cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass37_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description strap cap left', '\tlocal descriptionStrapCapLeft = frame(page, "Description strap cap left", UDim2.fromScale(0.055, 0.35), UDim2.fromScale(0.008, 0.36), FRAME_RIM)\n\tdescriptionStrapCapLeft.BackgroundTransparency = 0.55\n\tdescriptionStrapCapLeft.ZIndex = 5', 'local descriptionStrapCapBottom = frame(page, "Description strap cap bottom"', 'local sentencePlate = frame(page, "Sentence plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
