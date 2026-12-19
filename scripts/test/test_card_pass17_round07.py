"""Pass 17 round 7: deeper dark stroke on the card stat row."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_stat_stroke_deep(self) -> None:
        check_pin(self, 'statLabel.TextStrokeTransparency = 0.25',
            '\tstatLabel.TextStrokeTransparency = 0.25',
            'statLabel.TextStrokeTransparency = 0.55', '-- not met: dark, quiet, and still a card')


if __name__ == "__main__":
    unittest.main(verbosity=2)
