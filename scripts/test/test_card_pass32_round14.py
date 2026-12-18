"""Pass 32 round 14: Detail mount foot right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount foot cap right', 'local detailMountFootCapRight = Instance.new("Frame")\ndetailMountFootCapRight.Name = "Detail mount foot cap right"\ndetailMountFootCapRight.Position = UDim2.new(1, -4, 1, -4)\ndetailMountFootCapRight.Size = UDim2.fromOffset(2, 1)\ndetailMountFootCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountFootCapRight.BackgroundTransparency = 0.60\ndetailMountFootCapRight.BorderSizePixel = 0\ndetailMountFootCapRight.ZIndex = 38\ndetailMountFootCapRight.Parent = detailMount', 'detailMountFootLine.Parent = detailMount', 'local detailMountLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
