"""Pass 20 round 4: Art inset right rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, '"Art inset right"', '\tlocal artInsetRight = frame(art, "Art inset right", UDim2.fromOffset(80, 3), UDim2.fromOffset(1, 44), FRAME_RIM)\n\tartInsetRight.BackgroundTransparency = 0.65\n\tartInsetRight.ZIndex = 4\n', '\tlocal artInsetLeft = frame(art, "Art inset left",', '\tlocal artInsetLine = Instance.new("UIStroke")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
