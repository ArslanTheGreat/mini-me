"""Pass 32 round 12: Detail top band cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail top band cap right', 'local detailTopBandCapRight = Instance.new("Frame")\ndetailTopBandCapRight.Name = "Detail top band cap right"\ndetailTopBandCapRight.Position = UDim2.new(1, -1, 0, -1)\ndetailTopBandCapRight.Size = UDim2.fromOffset(1, 4)\ndetailTopBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTopBandCapRight.BackgroundTransparency = 0.55\ndetailTopBandCapRight.BorderSizePixel = 0\ndetailTopBandCapRight.ZIndex = 39\ndetailTopBandCapRight.Parent = detailTopBand', 'detailTopBandCapLeft.ZIndex = 39', 'local detailSideLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
