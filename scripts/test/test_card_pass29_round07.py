"""Pass 29 round 07: Detail title plate corner bottom left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner bottom left', """local detailTitlePlateCornerBottomLeft = Instance.new("Frame")
detailTitlePlateCornerBottomLeft.Name = "Detail title plate corner bottom left"
detailTitlePlateCornerBottomLeft.Position = UDim2.new(0, 6, 1, -3)
detailTitlePlateCornerBottomLeft.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerBottomLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerBottomLeft.BackgroundTransparency = 0.7
detailTitlePlateCornerBottomLeft.BorderSizePixel = 0
detailTitlePlateCornerBottomLeft.ZIndex = 39
detailTitlePlateCornerBottomLeft.Parent = detailTitlePlate""", 'detailTitlePlateCornerTopRight.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
