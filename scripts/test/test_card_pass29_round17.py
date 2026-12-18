"""Pass 29 round 17: Detail title plate corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner top left', 'local detailTitlePlateCornerTopLeft = Instance.new("Frame")\ndetailTitlePlateCornerTopLeft.Name = "Detail title plate corner top left"\ndetailTitlePlateCornerTopLeft.Position = UDim2.new(0, 6, 0, 2)\ndetailTitlePlateCornerTopLeft.Size = UDim2.fromOffset(1, 1)\ndetailTitlePlateCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateCornerTopLeft.BackgroundTransparency = 0.7\ndetailTitlePlateCornerTopLeft.BorderSizePixel = 0\ndetailTitlePlateCornerTopLeft.ZIndex = 39\ndetailTitlePlateCornerTopLeft.Parent = detailTitlePlate', 'detailTitlePlateRailRight.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
