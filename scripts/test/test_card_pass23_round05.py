"""Pass 23 round 05: Token plate foot rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Token plate foot rail', '\tlocal plateFootRail = frame(tokenPlate, "Token plate foot rail", UDim2.fromOffset(3, 10), UDim2.fromOffset(8, 1), FRAME_RIM)\n\tplateFootRail.BackgroundTransparency = 0.6\n\tplateFootRail.ZIndex = 5\n', '\tlocal plateBase = frame(tokenPlate, "Plate base", UDim2.fromOffset(3, 11), UDim2.fromOffset(8, 1), FRAME_INK)\n\tplateBase.BackgroundTransparency = 0.55\n\tplateBase.ZIndex = 5\n', '\ttoken(root, rank.token, rank.colour)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
