"""Pass 19 round 3: the token plate gets a quiet base line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_token_plate_base_line(self) -> None:
        check_pin(self, ART, MAP_ART, '"Plate base"', '\tlocal plateBase = frame(tokenPlate, "Plate base", UDim2.fromOffset(3, 11), UDim2.fromOffset(8, 1), FRAME_INK)\n\tplateBase.BackgroundTransparency = 0.55\n\tplateBase.ZIndex = 5', '\tplateTop.ZIndex = 5\n', '\ttoken(root, rank.token, rank.colour)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
