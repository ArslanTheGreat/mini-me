"""Pass 29 round 08: Binder band cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Binder band cap right', 'local binderBandCapRight = Instance.new("Frame")\nbinderBandCapRight.Name = "Binder band cap right"\nbinderBandCapRight.Position = UDim2.new(1, -2, 0, -1)\nbinderBandCapRight.Size = UDim2.fromOffset(2, 4)\nbinderBandCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nbinderBandCapRight.BackgroundTransparency = 0.55\nbinderBandCapRight.BorderSizePixel = 0\nbinderBandCapRight.ZIndex = 31\nbinderBandCapRight.Parent = binderBand', 'binderBandCapLeft.Parent = binderBand', "-- Pass 3 round 5: the bag's CARDS page opens full screen")


if __name__ == "__main__":
    unittest.main(verbosity=2)
