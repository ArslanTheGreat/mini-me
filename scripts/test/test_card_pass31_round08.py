"""Pass 31 round 08: Detail mount rail right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount rail cap right', 'local detailMountRailCapRight = Instance.new("Frame")\ndetailMountRailCapRight.Name = "Detail mount rail cap right"\ndetailMountRailCapRight.Position = UDim2.new(1, -10, 0, 3)\ndetailMountRailCapRight.Size = UDim2.fromOffset(2, 1)\ndetailMountRailCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountRailCapRight.BackgroundTransparency = 0.60\ndetailMountRailCapRight.BorderSizePixel = 0\ndetailMountRailCapRight.ZIndex = 38\ndetailMountRailCapRight.Parent = detailMount', 'detailMountRail.Parent = detailMount', 'local detailMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
