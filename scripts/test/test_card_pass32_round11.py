"""Pass 32 round 11: Detail top band cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass32_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail top band cap left', 'local detailTopBandCapLeft = Instance.new("Frame")\ndetailTopBandCapLeft.Name = "Detail top band cap left"\ndetailTopBandCapLeft.Position = UDim2.fromOffset(0, -1)\ndetailTopBandCapLeft.Size = UDim2.fromOffset(1, 4)\ndetailTopBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailTopBandCapLeft.BackgroundTransparency = 0.55\ndetailTopBandCapLeft.BorderSizePixel = 0\ndetailTopBandCapLeft.ZIndex = 39\ndetailTopBandCapLeft.Parent = detailTopBand', 'detailTopBand.Parent = detailPanel', 'local detailTopBandCapRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
