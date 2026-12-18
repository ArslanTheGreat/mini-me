"""Pass 29 round 04: Detail foot band cap right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail foot band cap right', """local detailFootBandCapRight = Instance.new("Frame")
detailFootBandCapRight.Name = "Detail foot band cap right"
detailFootBandCapRight.Position = UDim2.new(1, -(DETAIL_PAD + 3), 1, -7)
detailFootBandCapRight.Size = UDim2.fromOffset(3, 2)
detailFootBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)
detailFootBandCapRight.BackgroundTransparency = 0.45
detailFootBandCapRight.BorderSizePixel = 0
detailFootBandCapRight.ZIndex = 39
detailFootBandCapRight.Parent = detailPanel""", 'detailFootBandCapLeft.Parent = detailPanel', 'local detailFootCornerLeft = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
