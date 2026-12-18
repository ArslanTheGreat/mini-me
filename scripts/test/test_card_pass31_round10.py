"""Pass 31 round 10: Binder rule right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass31_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, CLIENT, MAP_CLIENT, 'Binder rule cap right', 'local binderRuleCapRight = Instance.new("Frame")\nbinderRuleCapRight.Name = "Binder rule cap right"\nbinderRuleCapRight.Position = UDim2.new(1, -3, 0, -1)\nbinderRuleCapRight.Size = UDim2.fromOffset(3, 3)\nbinderRuleCapRight.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\nbinderRuleCapRight.BackgroundTransparency = 0.50\nbinderRuleCapRight.BorderSizePixel = 0\nbinderRuleCapRight.ZIndex = 31\nbinderRuleCapRight.Parent = binderRule', 'binderRule.Parent = page', 'local binderBand = Instance.new("Frame")')


if __name__ == "__main__":
    unittest.main(verbosity=2)
