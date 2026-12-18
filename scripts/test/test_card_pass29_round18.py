"""Pass 29 round 18: Detail title plate corner top right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner top right', 'local detailTitlePlateCornerTopRight = Instance.new("Frame")\ndetailTitlePlateCornerTopRight.Name = "Detail title plate corner top right"\ndetailTitlePlateCornerTopRight.Position = UDim2.new(1, -7, 0, 2)\ndetailTitlePlateCornerTopRight.Size = UDim2.fromOffset(1, 1)\ndetailTitlePlateCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateCornerTopRight.BackgroundTransparency = 0.7\ndetailTitlePlateCornerTopRight.BorderSizePixel = 0\ndetailTitlePlateCornerTopRight.ZIndex = 39\ndetailTitlePlateCornerTopRight.Parent = detailTitlePlate', 'detailTitlePlateCornerTopLeft.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
