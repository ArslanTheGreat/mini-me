"""Pass 16 round 18: bold 3 px stone rule separates description from stat strip."""
from __future__ import annotations
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass16_pin import check_pin


class CardPass16Round18(unittest.TestCase):
    def test_page_facts_rule(self) -> None:
        check_pin(
            self, "Page facts rule",
            '\tlocal pageFactsRule = frame(page, "Page facts rule", UDim2.fromScale(0.06, 0.748), UDim2.fromScale(0.88, 0.012), Color3.fromRGB(186, 176, 158))\n'
            '\tpageFactsRule.BackgroundTransparency = 0.35\n'
            '\tpageFactsRule.ZIndex = 3',
            'statRight.ZIndex = 2', 'local facts = text(page, "Facts"',
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
