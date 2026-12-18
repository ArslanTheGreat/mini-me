"""Pass 24 round 10: Detail mount side foot left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass24_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount side foot left', 'local detailMountSideFootLeft = Instance.new("Frame")\ndetailMountSideFootLeft.Name = "Detail mount side foot left"\ndetailMountSideFootLeft.Position = UDim2.new(0, 1, 1, -3)\ndetailMountSideFootLeft.Size = UDim2.new(0, 1, 0, 1)\ndetailMountSideFootLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountSideFootLeft.BackgroundTransparency = 0.7\ndetailMountSideFootLeft.BorderSizePixel = 0\ndetailMountSideFootLeft.ZIndex = 38\ndetailMountSideFootLeft.Parent = detailMount', 'detailMountRight.Parent = detailMount', 'detailCard = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
