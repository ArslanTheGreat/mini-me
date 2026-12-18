"""Pass 38 round 20: Description strap cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description strap cap right', '\tlocal descriptionStrapCapRight = frame(page, "Description strap cap right", UDim2.fromScale(0.087, 0.35), UDim2.fromScale(0.008, 0.36), FRAME_RIM)\n\tdescriptionStrapCapRight.BackgroundTransparency = 0.60\n\tdescriptionStrapCapRight.ZIndex = 5', 'local descriptionStrapCapBottom = frame(page, "Description strap cap bottom"', 'local sentencePlate = frame(page, "Sentence plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)

    unittest.main(verbosity=2)
