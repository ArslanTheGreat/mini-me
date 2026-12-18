"""Pass 22 round 14: Detail mount foot inner line."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass22_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail mount foot line"', 'local detailMountFootLine = Instance.new("Frame")\ndetailMountFootLine.Name = "Detail mount foot line"\ndetailMountFootLine.Position = UDim2.new(0, 4, 1, -4)\ndetailMountFootLine.Size = UDim2.new(1, -8, 0, 1)\ndetailMountFootLine.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountFootLine.BackgroundTransparency = 0.75\ndetailMountFootLine.BorderSizePixel = 0\ndetailMountFootLine.ZIndex = 38\ndetailMountFootLine.Parent = detailMount\n', 'detailMountFoot.Parent = detailMount\n', 'local detailMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
