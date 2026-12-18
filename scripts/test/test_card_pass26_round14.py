"""Pass 26 round 14: Detail side corner right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail side corner right', 'local detailSideCornerRight = Instance.new("Frame")\ndetailSideCornerRight.Name = "Detail side corner right"\ndetailSideCornerRight.Position = UDim2.new(1, -3, 0, DETAIL_HEADER_H)\ndetailSideCornerRight.Size = UDim2.fromOffset(1, 4)\ndetailSideCornerRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailSideCornerRight.BackgroundTransparency = 0.7\ndetailSideCornerRight.BorderSizePixel = 0\ndetailSideCornerRight.ZIndex = 38\ndetailSideCornerRight.Parent = detailPanel', 'detailSideCornerLeft.ZIndex = 38', 'local detailTitle = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
