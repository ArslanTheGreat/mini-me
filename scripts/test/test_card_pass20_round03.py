"""Pass 20 round 3: Art inset left rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Art inset left"', '\tlocal artInsetLeft = frame(art, "Art inset left", UDim2.fromOffset(3, 3), UDim2.fromOffset(1, 44), FRAME_RIM)\n\tartInsetLeft.BackgroundTransparency = 0.6\n\tartInsetLeft.ZIndex = 4\n', '\tlocal artInset = frame(art, "Art inset",', '\tlocal artInsetLine = Instance.new("UIStroke")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
