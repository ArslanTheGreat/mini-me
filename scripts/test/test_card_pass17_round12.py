"""Pass 17 round 12: dark core plate behind page facts boosts stat strip contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_facts_plate(self) -> None:
        check_pin(self, '"Facts plate"',
            '\tlocal factsPlate = frame(page, "Facts plate", UDim2.fromScale(0.08, 0.755), UDim2.fromScale(0.84, 0.10), INK)\n'
            '\tfactsPlate.BackgroundTransparency = 0.4\n'
            '\tfactsPlate.ZIndex = 4',
            'pageFactsRule.ZIndex = 3', 'local facts = text(page, "Facts"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
