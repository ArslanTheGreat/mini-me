"""Pass 16 round 11: bold 2 px stone rule between ability and stat rows."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round11(unittest.TestCase):
    def test_ability_rule_bold(self) -> None:
        check_pin(
            self, "Ability rule bold",
            '\tlocal abilityRule = frame(root, "Ability rule bold", UDim2.fromOffset(10, 120), UDim2.fromOffset(76, 2), Color3.fromRGB(186, 176, 158))\n'
            '\tabilityRule.BackgroundTransparency = 0.35\n'
            '\tabilityRule.ZIndex = 5',
            'textBoxRail.ZIndex = 4', 'local textRule = frame(root, "Text rule"',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
