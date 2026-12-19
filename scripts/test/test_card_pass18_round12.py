"""Pass 18 round 12: bold stone foot band in the detail panel."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_detail_foot_band(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail foot band"',
            'local detailFootBand = Instance.new("Frame")\ndetailFootBand.Name = "Detail foot band"\ndetailFootBand.AnchorPoint = Vector2.new(0.5, 1)\ndetailFootBand.Position = UDim2.new(0.5, 0, 1, -7)\ndetailFootBand.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 2)\ndetailFootBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailFootBand.BackgroundTransparency = 0.45\ndetailFootBand.BorderSizePixel = 0\ndetailFootBand.ZIndex = 39\ndetailFootBand.Parent = detailPanel\n',
            'detailFoot.Parent = detailPanel', 'detailClose = CloseButton.make(detailPanel)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
