"""Pass 17 round 6: deeper dark stroke on the card ability name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_ability_stroke_deep(self) -> None:
        check_pin(self, 'attackLabel.TextStrokeTransparency = 0.3',
            '\tattackLabel.TextStrokeTransparency = 0.3',
            'attackLabel.TextStrokeTransparency = 0.6', '-- 7. the stat strip')


if __name__ == "__main__":
    unittest.main(verbosity=2)
