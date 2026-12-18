"""Pass 31 round 15: Detail mount corner top left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount corner top left', 'local detailMountCornerTopLeft = Instance.new("Frame")\ndetailMountCornerTopLeft.Name = "Detail mount corner top left"\ndetailMountCornerTopLeft.Position = UDim2.new(0, 1, 0, 1)\ndetailMountCornerTopLeft.Size = UDim2.fromOffset(1, 1)\ndetailMountCornerTopLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountCornerTopLeft.BackgroundTransparency = 0.6\ndetailMountCornerTopLeft.BorderSizePixel = 0\ndetailMountCornerTopLeft.ZIndex = 38\ndetailMountCornerTopLeft.Parent = detailMount', 'detailMountSideFootRight.Parent = detailMount', 'local detailMountCornerTopRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
