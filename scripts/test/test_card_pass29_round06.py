"""Pass 29 round 06: Detail title plate corner top right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail title plate corner top right', """local detailTitlePlateCornerTopRight = Instance.new("Frame")
detailTitlePlateCornerTopRight.Name = "Detail title plate corner top right"
detailTitlePlateCornerTopRight.Position = UDim2.new(1, -7, 0, 2)
detailTitlePlateCornerTopRight.Size = UDim2.fromOffset(1, 1)
detailTitlePlateCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailTitlePlateCornerTopRight.BackgroundTransparency = 0.7
detailTitlePlateCornerTopRight.BorderSizePixel = 0
detailTitlePlateCornerTopRight.ZIndex = 39
detailTitlePlateCornerTopRight.Parent = detailTitlePlate""", 'detailTitlePlateCornerTopLeft.Parent = detailTitlePlate', 'local detailRule = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
