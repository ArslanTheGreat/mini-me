"""Pass 35 round 20: Art foot band cap right and pass 35 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass35_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Art foot band cap right', '\tlocal artFootBandCapRight = frame(root, "Art foot band cap right", UDim2.fromOffset(90, 85), UDim2.fromOffset(1, 4), FRAME_RIM)\n\tartFootBandCapRight.BackgroundTransparency = 0.60\n\tartFootBandCapRight.ZIndex = 4', 'local artFootBand = frame(root, "Art foot band"', 'local tokenBacking = frame(root, "Token backing"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
