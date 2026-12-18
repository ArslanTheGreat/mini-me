"""Pass 26 round 17: Detail title plate rail left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate rail left', 'local detailTitlePlateRailLeft = Instance.new("Frame")\ndetailTitlePlateRailLeft.Name = "Detail title plate rail left"\ndetailTitlePlateRailLeft.Position = UDim2.fromOffset(6, 3)\ndetailTitlePlateRailLeft.Size = UDim2.new(0, 1, 1, -6)\ndetailTitlePlateRailLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTitlePlateRailLeft.BackgroundTransparency = 0.7\ndetailTitlePlateRailLeft.BorderSizePixel = 0\ndetailTitlePlateRailLeft.ZIndex = 39\ndetailTitlePlateRailLeft.Parent = detailTitlePlate', 'detailTitlePlateRailBottom.ZIndex = 39', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
