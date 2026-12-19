"""Pass 19 round 9: the detail panel gets a quiet right side rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_detail_right_side_rail(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail side right"', 'local detailSideRight = Instance.new("Frame")\ndetailSideRight.Name = "Detail side right"\ndetailSideRight.Position = UDim2.new(1, -3, 0, DETAIL_HEADER_H + 4)\ndetailSideRight.Size = UDim2.new(0, 1, 1, -(DETAIL_HEADER_H + 8))\ndetailSideRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailSideRight.BackgroundTransparency = 0.7\ndetailSideRight.BorderSizePixel = 0\ndetailSideRight.ZIndex = 38\ndetailSideRight.Parent = detailPanel', 'detailSideLeft.Parent = detailPanel\n', '\nlocal detailTitle = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
