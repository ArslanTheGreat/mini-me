"""Pass 25 round 13: Detail title plate rail top."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass25_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate rail top', 'local detailTitlePlateRailTop = Instance.new("Frame")\ndetailTitlePlateRailTop.Name = "Detail title plate rail top"\ndetailTitlePlateRailTop.Position = UDim2.fromOffset(6, 2)\ndetailTitlePlateRailTop.Size = UDim2.new(1, -12, 0, 1)\ndetailTitlePlateRailTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateRailTop.BackgroundTransparency = 0.7\ndetailTitlePlateRailTop.BorderSizePixel = 0\ndetailTitlePlateRailTop.ZIndex = 39\ndetailTitlePlateRailTop.Parent = detailTitlePlate', 'detailTitlePlate.Parent = detailPanel', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
