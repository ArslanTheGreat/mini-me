"""Pass 19 round 8: the detail panel gets a quiet left side rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass19_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_detail_left_side_rail(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail side left"', 'local detailSideLeft = Instance.new("Frame")\ndetailSideLeft.Name = "Detail side left"\ndetailSideLeft.Position = UDim2.fromOffset(2, DETAIL_HEADER_H + 4)\ndetailSideLeft.Size = UDim2.new(0, 1, 1, -(DETAIL_HEADER_H + 8))\ndetailSideLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailSideLeft.BackgroundTransparency = 0.7\ndetailSideLeft.BorderSizePixel = 0\ndetailSideLeft.ZIndex = 38\ndetailSideLeft.Parent = detailPanel', 'detailTopBand.Parent = detailPanel\n', '\nlocal detailTitle = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
