"""Pass 38 round 20: Detail mount top cap right and pass 38 guard."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass38_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / "scripts" / "test"


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail mount top cap right', 'local detailMountTopCapRight = Instance.new("Frame")\ndetailMountTopCapRight.Name = "Detail mount top cap right"\ndetailMountTopCapRight.Position = UDim2.new(1, -2, 0, 1)\ndetailMountTopCapRight.Size = UDim2.fromOffset(1, 1)\ndetailMountTopCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountTopCapRight.BackgroundTransparency = 0.60\ndetailMountTopCapRight.BorderSizePixel = 0\ndetailMountTopCapRight.ZIndex = 38\ndetailMountTopCapRight.Parent = detailMount', 'local detailMountTop = Instance.new("Frame")', 'local detailMountLip = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
