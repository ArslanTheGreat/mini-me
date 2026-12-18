"""Pass 29 round 10: Detail top corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail top corner right', 'local detailTopCornerRight = Instance.new("Frame")\ndetailTopCornerRight.Name = "Detail top corner right"\ndetailTopCornerRight.Position = UDim2.new(1, -1, 0, 0)\ndetailTopCornerRight.Size = UDim2.fromOffset(1, 3)\ndetailTopCornerRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTopCornerRight.BackgroundTransparency = 0.6\ndetailTopCornerRight.BorderSizePixel = 0\ndetailTopCornerRight.ZIndex = 39\ndetailTopCornerRight.Parent = detailTop', 'detailTopCornerLeft.Parent = detailTop', 'local detailTopBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
