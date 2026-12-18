"""Pass 36 round 17: Art inset corner bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass36_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Art inset corner bottom left', '\tlocal artInsetCornerBottomLeft = frame(art, "Art inset corner bottom left", UDim2.fromOffset(3, 45), UDim2.fromOffset(2, 2), FRAME_RIM)\n\tartInsetCornerBottomLeft.BackgroundTransparency = 0.60\n\tartInsetCornerBottomLeft.ZIndex = 4', 'local artInsetBottom = frame(art, "Art inset bottom"', 'local artInsetLine = Instance.new("UIStroke")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
