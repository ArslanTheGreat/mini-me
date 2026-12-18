"""Pass 29 round 19: Detail title plate corner bottom left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner bottom left', 'local detailTitlePlateCornerBottomLeft = Instance.new("Frame")\ndetailTitlePlateCornerBottomLeft.Name = "Detail title plate corner bottom left"\ndetailTitlePlateCornerBottomLeft.Position = UDim2.new(0, 6, 1, -3)\ndetailTitlePlateCornerBottomLeft.Size = UDim2.fromOffset(1, 1)\ndetailTitlePlateCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateCornerBottomLeft.BackgroundTransparency = 0.7\ndetailTitlePlateCornerBottomLeft.BorderSizePixel = 0\ndetailTitlePlateCornerBottomLeft.ZIndex = 39\ndetailTitlePlateCornerBottomLeft.Parent = detailTitlePlate', 'detailTitlePlateCornerTopRight.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
