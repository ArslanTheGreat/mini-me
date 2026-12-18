"""Pass 27 round 18: Detail rule bold cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail rule bold cap right', 'local detailRuleBoldCapRight = Instance.new("Frame")\ndetailRuleBoldCapRight.Name = "Detail rule bold cap right"\ndetailRuleBoldCapRight.Position = UDim2.new(1, -3, 0, -1)\ndetailRuleBoldCapRight.Size = UDim2.fromOffset(3, 4)\ndetailRuleBoldCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailRuleBoldCapRight.BackgroundTransparency = 0.55\ndetailRuleBoldCapRight.BorderSizePixel = 0\ndetailRuleBoldCapRight.ZIndex = 39\ndetailRuleBoldCapRight.Parent = detailRuleBold', 'detailRuleBoldCapLeft.Parent = detailRuleBold', 'local detailFoot = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
