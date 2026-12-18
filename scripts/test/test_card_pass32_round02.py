"""Pass 32 round 02: Frame top lip cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Frame top lip cap right', '\tlocal frameTopLipCapRight = frame(root, "Frame top lip cap right", UDim2.fromOffset(81, 3), UDim2.fromOffset(1, 3), FRAME_RIM)\n\tframeTopLipCapRight.BackgroundTransparency = 0.5\n\tframeTopLipCapRight.ZIndex = 2', '\tframeTopLipCapLeft.ZIndex = 2', '\t-- 2d. one static 1 px shine line')


if __name__ == "__main__":
    unittest.main(verbosity=2)
