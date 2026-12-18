"""Pass 18 round 13: full 2 px stone top band on the detail panel."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_detail_top_band(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail top band"',
            'local detailTopBand = Instance.new("Frame")\ndetailTopBand.Name = "Detail top band"\ndetailTopBand.Position = UDim2.fromOffset(2, 2)\ndetailTopBand.Size = UDim2.new(1, -4, 0, 2)\ndetailTopBand.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTopBand.BackgroundTransparency = 0.45\ndetailTopBand.BorderSizePixel = 0\ndetailTopBand.ZIndex = 39\ndetailTopBand.Parent = detailPanel\n',
            'detailTop.Parent = detailPanel', 'local detailTitle = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
