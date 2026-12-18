"""Pass 38 round 19: Detail mount top cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount top cap left', 'local detailMountTopCapLeft = Instance.new("Frame")\ndetailMountTopCapLeft.Name = "Detail mount top cap left"\ndetailMountTopCapLeft.Position = UDim2.fromOffset(1, 1)\ndetailMountTopCapLeft.Size = UDim2.fromOffset(1, 1)\ndetailMountTopCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountTopCapLeft.BackgroundTransparency = 0.60\ndetailMountTopCapLeft.BorderSizePixel = 0\ndetailMountTopCapLeft.ZIndex = 38\ndetailMountTopCapLeft.Parent = detailMount', 'local detailMountTop = Instance.new("Frame")', 'local detailMountLip = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
