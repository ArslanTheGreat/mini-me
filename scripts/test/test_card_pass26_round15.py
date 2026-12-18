"""Pass 26 round 15: Detail foot corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail foot corner left', 'local detailFootCornerLeft = Instance.new("Frame")\ndetailFootCornerLeft.Name = "Detail foot corner left"\ndetailFootCornerLeft.Position = UDim2.new(0, 2, 1, -9)\ndetailFootCornerLeft.Size = UDim2.fromOffset(10, 1)\ndetailFootCornerLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailFootCornerLeft.BackgroundTransparency = 0.7\ndetailFootCornerLeft.BorderSizePixel = 0\ndetailFootCornerLeft.ZIndex = 38\ndetailFootCornerLeft.Parent = detailPanel', 'detailFootBand.ZIndex = 39', 'local detailClose = CloseButton.make(detailPanel)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
