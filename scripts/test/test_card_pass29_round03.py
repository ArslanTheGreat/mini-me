"""Pass 29 round 03: Detail foot band cap left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail foot band cap left', """local detailFootBandCapLeft = Instance.new("Frame")
detailFootBandCapLeft.Name = "Detail foot band cap left"
detailFootBandCapLeft.Position = UDim2.new(0, DETAIL_PAD, 1, -7)
detailFootBandCapLeft.Size = UDim2.fromOffset(3, 2)
detailFootBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootBandCapLeft.BackgroundTransparency = 0.45
detailFootBandCapLeft.BorderSizePixel = 0
detailFootBandCapLeft.ZIndex = 39
detailFootBandCapLeft.Parent = detailPanel""", 'detailFootBand.Parent = detailPanel', 'local detailFootCornerLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
