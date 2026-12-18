"""Pass 29 round 09: Detail top corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail top corner left', 'local detailTopCornerLeft = Instance.new("Frame")\ndetailTopCornerLeft.Name = "Detail top corner left"\ndetailTopCornerLeft.Position = UDim2.fromOffset(0, 0)\ndetailTopCornerLeft.Size = UDim2.fromOffset(1, 3)\ndetailTopCornerLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTopCornerLeft.BackgroundTransparency = 0.6\ndetailTopCornerLeft.BorderSizePixel = 0\ndetailTopCornerLeft.ZIndex = 39\ndetailTopCornerLeft.Parent = detailTop', 'detailTop.Parent = detailPanel', 'local detailTopCornerRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
