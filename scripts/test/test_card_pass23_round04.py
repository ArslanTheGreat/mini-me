"""Pass 23 round 04: Text box right rail foot."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Text box right rail foot', '\tlocal textBoxRightRailFoot = frame(root, "Text box right rail foot", UDim2.fromOffset(88, 130), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\ttextBoxRightRailFoot.BackgroundTransparency = 0.5\n\ttextBoxRightRailFoot.ZIndex = 4\n', '\tlocal textBoxRightRail = frame(root, "Text box right rail", UDim2.fromOffset(88, 110), UDim2.fromOffset(2, 20), Color3.fromRGB(186, 176, 158))\n\ttextBoxRightRail.BackgroundTransparency = 0.5\n\ttextBoxRightRail.ZIndex = 4\n', '\tlocal textBoxRail = frame(root, "Text box rail"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
