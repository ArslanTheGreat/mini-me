"""Pass 21 round 15: Detail mount top inner rail."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass21_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail mount rail top"', 'local detailMountRail = Instance.new("Frame")\ndetailMountRail.Name = "Detail mount rail top"\ndetailMountRail.Position = UDim2.fromOffset(10, 3)\ndetailMountRail.Size = UDim2.new(1, -20, 0, 1)\ndetailMountRail.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountRail.BackgroundTransparency = 0.75\ndetailMountRail.BorderSizePixel = 0\ndetailMountRail.ZIndex = 38\ndetailMountRail.Parent = detailMount\n', 'local detailMountLip = Instance.new("Frame")', 'local detailMountBase = Instance.new("Frame")')
