"""Pass 20 round 7: Detail mount bottom foot."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail mount foot"', 'local detailMountFoot = Instance.new("Frame")\ndetailMountFoot.Name = "Detail mount foot"\ndetailMountFoot.Position = UDim2.new(0, 2, 1, -2)\ndetailMountFoot.Size = UDim2.new(1, -4, 0, 2)\ndetailMountFoot.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\ndetailMountFoot.BackgroundTransparency = 0.15\ndetailMountFoot.BorderSizePixel = 0\ndetailMountFoot.ZIndex = 38\ndetailMountFoot.Parent = detailMount\n', 'detailMountBase.Name = "Detail mount base"', 'detailMountLeft.Name = "Detail mount left"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
