"""Pass 33 round 15: Detail mount corner bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass33_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount corner bottom left', 'local detailMountCornerBottomLeft = Instance.new("Frame")\ndetailMountCornerBottomLeft.Name = "Detail mount corner bottom left"\ndetailMountCornerBottomLeft.Position = UDim2.new(0, 1, 1, -2)\ndetailMountCornerBottomLeft.Size = UDim2.fromOffset(1, 2)\ndetailMountCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountCornerBottomLeft.BackgroundTransparency = 0.6\ndetailMountCornerBottomLeft.BorderSizePixel = 0\ndetailMountCornerBottomLeft.ZIndex = 38\ndetailMountCornerBottomLeft.Parent = detailMount', 'detailMountCornerTopRight.Parent = detailMount', 'local detailMountCornerBottomRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
