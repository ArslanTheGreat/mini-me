"""Pass 34 round 16: Name bar cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass34_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Name bar cap right', '\tlocal nameBarCapRight = frame(root, "Name bar cap right", UDim2.fromOffset(88, 33), UDim2.fromOffset(1, 3), FRAME_RIM)\n\tnameBarCapRight.BackgroundTransparency = 0.60\n\tnameBarCapRight.ZIndex = 3', 'local nameBar = frame(root, "Name bar"', 'local titleFoot = frame(root, "Title foot"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
