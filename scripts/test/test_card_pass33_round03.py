"""Pass 33 round 03: Stat underline cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Stat underline cap left', '\tlocal statUnderlineCapLeft = frame(root, "Stat underline cap left", UDim2.fromOffset(9, 131), UDim2.fromOffset(1, 4), FRAME_RIM)\n\tstatUnderlineCapLeft.BackgroundTransparency = 0.5\n\tstatUnderlineCapLeft.ZIndex = 5', '\tstatUnderline.ZIndex = 4', '\tlocal statUnderlineCapRight')


if __name__ == "__main__":
    unittest.main(verbosity=2)
