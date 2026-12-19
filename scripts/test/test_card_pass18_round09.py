"""Pass 18 round 9: dark ink core behind the detail header title."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_detail_title_plate(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail title plate"',
            'local detailTitlePlate = Instance.new("Frame")\ndetailTitlePlate.Name = "Detail title plate"\ndetailTitlePlate.Position = UDim2.fromOffset(DETAIL_PAD - 4, 4)\ndetailTitlePlate.Size = UDim2.new(1, -(DETAIL_PAD * 2 + CloseButton.W + CloseButton.INSET - 4), 0, 27)\ndetailTitlePlate.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\ndetailTitlePlate.BackgroundTransparency = 0.35\ndetailTitlePlate.BorderSizePixel = 0\ndetailTitlePlate.ZIndex = 38\ndetailTitlePlate.Parent = detailPanel\n',
            'detailTitle.Parent = detailPanel', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
