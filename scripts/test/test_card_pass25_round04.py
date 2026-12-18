"""Pass 25 round 04: Text box base corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Text box base corner right', '\tlocal textBoxBaseCornerRight = frame(root, "Text box base corner right", UDim2.fromOffset(86, 131), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\ttextBoxBaseCornerRight.BackgroundTransparency = 0.6\n\ttextBoxBaseCornerRight.ZIndex = 4', '\ttextBoxBaseCornerLeft.ZIndex = 4', '\tlocal abilityPlate = frame(root, "Ability plate"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
