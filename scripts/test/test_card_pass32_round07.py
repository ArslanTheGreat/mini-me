"""Pass 32 round 07: Detail mount rail left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount rail cap left', 'local detailMountRailCapLeft = Instance.new("Frame")\ndetailMountRailCapLeft.Name = "Detail mount rail cap left"\ndetailMountRailCapLeft.Position = UDim2.fromOffset(8, 3)\ndetailMountRailCapLeft.Size = UDim2.fromOffset(2, 1)\ndetailMountRailCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountRailCapLeft.BackgroundTransparency = 0.65\ndetailMountRailCapLeft.BorderSizePixel = 0\ndetailMountRailCapLeft.ZIndex = 38\ndetailMountRailCapLeft.Parent = detailMount', 'detailMountRail.Parent = detailMount', 'local detailMountBase = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
