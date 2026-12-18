"""Pass 23 round 02: Frame rail foot right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass23_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Frame rail foot right', '\tlocal frameRailFootRight = frame(root, "Frame rail foot right", UDim2.fromOffset(91, 125), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\tframeRailFootRight.BackgroundTransparency = 0.65\n\tframeRailFootRight.ZIndex = 2\n', '\tlocal frameRailFootLeft = frame(root, "Frame rail foot left", UDim2.fromOffset(3, 125), UDim2.fromOffset(2, 1), Color3.fromRGB(186, 176, 158))\n\tframeRailFootLeft.BackgroundTransparency = 0.65\n\tframeRailFootLeft.ZIndex = 2\n', '\tlocal frameTopLip = frame(root, "Frame top lip"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
