"""Pass 27 round 15: Detail rule cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass27_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Detail rule cap left', 'local detailRuleCapLeft = Instance.new("Frame")\ndetailRuleCapLeft.Name = "Detail rule cap left"\ndetailRuleCapLeft.Position = UDim2.fromOffset(0, -1)\ndetailRuleCapLeft.Size = UDim2.fromOffset(3, 3)\ndetailRuleCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailRuleCapLeft.BackgroundTransparency = 0.55\ndetailRuleCapLeft.BorderSizePixel = 0\ndetailRuleCapLeft.ZIndex = 39\ndetailRuleCapLeft.Parent = detailRule', 'detailRule.Parent = detailPanel', 'local detailRuleBold = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
