"""Pass 26 round 11: Token plate corner bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Token plate corner bottom left', '\tlocal plateCornerBottomLeft = frame(tokenPlate, "Token plate corner bottom left", UDim2.fromOffset(2, 10), UDim2.fromOffset(1, 1), FRAME_RIM)\n\tplateCornerBottomLeft.BackgroundTransparency = 0.6\n\tplateCornerBottomLeft.ZIndex = 5', '\tplateCornerTopRight.ZIndex = 5', '\ttoken(root, rank.token, rank.colour)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
