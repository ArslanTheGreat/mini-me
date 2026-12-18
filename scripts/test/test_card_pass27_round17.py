"""Pass 27 round 17: Detail rule bold cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail rule bold cap left', 'local detailRuleBoldCapLeft = Instance.new("Frame")\ndetailRuleBoldCapLeft.Name = "Detail rule bold cap left"\ndetailRuleBoldCapLeft.Position = UDim2.fromOffset(0, -1)\ndetailRuleBoldCapLeft.Size = UDim2.fromOffset(3, 4)\ndetailRuleBoldCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailRuleBoldCapLeft.BackgroundTransparency = 0.55\ndetailRuleBoldCapLeft.BorderSizePixel = 0\ndetailRuleBoldCapLeft.ZIndex = 39\ndetailRuleBoldCapLeft.Parent = detailRuleBold', 'detailRuleBold.Parent = detailPanel', 'local detailFoot = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
