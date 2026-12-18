"""Pass 29 round 11: Detail foot band cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail foot band cap left', 'local detailFootBandCapLeft = Instance.new("Frame")\ndetailFootBandCapLeft.Name = "Detail foot band cap left"\ndetailFootBandCapLeft.Position = UDim2.fromOffset(0, -1)\ndetailFootBandCapLeft.Size = UDim2.fromOffset(1, 4)\ndetailFootBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailFootBandCapLeft.BackgroundTransparency = 0.6\ndetailFootBandCapLeft.BorderSizePixel = 0\ndetailFootBandCapLeft.ZIndex = 39\ndetailFootBandCapLeft.Parent = detailFootBand', 'detailFootBand.Parent = detailPanel', 'local detailFootCornerLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
