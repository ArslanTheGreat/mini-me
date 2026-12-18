"""Pass 31 round 16: Detail mount corner top right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount corner top right', 'local detailMountCornerTopRight = Instance.new("Frame")\ndetailMountCornerTopRight.Name = "Detail mount corner top right"\ndetailMountCornerTopRight.Position = UDim2.new(1, -2, 0, 1)\ndetailMountCornerTopRight.Size = UDim2.fromOffset(1, 1)\ndetailMountCornerTopRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountCornerTopRight.BackgroundTransparency = 0.6\ndetailMountCornerTopRight.BorderSizePixel = 0\ndetailMountCornerTopRight.ZIndex = 38\ndetailMountCornerTopRight.Parent = detailMount', 'detailMountCornerTopLeft.Parent = detailMount', 'for _, bracket in ipairs({')


if __name__ == "__main__":
    unittest.main(verbosity=2)
