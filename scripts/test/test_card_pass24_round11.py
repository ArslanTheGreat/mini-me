"""Pass 24 round 11: Detail mount side foot right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount side foot right', 'local detailMountSideFootRight = Instance.new("Frame")\ndetailMountSideFootRight.Name = "Detail mount side foot right"\ndetailMountSideFootRight.Position = UDim2.new(1, -2, 1, -3)\ndetailMountSideFootRight.Size = UDim2.new(0, 1, 0, 1)\ndetailMountSideFootRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountSideFootRight.BackgroundTransparency = 0.7\ndetailMountSideFootRight.BorderSizePixel = 0\ndetailMountSideFootRight.ZIndex = 38\ndetailMountSideFootRight.Parent = detailMount', 'detailMountSideFootLeft.Parent = detailMount', 'detailCard = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
