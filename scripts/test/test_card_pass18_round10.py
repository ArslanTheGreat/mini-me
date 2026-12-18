"""Pass 18 round 10: bold stone separator under the detail header."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass18_pin import CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_detail_rule_bold(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, '"Detail rule bold"',
            'local detailRuleBold = Instance.new("Frame")\ndetailRuleBold.Name = "Detail rule bold"\ndetailRuleBold.Position = UDim2.fromOffset(DETAIL_PAD, DETAIL_HEADER_H - 3)\ndetailRuleBold.Size = UDim2.new(1, -DETAIL_PAD * 2, 0, 2)\ndetailRuleBold.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\ndetailRuleBold.BackgroundTransparency = 0.45\ndetailRuleBold.BorderSizePixel = 0\ndetailRuleBold.ZIndex = 39\ndetailRuleBold.Parent = detailPanel\n',
            'detailRule.Parent = detailPanel', 'local detailFoot = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
