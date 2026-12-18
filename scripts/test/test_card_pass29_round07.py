"""Pass 29 round 07: Binder band cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Binder band cap left', 'local binderBandCapLeft = Instance.new("Frame")\nbinderBandCapLeft.Name = "Binder band cap left"\nbinderBandCapLeft.Position = UDim2.new(0, 0, 0, -1)\nbinderBandCapLeft.Size = UDim2.fromOffset(2, 4)\nbinderBandCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nbinderBandCapLeft.BackgroundTransparency = 0.55\nbinderBandCapLeft.BorderSizePixel = 0\nbinderBandCapLeft.ZIndex = 31\nbinderBandCapLeft.Parent = binderBand', 'binderBand.Parent = page', 'local binderBandCapRight = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
