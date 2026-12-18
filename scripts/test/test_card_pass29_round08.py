"""Pass 29 round 08: Detail title plate corner bottom right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner bottom right', """local detailTitlePlateCornerBottomRight = Instance.new("Frame")
detailTitlePlateCornerBottomRight.Name = "Detail title plate corner bottom right"
detailTitlePlateCornerBottomRight.Position = UDim2.new(1, -7, 1, -3)
detailTitlePlateCornerBottomRight.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerBottomRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerBottomRight.BackgroundTransparency = 0.7
detailTitlePlateCornerBottomRight.BorderSizePixel = 0
detailTitlePlateCornerBottomRight.ZIndex = 39
detailTitlePlateCornerBottomRight.Parent = detailTitlePlate""", 'detailTitlePlateCornerBottomLeft.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
