"""Pass 20 round 6: Detail mount top lip."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass20_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail mount lip"', 'local detailMountLip = Instance.new("Frame")\ndetailMountLip.Name = "Detail mount lip"\ndetailMountLip.Position = UDim2.fromOffset(2, 0)\ndetailMountLip.Size = UDim2.new(1, -4, 0, 2)\ndetailMountLip.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailMountLip.BackgroundTransparency = 0.45\ndetailMountLip.BorderSizePixel = 0\ndetailMountLip.ZIndex = 38\ndetailMountLip.Parent = detailMount\n', 'detailMountTop.Name = "Detail mount top"', 'detailMountBase.Name = "Detail mount base"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
