"""Pass 26 round 13: Detail side corner left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass26_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail side corner left', 'local detailSideCornerLeft = Instance.new("Frame")\ndetailSideCornerLeft.Name = "Detail side corner left"\ndetailSideCornerLeft.Position = UDim2.fromOffset(2, DETAIL_HEADER_H)\ndetailSideCornerLeft.Size = UDim2.fromOffset(1, 4)\ndetailSideCornerLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailSideCornerLeft.BackgroundTransparency = 0.7\ndetailSideCornerLeft.BorderSizePixel = 0\ndetailSideCornerLeft.ZIndex = 38\ndetailSideCornerLeft.Parent = detailPanel', 'detailSideRight.ZIndex = 38', 'local detailTitle = Instance.new("TextLabel")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
