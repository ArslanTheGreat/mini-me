"""Pass 22 round 01: Text box rail foot."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Text box rail foot"', '\tlocal textBoxRailFoot = frame(root, "Text box rail foot", UDim2.fromOffset(7, 130), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\ttextBoxRailFoot.BackgroundTransparency = 0.5\n\ttextBoxRailFoot.ZIndex = 4\n', '\ttextBoxRail.ZIndex = 4\n', '\tlocal textBoxBase = frame(root, "Text box base"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
