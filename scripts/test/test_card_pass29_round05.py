"""Pass 29 round 05: Detail title plate corner top left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner top left', """local detailTitlePlateCornerTopLeft = Instance.new("Frame")
detailTitlePlateCornerTopLeft.Name = "Detail title plate corner top left"
detailTitlePlateCornerTopLeft.Position = UDim2.fromOffset(6, 2)
detailTitlePlateCornerTopLeft.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerTopLeft.BackgroundTransparency = 0.7
detailTitlePlateCornerTopLeft.BorderSizePixel = 0
detailTitlePlateCornerTopLeft.ZIndex = 39
detailTitlePlateCornerTopLeft.Parent = detailTitlePlate""", 'detailTitlePlateRailRight.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
