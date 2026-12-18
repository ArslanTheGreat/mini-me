"""Pass 24 round 04: Text box top corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Text box top corner right', '\tlocal textBoxTopCornerRight = frame(root, "Text box top corner right", UDim2.fromOffset(86, 107), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\ttextBoxTopCornerRight.BackgroundTransparency = 0.6\n\ttextBoxTopCornerRight.ZIndex = 4', '\ttextBoxTopCornerLeft.ZIndex = 4', '\tlocal textBoxSide = frame(root, "Text box side"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
