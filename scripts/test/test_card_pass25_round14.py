"""Pass 25 round 14: Detail title plate rail bottom."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate rail bottom', 'local detailTitlePlateRailBottom = Instance.new("Frame")\ndetailTitlePlateRailBottom.Name = "Detail title plate rail bottom"\ndetailTitlePlateRailBottom.Position = UDim2.new(0, 6, 1, -2)\ndetailTitlePlateRailBottom.Size = UDim2.new(1, -12, 0, 1)\ndetailTitlePlateRailBottom.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateRailBottom.BackgroundTransparency = 0.7\ndetailTitlePlateRailBottom.BorderSizePixel = 0\ndetailTitlePlateRailBottom.ZIndex = 39\ndetailTitlePlateRailBottom.Parent = detailTitlePlate', 'detailTitlePlateRailTop.ZIndex = 39', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
