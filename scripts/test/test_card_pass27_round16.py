"""Pass 27 round 16: Detail rule cap right."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail rule cap right', 'local detailRuleCapRight = Instance.new("Frame")\ndetailRuleCapRight.Name = "Detail rule cap right"\ndetailRuleCapRight.Position = UDim2.new(1, -3, 0, -1)\ndetailRuleCapRight.Size = UDim2.fromOffset(3, 3)\ndetailRuleCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailRuleCapRight.BackgroundTransparency = 0.55\ndetailRuleCapRight.BorderSizePixel = 0\ndetailRuleCapRight.ZIndex = 39\ndetailRuleCapRight.Parent = detailRule', 'detailRuleCapLeft.Parent = detailRule', 'local detailRuleBold = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
