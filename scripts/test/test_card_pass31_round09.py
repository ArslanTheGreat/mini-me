"""Pass 31 round 09: Binder rule left."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Binder rule cap left', 'local binderRuleCapLeft = Instance.new("Frame")\nbinderRuleCapLeft.Name = "Binder rule cap left"\nbinderRuleCapLeft.Position = UDim2.fromOffset(0, -1)\nbinderRuleCapLeft.Size = UDim2.fromOffset(3, 3)\nbinderRuleCapLeft.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nbinderRuleCapLeft.BackgroundTransparency = 0.55\nbinderRuleCapLeft.BorderSizePixel = 0\nbinderRuleCapLeft.ZIndex = 31\nbinderRuleCapLeft.Parent = binderRule', 'binderRule.Parent = page', 'local binderBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
