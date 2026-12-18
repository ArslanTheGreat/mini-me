"""Pass 26 round 18: Detail title plate rail right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate rail right', 'local detailTitlePlateRailRight = Instance.new("Frame")\ndetailTitlePlateRailRight.Name = "Detail title plate rail right"\ndetailTitlePlateRailRight.Position = UDim2.new(1, -7, 0, 3)\ndetailTitlePlateRailRight.Size = UDim2.new(0, 1, 1, -6)\ndetailTitlePlateRailRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateRailRight.BackgroundTransparency = 0.7\ndetailTitlePlateRailRight.BorderSizePixel = 0\ndetailTitlePlateRailRight.ZIndex = 39\ndetailTitlePlateRailRight.Parent = detailTitlePlate', 'detailTitlePlateRailLeft.ZIndex = 39', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
