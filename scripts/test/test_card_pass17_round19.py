"""Pass 17 round 19: dark stroke on the heritage line makes the small label crisp."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass17_pin import check_pin


class T(unittest.TestCase):
    def test_heritage_stroke(self) -> None:
        check_pin(self, 'heritageLine.TextStrokeColor3 = TITLE_BAR_INK',
            '\t\theritageLine.TextStrokeColor3 = TITLE_BAR_INK\n'
            '\t\theritageLine.TextStrokeTransparency = 0.4',
            'heritageLine.TextSize = CardArt.LINE_SIZE', 'heritageLine.Position = UDim2.fromScale(0.09, 0.935)')


if __name__ == "__main__":
    unittest.main(verbosity=2)
