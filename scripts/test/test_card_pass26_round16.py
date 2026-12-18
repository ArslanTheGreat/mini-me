"""Pass 26 round 16: Detail foot corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail foot corner right', 'local detailFootCornerRight = Instance.new("Frame")\ndetailFootCornerRight.Name = "Detail foot corner right"\ndetailFootCornerRight.Position = UDim2.new(1, -12, 1, -9)\ndetailFootCornerRight.Size = UDim2.fromOffset(10, 1)\ndetailFootCornerRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailFootCornerRight.BackgroundTransparency = 0.7\ndetailFootCornerRight.BorderSizePixel = 0\ndetailFootCornerRight.ZIndex = 38\ndetailFootCornerRight.Parent = detailPanel', 'detailFootCornerLeft.ZIndex = 38', 'local detailClose = CloseButton.make(detailPanel)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
