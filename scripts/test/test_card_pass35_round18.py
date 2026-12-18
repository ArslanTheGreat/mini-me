"""Pass 35 round 18: Art inset corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass35_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Art inset corner bottom right', '\tlocal artInsetCornerBottomRight = frame(art, "Art inset corner bottom right", UDim2.fromOffset(79, 45), UDim2.fromOffset(2, 2), FRAME_RIM)\n\tartInsetCornerBottomRight.BackgroundTransparency = 0.55\n\tartInsetCornerBottomRight.ZIndex = 4', 'local artInsetBottom = frame(art, "Art inset bottom"', 'local artInsetLine = Instance.new("UIStroke")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
