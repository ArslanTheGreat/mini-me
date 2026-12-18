"""Pass 38 round 17: Description strap corner top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description strap corner top left', '\tlocal descriptionStrapCornerTopLeft = frame(page, "Description strap corner top left", UDim2.fromScale(0.058, 0.333), UDim2.fromScale(0.006, 0.006), FRAME_RIM)\n\tdescriptionStrapCornerTopLeft.BackgroundTransparency = 0.55\n\tdescriptionStrapCornerTopLeft.ZIndex = 6', 'local descriptionStrapCapRight = frame(page, "Description strap cap right"', 'local sentencePlate = frame(page, "Sentence plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
