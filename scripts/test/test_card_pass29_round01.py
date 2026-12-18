"""Pass 29 round 01: Ability rule cap left."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass29_pin import ROOT, ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, check_pin

TESTS = ROOT / 'scripts' / 'test'


class T(unittest.TestCase):
    def test_round(self) -> None:
        check_pin(self, ART, MAP_ART, 'Ability rule cap left', '\tlocal abilityRuleCapLeft = frame(abilityRule, "Ability rule cap left", UDim2.fromOffset(0, -1), UDim2.fromOffset(2, 4), Color3.fromRGB(186, 176, 158))\n\tabilityRuleCapLeft.BackgroundTransparency = 0.55\n\tabilityRuleCapLeft.ZIndex = 5', '\tabilityRule.ZIndex = 5', '\tlocal abilityRuleCapRight = frame(abilityRule, "Ability rule cap right"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
