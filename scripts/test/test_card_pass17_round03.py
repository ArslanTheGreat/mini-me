"""Pass 17 round 3: dark ink plate behind the ability row boosts ability contrast."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_ability_plate(self) -> None:
        check_pin(self, '"Ability plate"',
            '\tlocal abilityPlate = frame(root, "Ability plate", UDim2.fromOffset(11, 108), UDim2.fromOffset(74, 11), INK)\n'
            '\tabilityPlate.BackgroundTransparency = 0.4\n'
            '\tabilityPlate.ZIndex = 4',
            'textBoxRail.ZIndex = 4', 'local abilityRule = frame(root, "Ability rule bold"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
