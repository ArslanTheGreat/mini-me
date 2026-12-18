"""Pass 33 round 16: Detail mount corner bottom right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount corner bottom right', 'local detailMountCornerBottomRight = Instance.new("Frame")\ndetailMountCornerBottomRight.Name = "Detail mount corner bottom right"\ndetailMountCornerBottomRight.Position = UDim2.new(1, -2, 1, -2)\ndetailMountCornerBottomRight.Size = UDim2.fromOffset(1, 2)\ndetailMountCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountCornerBottomRight.BackgroundTransparency = 0.6\ndetailMountCornerBottomRight.BorderSizePixel = 0\ndetailMountCornerBottomRight.ZIndex = 38\ndetailMountCornerBottomRight.Parent = detailMount', 'detailMountCornerBottomLeft.Parent = detailMount', 'for _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
