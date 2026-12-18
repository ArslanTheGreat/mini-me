"""Pass 38 round 20: Description strap corner bottom right and pass 38 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Description strap corner bottom right', '\tlocal descriptionStrapCornerBottomRight = frame(page, "Description strap corner bottom right", UDim2.fromScale(0.086, 0.714), UDim2.fromScale(0.006, 0.006), FRAME_RIM)\n\tdescriptionStrapCornerBottomRight.BackgroundTransparency = 0.55\n\tdescriptionStrapCornerBottomRight.ZIndex = 6', 'local descriptionStrapCapRight = frame(page, "Description strap cap right"', 'local sentencePlate = frame(page, "Sentence plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
