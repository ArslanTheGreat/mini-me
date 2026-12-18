"""Pass 25 round 03: Text box base corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Text box base corner left', '\tlocal textBoxBaseCornerLeft = frame(root, "Text box base corner left", UDim2.fromOffset(8, 131), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\ttextBoxBaseCornerLeft.BackgroundTransparency = 0.6\n\ttextBoxBaseCornerLeft.ZIndex = 4', '\ttextBoxBase.ZIndex = 4', '\tlocal abilityPlate = frame(root, "Ability plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
