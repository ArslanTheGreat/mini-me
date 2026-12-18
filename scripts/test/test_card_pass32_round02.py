"""Pass 32 round 02: Title lip cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Title lip cap right', '\tlocal titleLipCapRight = frame(root, "Title lip cap right", UDim2.fromOffset(88, 7), UDim2.fromOffset(1, 1), FRAME_RIM)\n\ttitleLipCapRight.BackgroundTransparency = 0.6\n\ttitleLipCapRight.ZIndex = 2', 'local titleLip = frame(root, "Title lip"', 'local titleAccent = frame(root, "Title accent"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
