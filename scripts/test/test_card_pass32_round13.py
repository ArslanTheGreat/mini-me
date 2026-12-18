"""Pass 32 round 13: Detail mount foot left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount foot cap left', 'local detailMountFootCapLeft = Instance.new("Frame")\ndetailMountFootCapLeft.Name = "Detail mount foot cap left"\ndetailMountFootCapLeft.Position = UDim2.new(0, 2, 1, -4)\ndetailMountFootCapLeft.Size = UDim2.fromOffset(2, 1)\ndetailMountFootCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountFootCapLeft.BackgroundTransparency = 0.65\ndetailMountFootCapLeft.BorderSizePixel = 0\ndetailMountFootCapLeft.ZIndex = 38\ndetailMountFootCapLeft.Parent = detailMount', 'detailMountFootLine.Parent = detailMount', 'local detailMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
