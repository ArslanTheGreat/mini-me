"""Pass 32 round 14: Detail mount rail cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount rail cap right', 'local detailMountRailCapRight = Instance.new("Frame")\ndetailMountRailCapRight.Name = "Detail mount rail cap right"\ndetailMountRailCapRight.Position = UDim2.new(1, -10, 0, 2)\ndetailMountRailCapRight.Size = UDim2.fromOffset(2, 3)\ndetailMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountRailCapRight.BackgroundTransparency = 0.65\ndetailMountRailCapRight.BorderSizePixel = 0\ndetailMountRailCapRight.ZIndex = 38\ndetailMountRailCapRight.Parent = detailMount', 'detailMountRailCapLeft.ZIndex = 38', 'local detailMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
